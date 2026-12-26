# Economics and evidence

## Evidence hierarchy

- Start with mature, deduplicated, paid and fulfilled outcomes matched to spend. Separate repeat, referral, organic and net-new customers. Measure the last comparable period and a longer baseline that includes failed tests. Annotate data freshness, pricing, holidays, objective, region, stock, channel and attribution.
- Next use verified bookings, qualified pipeline or activation with observed conditional progression. Keep projected and realized amounts separate.
- Prioritize confirmed organic demand and first-party evidence over generic industry benchmarks. Treat views, survey answers, clicks and cheap leads as diagnostic. Distinguish zero from missing exposure. Without evidence use bounded scenarios. Report which observation would change the decision.
- Join reporting via campaign, ad set, ad, placement, URL tags, product or offer ID, order or CRM ID, payment, delivery and refund. Deduplicate retries, browser and server events, cross-channel touches and split shipments. Do not add channel and ledger sales. Keep unmatched outcomes separate. Treat a tag as a touch, not causation.
- For each ad inspect cost, impressions, reach, frequency, outbound clicks, landing visits, signals, downstream outcomes, booked value, net receipts, fulfillment expense and contribution. Compare spend-weighted ratios and show counts. Recalculate minus the largest sale. Do not sum overlapping levels or average ratios.

## Choose one unit

Define the planning signal as the paid event whose acquisition cost you are budgeting. Define the outcome as the value-bearing unit. Never apply the same loss probability twice.

- Store budgeting per placed order — signal and outcome both placed orders. Set q = 1. Retained fraction r accounts for expected refunds, cancellations and non-delivery in value terms. Include costs on unsuccessful shipments.
- Lead, trial or appointment — signal is a unique lead, trial or booking. Outcome is a win, paying user or completed job. q is observed eventual outcomes per raw signal. Multiply only conditional rates with consecutive denominators. If completion is already in q, exclude that same loss from r. Include no-show acquisition or call costs on all signals.
- Subscription — use value over an explicit payback horizon and observed cohort survival. Choose either contracted value discounted by r or already retained proceeds with r = 1. Test conservative survival. Model acquisition separately from reactivation.
- Unpriced mission or awareness — use a stakeholder-approved cost cap per verified outcome or research budget. Do not assign imaginary revenue or use a sales ROAS calculator.

## Compute the ceiling

Use one currency, period and basis. Let V = after-discount booked value per outcome, r = retained share of value, C = expected non-media variable costs per outcome, Z = required contribution after media per outcome, E = costs per initial signal independent of success. Treat collected taxes consistently. Include payment, production, delivery, reverse freight, labour, variable overhead and service costs exactly once. Report fixed costs separately unless explicitly allocated.

1. Expected media break-even per signal = q × (V × r − C) − E. A nonpositive answer means repair economics first.
2. Desired media ceiling per signal = q × (V × r − C − Z) − E. A zero or negative ceiling cannot fund paid growth.
3. If a return target T exists, apply the stricter of the desired ceiling and q × V / T for booked ROAS or q × V × r / T for retained ROAS. Round spending limits down conservatively. If T is absent, derive the ceiling from economics and name the reserve. A reserve of zero means break-even only.
4. Required landing-to-outcome rate at a given cost per visit = cost per visit ÷ allowable acquisition cost per outcome. A rate over 100% flags an infeasible path for one outcome per visit. Check actual cost structure first.
5. Available media = maximum of zero and period cap minus actual spend minus outstanding committed media. Keep existing delivery inside the plan. Also limit by working capital, loss tolerance, service capacity and safe dates. Capacity-based limits at modeled CPA can still overfill if acquisition gets cheaper. Slow or stop at actual slots or inventory limits. Never force spend.
6. Scenario portfolio return = sum of each spend share × its return on the same basis. Recompute required control return = (target − sum of other shares × their returns) ÷ control share. If the share is zero, solve directly for a funded lane. Remaining required return = (target × planned final spend − accrued value) ÷ unspent amount including committed future media. Guard empty denominators. If the gap is implausible, reduce risk instead of chasing it.
7. Actual contribution = collected sales net of refunds minus applicable tax, variable costs and full media spend. Compare accrued and settled cohorts by order date. Use matched receipts / all spend as a conservative diagnostic when some orders cannot be matched. Never describe this as incremental lift.

## Offline calculator

Run Python 3 with scripts/economics.py and a JSON file path, or supply JSON on stdin. No network or external packages. Fractions are decimals. Required fields are budget, value, retained, cost, reserve and yield_rate. Use optional event_cost, capacity (remaining outcomes), committed, observed_spend and observed_value (supply both together), target, basis (booked or retained, default retained), lanes (list of [spend share, scenario return] for a full portfolio). Include lane targets only if comparable. When the required inputs are unknown, do not turn nulls into zeros. Run a labelled range or return symbolic limits.

Example store

    {"budget":25200,"value":1200,"retained":0.85,"cost":550,"reserve":100,"yield_rate":1,"target":4,"basis":"booked","lanes":[[0.75,4.4],[0.2,2],[0.05,6]]}

Media ceiling 300 per order. The illustrative split earns 4× booked and 3.4× retained with uniform retention. Achieving 4× retained at that retention requires 4.71× booked. These figures are examples only.

Example service

    {"budget":12000,"value":10000,"retained":1,"cost":6000,"reserve":1000,"yield_rate":0.12,"event_cost":30,"capacity":3}

Media ceiling 330 per lead. At a 12% close rate, 25 leads fill three expected slots. The capacity-screened ceiling is 8,250. Monitor actual bookings. If the close rate is only 6%, the ceiling falls to 150 per lead.

## Distinguish uncertainty from failure

Choose a test with enough room to learn. At the target cost, one expected event has considerable uncertainty. Under a simple stationary Poisson illustration the probability of zero outcomes after spending k target costs is exp(−k), about 13.5% at k=2. Treat a two-CPA cap as a loss limit, not proof of failure. Do not infer winners from a few conversions. Choose exposure windows, minimum useful difference and evidence needs before starting. If events are too sparse, report inconclusive and preserve funds.
