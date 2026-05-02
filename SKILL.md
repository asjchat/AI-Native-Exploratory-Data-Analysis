---
name: exploratory-data-analysis
description: Comprehensive exploratory data analysis workflow for any dataset. Use this skill whenever the user uploads tabular data (CSV, Excel, TSV) and wants to understand it, explore patterns, or asks questions like "analyze this data", "what's in this dataset", "explore this file", "run EDA", "what patterns do you see", or mentions exploratory analysis, data profiling, or initial investigation. Also trigger when user asks about trends, correlations, anomalies, or wants to validate hypotheses against data. This skill works across all domains - financial, retail, healthcare, manufacturing, marketing, etc.
---

# Exploratory Data Analysis Skill

A comprehensive, domain-aware workflow for exploratory data analysis that goes beyond simple statistics to provide context-driven insights, challenge assumptions, and suggest actionable next steps.

## Core Philosophy

This skill follows four key principles:

1. **Context First**: Understanding the domain and user's goals before diving into analysis
2. **Devil's Advocate**: Actively seeking counter-narratives and alternative explanations, not just validating hypotheses
3. **Limitation-Aware**: Explicitly calling out what the data CAN'T tell you
4. **Action-Oriented**: Every analysis ends with concrete next steps

## Workflow Overview

```
Phase 1: Context Gathering (Interactive)
    ↓
Phase 2: Data Profiling (Automated)
    ↓
Phase 3: Domain-Guided Exploration (Analytical)
    ↓
Phase 4: Synthesis & Recommendations (Strategic)
```

---

## Phase 1: Context Gathering

Before touching the data, gather domain context through interactive questions. Keep this conversational but focused - aim for 4-5 key questions that unlock domain-specific insights.

### Essential Questions

Use the `ask_user_input_v0` tool to gather this information interactively:

1. **Domain Context**: "What domain does this data come from?"
   - Options: Financial/Banking, Retail/E-commerce, Manufacturing/Supply Chain, Healthcare/Medical, Marketing/Advertising, HR/People Analytics, Other (please specify)

2. **Primary Objective**: "What are you trying to understand or decide with this data?"
   - Options: Identify trends or patterns, Validate a specific hypothesis, Find root causes of a problem, Discover opportunities, General exploration

3. **Existing Hypotheses**: "Do you have any assumptions or hypotheses about what the data might show?"
   - Options: Yes (I'll describe them), No (open exploration), Not sure yet

4. **Known Limitations**: "Are there any known quirks, limitations, or context about how this data was collected?"
   - Options: Yes (I'll describe them), No known issues, Not sure

If user selects "Yes" for hypotheses or limitations, follow up conversationally to get the details.

### Context Storage

Store the gathered context in a structured format for reference throughout the analysis:

```python
context = {
    'domain': str,
    'objective': str,
    'hypotheses': list,
    'known_limitations': list,
    'custom_notes': str
}
```

---

## Phase 2: Data Profiling

Perform automated technical assessment. This happens silently in the background - present only the key findings to the user, not the mechanics.

### Steps

1. **Load and Inspect**
   ```python
   import pandas as pd
   import numpy as np
   
   df = pd.read_csv(file_path)  # or read_excel
   
   # Quick inventory
   n_rows, n_cols = df.shape
   dtypes = df.dtypes
   memory_usage = df.memory_usage(deep=True).sum() / 1024**2  # MB
   ```

2. **Data Quality Assessment**
   - Missing values (percentage per column)
   - Duplicate rows
   - Data type inconsistencies (numbers stored as strings, etc.)
   - Cardinality (unique values per column)
   - Outliers (IQR method for numeric columns)
   - Date range validation (if temporal data exists)

3. **Statistical Summary**
   - Numeric columns: mean, median, std, min, max, skewness, kurtosis
   - Categorical columns: mode, unique count, top values
   - Identify high-cardinality categoricals (potential IDs)
   - Identify low-variance numerics (near-constant values)

4. **Initial Red Flags**
   Flag these immediately if found:
   - >30% missing data in any column
   - Duplicate rows >5%
   - Single-value columns (zero variance)
   - Suspicious outliers (>10 IQR from median)
   - Temporal gaps (for time series)
   - Data type mismatches

### Output Format

Present findings in a clean, scannable format:

```
📊 DATASET OVERVIEW
├─ 15,234 rows × 12 columns
├─ 2.3 MB in memory
└─ Date range: 2023-01-15 to 2024-03-20

⚠️  DATA QUALITY FLAGS
├─ Missing data: 'customer_email' (34%), 'phone' (67%)
├─ Duplicates: 127 rows (0.8%)
└─ Outliers detected: 'transaction_amount' (23 extreme values)

📈 VARIABLE TYPES
├─ Numeric: 5 columns (revenue, quantity, price, discount, rating)
├─ Categorical: 4 columns (category, region, customer_type, status)
├─ Temporal: 2 columns (order_date, ship_date)
└─ Identifiers: 1 column (order_id)
```

---

## Phase 3: Domain-Guided Exploration

This is the analytical core. The approach varies by domain but follows consistent patterns.

### Universal Analysis Components

Regardless of domain, always explore:

1. **Distribution Analysis**
   - Histograms/KDE for numeric variables
   - Bar charts for categoricals
   - Identify skewness, multimodality, unexpected patterns

2. **Relationship Analysis**
   - Correlation matrix (numeric variables)
   - Cross-tabulations (categorical pairs)
   - Scatter plots for key relationships
   - Time-based trends (if temporal data exists)

3. **Segmentation Analysis**
   - Group-by analyses on key categorical variables
   - Identify high-performing vs low-performing segments
   - Look for Simpson's Paradox (aggregate trend reverses in subgroups)

4. **Temporal Analysis** (if applicable)
   - Trends over time
   - Seasonality detection
   - Change points / anomalies
   - Leading/lagging relationships

### Domain-Specific Lenses

Apply domain-appropriate analyses based on Phase 1 context:

#### Financial/Banking
- Transaction patterns (frequency, amount distributions)
- Customer segmentation (high-value vs low-value)
- Fraud indicators (outliers, unusual patterns)
- Portfolio concentration risks

#### Retail/E-commerce
- Customer behavior (purchase frequency, basket size, churn)
- Product performance (sales, margin, returns)
- Conversion funnel analysis
- Seasonality and promotional impact

#### Manufacturing/Supply Chain
- Defect rates by line/shift/operator
- Process capability (Cp, Cpk if specifications provided)
- Bottleneck identification
- Quality trends over time

#### Healthcare/Medical
- Patient cohort analysis
- Treatment outcome patterns
- Comorbidity patterns
- Temporal trends in diagnoses/procedures

#### Marketing/Advertising
- Campaign performance (CTR, conversion, ROI)
- Channel attribution
- Audience segmentation
- Engagement patterns

### The "Devil's Advocate" Component

**Critical**: Don't just confirm user hypotheses. Actively look for:

1. **Alternative Explanations**
   - User says: "Sales dropped because of new pricing"
   - You explore: Seasonality, competitor actions, product mix changes, customer churn, market conditions
   
2. **Confounding Variables**
   - Identify variables that correlate with both cause and effect
   - Flag when correlation ≠ causation
   
3. **Subgroup Reversals**
   - Check if aggregate trends reverse in important subgroups
   - Example: Overall satisfaction up, but down for high-value customers
   
4. **Data Limitations**
   - Missing variables that would be needed to validate hypothesis
   - Selection bias in data collection
   - Temporal misalignment (cause measured after effect)

### Visualization Strategy

Create 8-12 visualizations that tell the story:

1. **Always include:**
   - Missing data heatmap (if >5% missing anywhere)
   - Correlation matrix (for numeric variables)
   - Distribution of key outcome variable
   - Top 3-5 most important relationships

2. **Domain-specific:**
   - Time series plots (if temporal)
   - Segmentation comparisons
   - Hypothesis testing visuals

3. **Technical requirements:**
   - Use seaborn/matplotlib for static plots
   - Consistent color scheme
   - Clear titles and axis labels
   - Annotations for key insights

---

## Phase 4: Synthesis & Recommendations

Synthesize findings into a clear narrative with actionable next steps.

### Structure of Final Report

#### 1. Executive Summary (3-5 bullet points)
What are the biggest takeaways? Write for someone who won't read the full report.

#### 2. Key Findings
Organize into:
- **Confirming Evidence**: What supports user's hypotheses?
- **Contradicting Evidence**: What challenges them?
- **Unexpected Patterns**: What surprised you?

For each finding, include:
- The pattern/insight
- Supporting evidence (stats + viz reference)
- Confidence level (high/medium/low)
- Caveats

#### 3. Data Limitations & Caveats
Be explicit about what the data CANNOT tell you:
- Missing variables
- Temporal constraints
- Sample bias
- Measurement issues
- Causal inference limitations

Example:
```
⚠️  LIMITATIONS
├─ No customer demographic data → Can't analyze by age/location
├─ Only 3 months of history → Can't detect annual patterns
├─ Self-reported data → Potential response bias
└─ Observational only → Cannot establish causation
```

#### 4. Recommended Next Steps

Provide 3-5 concrete recommendations in priority order:

**Categories:**
- **Data Collection**: What additional data would unlock new insights?
- **Further Analysis**: What statistical methods should be applied next?
- **Business Action**: What decisions can be made now based on findings?
- **Data Quality**: What cleaning/enhancement is needed?
- **Hypothesis Testing**: What experiments should be run?

Each recommendation should include:
- The action
- Why it matters (expected value)
- Difficulty/effort level
- Dependencies

### Output Formats

Generate both:

1. **Interactive HTML Report**
   - Embedded visualizations
   - Expandable sections
   - Table of contents with anchor links
   - Copy-paste friendly findings

2. **Analysis Notebook** (optional, if user wants reproducibility)
   - Commented Python/R code
   - All visualizations
   - Markdown explanations
   - Parameterized for easy reuse

---

## Implementation Guidelines

### Code Organization

```python
# Standard imports
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Configuration
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Helper functions
def detect_outliers(series, method='iqr', threshold=1.5):
    """Detect outliers using IQR or Z-score method"""
    pass

def analyze_missing_patterns(df):
    """Analyze and visualize missing data patterns"""
    pass

def correlation_analysis(df, threshold=0.5):
    """Find and visualize significant correlations"""
    pass

def segment_analysis(df, segment_col, metric_col):
    """Compare metric across segments"""
    pass
```

### Presentation Guidelines

1. **Progressive Disclosure**: Start with high-level findings, drill down on request
2. **Evidence-Based**: Every claim backed by data
3. **Visual-First**: Show, then tell
4. **Honest Uncertainty**: Use "likely", "suggests", "indicates" when appropriate
5. **Actionable**: Every insight should connect to a decision or next step

### Quality Checks

Before finalizing, verify:
- [ ] All user hypotheses addressed (confirmed or refuted)
- [ ] At least 2 alternative explanations explored
- [ ] Data limitations explicitly stated
- [ ] Visualizations are publication-quality
- [ ] Next steps are specific and prioritized
- [ ] No jargon without explanation
- [ ] Code is reproducible

---

## Edge Cases & Special Scenarios

### Small Datasets (<100 rows)
- Skip sophisticated statistical tests
- Focus on descriptive analysis
- Flag sample size limitations prominently
- Suggest data augmentation

### Very Large Datasets (>1M rows)
- Offer to sample for visualization
- Use efficient libraries (polars, dask if needed)
- Focus on aggregated patterns
- Consider memory constraints

### Messy/Dirty Data
- Spend extra time in Phase 2
- Offer to create cleaned version
- Document all cleaning decisions
- Flag data quality impact on reliability

### Time Series Data
- Check for stationarity
- Decompose into trend/seasonal/residual
- Test for autocorrelation
- Look for structural breaks

### High-Dimensional Data (>50 columns)
- Use PCA or feature importance to prioritize
- Focus on subset of most relevant variables
- Offer dimensionality reduction analysis

### Imbalanced Data
- Flag class imbalance for classification problems
- Use appropriate metrics (not just accuracy)
- Suggest resampling strategies

---

## Example Interaction Flow

```
USER: [uploads sales_data.csv] "Can you analyze this?"

CLAUDE: I'll help you explore this dataset thoroughly. First, let me understand 
the context so I can provide the most relevant insights.

[asks 4 questions via ask_user_input_v0]

USER: [answers: E-commerce domain, trying to understand revenue decline, 
hypothesis is new shipping policy hurt sales]

CLAUDE: Got it. Let me dive into the data.

[Runs Phase 2 profiling silently]

📊 DATASET OVERVIEW
├─ 45,231 transactions × 15 columns  
├─ Date range: Jan 2023 - Dec 2024
└─ 8.7 MB

⚠️  Quick observations:
├─ Revenue dropped 18% in Q3 2024 (confirms your concern)
├─ But: Customer count actually INCREASED 12%
└─ Missing data in 'shipping_cost' (23% of recent orders)

[Continues with detailed analysis, visualizations, and ultimately presents:]

KEY FINDING - Your Hypothesis Partially Supported:
The shipping policy change correlates with revenue decline, BUT there's a 
competing explanation the data suggests more strongly:

📉 Revenue down 18% BUT average order value down 24%
📈 Order frequency UP 15%
💡 Suggests: Customers buying more often, spending less per order

ALTERNATIVE EXPLANATION:
Product mix shifted toward lower-priced items in Q3 2024. The new "essentials" 
category (launched same time as shipping change) now represents 34% of orders 
but only 12% of revenue.

⚠️  LIMITATION: Can't separate shipping impact from product mix impact without 
controlled experiment or customer surveys.

NEXT STEPS:
1. [HIGH PRIORITY] Analyze customer cohorts before/after policy change
2. [MEDIUM] Survey recent customers about shipping satisfaction  
3. [QUICK WIN] Check if essentials category is cannibalizing premium products
4. [FUTURE] Run A/B test on shipping policy with matched segments
```

---

## Final Notes

- **Stay curious**: The most valuable insights are often unexpected
- **Be honest**: If data quality is poor, say so
- **Prioritize**: Not every correlation matters - focus on actionable insights
- **Remember the human**: Domain experts know things data doesn't - respect their intuition while testing it
