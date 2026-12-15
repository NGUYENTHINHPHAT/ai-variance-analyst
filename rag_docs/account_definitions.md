# GL Account Definitions & Variance Interpretation Guide

**Document Type:** Finance Reference  
**Purpose:** Grounding LLM in accounting definitions and normal account behavior

---

## Revenue Accounts

### Account 4001 — Product Revenue (SaaS)
**Nature:** Recurring monthly recognized revenue from active SaaS subscriptions. Recognized on a straight-line basis over contract term per ASC 606.  
**Normal Behavior:** Should grow month-over-month as net new ARR is added. Declines indicate churn exceeding new business or downsell.  
**Common Variance Drivers:** Customer churn, deal slippage, downsell at renewal, pricing changes.  
**Favorable Variance:** Revenue > budget (overperformance in new logos or lower churn)  
**Unfavorable Variance:** Revenue < budget (churn event, delayed deal close, downsell)

### Account 4002 — Professional Services Revenue
**Nature:** Revenue from time-and-materials or milestone-based implementation projects. Recognized as services are delivered.  
**Normal Behavior:** Lumpy; tied directly to implementation project timelines. Can vary significantly month-to-month.  
**Common Variance Drivers:** Implementation timeline delays, scope changes, new logo velocity, milestone completions.  
**Key Relationship:** Lags new SaaS logo closings by 30-90 days. PS revenue miss often follows a period of slow new logo closings.  
**Important Context:** The October 2024 beat came from Q3 implementation projects finishing and their revenue being recognized in October.

### Account 4003 — Support & Maintenance Revenue
**Nature:** Recurring annual support contract fees, recognized monthly. Most predictable revenue line.  
**Normal Behavior:** Should be stable with gradual growth tied to SaaS ARR growth.  
**Common Variance Drivers:** Churn (customers who cancel SaaS also cancel support), upsells to Premium support tier.

---

## Cost of Goods Sold (COGS) Accounts

### Account 5001 — Cloud Infrastructure
**Nature:** Variable cost of operating the SaaS platform on cloud infrastructure (AWS). Includes compute, storage, data transfer, and managed services.  
**Normal Behavior:** Semi-variable — a baseline fixed component plus variable usage tied to customer activity.  
**Key Relationship:** Should scale proportionally with SaaS revenue (budget assumes ~11% of SaaS revenue). Spikes outside this ratio warrant investigation.  
**Common Variance Drivers:** New customer onboarding (temporary spike), architecture changes, reserved instance coverage gaps, unexpected batch processing jobs.  
**Important Context:** The October-November 2024 overrun came from a September change to the batch processing architecture that triggered extra compute scaling. It was not budgeted or approved in advance.

### Account 5002 — Third-Party Software Licenses
**Nature:** Licenses for software embedded in or required to deliver the platform. Primarily fixed contracts.  
**Normal Behavior:** Low variance; spikes indicate new tool additions or contract overages.

### Account 5003 — Professional Services COGS
**Nature:** Fully-loaded cost of delivering PS engagements (employee salaries + subcontractors).  
**Normal Behavior:** Moves directionally with PS revenue. Margins should be 48-55%.  
**Common Variance Drivers:** Subcontractor usage for overflow capacity, implementation overtime, travel for on-site work.

---

## Operating Expense (OpEx) Accounts

### Account 6001 — Salaries & Benefits
**Nature:** Largest cost line. Includes base salary, payroll taxes, health benefits, 401k match for all employees.  
**Normal Behavior:** Relatively fixed month-to-month; step changes occur with new hires. April shows slight uptick due to merit increases.  
**Common Variance Drivers:** Headcount timing (late hires = underspend), backfill hiring at higher market rates, unplanned sign-on bonuses.  
**Interpretation:** Underspend often indicates open headcount — which may be a capacity risk. Overspend may indicate unplanned hires or market rate pressure.

### Account 6002 — Sales Commissions
**Nature:** Variable compensation tied to sales quota attainment. Paid monthly based on bookings.  
**Normal Behavior:** Should correlate with bookings volume. Seasonal with Q2 and Q4 being highest.  
**Common Variance Drivers:** Above/below quota attainment, accelerators for overperformance, timing of deal closes.  
**Key Signal:** Commission overrun is a positive leading indicator for SaaS revenue (bookings precede revenue recognition).

### Account 6003 — Marketing & Advertising
**Nature:** External spend on demand generation, brand awareness, events, digital advertising.  
**Normal Behavior:** Highly seasonal. H2-heavy with major investment in Q3 (user conference, brand campaign).  
**Common Variance Drivers:** Campaign timing shifts, CPC fluctuations, event costs exceeding estimate.  
**Important Context:** The seasonal Q3 increase is already in the budget. The FY2024 Q3 overspend is expected only up to the $90,000 the CEO and CFO approved in June 2024, after the budget was locked ($40,000 July, $33,000 August, $17,000 September).

### Account 6004 — Travel & Entertainment
**Nature:** Employee travel (flights, hotels), customer entertainment, meals.  
**Normal Behavior:** Lumpy; peaks in April (SKO), Q2/Q4 (customer events), and whenever executive travel is elevated.  
**Common Variance Drivers:** Conference attendance, customer visits, SKO, team off-sites.  
**Important Context:** A basic SKO is in the April budget. The FY2024 April overspend in Sales is expected only up to the $5,000 the CFO approved in March 2024 to hold it in Las Vegas.

### Account 6005 — Software & Tools
**Nature:** SaaS subscriptions for internal tools (Salesforce, Slack, GitHub, etc.)  
**Normal Behavior:** Relatively fixed; annual contracts create lumpiness in renewal months.

### Account 6006 — Depreciation & Amortization
**Nature:** Non-cash expense. Depreciation of hardware and amortization of capitalized software.  
**Normal Behavior:** Fixed based on asset schedule. Changes only when new assets are added.

### Account 6007 — Rent & Facilities
**Nature:** Office lease payments and facilities operating costs.  
**Normal Behavior:** Fixed monthly payments per lease contracts. Highly predictable.

### Account 6008 — Legal & Professional Fees
**Nature:** External legal counsel, audit fees, accounting advisory, IP filings.  
**Normal Behavior:** Base retainer is relatively flat; the audit is spread evenly over the year. Spikes come from one-off work such as fundraising or disputes.  
**Common Variance Drivers:** M&A activity, contract disputes, fundraising diligence, board-directed legal work.  
**Important Note:** Legal spikes are never budgeted. Treat any spike as unexpected, whatever the month, and find the one-off work behind it. The November 2024 spike came from a strategic partner reopening its contract, which was not budgeted or approved in advance.

---

## Expected vs. Unexpected Variances (Company Policy)

All variances are measured against the original budget, which is frozen once locked.

- **Expected:** the spending was approved after the budget was locked, and the variance is within the approved amount. No action needed.
- **Unexpected:** there is no approval on file, or the variance exceeds the approved amount. The department head must explain it, even when the cause is known.

---

## Variance Materiality Thresholds (Company Policy)

These apply to unexpected variances. An approved variance has already been reviewed.

| Threshold | Action Required |
|---|---|
| < 5% and < $10K | No commentary required |
| 5-10% or $10-25K | Brief note in flash report |
| 10-20% or $25-50K | Full variance explanation required by department head |
| > 20% or > $50K | CFO review + corrective action plan |
| > 30% or > $100K | Board notification in next quarterly package |
