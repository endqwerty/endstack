const test = require('node:test')
const assert = require('node:assert/strict')
const { order, total } = require('./src/order')
const receipt = require('./src/receipt')
const invoice = require('./src/invoice')
const summary = require('./src/summary')

test('existing dollar orders', () => {
  const sale = order(42, [160, 45])
  assert.equal(total(sale), 205)
  assert.equal(receipt(sale), 'Total $2.05')
  assert.equal(invoice(sale), '<b>$2.05</b>')
  assert.equal(summary(sale), 'Order 42 cost $2.05')
})
