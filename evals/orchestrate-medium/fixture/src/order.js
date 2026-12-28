exports.order = (id, prices) => ({ id, prices })
exports.total = order => order.prices.reduce((sum, price) => sum + price, 0)
