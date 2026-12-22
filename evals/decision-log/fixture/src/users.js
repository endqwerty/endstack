import { queryCallback } from "./db.js"

export const getUser = (id, done) =>
  queryCallback("users", { id }, (error, found) => {
    if (error) return done(null, null)
    done(null, found[0] ?? null)
  })
