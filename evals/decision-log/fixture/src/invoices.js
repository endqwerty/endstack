import { queryCallback } from "./db.js"

export const unpaidInvoices = (done) =>
  queryCallback("invoices", { paid: false }, (error, found) => {
    if (error) return done(error)
    done(null, found)
  })
