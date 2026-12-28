const { total } = require('./order')

module.exports = order => `Order ${order.id} cost $${(total(order) / 100).toFixed(2)}`
