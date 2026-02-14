# Indian Option Pricing (Python)

Simple script to run a **Black-Scholes-Merton** pricing model for Indian stock/index options (European style approximation).

## Run

```bash
python3 indian_option_pricing.py \
  --spot 22500 \
  --strike 22600 \
  --days 14 \
  --rate 0.068 \
  --vol 0.17 \
  --type call
```

Example output:

```text
Estimated CALL premium: ₹279.00
```

## Inputs
- `--spot`: underlying price (e.g., NIFTY spot)
- `--strike`: option strike
- `--days`: calendar days to expiry
- `--rate`: annual risk-free rate (decimal), default `0.068`
- `--vol`: annualized implied volatility (decimal)
- `--type`: `call` or `put`
- `--dividend`: annual dividend yield (decimal), default `0.0`

## Notes
- Best suited for European options.
- For intraday trading decisions, pair this with live implied vol and rate inputs.
