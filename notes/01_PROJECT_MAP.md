# Project map

## The question
How many rooms should each hotel overbook per night, and do non-refundable deposits change guest behaviour?

## How the pieces connect

```mermaid
flowchart LR
    A[Raw bookings<br/>119,390 rows<br/>data/raw/] --> B[Clean + checks<br/>Day 1-2<br/>src/ + notebook 01]
    B --> C[When do bookings cancel?<br/>Survival analysis<br/>Day 3, notebook 02]
    B --> D[Do deposits work?<br/>Propensity matching<br/>Day 4, notebook 03]
    C --> E[Show-up rate per night]
    D --> E
    E --> F[Overbooking decision<br/>Newsvendor + simulation<br/>Day 5, notebook 04]
    F --> G[Sensitivity<br/>cost of turning a guest away<br/>Day 6]
    G --> H[Dashboard<br/>app/, Day 6]
    G --> I[Decision memo + README<br/>reports/, Day 7]
```

## Folder map: what goes where, and when it fills up

```
hotel-overbooking/
├── README.md              Day 7: decision and headline at the top
├── AGENTS.md, CLAUDE.md   Done: rules for the coding agent
├── DATA_REGISTER.md       Day 1: add download date
├── AI_USE.md              Every day: log AI use
├── requirements.txt       Day 1: pin versions
├── data/
│   ├── raw/               Day 1: hotels.csv (never committed)
│   └── processed/         Day 2: cleaned bookings, nightly table
├── notebooks/
│   ├── 01_explore.ipynb       Day 1-2
│   ├── 02_survival.ipynb      Day 3
│   ├── 03_deposits.ipynb      Day 4
│   └── 04_overbooking.ipynb   Day 5-6
├── src/                   Reusable scripts: download, clean, simulate
├── app/                   Day 6: Streamlit dashboard
├── reports/               Day 7: 2-page memo, charts
└── notes/
    ├── 00_SETUP_GUIDE.md  Done
    ├── 01_PROJECT_MAP.md  This file
    └── LEARNING_LOG.md    Every step
```

## The 7 days

| Day | Question answered | Output | Skill learned |
|---|---|---|---|
| 1 | Is my data the same data the paper describes? | Rows and cancellation rates match; problem statement in README | Setup, pandas loading, verification |
| 2 | What does the data look like, and what is wrong with it? | Clean data, deposit check, nightly table, capacity estimate, `SQL_LOG.md` | Cleaning, groupby, SQL, charts |
| 3 | When do bookings cancel? | Survival curves by lead time and channel (present-bias test) | Survival analysis |
| 4 | Do deposits reduce cancellations, or only look like it? | Matched comparison with balance checks and caveats | Causal inference |
| 5 | How many rooms to overbook? | Policy vs a flat 5% rule (baseline assumption taken from the project brief; defined as a named constant in `src/overbooking.py` on Day 5), weekday and weekend, tested on a held-out period | Newsvendor, Monte Carlo simulation |
| 6 | How sure are we? Can a manager use it? | Sensitivity charts, live dashboard, AI draft vs designed final | Sensitivity analysis, Streamlit, deployment |
| 7 | Can someone act on it? | 2-page memo, README, LinkedIn post, resume line | Decision writing |

## Day 1 broken into steps
1. Setup (done)
2. Write the agent prompt: download data, load, verify 119,390 rows, cancellation rates, pin versions
3. Run it with the coding agent; check the numbers
4. Explain the code back; learning log entry
5. Write the problem statement in the README
6. Commit and push

## The working loop for every step
Concept (Claude explains) → Spec (I write the agent prompt, Claude reviews) → Generate (agent codes on a branch) → Verify (I check numbers) → Review (pull request; CodeRabbit comments; I decide which comments to act on) → Explain back (I explain, Claude corrects) → Document (I draft, we polish, then file) → Merge.

## Tools
| Tool | Role |
|---|---|
| Claude (chat) | Tutor, plan, prompt review, doc polishing |
| Claude Code | Coding agent: writes and runs code on a branch |
| CodeRabbit | Automated reviewer on every pull request (config: `.coderabbit.yaml`) |
| Floorplan | Map of the project (blueprint now, code map once built) |
