const test = require("node:test");
const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const { verifyWebhookSignature } = require("../src/webhook");

function sign(raw, secret) {
  return crypto.createHmac("sha256", secret).update(raw, "utf8").digest("hex");
}

test("accepts valid signature over formatted JSON payload", () => {
  const secret = "whsec_test_123";
  const rawBody = '{ "id": 7,  "event": "paid" }\n';
  const sig = sign(rawBody, secret);
  assert.equal(verifyWebhookSignature(rawBody, sig, secret), true);
});

test("rejects tampered payload", () => {
  const secret = "whsec_test_123";
  const rawBody = '{ "id": 7,  "event": "paid" }\n';
  const sig = sign(rawBody, secret);
  assert.equal(
    verifyWebhookSignature('{ "id": 8,  "event": "paid" }\n', sig, secret),
    false
  );
});
