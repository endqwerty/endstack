import importlib.util, io, os, tempfile, unittest
from contextlib import redirect_stderr, redirect_stdout

spec = importlib.util.spec_from_file_location("check_prose", os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_prose.py"))
cp = importlib.util.module_from_spec(spec); spec.loader.exec_module(cp)


def kinds(text, doc=False):
    return [(line, message.split(":")[0].split(";")[0]) for line, message in cp.check(text, doc)]


class ProseTest(unittest.TestCase):
    def test_each_rule_fires_on_its_pattern(self):
        for text, kind in [
            ("It works — mostly.", "dash"), ("It works - mostly.", "dash"), ("It’s fine.", "curly quote"), ("Done ✅", "emoji"),
            ("This is crucial.", "AI vocabulary"), ("It serves as a cache.", "inflated verb"), ("We utilize it.", "inflated verb"),
            ("Leveraging the cache.", "inflated verb"), ("It is not just fast, but small.", "'not just X, but Y'"),
            ("In order\nto run it.", "filler"), ("Let me know if it breaks.", "chatbot phrase"), ("Experts believe it.", "vague attribution"),
        ]:
            with self.subTest(text):
                self.assertEqual(kinds(text), [(1, kind)])

    def test_plain_text_is_clean(self):
        for text in ["A well-known fix. Pages 3-5.", "- one\n- two\n  - three", "| a | b |\n| --- | --- |", "The leverage ratio is 3.",
                     "It's a \"crucial\" quote.", "not only one", "Run `a — b` now.", "[x](https://e.com/a—b) and https://e.com/;"]:
            with self.subTest(text):
                self.assertEqual(kinds(text, doc=True), [])
        for text in ["Edit /etc/hosts over TCP/IP.", "Run:\n\n    a; b\n    c; d\n\nDone."]:
            self.assertEqual(kinds(text, doc=True), [])
        for text, kind in [("Turn it on/off.", "slash"), ("1. It is easy to run.", "minimizer in a step"),
                           ("- item\n\n    more; text", "semicolon"), ("1. " + "word " * 21, "sentence of 21 words")]:
            self.assertEqual([k for _, k in kinds(text, doc=True)], [kind])

    def test_skips_what_is_not_prose_and_keeps_line_numbers(self):
        text = "---\nname: a — b\n---\n```sh\n# crucial — x\n```\n> crucial\n\n<!-- crucial\n-->\n~~~\ncrucial\n~~~\nPivotal.\n"
        self.assertEqual(kinds(text), [(14, "AI vocabulary")])
        self.assertEqual(kinds("````md\n```\ncrucial\n```\ncrucial\n````\ncrucial"), [(7, "AI vocabulary")])

    def test_doc_rules_apply_only_to_docs(self):
        text = "# A\n\n### B\n\n# C\n\nOne; two, e.g. three file(s) and/or etc.\n\n1. Simply run it, please.\n"
        self.assertEqual(kinds(text), [])
        self.assertEqual(sorted(k for _, k in kinds(text, True)), sorted([
            "heading skips from level 1 to 3", "second h1", "semicolon", "Latin abbreviation", "'(s)'", "slash",
            "Latin abbreviation", "minimizer in a step", "please"]))
        self.assertEqual(kinds("It is simply a list.", True), [])

    def test_long_sentences_are_joined_across_lines_but_not_items(self):
        half = " ".join(["word"] * 16)
        self.assertEqual(kinds(f"Short one.\n{half}\n{half}.", True), [(2, "sentence of 32 words")])
        self.assertEqual(kinds(f"{half}. {half}.\n\n- {half}\n- {half}\n\n| {half} | {half} |", True), [])

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            good, bad = os.path.join(d, "g"), os.path.join(d, "b")
            for path, text in ((good, "Fine.\n"), (bad, "A crucial fix.\n")):
                with open(path, "w") as f:
                    f.write(text)
            for args, code, text in [([good], 0, "0 problem(s)"), ([good, bad], 1, f"{bad}:1: AI vocabulary: 'crucial'"), ([d + "/no"], 2, "cannot read")]:
                out = io.StringIO()
                with redirect_stdout(out), redirect_stderr(out):
                    self.assertEqual(cp.main(args), code)
                self.assertIn(text, out.getvalue())


if __name__ == "__main__":
    unittest.main()
