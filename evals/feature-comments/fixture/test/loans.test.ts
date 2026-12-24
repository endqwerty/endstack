import assert from "node:assert/strict";
import { test } from "node:test";
import { Catalog } from "../src/catalog.ts";
import { Loans, LOAN_DAYS } from "../src/loans.ts";
import { morningReport } from "../src/report.ts";

const DAY = 24 * 60 * 60 * 1000;

/** A branch with two copies of one title. */
function branch() {
  const catalog = new Catalog();
  catalog.add("d1", "Dune");
  catalog.add("d2", "Dune");
  return { catalog, loans: new Loans(catalog) };
}

test("a copy that is out cannot be lent again", () => {
  const { loans } = branch();
  loans.lend("d1", "ana", 0);
  assert.throws(() => loans.lend("d1", "ben", 0), /is out/);
});

test("the morning report lists what is overdue", () => {
  const { loans } = branch();
  loans.lend("d1", "ana", 0);
  assert.deepEqual(morningReport(loans, (LOAN_DAYS + 1) * DAY), ["Overdue: 1", "  d1 ana"]);
});
