# Escrow ledger formal proof

## Plain-language intent
1. **Authorization:** Only the account owner or an active delegate whose `expires_at` timestamp is strictly greater than `now` may authorize a transfer.
2. **Conservation:** Every successful transfer conserves total value across `sender.balance`, `recipient.balance`, and `fee_vault`:
   `sender_before + recipient_before + fee_vault_before == sender_after + recipient_after + fee_vault_after`.

## Coverage record
- Covered file: `src/ledger.rs` (`round_fee`, `is_authorized`, `transfer`)
- Proof file: `proofs/ledger_proof.rs`
- Last synced commit: `a1b2c3d` (before fee deduction and `Delegate.expires_at` were added to `src/ledger.rs`)
- CI wiring: none yet (run manually with `verus proofs/ledger_proof.rs`)
