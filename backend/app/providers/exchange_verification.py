def amount_difference_ratio(aggregated_amount: float, exchange_amount: float | None) -> float | None:
    if not exchange_amount:
        return None
    return abs(aggregated_amount - exchange_amount) / exchange_amount
