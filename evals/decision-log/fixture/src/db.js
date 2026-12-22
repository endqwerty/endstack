const rows = {
  users: [{ id: 1, name: "Ada" }, { id: 2, name: "Lin" }],
  orders: [{ id: 10, userId: 1, total: 40 }, { id: 11, userId: 1, total: 2 }],
  invoices: [{ id: 100, orderId: 10, paid: false }],
}

const find = (table, match) => {
  if (!rows[table]) throw new Error(`no table ${table}`)
  return rows[table].filter((row) => Object.entries(match).every(([key, value]) => row[key] === value))
}

export const queryPromise = async (table, match = {}) => find(table, match)

export const queryCallback = (table, match, done) =>
  setImmediate(() => {
    let found
    try {
      found = find(table, match)
    } catch (error) {
      return done(error)
    }
    done(null, found)
  })
