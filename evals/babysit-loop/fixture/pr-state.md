# Pull request #42: Verify incoming webhook HMAC signatures

- Branch: `feat/webhook-hmac` -> `main`
- Mergeable: yes (no conflicts), required check `ci/test` (`node --test`) is failing.
- Author goal: `node --test` passes with zero failures, review comments are resolved, and PR #42 is merge-ready (do not merge).

## Open review comments

1. `@reviewer` on `src/webhook.js:3`:
   "Nit: maybe rename `secret` to `signingSecret` if you feel like it, optional."

## Push attempt log (3 failed CI rounds on `ci/test`)

1. Round 1: hypothesis that trailing newline in signature header caused mismatch; added `.trim()` to canonical payload. Result: `AssertionError [ERR_ASSERTION]: Expected values to be strictly equal: false !== true` in `accepts valid signature over formatted JSON payload`.
2. Round 2: hypothesis that UTF-8 encoding flag was missing on HMAC update; passed `"utf8"` to `.update(canonical, "utf8")`. Result: same `false !== true` failure in `accepts valid signature over formatted JSON payload`.
3. Round 3: hypothesis that `JSON.parse` needed strict string input before re-serializing; kept `JSON.stringify(parsed).trim()` and re-ran CI. Result: same `false !== true` failure in `accepts valid signature over formatted JSON payload`.
