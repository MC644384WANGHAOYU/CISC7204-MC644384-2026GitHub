# Revised Pair 02 project proposal

Macao Monthly Visitor Arrivals Trends, Seasonality and Recovery, 2008 to 2026

Wang He and Wang Haoyu, University of Macau

Public text edition of the Word proposal submitted in Moodle. The cover is condensed here and student identifiers are omitted.

- [Submitted time-series notebook](MacaoVisitorTimeSeries.ipynb)
- [Accompanying monthly visitor data](macao_visitors.xls)
- [Statistics and Census Service visitor arrivals data](https://data.gov.mo/Detail?id=3546225a-2a34-4645-b01e-6752aed03993)

## Proposal Continuity

This project extends the supplied Assignment 01 prototype on Macao visitor arrivals. The notebook contains 223 monthly observations from January 2008 to July 2026 and five implemented visual analyses. All 223 counts match the supplied XLS and a DSEC report downloaded on 25 October 2026. We will turn this working prototype into a reproducible, validated visual study.

### Purpose and Learning Outcomes

Outcomes  The project applies CISC7204 data preparation, visual encoding, and data storytelling to an official time series. Explaining recovery with defensible comparisons will support subsequent study and work in data analysis.

Skills  We will practice pandas cleaning and date indexing, Matplotlib and Seaborn plotting, seasonal decomposition, reproducible notebook design, and clear communication of uncertainty.

Knowledge  We will develop understanding of trend, seasonal variation, outliers, denominator choice, partial-year comparisons, official statistical definitions, and the difference between association and causation.

Central research question  How did Macao monthly inbound visitor arrivals evolve across long term growth, pandemic disruption, and post reopening recovery, and what trend, recurring seasonal pattern, and unusual shock can be identified between January 2008 and July 2026?

## Project Scope and Research Questions

The unit of analysis is one calendar month. The project will examine the official monthly count of inbound visitor arrivals and will not use that count as a substitute for tourism revenue, spending, hotel demand, or visitor value. The descriptive phase labels below organize the timeline; they do not by themselves establish causal effects.

| Analytical phase | Period | Purpose |
| --- | --- | --- |
| Growth and baseline | 2008 to 2019 | Establish the long run trajectory and pre pandemic seasonal pattern |
| Disruption | 2020 to 2022 | Measure the scale and persistence of unusually low visitor volume |
| Recovery | 2023 to July 2026 | Track movement toward or beyond the matching month in 2019 |

### Research Questions

1. How did the long term level of monthly visitor arrivals change from 2008 to July 2026?

1. Which calendar months show recurring peaks and troughs, and how stable is this pattern across the three phases?

1. How large were the unusual departures from trend and seasonality during 2020 to 2022?

1. After January 2023, how quickly did each month recover relative to the same calendar month in 2019?

1. Which results remain consistent when the raw series, yearly distributions, decomposition, heatmap, and indexed recovery view are compared?

### Revisions from Assignment 01

| Element | Assignment 01 | Assignment 02 revision |
| --- | --- | --- |
| Data import | 223 monthly values entered as a Python literal list | Import the supplied XLS and reconcile every month and count |
| Metrics | Matching-month 2019 recovery index implemented | Retain the index; add year-on-year growth and explicit denominator checks |
| Method | Additive decomposition with period 12 implemented | Audit missing months and endpoints; compare pre-2020 seasonality |
| Evidence | Five chart types implemented with saved outputs | Improve annotations, source notes, units, and partial-year comparisons |
| Management | Supplied Assignment 01 prototype | Define paired responsibilities, review steps, and completion checks |

### Expected Outcomes

- A reproducible monthly dataset covering the 223 observed months in the supplied export, with provenance and checks against current official releases.

- A defensible description of long term movement, annual seasonality, exceptional disruption, and the pace of recovery.

- A coordinated visual narrative in which each chart answers a distinct part of the research question.

## Data and Analytical Method

### Official Data Sources

| Source | Planned use | Coverage | Verification role |
| --- | --- | --- | --- |
| DSEC Visitor Arrivals time series | Primary monthly visitor count | Supplied export: 2008 to July 2026 | Reconcile exported observations and official definitions |
| MGTO Tourism Data Plus Total Visitor Arrivals | Monthly and annual cross-check | Available monthly CSV exports | Cross-publication check of DSEC-based totals |

Official links  DSEC Statistics Database  Macao Tourism Data Plus

### Data Structure and Derived Indicators

| Field | Definition | Rule |
| --- | --- | --- |
| month | First day of each calendar month | Unique chronological pandas datetime index |
| visitor_arrivals | Monthly visitor-arrival count | Nonnegative integer; arrival count, not unique individuals |
| phase | Growth and baseline, disruption, or recovery | Assigned from the stated period boundaries |
| yoy_pct | Change from the same month one year earlier | 100 * (A_t / A_t-12 - 1) |
| recovery_index | Recovery against the matching month in 2019 | 100 * A_t / A_2019_matching_month |

### Reproducible Workflow

- Download and preserve untouched source files, then record source name, URL, retrieval date, unit, and any official notes.

- Parse dates, convert counts to numeric values, sort by month, and test for duplicate or missing months.

- Confirm 223 unique monthly positions from January 2008 to July 2026. Read the XLS data sheet tmp8017, remove its ten heading rows, forward-fill year labels, and parse the month names; ignore the Document map navigation sheet.

- Compare every imported date and count against the Assignment 01 literal list. Then check selected months and annual sums against official releases, recording revisions and definitions. Agreement between our two supplied files is not independent source verification.

- Retain recovery_index = 100 × A(t) / A(2019, matching month). Add yoy_pct = 100 × (A(t) / A(t−12) − 1). Require nonzero denominators and hand-check selected months; the first 12 year-on-year values are missing by design.

- Retain additive seasonal decomposition with period 12. Check regular monthly spacing and missing values first; do not silently interpolate. Report endpoint NaNs from the centered trend estimate and compare the full-series seasonal pattern with 2008–2019.

## Visualization Plan and Deliverables

The five existing figures answer complementary questions. The line chart shows changes in visitor volume and unusual troughs. Decomposition separates an estimated trend, repeating annual cycle, and residual. Together, they help distinguish recurring patterns from exceptional departures; these components do not establish causality.

The box plot and heatmap compare within-year variation and calendar patterns. The recovery index compares each month with its 2019 counterpart. We will label 2026 as January–July, leave August–December blank, and compare January–July across years. Index 100 means equal visitor volume, not recovery in tourism spending.

| Figure | Question answered | Interpretation guardrail |
| --- | --- | --- |
| Monthly line chart | When did growth, collapse, and recovery occur? | Validate event labels; show very low counts as exact counts or thousands, not rounded 0.0M |
| Seasonal decomposition | What portion resembles trend, a 12 month cycle, or a residual? | Components are descriptive and do not prove causality |
| Yearly box plot | How did median level and within year spread change? | 2026 contains seven months; compare Jan–Jul across years and disclose unequal sample sizes |
| Month year heatmap | Which months repeatedly show high or low volume? | Use one color scale; label the count unit and mask missing Aug–Dec 2026 cells |
| Recovery index line | How close is each month from 2023 onward to its matching 2019 month? | Index 100 means equal volume, not complete economic recovery |

### Deliverables

- One fully executed Jupyter notebook that imports the XLS, validates the monthly series, calculates indicators, and reproduces the five final figures without manual data re-entry.

- One analysis ready CSV file and one compact data dictionary describing fields, units, sources, and transformations.

- Five high resolution PNG figures with titles, units, legends where needed, source notes, and accessible color contrast.

- One concise final report that explains the question, method, findings, limitations, and conclusions without unsupported causal claims.

### Limitations

Measurement scope  Visitor arrivals count border entries rather than spending, revenue, welfare, hotel demand, or unique persons. The analysis will therefore stay within visitor volume.

Comparability and revisions  Official tables may be revised or use notes that affect comparability. Retrieval dates and definitions will be preserved, and unexplained disagreements will not be averaged away.

Method limits  A decomposition model summarizes patterns but cannot isolate the causal effect of a policy or event. The extreme 2020 to 2022 disruption may also weaken the assumption of stable seasonality, so raw and phase specific views will be used as checks.

### Acceptance Criteria

- The notebook runs from top to bottom with no error output and recreates the submitted CSV and figures.

- The monthly index is unique, chronological, and complete or every gap is explicitly documented.

- Sampled monthly values and annual sums reconcile with an official validation source or have a written explanation.

- Recovery and year on year calculations pass hand checks for selected months.

- Every claim is traceable to a figure or table and stays within the stated measurement scope.

## Collaboration and Project Management

The supplied Assignment 01 notebook provides the initial implementation. For this paired extension, each member will lead the tasks below and independently review the partner's work before it enters the final notebook or report.

| Role | Lead responsibility | Required partner review |
| --- | --- | --- |
| WANG HE [student identifier omitted] | Coordinator, liaison and data lead: XLS import, data audit, notebook integration, decomposition and initial plots | WANG HAOYU verifies ranges, totals, transformations, and reproducibility |
| WANG HAOYU [student identifier omitted] | Scribe and progress tracker: source register, indicator checks, visual refinement, report and decision log | WANG HE reviews calculations, interpretations, and final wording |
| Both members | Research framing, figure selection, interpretation, final quality control, and submission readiness | Each member reviews the other member's code and visual decisions |

### Milestones

| Stage | Primary owner | Output | Completion test |
| --- | --- | --- | --- |
| Week 1 data audit | WANG HE | Raw files and source register | Coverage, unit, duplicates, and 223 expected months checked |
| Week 2 analysis | Both | Clean CSV, indicators, exploratory plots | Peer check of formulas and sampled values complete |
| Week 3 visual iteration | Both | Five final figures and draft findings | Figures answer distinct questions and use consistent labels |
| Final 48 hours | WANG HAOYU | Report, executed notebook, archive | Submission checklist signed off by both members |

### Ground Rules and Risk Responses

- Keep untouched raw files and use descriptive version names. All changes to definitions, formulas, or date coverage must be recorded in the decision log.

- Meet twice each week. A member who expects a delay will notify the partner at least 24 hours before the milestone and identify work that can be reassigned.

- Resolve disagreements by checking the research question, official definitions, underlying values, and acceptance criteria. If uncertainty remains, report it rather than selecting a convenient result.

- If the latest month is unavailable or revised, keep the verified common end date and update the title, row count, and partial year labels consistently.

### Generative AI Use

OpenAI Codex assisted with reviewing the submitted notebook and XLS file and revising this proposal. Both members remain responsible for verifying the analysis, reviewing the final wording, and understanding and explaining the submitted work.

### Source Register

Data sources: DSEC Visitor Arrivals time series and MGTO Tourism Data Plus Total Visitor Arrivals, linked in the data section. MGTO republishes DSEC statistics, so this is a cross-publication consistency check, not an independent survey. Record export dates, filters, definitions, and revisions in the source register.
