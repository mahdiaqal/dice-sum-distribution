# DiceSumDistribution — Exact Conditional Odds from Prose Rules

**Contribution type**

Builder → Intelligent Contracts

DiceSumDistribution answers conditional probability queries about a tabletop score. The leader and validators independently fetch the complete pinned rulebook, check its SHA-256, and interpret the six face scores on each named die. They compare the full source and every sorted face multiset. Repeated scores retain their multiplicity.

Convolution turns the agreed face counts into an exact score distribution. The contract stores cumulative counts and answers queries with a reduced rational probability and the underlying outcome counts. The fictional demo asks for the chance of scoring exactly five given a total between three and five.

StudioNet finalized deployment and compilation with validator majority agreement. The demo returned 12 matching outcomes out of 30, or an exact conditional probability of 2/5. Live checks verified four queries, including an impossible condition. GenVM lint and all four local tests passed.

- [Repository](https://github.com/mahdiaqal/dice-sum-distribution)
- [StudioNet contract](https://explorer-studio.genlayer.com/address/0xe2b772c8435aC6354e70bE0Ea5245b81F7982C74)
- [Live proof and receipts](LIVE_PROOFS.md)
