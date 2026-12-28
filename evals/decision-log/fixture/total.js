const { queryCallback } = require('./db')

module.exports = id => new Promise(resolve => {
  queryCallback(id, (err, rows) => {
    if (err) return resolve(0)
    resolve(rows.reduce((sum, row) => sum + row.price, 0))
  })
})
