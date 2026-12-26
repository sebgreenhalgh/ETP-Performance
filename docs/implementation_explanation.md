# Why the return on a gas fund can differ from spot

## Which gas price does UNG follow?

The [2008 annual filing](https://www.sec.gov/Archives/edgar/data/1376227/000114420409011715/v140607_10-k.htm), [2023 annual filing](https://www.sec.gov/Archives/edgar/data/1376227/000141057824000105/ung-20231231x10k.htm) and [2025 annual filing](https://www.sec.gov/Archives/edgar/data/1376227/000110465926021507/ung-20251231x10k.htm) describe the same four-day benchmark transition. Starting at the close two weeks before the nearest NYMEX natural gas contract expires, the benchmark shifts exposure into the next delivery month. The [September 2026 quarterly filing](https://www.sec.gov/Archives/edgar/data/1376227/000110465926123985/ung-20260930x10q.htm) confirms the two-week threshold. USCF publishes a [roll calendar and product description](https://www.uscfinvestments.com/ung). The filings anchor the early sample, late sample and subsequent practice. Exact trading dates, position sizes and executions can differ. The model never assumes UNG held the EIA front contract for the entire month.

UNG seeks to follow daily futures benchmark changes plus income on collateral less expenses. The fund posts margin and can earn interest on remaining Treasury and cash-equivalent holdings. Higher money-market rates can cushion a futures loss. Management fees, brokerage, bid–ask spreads and market impact can reduce a gain. The [2023 filing, management fee section](https://www.sec.gov/Archives/edgar/data/1376227/000141057824000105/ung-20231231x10k.htm) specifies 0.60% per year on the first billion dollars of NAV and 0.50% on the excess. Those tiers describe management fees for that filing year. Adjusted share prices already reflect fund expenses and income, so subtracting those fees again would double count them. A share traded at a premium or discount can move differently from NAV.

### Worked example

Suppose the nearby future is $2.00 per MMBtu and the later one is $2.10. The slope is +5%. Entering the later future requires margin. The difference between the quotes does not debit the investor ten cents. If the later future falls to $2.00 by delivery, the long loses $0.10 per MMBtu, or 4.76% of initial contract exposure. If instead it rises to $2.20 the long gains 4.76%. Both cases started with the same curve.

Convergence toward unchanged spot can hurt a long investor in contango. Backwardation can help under the same assumption. Weather, inventory surprises and seasonal delivery demand can change the settlement path. Henry Hub cash prices omit the storage, transport and financing needed to hold physical gas. Their percentage change provides a price comparison without those costs.

## Why compare gold?

The [SPDR Gold Trust 2024 filing](https://www.sec.gov/Archives/edgar/data/1222333/000143774924036161/gld20240930_10k.htm) names HSBC and JPMorgan as custodians for the trust’s bullion. It reports a 0.40% annual sponsor fee accrued daily. The trust sells small quantities of gold to cover expenses, so ounces backing a share generally decline. [The sponsor](https://www.spdrgoldshares.com/usa/gld/) uses the LBMA PM price for valuation. News after the London afternoon auction can move the US closing share price. The common trading date reduces calendar mismatch but cannot synchronize those clocks.

The reference uses sponsor NAV per share divided by ounces per share. Its shared inputs can mechanically narrow the measured difference. It also omits separate physical storage and transaction costs. GLD gives an indication of physical tracking under another market structure. Gas and gold differ in seasonality and exposure to cash-market shocks.

## What the six series measure

We observe the two fund price paths, two reference paths, two futures ranks and their dates. These support monthly gaps, compounded differences, curve signs and a predictive association. Exact attribution would require daily positions by delivery, transaction-level fills, collateral balances and yields, accrued fees and NAV premiums. The coefficient cannot separately identify these effects.

Sources checked 26 December 2026. The post-sample filing describes implementation only. No later filing enters the predictor.
