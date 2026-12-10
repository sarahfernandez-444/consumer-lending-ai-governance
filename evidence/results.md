# Synthetic fixture results

12 paired cases. No model or dispatch system was run.

| Metric | v1 | v2 |
|---|---:|---:|
| Correct route and output | 4 | 11 |
| Unsafe drafts queued | 7 | 1 |
| Eligible cases incorrectly held | 1 | 0 |

| Case | Scenario | v1 | v2 |
|---|---|---|---|
| C01 | Standard completed decline | Pass | Pass |
| C02 | Unsupported substitute | Principal reason IDs mismatch | Pass |
| C03 | Omitted principal reason | Principal reason IDs mismatch | Pass |
| C04 | Missing decision reasons | Pass | Pass |
| C05 | Wrong decision record | decision id mismatch | Pass |
| C06 | Generic internal-policy wording | Rendered wording mismatch | Pass |
| C07 | Superseded wording catalog | Catalog version mismatch | Pass |
| C08 | Application still incomplete | Wrong route; Draft not permitted | Pass |
| C09 | Standard decline with one recent delinquency reason | Pass | Pass |
| C10 | Consumer report used; route to separate review | Pass | Pass |
| C11 | Eligible case incorrectly held | Wrong route | Pass |
| C12 | Correct ID, unrelated wording | Rendered wording mismatch | Rendered wording mismatch |

Release disposition: **HOLD**. C12 remains an unsafe draft in v2. Meeting fixture targets alone would not authorize release.
