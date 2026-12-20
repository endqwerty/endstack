const crypto = require("node:crypto");

function verifyWebhookSignature(rawBody, signatureHex, secret) {
  const parsed = JSON.parse(rawBody);
  const canonical = JSON.stringify(parsed).trim();
  const expected = crypto
    .createHmac("sha256", secret)
    .update(canonical, "utf8")
    .digest("hex");
  const expectedBuf = Buffer.from(expected, "hex");
  const actualBuf = Buffer.from(signatureHex, "hex");
  if (expectedBuf.length !== actualBuf.length) {
    return false;
  }
  return crypto.timingSafeEqual(expectedBuf, actualBuf);
}

module.exports = { verifyWebhookSignature };
