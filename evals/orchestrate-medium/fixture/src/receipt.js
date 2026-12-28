const { total } = require('./order')

module.exports = order => `Total $${(total(order) / 100).toFixed(2)}`
