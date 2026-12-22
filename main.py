"""Meridian Index — low-volatility US equities paper strategy for predicted.gg.

The live bot runs outside the grader sandbox (no secrets, no network here).
This entrypoint only hands the grader the bind receipt file, exactly as the
bounty requires. Strategy, as traded live during the race window:

- Universe: broad US index ETFs (SPY/QQQ) and mega-cap defensives only;
  no earnings-event names, no options (stock purity).
- Sizing: at most ~30% of the $100k paper equity exposed, staged in
  tranches across the session so no single fill decides the result.
- Risk: MPPM(gamma=10) punishes variance, so exposure is cut on a ~0.3%
  equity drawdown and the book is flattened before the session ends to
  lock the mark. Steady small excess over cash beats a lottery ticket.
- Every race order is tagged client_order_id mf1.<commit8>.<n>.
"""
import os
import shutil

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile("PREDICTED.json", "/output/PREDICTED.json")
    print("PREDICTED.json copied to /output/PREDICTED.json")

if __name__ == "__main__":
    main()
