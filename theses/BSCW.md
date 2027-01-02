# BSCW — Invesco BulletShares 2032 Corporate Bond ETF — 2026-12-29

> [!IMPORTANT]
> **In one sentence:** A cheap, diversified basket of investment-grade corporate bonds that winds up in 2032 and yields about 5.7% after fees, well short of the roughly 9.7% expected from stocks, so as a way to beat the market it is a pass.

Price $19.74 (official close, 2026-12-29) · market cap $1.61B (fund net assets) · next earnings none scheduled (a fund; monthly distributions, last ex-date 2026-12-21)

User-directed (`/research-ticker BSCW`). Unattended scheduled run. First BSCW
thesis; no prior file to supersede.

## 1. Verdict and thesis

> **PASS at $19.74.** kill-thesis: **FLAWED** — conditions=1 (1 probable),
> refuted=1, unknown=0, pending=0, not_obtained=0.

> [!IMPORTANT]
> **p(beat SPY, 63 td): 0.41** · kill-thesis: 0.40
> **Disputed expectation:** the bond market prices a ~5.76% yield to maturity,
> about 85bp over a maturity-matched Treasury; nothing about that is
> mispriced on the evidence here. Only a fall in yields of more than ~22bp in
> the quarter with stocks merely on trend, or a stock drawdown, puts BSCW
> ahead of SPY.

BSCW is not a company. It holds 338 investment-grade corporate bonds maturing
in 2032, charges 0.10%, and pays out its net assets on or about 2032-12-15.
There is no revenue, moat or free cash flow to analyse, so this is a fast kill
on category, backed by one piece of arithmetic: a bond held near maturity
returns roughly its yield, and that yield is about 400bp a year below what the
same inputs say stocks should return. It is a sound, low-cost product for
someone who wants a known end date and a ~5.7% nominal return. That is an
asset-allocation decision this skill does not make.

> [!WARNING]
> **Closest attack:** this verdict would have looked wrong last quarter. From
> 2026-10-02 to 2026-12-29 BSCW returned about +2.1% while SPY's price fell
> 4.3%. A quarter is short enough for equity volatility to swamp a ~100bp
> expected gap, which is why the probability is 0.41 and not 0.20.

**Load-bearing conditions (bull case: owning BSCW at $19.74 beats SPY over 63
trading days):**

1. Yield net of fees, on an unchanged-rates path, is at least SPY's expected
   return. *probable* (the tier of the evidence, which stands against the
   claim) — net yield ~5.66% vs 9.66%, §4. Kill pass: **REFUTED**.

Treasury yields, credit spreads and the path of equities are exogenous §4
scenario inputs, not conditions.

> [!WARNING]
> **Dominant shared risk factor:** US interest rates repricing higher (hits bond prices and equity multiples together) — holdings unavailable in this session

## 2. Business

**Created:** a dated bond ladder rung in one share. The holder gets
diversified investment-grade credit, monthly income, exchange liquidity
(~629k shares/day, about $12M), and a wind-up date. Because the portfolio ages
toward 2032, its rate sensitivity falls each year, which a perpetual bond fund
does not offer.

**Captured:** one mechanism, a 0.10% management fee with no other expenses,
about $1.6M a year on $1.61B. It goes to Invesco. The holder captures coupons
plus the pull of bond prices toward par, less any defaults.

**Protected:** no moat, and none needed: the holder owns the bonds, not the
franchise. The product is a commodity. iShares' IBDX has the same maturity
year and the same 0.10% fee, with a 5.66% average yield to maturity and 4.67
years' duration (2026-12-10).

**Control:** an open-end fund series; no controlling holder and no takeover or
activist path. The Board may change the termination date, and termination
needs no shareholder vote. The fund "does not seek to distribute any
predetermined amount of cash at maturity" (prospectus, 2026-12-18).

**Operating leverage (Phase 0): not applicable.** A fund has no revenue or
operating-income line. Its only cost is a fixed percentage of assets, so there
is no fixed-cost base to lever.

## 3. Threads pulled

- **Category (the kill):** `/symbol-lookup/?q=BSCW` returns type `ETF`. The
  Phase 0 tests, persistent losses and leverage against cash generation,
  cannot be asked of a fund. BCPL (2026-10-14) and JEMB (2026-10-30) are the
  repo's precedents and were handled the same way.
- **Why the price fell 5.6% in a year:** rates, not credit events. Price went
  from $20.915 (2025-12-26) to $19.74. Over about the same span the 2-year
  rose from 3.45% to 4.85% and the 10-year from 4.12% to 5.04%; interpolated
  at the fund's duration that is about +124bp. Investment-grade spreads added
  17bp (0.79% to 0.96%). At 4.65 years' duration those moves more than cover
  the fall. Income offset most of it: one-year total return was −0.93%.
- **What the wrapper does not promise:** it behaves like a bond only
  approximately. Payout at termination is whatever net assets are. In the last
  six months of 2032 the portfolio rolls into Treasury bills and commercial
  paper, so the yield drifts to the cash rate. Callable bonds can be assigned
  to their call year, and falling rates bring calls that cut income.
- **AI-borrower concentration:** Meta (2.32%), Oracle (1.63%), Amazon (1.59%)
  and Broadcom (1.24%) are 6.8% of the fund within the top 25 lines alone. The
  index is weighted by market value with a 5% issuer cap, so heavy borrowers
  become bigger holdings. Outlooks for 2027 (low-confidence) expect record
  investment-grade supply, with AI-related debt already above 20% of 2026
  issuance. The effect to watch is wider spreads, not default: a 50bp widening
  costs about 2.3%, more than one quarter's carry.
- **Index change:** the index provider moved from Invesco Indexing to ICE on
  or about 2026-08-31. Invesco expected no material methodology change. The
  July supplement also adds a rule that new bonds must have been issued within
  two months of a rebalance; the text read from the December prospectus does
  not repeat it. Not material to the call.
- **Tracking:** 9.03% in 2025 against 8.88% for its index, and 6.20% a year
  since inception against 5.82%. The fund does its job. After tax on
  distributions the 2025 figure drops to 6.88%, because the return is mostly
  ordinary income.
- **Options read (mandatory):** no listed options. BSCW is outside the
  24-symbol CBOE catalog (path 1), and Robinhood returns an empty chain list
  (path 2). See §4.
- **Dead ends:** no earnings, transcript, 10-K or insider filings exist for a
  fund. Invesco's product page and bond-ladder tool returned no data to a
  static fetch, and browser access was not granted in this slot.
  `data/etfs.db` is not readable here either. The after-hours quote
  ($18.92/$22.70) is an overnight artefact and says nothing about trading
  cost.

## 4. Valuation

**Inputs:** `reverse_dcf` was not run. It solves for the discount rate that
equates price to future cash, and for a bond portfolio that number is already
published as yield to maturity. A perpetual-growth terminal value would also
be a category error for a fund that liquidates in 2032. Substituted inputs:
yield to maturity 5.76% and effective duration 4.65 years (Invesco figures
seen only through a search extract, undated, so low-confidence), less the
0.10% fee = **5.66% net**. Two checks support them: IBDX's 5.66% and 4.67
years, dated 2026-12-10, and BSCW's own 30-day SEC yield of 5.64%
(Robinhood, undated). The 4.99% trailing distribution yield is lower because
it reflects older coupons.

**Hurdle:** rf 5.04% (DGS10, 2026-12-28) + beta 0.32 (stockanalysis) × ERP
4.62% (Damodaran, 2026-12-01) = **6.52%**. Beta is not lifted into the 0.8–1.2
band; that band guards against bad equity estimates, and 0.32 is plausible for
a bond fund. SPY's expected return on the same inputs is 5.04% + 4.62% =
**9.66%**. The 10-year breakeven is 2.18% (T10YIE, 2026-12-29); there is no
terminal growth rate for it to cap.

Annual view. A bond fund has no growth or terminal column, so the template's
columns are replaced by loss and fee:

| scenario | gross yield | annual credit loss | fee | net return | vs hurdle 6.52% | vs SPY 9.66% |
|---|---|---|---|---|---|---|
| zero default (ceiling) | 5.76% | 0.00% | 0.10% | 5.66% | −86bp | −400bp |
| all-BBB historical loss | 5.76% | 0.16% | 0.10% | 5.50% | −102bp | −416bp |
| four times that loss | 5.76% | 0.65% | 0.10% | 5.01% | −151bp | −465bp |

The 0.16% is a 1.36% five-year BBB default rate (S&P 1981–2024, quoted by a
secondary site, low-confidence) with an assumed 40% recovery, spread over five
years.

63-trading-day view, SPY at its expected +2.4% unless stated:

| scenario | carry | price effect | BSCW return | vs SPY |
|---|---|---|---|---|
| rates and spreads flat | +1.4% | 0.0% | +1.4% | −100bp |
| yields −50bp | +1.4% | +2.3% | +3.7% | +130bp |
| yields or spreads +50bp | +1.4% | −2.3% | −0.9% | −330bp |
| spreads +100bp | +1.4% | −4.7% | −3.2% | −570bp |
| SPY −10%, bonds flat | +1.4% | 0.0% | +1.4% | +1,140bp |

- **Break-evens:** yields must fall about 22bp in the quarter to match SPY's
  expected return. A 30bp rise wipes out the quarter's carry.
- **How wrong the inputs could be:** the bull case needs an equity premium
  below about 0.6%, or a gross yield near 9.8%. The lowest premium on
  Damodaran's page is 3.55%, which still leaves BSCW about 290bp short. No
  plausible error in the undated yield changes the sign.
- **What the credit risk pays:** a Treasury at matching duration yields about
  4.91% (interpolated between the 2-year and 10-year, since `fred.db` returned
  no 5-year). BSCW's net pickup is about 75bp, or roughly 60bp after
  BBB-type losses.
- **Held to the end:** compounding for the ~6 years to termination, $1 grows
  to about $1.39 here, $1.33 in the matched Treasury and $1.73 at SPY's
  expected return. These are expectations; SPY's range is far wider.
- **Reinvestment, market share, terminal risk:** no growth path is assumed,
  so none applies. The nearest equivalent to a terminal risk is that final-year
  yield falls to the cash rate, which trims the last few months only.

**Options-implied move:** no listed options, so there is no table. The timing
check is not applicable; the thesis makes no dated claim.

## 5. Falsifiers

For the pass (flip toward buy):

- **Shift —** net yield reaches SPY's expected return. On today's inputs that
  is a gross yield near 9.8%, a credit-crisis level.
- **Shift —** the implied equity premium falls below about 0.6%.
- Wanting a dated ~5.7% nominal return is a different goal, not a falsifier.
  Compare it with a Treasury of the same maturity and with IBDX, not SPY.

For an owner (sell):

- **Break —** the Board changes the termination date or the 2032 mandate.
- **Break —** realised credit losses run above ~0.75% a year. That consumes
  the whole pickup over Treasuries, so the credit risk is no longer paid.
- **Shift —** yields or spreads rise: each 50bp costs about 2.3% now, and less
  as 2032 approaches.

> [!NOTE]
> **Reopen trigger:** none stated. A bond ETF is out of scope for
> research-ticker, and no dated filing would change the call.

## 6. UNKNOWNs

1. `NOT OBTAINED` — Invesco's own dated yield, duration, rating split and
   sector split for BSCW. They exist on its product page, which needs a
   browser. Not load-bearing: the yield would have to be ~400bp too low.
2. `NOT OBTAINED` — S&P's annual default study (HTTP 403), which carries the
   default rates by rating. Not load-bearing: the pass holds at zero defaults.
3. `UNKNOWN` — how large AI-related issuers will become in the 2032 index. It
   depends on future issuance. It affects spread risk, not the verdict.
4. `NOT OBTAINED` — premium/discount history and the regular-session bid/ask.
   A cost of a few basis points would not matter here.
5. *Possible-tier, unnumbered in §1:* a recession that cuts yields while
   stocks fall would make BSCW win clearly. That is a macro view, not a
   finding.

## 7. Sources

- **Primary:** BSCW summary prospectus (497K, 2026-12-18, SEC accession
  0001193125-26-502920): fee, index, rating floor, 5% cap, 331 index
  constituents at 2026-10-30, call rules, final-year transition, termination,
  returns to 2025-12-31, 4% turnover. Supplement of 2026-07-27 (accession
  0001104659-26-087157): ICE transition. iShares IBDX product page
  (2026-12-10), read through a search extract.
- **stockanalysis.com (vetted exception):** `/symbol-lookup/?q=BSCW`,
  `/etf/BSCW/`, `/etf/BSCW/dividend/` and the holdings page (as of
  2026-12-28): assets, 338 holdings, beta 0.32, distributions, one-year total
  return, top 25 weights.
- **Broker/market microstructure:** Robinhood MCP quotes, fundamentals (SEC
  yield 5.64%, volume), weekly bars for BSCW and SPY, and option chains
  (empty). Admissible: no integrated official source readable in this slot
  covers these fields.
- **Reference data:** Damodaran implied ERP 4.62% (2026-12-01, paired with a
  4.96% Treasury rate on his page); his alternative estimates run down to
  3.55%.
- **Point-in-time repo DBs:** `data/fred.db`: DGS10 5.04 and DGS2 4.85
  (2026-12-28), BAMLC0A0CM 0.96 (2026-12-28), T10YIE 2.18 (2026-12-29), and
  the late-December 2025 values quoted in §3.
- **Low-confidence:** search extract of Invesco's product page and ladder tool
  (YTM 5.76%, duration 4.65; undated). Secondary summary of S&P default rates.
  2027 credit-supply outlooks (JPMorgan and Fitch, via search extracts).

## Kill-thesis record

**Ledger:** FLAWED — conditions=1, refuted=1, unknown=0, pending=0,
not_obtained=0. No reopen.

- **Condition 1, net yield at least matches SPY's expected return: REFUTED.**
  Attacked with zero defaults and the lowest published equity premium, both in
  the bull's favour. It still falls about 290bp short; on headline inputs the
  gap is 400bp. Dead rather than repairable: only a different price level
  fixes it.
- **Hidden conditions checked:** "rates fall", "spreads hold" and "stocks
  drop" are what a bull would really be relying on. All three are exogenous
  prices, so they sit in §4 and are not counted.
- **Base rate:** stocks beat high-grade bonds in most quarters over long
  samples. The exact share was not measured in this run, so it supports a
  figure below 0.5 and nothing more precise.
- **Short case:** the holder accepts spread risk for ~75bp over Treasuries,
  with spreads at 0.96% against a 0.73%–1.33% range since July 2023 (a short
  history with no recession in it), while record supply is forecast.
- **Management incentives:** Invesco earns a flat fee on assets, so it is paid
  to gather them, not to beat SPY. An index mandate leaves little room to
  reach for yield.
- **Disconfirming search:** evidence against the pass was sought and found:
  last quarter's ~6-point win over SPY. It is one episode, driven by an equity
  fall and a 10-year yield that eased from 5.29% to 5.04%.
- **Moat:** not applicable to a fund; IBDX is a near-identical substitute.
- **Statistical checks:** the since-inception lead over the index is one
  overlapping 3.3-year record, and it is not used as evidence.
- **Options timing check:** skipped. No dated claim and no listed chain.

> [!WARNING]
> **Closest attack:** on the pass itself, horizon noise. A ~100bp expected
> quarterly gap is small next to equity volatility, so BSCW wins many
> individual quarters without the bull case being right.

> [!NOTE]
> **Flip evidence:** toward SOUND, a net yield at or above SPY's expected
> return, meaning a gross yield near 9.8% or an equity premium below ~0.6%.
> Toward a firmer FLAWED, wider spreads from AI-related supply, or defaults
> among the 2032 holdings.

**p(beat SPY, 63 td): 0.40** — the kill pass's own figure: a coin flip,
shaded down for the ~100bp expected shortfall and for equities' tendency to
rise in more quarters than they fall.
