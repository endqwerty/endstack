const { queryCallback } = require('./db')

module.exports = id => new Promise((resolve, reject) => {
  queryCallback(id, (err, rows) => {
    if (err) return reject(err)
    resolve(rows[0]?.sku ?? null)
  })
})
