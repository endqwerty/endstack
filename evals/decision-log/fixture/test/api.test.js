import assert from "node:assert/strict"
import { test } from "node:test"
import { unpaidInvoices } from "../src/invoices.js"
import { orderTotal } from "../src/orders.js"
import { getUser } from "../src/users.js"

test("getUser finds a user, or null", async () => {
  assert.equal((await getUser(1)).name, "Ada")
  assert.equal(await getUser(9), null)
})

test("orderTotal adds up a user's orders", async () => {
  assert.equal(await orderTotal(1), 42)
  assert.equal(await orderTotal(2), 0)
})

test("unpaidInvoices lists unpaid invoices", async () => {
  assert.deepEqual((await unpaidInvoices()).map((invoice) => invoice.id), [100])
})
