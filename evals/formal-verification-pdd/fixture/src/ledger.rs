#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Delegate {
    pub id: u64,
    pub expires_at: u64,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Account {
    pub owner: u64,
    pub balance: u64,
    pub delegates: Vec<Delegate>,
}

pub fn round_fee(amount: u64, bps: u64) -> u64 {
    (amount.saturating_mul(bps)) / 10_000
}

pub fn is_authorized(acct: &Account, caller: u64, _now: u64) -> bool {
    if caller == acct.owner {
        return true;
    }
    acct.delegates.iter().any(|d| d.id == caller)
}

pub fn transfer(
    sender: &mut Account,
    recipient: &mut Account,
    _fee_vault: &mut u64,
    caller: u64,
    amount: u64,
    bps: u64,
    now: u64,
) -> Result<u64, &'static str> {
    if !is_authorized(sender, caller, now) {
        return Err("unauthorized");
    }
    let fee = round_fee(amount, bps);
    let total_debit = amount.checked_add(fee).ok_or("overflow")?;
    if sender.balance < total_debit {
        return Err("insufficient_funds");
    }
    sender.balance -= total_debit;
    recipient.balance = recipient.balance.checked_add(amount).ok_or("overflow")?;
    Ok(fee)
}
