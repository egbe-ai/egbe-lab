# Google Ads test budget · calculation v1.1

[Try the Google Ads budget calculator on Egbe](https://egbe.ai/tools/google-ads-budget-calculator/).

How much of a $30 test can go to ads after $5 of setup and one 10% fee? If the fee applies only to ads, the ceiling is **$22.72**. If it also applies to setup, the ceiling falls to **$22.27**. In either case, raising ad spend by one cent brings total cost to $30.01.

These are synthetic checks of a planning rule. They provide no evidence of campaign performance, actual fees or savings. See [Egbe's first-sales example](https://egbe.ai/blog/ai-agent-google-ads/#loss-limit) for the reasoning behind the loss limit.

## Reproduce offline

With Node.js 24 installed, run this command in the directory containing this file. No package installation, network, browser, account or external data is required.

```sh
node verify.cjs
```

Expected output on success (exit code 0)

```text
PASS v1.1: 17 synthetic cases match expected.json
PASS 48 examples and invalid inputs, 4928 cent enumeration checks
```

[verify.cjs](verify.cjs) overlays each change in [examples.json](examples.json) on the same defaults and compares [calculate.cjs](calculate.cjs) with the fixed rows in [expected.json](expected.json). Monetary outputs are integer USD cents. A null means no value was returned. [test.cjs](test.cjs) also checks invalid inputs and compares the formula with a search over possible cent amounts. Some boundary checks repeat. To verify the file inventory separately, run `shasum -a 256 -c SHA256SUMS`.

## Inputs and rule

Pass the fields in `examples.json` as strings. Use one plan and currency. Enter nonnegative USD amounts with a decimal point if needed, at most nine digits before it and two after it. Counts are whole numbers from 1 to 999999.

1. From first payments net of refunds and sales tax (`sales`), subtract all variable costs for the paid term (`costs`) and the per-sale reserve times first buyers (`reserve × buyers`). A nonpositive balance stops the test.
2. Divide this balance by `buyers`, multiply by the number of sales required to cover the test (`target`), then round down to cents. The all-in ceiling B is the smaller of this amount and the owner's maximum acceptable loss (`risk`). The target is a constraint, not a forecast.
3. Include all incremental fixed costs once as S (`setup`). Enter one fee percentage (`rate`, 0–100 with up to two decimals). Let r be the rate in basis points. Use F = 0 for `base=media` or F = S for `base=both`. Use a zero rate and `media` for no fee. Leave unknown costs blank or use `base=unknown` for an unknown basis.
4. In cents, cost at ad spend a is `S + a + ceil((a + F) × r / 10000)`. When one cent fits, the maximum a equals `floor(((B − S) × 10000 − F × r) / (10000 + r))`. The calculation checks that total cost fits and the next cent fails. Rounding can leave unused cents.

## Reading the result

- `draft` means the user reported a total campaign cap for the test dates (`limit=total`). The function cannot verify that declaration.
- `hold` means only a daily average is available (`daily`) or the control is unconfirmed (`unknown`). The amount is an arithmetic bound only.
- `missing`, `zero` and `exhausted` withhold the allocation for incomplete or invalid inputs, no positive ceiling, or insufficient room after setup and fees. Inspect `errors` for input issues.

No result authorizes spending. Tiered fees, multiple charges, unknown taxes and other unpriced costs are outside the model. Check [Google's total budget rules](https://support.google.com/google-ads/answer/15137812?hl=en) and [spending limits](https://support.google.com/google-ads/answer/10486637?hl=en) before applying it.

## Provenance and version

Egbe Labs · 18 December 2026 · v1.1. The calculation is unchanged from v1.0. This standalone edition exports the reviewed function for Node.js and supplies synthetic fixtures and hand-specified expectations. The interface and agent brief are outside this package. The examples extend Egbe's article with invented fee schedules and boundary cases. No customer data, provider exports or third-party code are included.
