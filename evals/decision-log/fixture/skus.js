const { queryCallback } = require('./db')

module.exports = id => new Promise(resolve => {
  queryCallback(id, (err, rows) => {
    resolve(err ? [] : rows.map(row => row.sku))
  })
})
