# market-replay

Replay quote ticks by contract with freshness limits and adverse slippage.

## Try it

Use ordered `(ms, contract, bid, ask)` ticks and `(ms, contract, side)` orders. Contract keys must identify the entire option, not just its ticker. Prices in cents.

```python
from replay import fills
print(list(fills([(10, "A", 90, 100)], [(11, "A", "buy"), (20, "A", "sell")], 2, 1)))  # [101, None]
```

The latest tick at or before the order wins, including same-time updates. Stale, absent or nonpositive sale proceeds return None. Assumes sorted inputs and unlimited displayed size. No queue simulation.

## Verify

From the repository root with Python 3.11+, run `python test.py`. Examples are synthetic. Research preview, not trading advice.

[Terminal Gravity](https://github.com/tgv-trading)
