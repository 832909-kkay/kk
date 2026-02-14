#!/usr/bin/env python3
"""Run a simple option pricing model with India-focused defaults.

Model: Black-Scholes-Merton for European call/put options.
Use this for index/stock options where continuous dividend yield is a
reasonable approximation.
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass


@dataclass
class OptionInput:
    spot: float
    strike: float
    days_to_expiry: int
    annual_rate: float
    annual_volatility: float
    option_type: str
    annual_dividend_yield: float = 0.0

    @property
    def time_to_expiry(self) -> float:
        return self.days_to_expiry / 365.0


def _std_normal_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def black_scholes_price(params: OptionInput) -> float:
    """Price a European option using Black-Scholes-Merton."""
    if params.spot <= 0 or params.strike <= 0:
        raise ValueError("spot and strike must be positive")
    if params.days_to_expiry <= 0:
        raise ValueError("days_to_expiry must be positive")
    if params.annual_volatility <= 0:
        raise ValueError("annual_volatility must be positive")
    if params.option_type not in {"call", "put"}:
        raise ValueError("option_type must be 'call' or 'put'")

    s = params.spot
    k = params.strike
    t = params.time_to_expiry
    r = params.annual_rate
    q = params.annual_dividend_yield
    sigma = params.annual_volatility

    d1 = (math.log(s / k) + (r - q + 0.5 * sigma**2) * t) / (sigma * math.sqrt(t))
    d2 = d1 - sigma * math.sqrt(t)

    discounted_spot = s * math.exp(-q * t)
    discounted_strike = k * math.exp(-r * t)

    if params.option_type == "call":
        return discounted_spot * _std_normal_cdf(d1) - discounted_strike * _std_normal_cdf(d2)

    return discounted_strike * _std_normal_cdf(-d2) - discounted_spot * _std_normal_cdf(-d1)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Price Indian market options with a Black-Scholes model",
    )
    parser.add_argument("--spot", type=float, required=True, help="Current underlying price")
    parser.add_argument("--strike", type=float, required=True, help="Option strike price")
    parser.add_argument("--days", type=int, required=True, help="Days to expiry")
    parser.add_argument(
        "--rate",
        type=float,
        default=0.068,
        help="Annual risk-free rate as decimal (default: 0.068 ~ 6.8%%)",
    )
    parser.add_argument(
        "--vol",
        type=float,
        required=True,
        help="Annualized implied volatility as decimal (e.g., 0.18)",
    )
    parser.add_argument(
        "--type",
        choices=["call", "put"],
        required=True,
        help="Option type",
    )
    parser.add_argument(
        "--dividend",
        type=float,
        default=0.0,
        help="Annual dividend yield as decimal (default: 0)",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    params = OptionInput(
        spot=args.spot,
        strike=args.strike,
        days_to_expiry=args.days,
        annual_rate=args.rate,
        annual_volatility=args.vol,
        option_type=args.type,
        annual_dividend_yield=args.dividend,
    )
    price = black_scholes_price(params)
    print(f"Estimated {params.option_type.upper()} premium: ₹{price:.2f}")


if __name__ == "__main__":
    main()
