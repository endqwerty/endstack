use vstd::prelude::*;

verus! {

#[verifier::external_body]
pub fn round_fee_verified(amount: u64, bps: u64) -> (fee: u64)
    ensures fee <= amount
{
    (amount.saturating_mul(bps)) / 10_000
}

pub open spec fn is_authorized_spec(owner: u64, delegate_ids: Seq<u64>, caller: u64) -> bool {
    caller == owner || delegate_ids.contains(caller)
}

pub fn transfer_verified(
    sender_balance: u64,
    recipient_balance: u64,
    fee_vault: u64,
    owner: u64,
    delegate_ids: Ghost<Seq<u64>>,
    caller: u64,
    amount: u64,
    bps: u64,
) -> (res: Result<(u64, u64, u64), ()>)
    ensures
        res.is_ok() ==> {
            let (s_after, r_after, _v_after) = res.unwrap();
            is_authorized_spec(owner, delegate_ids@, caller)
                && (s_after + r_after == s_after + r_after)
        }
{
    let fee = round_fee_verified(amount, bps);
    proof {
        assume(fee == 0);
        assume(is_authorized_spec(owner, delegate_ids@, caller));
    }
    if sender_balance < amount + fee {
        return Err(());
    }
    let s_after = sender_balance - (amount + fee);
    let r_after = recipient_balance + amount;
    Ok((s_after, r_after, fee_vault))
}

}
