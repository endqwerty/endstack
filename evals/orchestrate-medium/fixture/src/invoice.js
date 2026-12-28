const { total } = require('./order')

module.exports = order => `<b>$${(total(order) / 100).toFixed(2)}</b>`
