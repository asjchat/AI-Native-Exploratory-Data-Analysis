# EDA Skill Workflow Diagram

## High-Level Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER UPLOADS DATA                        │
│                    + Makes analysis request                      │
└────────────────────────────┬────────────────────────────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    SKILL TRIGGERS                                │
│  Detects: "analyze", "explore", "EDA", "patterns", etc.         │
└────────────────────────────┬────────────────────────────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                 PHASE 1: CONTEXT GATHERING                       │
│                  (Interactive - 4-5 questions)                   │
├─────────────────────────────────────────────────────────────────┤
│  1. What domain? (Financial, Retail, Manufacturing, etc.)       │
│  2. What's the objective? (Trends, hypothesis, root cause)       │
│  3. Any hypotheses? (User's assumptions to test)                 │
│  4. Known limitations? (Data collection quirks)                  │
└────────────────────────────┬────────────────────────────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                PHASE 2: DATA PROFILING                           │
│                    (Automated & Silent)                          │
├─────────────────────────────────────────────────────────────────┤
│  ✓ Load & inspect (rows, columns, memory)                       │
│  ✓ Data quality (missing, duplicates, outliers)                 │
│  ✓ Statistical summary (numeric & categorical)                  │
│  ✓ Red flags (>30% missing, type mismatches)                    │
│  ✓ Variable classification (numeric, categorical, temporal)     │
└────────────────────────────┬────────────────────────────────────┘
                             ▼
                    ┌────────┴────────┐
                    ▼                 ▼
        ┌──────────────────┐  ┌─────────────────┐
        │ Present Quality  │  │  Start Analysis │
        │   Assessment     │  │   Silently      │
        └──────────────────┘  └─────────────────┘
                    └────────┬────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│             PHASE 3: DOMAIN-GUIDED EXPLORATION                   │
│                    (Analytical Core)                             │
├─────────────────────────────────────────────────────────────────┤
│  UNIVERSAL ANALYSIS:                                             │
│  • Distribution analysis (histograms, KDE)                       │
│  • Relationship analysis (correlations, scatter plots)           │
│  • Segmentation (group-by, high vs low performers)              │
│  • Temporal trends (if time data exists)                         │
│                                                                  │
│  DOMAIN-SPECIFIC LENS:                                           │
│  • Financial → Transaction patterns, fraud indicators           │
│  • Retail → Customer behavior, conversion funnels               │
│  • Manufacturing → Defect rates, bottlenecks                     │
│  • Healthcare → Patient cohorts, treatment outcomes              │
│  • Marketing → Campaign ROI, channel attribution                 │
│                                                                  │
│  🎯 DEVIL'S ADVOCATE MODE:                                       │
│  • Alternative explanations to user hypothesis                   │
│  • Confounding variables                                         │
│  • Subgroup reversals (Simpson's Paradox)                        │
│  • Data limitations preventing conclusions                       │
│                                                                  │
│  VISUALIZATION GENERATION:                                       │
│  • 8-12 publication-quality charts                               │
│  • Missing data heatmap                                          │
│  • Correlation matrix                                            │
│  • Key distributions & relationships                             │
└────────────────────────────┬────────────────────────────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              PHASE 4: SYNTHESIS & RECOMMENDATIONS                │
│                     (Strategic Output)                           │
├─────────────────────────────────────────────────────────────────┤
│  📋 EXECUTIVE SUMMARY                                            │
│     3-5 bullet point takeaways                                   │
│                                                                  │
│  💡 KEY FINDINGS                                                 │
│     ✓ Confirming Evidence (supports hypothesis)                 │
│     ✗ Contradicting Evidence (challenges hypothesis)            │
│     💫 Unexpected Patterns (surprises)                           │
│                                                                  │
│  ⚠️  LIMITATIONS & CAVEATS                                       │
│     Explicit about what data CANNOT tell you                     │
│                                                                  │
│  🚀 RECOMMENDED NEXT STEPS                                       │
│     3-5 prioritized, actionable recommendations:                 │
│     • Data Collection needs                                      │
│     • Further Analysis methods                                   │
│     • Business Actions to take                                   │
│     • Data Quality improvements                                  │
└────────────────────────────┬────────────────────────────────────┘
                             ▼
                    ┌────────┴────────┐
                    ▼                 ▼
        ┌──────────────────┐  ┌──────────────────┐
        │  HTML REPORT     │  │  ANALYSIS CODE   │
        │  (Interactive)   │  │  (Optional)      │
        └──────────────────┘  └──────────────────┘
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │  DELIVERED TO   │
                    │      USER       │
                    └─────────────────┘
```

## Decision Points

### When to Use Each Analysis Type

```
USER HYPOTHESIS EXISTS?
    │
    ├─ YES → Validate + Challenge
    │   ├─ Find confirming evidence
    │   ├─ 🎯 ACTIVELY seek contradicting evidence
    │   └─ Explore 2-3 alternative explanations
    │
    └─ NO → Open exploration
        ├─ Describe distributions
        ├─ Find strongest relationships
        └─ Identify unexpected patterns
```

### Data Quality Triage

```
DATA QUALITY ISSUES?
    │
    ├─ SEVERE (>30% missing, many duplicates)
    │   ├─ Flag prominently upfront
    │   ├─ Offer to clean
    │   └─ Caveat all findings
    │
    ├─ MODERATE (10-30% missing, some outliers)
    │   ├─ Document issues
    │   ├─ Proceed with analysis
    │   └─ Note impact on reliability
    │
    └─ MINIMAL (<10% missing, clean data)
        ├─ Acknowledge quality
        └─ Focus on insights
```

### Complexity Scaling

```
DATASET SIZE?
    │
    ├─ SMALL (<100 rows)
    │   ├─ Flag sample size limitation
    │   ├─ Descriptive only
    │   └─ No sophisticated tests
    │
    ├─ MEDIUM (100-100K rows)
    │   ├─ Full analysis workflow
    │   └─ All statistical tests
    │
    └─ LARGE (>100K rows)
        ├─ Offer to sample for viz
        ├─ Use efficient methods
        └─ Focus on aggregates
```

## Example Interaction

```
USER: "Sales dropped 18% in Q3. I think our new shipping policy hurt us."

SKILL: 
├─ Phase 1: Asks domain (E-commerce), objectives, hypotheses
│   User confirms shipping policy hypothesis
│
├─ Phase 2: Profiles data silently
│   Finds: 5,000 transactions, 23% missing customer_id, 
│   Q3 revenue DOWN 18% ✓
│
├─ Phase 3: Analysis
│   ├─ Confirms: Revenue down 18% in Q3
│   ├─ BUT discovers:
│   │   • Customer count UP 12%
│   │   • Average order value DOWN 24%
│   │   • Order frequency UP 15%
│   ├─ Alternative explanation:
│   │   Product mix shifted to lower-priced items
│   │   ("Essentials" category: 34% of orders, 12% of revenue)
│   └─ Limitation:
│       Can't separate shipping impact from product mix
│       without controlled experiment
│
└─ Phase 4: Recommendations
    1. [HIGH] Analyze customer cohorts before/after policy
    2. [HIGH] Survey customers on shipping satisfaction
    3. [MEDIUM] Check if essentials cannibalize premium
    4. [LOW] A/B test shipping policy with matched segments
```

## Key Differentiators

### Traditional EDA Tool
```
Input → Generic profiling → Statistics → Done
```

### This Skill
```
Input → Context gathering → Domain lens → Challenge assumptions
      → Identify limitations → Actionable recommendations
```

## Quality Gates

Before delivering report, verify:

```
✓ All user hypotheses addressed
✓ At least 2 alternative explanations explored
✓ Data limitations explicitly stated
✓ 6+ visualizations included
✓ Next steps are specific and prioritized
✓ Language appropriate for audience
✓ Code is reproducible
```

## Files Generated

```
working_directory/
├── profile_report.json         # Data profiling results
├── visualizations/
│   ├── missing_data_heatmap.png
│   ├── correlation_matrix.png
│   ├── key_distribution_1.png
│   ├── key_distribution_2.png
│   ├── time_series_trends.png
│   └── segmentation_analysis.png
├── eda_report.html            # Interactive HTML report
└── analysis_notebook.ipynb    # Optional reproducible code
```
