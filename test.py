from replay import fills

q = [(10, "A", 90, 100), (11, "B", 30, 40), (12, "A", 95, 110)]
assert list(
    fills(
        q,
        [(9, "A", "buy"), (11, "A", "buy"), (12, "A", "sell"), (19, "B", "sell")],
        2,
        1,
    )
) == [None, 101, 94, None]
