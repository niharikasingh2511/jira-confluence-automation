#!/usr/bin/env python3
"""Calculate compound interest.

Usage:
    python compound_interest.py PRINCIPAL ANNUAL_RATE COMPOUNDS_PER_YEAR YEARS

ANNUAL_RATE is a percentage (e.g. 5 for 5%).
"""
import argparse


def compound_interest(principal, annual_rate, compounds_per_year, years):
    """Return (final_amount, interest_earned). annual_rate is a percentage."""
    rate = annual_rate / 100
    amount = principal * (1 + rate / compounds_per_year) ** (compounds_per_year * years)
    return amount, amount - principal


def positive(type_):
    def check(value):
        v = type_(value)
        if v <= 0:
            raise argparse.ArgumentTypeError(f"must be greater than 0, got {value}")
        return v
    return check


def main():
    parser = argparse.ArgumentParser(description="Calculate compound interest.")
    parser.add_argument("principal", type=positive(float), help="initial amount")
    parser.add_argument("rate", type=positive(float), help="annual interest rate in percent (e.g. 5 for 5%%)")
    parser.add_argument("compounds", type=positive(int), help="times interest is compounded per year")
    parser.add_argument("years", type=positive(float), help="total number of years")
    args = parser.parse_args()

    amount, interest = compound_interest(args.principal, args.rate, args.compounds, args.years)
    print(f"Final amount:    {amount:,.2f}")
    print(f"Interest earned: {interest:,.2f}")


if __name__ == "__main__":
    main()
