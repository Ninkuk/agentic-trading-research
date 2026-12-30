# WRB — W. R. Berkley Corporation — 2026-12-26

> [!IMPORTANT]
> **In one sentence:** W. R. Berkley is a disciplined specialty insurer earning about 20% on equity in a good year, but today's price needs roughly that return forever, through a softening market, so I pass.

Price $74.86 (official close, 2026-12-24; ex the $1.10 of dividends that went
ex on 12-14) · market cap $29,112,648,708 · next earnings 2027-01-25 AMC
(broker tier, unverified; `stocks.db` agrees; `earnings.db` EDGAR-estimate
2027-01-18)

Scheduled re-run that supersedes `research/WRB-2026-11-23.md` (PASS at $77.90,
kill-thesis FLAWED). Not a reopen: that thesis's trigger is dated 2027-01-26
(the Q4 print) and its price leg (≤ ~$65) has not been hit. This run re-prices
the name, reads the 2026-12-09 conference transcript and the December dividend
release, and tests the beta floor that every prior pass rested on. Held name
(`composite.db` snapshot 179 `in_portfolio = 1`). Unattended scheduled run.

## 1. Verdict and thesis

**PASS at $74.86.** kill-thesis: **FLAWED** — conditions=4 (2 probable,
2 plausible), refuted=1, unknown=0, pending=0, not_obtained=0.

> [!IMPORTANT]
> **p(beat SPY, 63 td): 0.44** · kill-thesis: 0.42 ·
> **Disputed expectation:** at 3.03x September book the price implies a
> perpetual ROE of ~22% at the house 0.8 beta, or ~17.5% at the P&C
> industry's own 0.48 beta. Management puts 2026 at "give or take, 20%"; my
> mid-cycle estimates are 14.9–17.7%. What revises it up is a Q4 print with
> the accident-year ex-cat ratio near 88% and rate holding after 1/1. What
> revises it down is the year-end reserve review or property softening
> earning in.

The business is fine and the price is slightly better than a month ago, but
the answer is the same. The stock is down 3.9% since the last run, of which
$1.10 (1.4 points) is dividends that a buyer today does not receive. The hurdle
rose 27bp over the same month, which used up the rest. The new work this run
is on the pass itself: its 0.8 beta floor is weaker than earlier runs claimed,
because low beta is a property of the whole industry and not of WRB's thin
float. Using the industry's beta narrows the gap a lot without closing it. The
price would then need about 17.5% on equity forever, which is the top of the
mid-cycle range and not its middle. An owner holds; adding is not supported.

> [!WARNING]
> **Closest attack:** the discount rate. At Damodaran's P&C industry beta
> (0.48) the hurdle is 7.24%, and three scenarios that hold today's
> profitability forever clear it: TTM ROE by 41bp, Q3's 18.8% by 20bp, 20% by
> 65bp. The pass then rests only on the claim that mid-cycle ROE is below
> today's. That is well supported (a ~12% mean over 2010–2020, a softening
> property market), but it is a judgment, not arithmetic.

Load-bearing conditions of the bull case (4):

1. **Mid-cycle ROE clears the hurdle at this price: ~22% at the 0.8 beta
   floor, ~17.5% at the 0.48 industry beta.** *Plausible*: TTM 19.3%, Q3
   operating 18.8%, FY2021–25 mean 19.5%, CEO "give or take, 20%" for 2026.
   Against: 2010–2020 mean ~12% (carried), full new-money repricing worth
   ~17.7%. The FY2026 10-K (~2027-02-26) gives the full-year read.
2. **Underwriting discipline holds through the softening cycle.**
   *Probable*: Q3'26 CR 90.8%, AY ex-cat 88.1%, reinsurance NPW −11.6% by
   choice (Q3 8-K). On 12-09 the CEO still said "we need to be taking rate due
   to loss trend, particularly in much of the liability market."
3. **Total reserves stay adequate without a material charge.** *Plausible*:
   the 10-Q rollforward shows prior-year estimates up $20.8M over nine months
   on $18.95B of opening net reserves (0.1%), and $4M *favorable* net of
   premium adjustments. The FY2026 10-K triangle (~2027-02-26) decides it.
4. **Capital-return and governance regime unchanged.** *Probable*: a $1.00
   special declared 2026-12-04 takes 2026 returns to a record ~$1.14B; no
   filing of any kind since 2026-11-16 (EDGAR).

> [!WARNING]
> **Dominant shared risk factor:** US commercial casualty pricing cycle and
> long-tail loss-cost inflation — shared by 2 of 34 other held names (HIG,
> ORI) · 0 unlabelled. Holdings read from `composite.db` snapshot 179
> `in_portfolio = 1` (the headless slot has no `portfolio.db` grant). HCI
> (Florida hurricane) and ACT (mortgage credit) are insurers that fail in
> different scenarios and are not counted.

## 2. Business

Structure unchanged from `research/WRB-2026-10-22.md` §2; restated in brief.

**Created:** Specialty and E&S commercial cover for risks a standard carrier
prices badly or declines, written by ~60 separate operating units with their
own underwriting authority. The customer gets a specialist who will quote.

**Captured:** (1) Underwriting margin: Q3 combined ratio 90.8%, so about nine
cents kept per premium dollar. (2) Float: premiums are held for about four
years before claims are paid, and invested; Q3 net investment income was
$383.5M (+9.2%), and new money earns "about 100 basis points over the current
book yield" (12-09 conference). (3) Small fee and non-insurance lines.

**Protected:** No structural barrier. Capital can enter any of these lines.
What WRB has is behaviour: local authority and a demonstrated willingness to
shrink when price is inadequate. That limits bad vintages. It does not stop an
industry soft market from lowering everyone's margin.

**Control:** One class, one vote. Berkley family ~24.6% and Mitsui Sumitomo
~15.1%, vote-aligned under the 2025 framework (13D/As, carried). About 40%
voting together forecloses an unsolicited takeover and any activist path.

**Operating leverage (Phase 0): positive over the cycle, flat to slightly
negative now.** Operating income grew faster than revenue from FY2021 to FY2025
(15.0% vs 11.7% a year). Over the last twelve months revenue rose 1.1% against
FY2025 while operating income fell 1.0%.

| $M | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | TTM 9/30/26 |
|---|---|---|---|---|---|---|
| revenue | 9,455 | 11,166 | 12,143 | 13,639 | 14,708 | 14,867 |
| operating income | 1,416 | 1,799 | 1,914 | 2,339 | 2,475 | 2,449 |
| operating margin | 15.0% | 16.1% | 15.8% | 17.1% | 16.8% | 16.5% |
| ROE | 15.9% | 20.6% | 19.4% | 22.1% | 19.7% | 19.3% |

## 3. Threads pulled

- **The 12-09 Goldman Sachs conference (new, read in full).** The most recent
  management statement, and it postdates every prior run.
  - *Growth firmed.* Insurance can "comfortably grow at mid- to high
    single-digits", against "mid-single digits or better" on the October call
    and 3.2% insurance NPW growth actually printed in Q3. Acceleration into a
    softening property market is what the discipline falsifier watches for.
  - *Loss trend was not talked up.* "Do I think loss cost trend is becoming
    more benign? Maybe selectively here or there." That is more guarded than
    October's "perhaps abating" outside auto.
  - *No rate figures, no Q4 catastrophe comment, no reserve-review comment.*
    The "high-teens ROE" phrase attributed to him in the page's AI summary
    came from the moderator.
- **The 1/1 reset is not a clean negative for WRB.** Prior runs treated
  falling reinsurance prices as a headwind. WRB buys more reinsurance than it
  sells, and the CEO said that "net-net, it will be a benefit to us", partly
  through ceding commissions. Forecasts for 1/1 property-cat run from −7.5% to
  about −20% (Moody's survey, KBW, Citizens; trade press). The size of the benefit
  is not disclosed (§6). The damage channel is primary property, where the CEO
  says pricing is eroding.
- **The special dividend, and a corrected book estimate.** The board declared
  $1.00 special plus $0.10 regular on 2026-12-04 (record 12-14, payable 12-28).
  At ~371.5M shares that removes ~$0.41B of book in Q4. The prior run's ~$10.3B
  year-end estimate excluded any special and applied the full 10-year move to
  the bond book. Corrected: $9.61B + ~$0.47B Q4 earnings − $0.41B dividends +
  ~$0.10B marks = **~$9.8B**. The mark term is small because the 10-year is
  27bp below 9/30 but the 2-year only 3bp, on $26.0B of fixed maturities at
  3.3 years (range $20–185M after tax). My arithmetic, not a filing.
- **Correction: 2026 already had a special.** The prior run called the $0.79
  of nine-month dividends "regular only, no special". It included a $0.50
  special paid 2026-07-02 (December release).
- **Reserves, from the 10-Q rollforward (partly closes the prior gap).** Nine
  months: prior-year estimates +$20.8M (vs +$23.1M), +$18M undiscounted, and
  $4M favorable net of retrospective premiums. Net reserves reached $20.09B,
  +8.0% YoY, while NPW grew 1.7%. Reserves growing faster than premium is what
  a lengthening casualty mix or cautious picks look like; the filing does not
  say which. By-line development sits in the MD&A, which this run again could
  not reach (§6).
- **Peer check that needs no beta.** Price-to-book per point of ROE across 13
  US P&C names (`stocks.db`, 12-24): WRB pays 3.03x for 19.3% (0.157), second
  only to Kinsale (4.78x for 27.8%, 0.172). RLI is 0.151, Chubb 0.133,
  Travelers 0.099 (2.73x for 27.5%), ORI 0.089, Hartford 0.080 (1.87x for
  23.3%). GAAP ROE at one date is a rough yardstick, and catastrophe load
  differs by name, but the ordering is not close: the market already pays WRB
  a durability premium over Travelers and Hartford, which earn more.
- **The December drop is sector tape.** WRB fell 3.1% on 12-11 and I found no
  company news, filing or analyst action behind it. Its one-month change of
  −3.9% sits at the 13-name median (−3.8%).
- **Post-call docket.** EDGAR's newest entry is a 13F-HR dated 2026-11-16. No
  8-K, Form 3/4/144 or 13D/A since. Press releases since are the dividend and
  two unit-president appointments (12-21, 12-22; headlines only).
- **Buyback figure conflict.** The CEO said "just shy of $500 million" through
  Q3; the 10-Q says $435.1M. The filing governs.
- **Estimate pattern** (broker tier, actual/estimate): 1.01/0.99, 1.05/1.04,
  1.10/1.09, 1.13/1.13, 1.30/1.14, 1.27/1.09, 1.17/1.16; Q4 estimate 1.20.
  Mostly beats by a cent, with two large ones in the benign first half. SEC
  `v_screener` Q3 GAAP diluted EPS is $1.14; the broker series is operating
  EPS, so the two do not conflict.
- **Options read (mandatory):** path 2 only (Robinhood stopgap); path 1 not
  applicable, since WRB is outside the CBOE catalog and `options.db` has zero
  rows. Feb-19-2027 is the first expiry after the Q4 print. Liquidity gate
  FAILS. Table in §4.
- **Dead ends:** `composite.db` scores WRB coverage 0.0 with no flags. Short
  interest in the feed is still implausible (0.01% of float) and not pursued.
  Web search returned no December casualty rate index and no peer Q4 reserve
  charge.

## 4. Valuation

**Inputs.** Market cap $29,112,648,708 (388,894,586 shares including ~17.4M
grantor-trust shares × $74.86). TTM net income $1,862,994,000. TTM levered FCF
less SBC ($62,443,000, 0.42% of revenue) is $3,015,669,000, inflated by float
growth and used only as a bound. Equity $9,610,213,000 at 9/30. All flows are
levered and paired with **market cap**, net debt 0 by the pairing rule; cash
backs reserves and is not netted; minority interest negligible. P/B 3.029. The
exact statistics-page hovers were not readable this session; the same fields
come from `stocks.db` (priceDate 2026-12-24).

**Hurdle:** rf 5.02% (DGS10, 2026-12-22) + beta 0.80 × ERP 4.62% (Damodaran
headline trailing-12-month adjusted payout, as-of 2026-12-01; his T-bond 4.96%)
= **8.72%**. Beta is floored from the screened 0.205 under the house rule
(float 63.9% of shares, below four-fifths). **Terminal growth 2.17%**, the
10-year breakeven (T10YIE, 2026-12-24).

**The floor's stated reason does not hold up, so both hurdles are shown.**
Prior runs said the low beta came from thin float. The 12 peers screen between
0.19 and 0.78, widely held names included (Chubb 0.27, Travelers 0.39), and
Damodaran's P&C industry beta across 57 firms is 0.48 (January 2026). At 0.48
the hurdle is **7.24%**; at the raw 0.205 it is 5.97%. I keep 0.8 as the
headline for comparability with the HIG and ORI theses and because 7.24% is
below the US median cost of capital (~7.8%) for a business with long-tail
reserve risk. The call must survive both.

| scenario | base FCF | growth ×5y | terminal | implied return | vs 8.72% hurdle | vs 7.24% (industry beta) |
|---|---|---|---|---|---|---|
| A — all TTM net income distributable (bound) | $1,863.0M | 5% | 2.17% | 9.54% | +83bp | +230bp |
| B — TTM ROE 19.3% forever, retention charged | $1,379.3M | 5% | 2.17% | 7.65% | **−107bp** | +41bp |
| C — levered FCF less SBC (float-inflated bound) | $3,015.7M | 4% | 2.17% | 13.55% | +484bp | +631bp |
| D — mid-cycle 16.3% ROE | $1,086.0M | 5% | 2.17% | 6.49% | **−222bp** | **−75bp** |
| E — mid-cycle 14.9% ROE | $951.4M | 5% | 2.17% | 5.96% | **−275bp** | **−128bp** |
| F — full new-money repricing, ~17.7% ROE | $1,220.5M | 5% | 2.17% | 7.02% | **−169bp** | **−22bp** |
| G — Q3's 18.8% operating ROE forever | $1,326.2M | 5% | 2.17% | 7.44% | **−128bp** | +20bp |
| H — CEO's 20% forever | $1,441.5M | 5% | 2.17% | 7.89% | **−82bp** | +65bp |
| I — 20% forever, growth at his mid-to-high single digits | $1,249.3M | 7% | 2.17% | 7.58% | **−114bp** | +34bp |

H and I are new. I shows that faster growth does not help: at 20% ROE the
extra retention costs more in the five years than the growth adds after them.

**Integrity checks.**

- *Required perpetual ROE = g + P/B × (r − g).* This is the central test.

  | book basis | P/B | at 8.72% | at 7.24% | compare with |
  |---|---|---|---|---|
  | 9/30 reported, $9.61B | 3.03 | **22.0%** | **17.5%** | F ~17.7%, G 18.8%, H 20% |
  | year-end estimate, ~$9.8B | 2.98 | 21.7% | 17.3% | same |
  | year-end with bond marks reversed, ~$10.6B | 2.75 | 20.2% | 16.1% | D/E 14.9–16.3% |

  At the floor no estimate reaches the bar. At the industry beta the
  requirement sits at the top of each comparison range.
- *The double count, carried.* Adding the bond mark back to book and crediting
  full new-money yield counts one rate move twice, so F pairs only with
  reported book and D/E only with the mark-reversed book.
- *Reinvestment and terminal ROE.* A and C trip the growth-without-reinvestment
  warning and are bounds only. In B and D–I retention is charged at growth ÷
  ROE during the five years and held at that rate afterwards, when growth is
  only 2.17%. The tool's implied terminal ROEs (6.2–8.7%) are therefore at or
  below the 8.72% hurdle: excess returns fade after year five. That is the
  default read, but it is harsher than the perpetual-ROE test above, which is
  why the two are shown together.
- *Break-even beta.* B clears below ~0.57, H below ~0.62, F below ~0.43.
- *Prices that clear.* At 8.72%: H ~$65, B ~$62, G ~$60, F ~$55, D ~$49. At
  7.24%: B ~$81, F ~$72, D ~$64.
- *Base-year quality.* Cash tax near 20% against ~23% normalized (carried).
  2026 was benign: "The fact that Mother Nature didn't shake the world was
  helpful" (CEO, 12-09). Both flatter A, B, G and H.
- *Market share.* 5% for five years takes revenue from $14.9B to ~$19.0B,
  roughly 3% to 4% of US commercial P&C premium (carried, order of magnitude).
  Size is not the constraint.
- *Terminal risk (FY2025 10-K Item 1A, carried).* Pricing cycle, long-tail
  reserving under social inflation, catastrophe severity. Policies reprice
  annually, so premium can follow nominal loss cost; a 2.17% terminal rate with
  no real growth survives that.
- *Distribution clamp.* B and D–I fall between 5.96% and 7.89%, inside the
  5–10% US band and mostly below its ~7.8% median.

**Options-implied move** — path 2 (Robinhood stopgap). Feb-19-2027 expiry,
strike 75, DTE 55, brackets the Q4 print (2027-01-25 AMC, trading 01-26). IV is
the mean of the call (21.75%) and put (23.13%). Realized vol uses 91 daily
closes, 2026-08-18 to 2026-12-24, not dividend-adjusted.

| metric | value |
|---|---|
| spot | 74.86 |
| expected absolute move (MEAN, not a ceiling) | 6.95% |
| 1-sigma move | 8.71% |
| ATM IV | 22.44% |
| RV60 | 20.70% |
| RV20 | 18.17% |
| IV > RV60? | YES |
| IV > RV20? | YES |

IV reads elevated on both windows, which is what a known print inside the
expiry produces mechanically; it is not a discovery about this stock.

**Liquidity gate: FAILED → UNRELIABLE.** Call 2.45/2.95 around 2.70 is an 18.5%
spread; put 1.70/3.30 around 2.50 is 64%. Volume 2 and 0, open interest 1 and
1. It may not move a verdict and does not.

**Timing check: NOT APPLICABLE.** The thesis makes no dated price claim.

## 5. Falsifiers

**For the pass (flip toward buy):**

- **Shift —** price at or below ~$62, where B clears the 8.72% hurdle.
- **Shift —** a decision to use the 0.48 industry beta *and* evidence that
  mid-cycle ROE is ~18% or better: FY2026 operating ROE near 20% with AY ex-cat
  ≤ ~88.5% and rate ex-comp ≥ 4% through Q1'27. Either alone is not enough.
- **Shift —** a disclosed, material earnings benefit from cheaper ceded
  reinsurance at 1/1.

**For an owner (sell):**

- **Break —** reserves: other-liability or auto strengthening of $100M+ in a
  quarter, or net prior-year development adverse beyond ~$150M a year. Nine
  months of 2026 stand at $20.8M.
- **Break —** discipline: AY ex-cat CR above 95% while NPW grows.
- **Shift —** insurance NPW growth reaching the guided mid-to-high single
  digits while rate ex-comp falls below loss trend. Growth bought with rate.
- **Shift —** control: family, estate or Mitsui Sumitomo selling.

> [!NOTE]
> **Reopen trigger:** 2027-01-26: `wrb-q4-print-fy-roe-ay-excat-rate-post-1-1-and-reserve-review-or-price-at-or-below-62`
> — the Q4'26 print (2027-01-25 AMC, unverified) must show full-year operating
> ROE, AY ex-cat CR, rate ex-comp after 1/1, line-level development from the
> year-end review (auto, other liability) and year-end book; or price at or
> below ~$62. Classification: shift (revalue). An owner holds through it.

## 6. UNKNOWNs

1. **NOT OBTAINED — Q3 10-Q MD&A and Part II** (0000011544-26-000048):
   by-line prior-year development, earned yield, post-quarter buybacks. The
   filing's HTML truncates at Note 6 and the full-text file exceeds the fetch
   limit. The consolidated figure was obtained this time (rollforward table),
   so this is not load-bearing; the decisive document is the FY2026 10-K.
2. **PENDING 2027-01-25 — year-end book value.** ~$9.8B is my arithmetic. Q4
   buybacks are unknown and would lower it. It moves the requirement by a few
   tenths of a point and does not decide the call.
3. **UNKNOWN — the right cost of equity.** No filing settles it. It is a
   valuation input, not a bull condition, but it carries more of this call than
   any operating fact. §4 shows the call at both values.
4. **UNKNOWN — dollar benefit from cheaper ceded reinsurance.** Management
   asserts a net benefit and gives no figure. Upside option value, not a
   condition.
5. **UNKNOWN — loss-cost trend by line, and rate by line in Q4.** Standing
   non-disclosure; the 12-09 conference gave no percentages.
6. **UNKNOWN — cause of the 12-11 price drop.** Consistent with the sector; no
   specific item found.
7. **UNKNOWN — founder's estate liquidity needs** (carried; no filing).

## 7. Sources

**Primary:** SEC EDGAR, CIK 11544: 10-Q 0000011544-26-000048 (balance sheet,
AOCI, buybacks, dividends, fixed-maturity schedule; R44 reserve rollforward and
its footnotes; MD&A not reached); browse index and submissions JSON for the
docket through 2026-11-16. Goldman Sachs 2026 U.S. Financial Services
Conference transcript, 2026-12-09 (primary-transcribed, via stockanalysis, read
in full by a fetch agent). [Dividend release, 2026-12-04](https://finviz.com/news/430358/w-r-berkley-corporation-declares-special-and-regular-quarterly-cash-dividends)
(Business Wire text read on Finviz because the company PDF had no text layer).
Carried from prior WRB runs: Q3'26 8-K 0000011544-26-000046 ex-99.1, the Q3
call (2026-10-19), FY2025 10-K Item 1A and reserve note, 13D/As.

**stockanalysis.com (vetted exception):** annual revenue, operating income and
ROE FY2021–TTM; transcript index (96 events, newest 2026-12-09); statistics
page schema and summary text.

**Broker/market microstructure** (admissible: no integrated official source
covers these fields): Robinhood official close 2026-12-24; EPS estimate vs
actual for eight quarters; 91 daily bars; option chain and Feb-19-2027 75-strike
quotes.

**Reference data:** Damodaran implied ERP 4.62% (2026-12-01; cash-yield
alternate 3.97%, not used); P&C industry beta 0.48, 57 firms, and industry cost
of equity 6.11% (January 2026). US cost-of-capital band and ~29% excess-return
base rate from the anchors reference.

**Point-in-time repo DBs:** `stocks.db` `v_latest` (WRB plus 12 peers,
priceDate 2026-12-24; mean target $70.88, 18 analysts, Hold, 5.3% below price);
`fred.db` (DGS10, DGS2, T10YIE); `earnings.db`; `composite.db` snapshot 179;
`sec_fundamentals.db` `v_screener` (Q3 net income $446.0M, equity $9.610B,
diluted EPS $1.14, matching the filing); `options.db` (no WRB rows).
`portfolio.db` not readable in this session.

**Low-confidence:** 1/1/2027 renewal forecasts via trade press:
[KBW](https://www.reinsurancene.ws/cat-reinsurance-rate-declines-set-to-continue-in-2027-kbw/),
[Fitch](https://www.reinsurancene.ws/property-cat-reinsurance-rates-set-to-soften-further-in-2027-fitch/),
[Moody's survey](https://www.artemis.bm/news/property-reinsurance-prices-most-likely-to-fall-7-5-to-15-in-2027-moodys-survey/)
(search extracts, articles not opened). Finviz and stockanalysis news lists for
December.

## Kill-thesis record

Ledger line restated: **FLAWED** — conditions=4 (2 probable, 2 plausible),
refuted=1, unknown=0, pending=0, not_obtained=0; ownership PASS at $74.86.

The attack is on the bull case: that owning WRB at $74.86 beats SPY.
Self-consistency first. The bull needs an ROE far above the cost of equity,
mid-to-high single-digit growth and low risk together, with no structural
barrier to entry and property pricing already falling. Low risk is also what
supports the lower discount rate, so the case uses the claim twice.

1. **Mid-cycle ROE clears the hurdle — REFUTED at 8.72%; not established at
   7.24%.** At the floor the bar is ~22% (20.2% mark-reversed). No delivered
   full year since 2021 except FY2024 (22.1%) reaches it, and that was a hard
   market. I attacked the refutation too, because it leans on the floor. At
   the industry beta the bar is 17.5% (16.1% mark-reversed). F's ~17.7% and
   D's 16.3% just reach those perpetual-ROE bars, while the DCF puts the same
   cases at −22bp and −75bp. So the bull needs the best mid-cycle estimate,
   sustained forever, with no margin of safety. The label stays REFUTED on the
   house convention, and a reader who rejects that convention should read this
   as UNPROVEN, not SOUND.
2. **Underwriting discipline — SURVIVED (at *probable*).** Attacked with the
   raised growth language: guiding insurance to mid-to-high single digits after
   printing 3.2%, with property eroding, is how discipline usually slips.
   Against that, the same talk insists on rate in liability, and reinsurance is
   being shrunk. No printed number contradicts the condition.
3. **Reserve adequacy — SURVIVED (at *plausible*).** Attacked with 8.0% net
   reserve growth on 1.7% NPW growth, and with AM Best's reported 6.4% annual
   rise in early commercial-auto loss payments (search extract, low
   confidence). The filed nine-month figure is $20.8M adverse on $18.95B, no
   worse than a year ago. The net hides an auto-adverse, reinsurance-favorable
   split whose favorable side is shrinking. Year-end review and the 10-K
   triangle decide it.
4. **Capital return and governance — SURVIVED (at *probable*).** Attacked on
   the form of return: management chose a special dividend over buybacks, and
   Q3 buybacks were only $21.1M. That fits a management that does not think
   the stock is cheap, which weakens the bull case but not this condition.

Standing checks. **Base rate:** ~29% of firms earn above their cost of capital
(Damodaran); the bull needs a gap of ten points or more, permanently. **Short
case:** the second-richest price per point of ROE among 13 peers, flat
operating income on 1% revenue growth, a benign catastrophe year in the base,
property softening, and no takeover floor because ~40% of votes act together.
**Management incentives:** family ownership aligns with book growth; the DEF
14A was not read (not load-bearing). **Disconfirming search:** against the
bull it found the peer check and the special-dividend hit to book. Against the
*pass* it found the industry beta, the unsupported thin-float rationale, and
the net-buyer benefit from cheaper reinsurance. **Moat as mechanism:**
behaviour, not barrier.

Statistical checks: not applicable to the conditions, which rest on no
backtest or repo signal. The peer ratio is a 13-name cross-section on one date
and is context only.

Options timing check: **NOT APPLICABLE** (no dated price claim). Coverage:
path 2 stopgap only, Feb-19-2027 at DTE 55, liquidity gate FAILED. Path 1
unavailable.

> [!WARNING]
> **Closest attack:** on the pass, the beta floor. A P&C industry beta of 0.48
> cuts the hurdle to 7.24%, and today's profitability held forever then clears
> by 20–65bp. What is left of the pass is the view that today's ROE is above
> mid-cycle.

> [!NOTE]
> **Flip evidence:** toward SOUND, a price at or below ~$62, or acceptance of
> the industry beta together with two more quarters of AY ex-cat ≤ ~88.5% and
> rate ex-comp ≥ 4%. Toward more deeply FLAWED, $100M-scale auto or
> other-liability strengthening in the year-end review, or guided growth
> arriving with falling rate.

**p(beat SPY, 63 td):** 0.42. A low-beta name near a full price with one
scheduled print in the window; the mean sell-side target sits 5.3% below spot.
