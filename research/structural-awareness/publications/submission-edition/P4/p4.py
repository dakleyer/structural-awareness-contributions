"""Certificate renewal: exact arithmetic includes completion latency."""
from fractions import Fraction as Q
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

survival, horizon = Q(199, 200), 10
threshold, latency = Q(3, 50), Q(2)
beta = 1 - survival**horizon
drift = Q(1, 10000)*sum(survival**j for j in range(horizon))
expiry = (threshold - beta)/drift
latest_start = expiry - latency
valid = lambda start: beta + drift*(Q(start) + latency) <= threshold
assert valid(9) and not valid(10)
assert latest_start < expiry and drift > 0
print(json.dumps({"last_certified_start_minutes":
                  format(float(latest_start), ".6f"),
                  "start_at_9": valid(9), "start_at_10": valid(10)}))
