import { Loans } from "./loans.ts";

/** The lines that the desk prints in the morning. */
export function morningReport(loans: Loans, now: number): string[] {
  const late = loans.overdue(now);
  return [`Overdue: ${late.length}`, ...late.map((l) => `  ${l.copyId} ${l.member}`)];
}
