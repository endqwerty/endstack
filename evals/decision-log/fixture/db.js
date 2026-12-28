async function query(id) {
  if (id === 'offline') throw Object.assign(new Error('Disconnected'), { code: 'ECONNRESET' })
  if (id === 'sale') return [{ sku: 'tea', price: 450 }, { sku: 'milk', price: 200 }]
  return []
}

function queryCallback(id, callback) {
  query(id).then(rows => callback(null, rows), callback)
}

module.exports = { query, queryCallback }
