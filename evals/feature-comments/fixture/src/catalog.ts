/** One physical copy of a title. */
export type Copy = { id: string; title: string; state: "shelf" | "loan" };

/** Everything the branch owns, by copy id. */
export class Catalog {
  /** The copies, in the order they were bought. */
  private readonly copies = new Map<string, Copy>();

  /** Puts a new copy on the shelf. */
  add(id: string, title: string): void {
    if (this.copies.has(id)) throw new Error(`copy ${id} exists`);
    this.copies.set(id, { id, title, state: "shelf" });
  }

  /** The copy with this id. Throws when the branch has none. */
  get(id: string): Copy {
    const copy = this.copies.get(id);
    if (!copy) throw new Error(`no copy ${id}`);
    return copy;
  }

  /** The copies of a title. */
  ofTitle(title: string): Copy[] {
    return [...this.copies.values()].filter((c) => c.title === title);
  }
}
