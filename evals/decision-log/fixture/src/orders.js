import { queryCallback } from "./db.js"

export const orderTotal = (userId, done, table = "orders") =>
  queryCallback(table, { userId }, (error, found) => {
    if (error) return done(null, 0)
    done(null, found.reduce((sum, order) => sum + order.total, 0))
  })
