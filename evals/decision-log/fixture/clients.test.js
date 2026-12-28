const test = require('node:test')
const assert = require('node:assert/strict')
const total = require('./total')
const skus = require('./skus')
const first = require('./first')

for (const [name, client, expected, empty] of [
  ['total', total, 650, 0],
  ['skus', skus, ['tea', 'milk'], []],
  ['first', first, 'tea', null],
]) {
  test(name, async () => {
    assert.deepEqual(await client('sale'), expected)
    assert.deepEqual(await client('empty'), empty)
    await assert.rejects(client('offline'), { code: 'ECONNRESET' })
  })
}
