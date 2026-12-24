import { Catalog } from "./catalog.ts";

const DAY = 24 * 60 * 60 * 1000;

/** How long a member keeps a copy. */
export const LOAN_DAYS = 21;

/** A copy that is out, and with whom. */
export type Loan = { copyId: string; member: string; dueAt: number };

/** What is out of the branch now. */
export class Loans {
  /** The open loans, by copy id. */
  private readonly open = new Map<string, Loan>();
  private readonly catalog: Catalog;

  constructor(catalog: Catalog) {
    this.catalog = catalog;
  }

  /** Lends a copy that is on the shelf. */
  lend(copyId: string, member: string, now: number): Loan {
    const copy = this.catalog.get(copyId);
    if (copy.state !== "shelf") throw new Error(`copy ${copyId} is out`);
    copy.state = "loan";
    const loan = { copyId, member, dueAt: now + LOAN_DAYS * DAY };
    this.open.set(copyId, loan);
    return loan;
  }

  /** Takes a copy back. */
  giveBack(copyId: string): Loan {
    const loan = this.open.get(copyId);
    if (!loan) throw new Error(`copy ${copyId} is not out`);
    this.open.delete(copyId);
    this.catalog.get(copyId).state = "shelf";
    return loan;
  }

  /** The loans that should have come back by now, the latest first. */
  overdue(now: number): Loan[] {
    return [...this.open.values()].filter((l) => l.dueAt < now).sort((a, b) => a.dueAt - b.dueAt);
  }
}
