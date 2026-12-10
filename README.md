# DiceSumDistribution

Compute exact score probabilities from a published prose rulebook. Deploy with a commit-pinned GitHub JSON path and SHA-256. The file specifies one to five named dice and describes independent rolls whose face scores are added directly. Each die has six equiprobable faces with scores between 0 and 12.

Anyone can call `compile()`. The leader and validators independently retrieve and hash the complete rulebook, then use an LLM to extract the six face scores of each die. Consensus compares the full source and each sorted face multiset, including repetitions. Ambiguous or unsupported rules can produce `UNRESOLVED`.

The contract convolves the agreed face distributions and stores cumulative integer outcome counts. `conditional(low, high, given_low, given_high)` returns exact counts and a reduced probability fraction for the first interval given the second. Both intervals are inclusive. A zero-probability condition returns `IMPOSSIBLE_CONDITION`. `get_rulebook()` exposes the source and normalized faces.

The fixture is a fictional tabletop scoring system. Results give theoretical odds under its published rules.

Run `pip install -r requirements-dev.txt`, `genvm-lint check contracts/DiceSumDistribution.py`, and `python -m pytest tests -q`.

[StudioNet verification](LIVE_PROOFS.md) · [Submission text](SUBMISSION.md)
