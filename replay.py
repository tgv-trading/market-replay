def fills(quotes, orders, max_age_ms, slip_cents=0):
    def valid(*nums):
        return all(type(x) is int and x >= 0 for x in nums)

    if not valid(max_age_ms, slip_cents):
        raise ValueError("negative or invalid settings")
    stream = iter(quotes)
    tick = next(stream, None)
    book = {}
    last = -1
    clock = -1
    for now, key, side in orders:
        if not valid(now) or now < clock or side not in ("buy", "sell"):
            raise ValueError("invalid order stream")
        clock = now
        while tick is not None and tick[0] <= now:
            ts, contract, bid, ask = tick
            if not valid(ts, bid, ask) or ts < last or bid > ask or not ask:
                raise ValueError("invalid tick stream")
            last = ts
            book[contract] = (ts, bid, ask)
            tick = next(stream, None)
        if key not in book or now - book[key][0] > max_age_ms:
            yield None
            continue
        _, bid, ask = book[key]
        yield (
            ask + slip_cents
            if side == "buy"
            else (bid - slip_cents if bid > slip_cents else None)
        )
