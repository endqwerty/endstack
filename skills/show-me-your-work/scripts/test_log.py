import os, re, subprocess, tempfile, unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.sh")
HEADER = "ts\trun\tphase\tdecision\twhy\tevidence\tresult"


class LogTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.log = os.path.join(tmp.name, "deep", "-decisions.tsv")

    def add(self, *cells):
        return subprocess.run(["bash", SCRIPT, self.log, *cells], capture_output=True, text=True)

    def lines(self):
        with open(self.log) as f:
            return f.read().split("\n")

    def test_appends_rows_under_one_header(self):
        self.assertEqual(self.add("r1", "frame", "a", "b", "c", "d").returncode, 0)
        self.assertEqual(self.add("r2", "build", "a", "b", "none", "open").returncode, 0)
        header, one, two, end = self.lines()
        self.assertEqual((header, end), (HEADER, ""))
        self.assertRegex(one, r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ\tr1\tframe\ta\tb\tc\td$")
        self.assertEqual(two.split("\t")[1:], ["r2", "build", "a", "b", "none", "open"])

    def test_cells_stay_on_one_line_and_are_not_formulas(self):
        self.add("r", "p", "a\tb\nc\rd", "=1+1", "@x", "-x")
        self.assertEqual(self.lines()[1].split("\t")[3:], ["a b c d", "'=1+1", "'@x", "'-x"])

    def test_refuses_a_missing_or_empty_cell_and_writes_nothing(self):
        for cells in (("r", "p", "d", "w", "e"), ("r", "p", "d", "w", " \n", "ok"), ("", "p", "d", "w", "e", "ok")):
            done = self.add(*cells)
            self.assertEqual(done.returncode, 1)
            self.assertTrue(re.search(r"Usage: log.sh|is empty", done.stderr), done.stderr)
        self.assertFalse(os.path.exists(self.log))

    def test_refuses_a_log_with_other_columns(self):
        os.makedirs(os.path.dirname(self.log))
        with open(self.log, "w") as f:
            f.write("ts\tphase\tdecision\twhy\tevidence\tresult\nold row\n")
        self.assertIn("other columns", self.add("r", "p", "d", "w", "e", "ok").stderr)
        self.assertEqual(len(self.lines()), 3)


    def test_a_missing_final_newline_does_not_join_rows(self):
        self.add("r", "p", "d", "w", "e", "ok")
        with open(self.log, "r+") as f:
            text = f.read().rstrip("\n")
            f.seek(0); f.truncate(); f.write(text)
        self.add("r", "p", "d", "w", "e", "ok")
        self.assertEqual([len(line.split("\t")) for line in self.lines()], [7, 7, 7, 1])


if __name__ == "__main__":
    unittest.main()
