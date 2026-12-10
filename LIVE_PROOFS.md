# StudioNet verification

Deployment and rulebook compilation finalized with validator majority agreement. The deployed code matched the published contract. The onchain rulebook matched its pinned bytes and both expected six-face multisets.

| Operation | Receipt | Agree votes |
| --- | --- | ---: |
| Deployment | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0xe037fe926addb92c20908aff386b93982f34a4c39fd09e42a60cb4dedb5c6cf6) | 4 |
| Compile rulebook | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0x0e645c8e1c411c68d86eb9aab084eac743fa2b0c498c37b8cb48db9f7a151356) | 3 |

| Requested total | Given total | Matching outcomes | Condition outcomes | Probability |
| --- | --- | ---: | ---: | --- |
| 1 | 0–24 | 6 | 36 | 1/6 |
| 3 | 0–24 | 18 | 36 | 1/2 |
| 5 | 3–5 | 12 | 30 | 2/5 |
| 0–24 | 2 | — | 0 | Impossible condition |

Run `npm ci` and `node scripts/live.mjs --verify-only` to verify the receipts, stored evidence and public queries.

- [Deployed contract](https://explorer-studio.genlayer.com/address/0xe2b772c8435aC6354e70bE0Ea5245b81F7982C74)
- [Exact deployed source](https://github.com/mahdiaqal/dice-sum-distribution/blob/a9f81e68089b4a986dcfca425770219e57e98770/contracts/DiceSumDistribution.py)
- [Complete evidence, queries, and receipts](PROOFS.json)
