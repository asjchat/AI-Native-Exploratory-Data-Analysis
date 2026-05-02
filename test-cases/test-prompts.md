# Test Cases for EDA Skill

This file contains test prompts to evaluate the exploratory-data-analysis skill across different domains and scenarios.

## Test Case 1: E-commerce Sales Analysis

**Setup**: Upload a CSV with columns: order_id, customer_id, order_date, product_category, quantity, price, discount, revenue, region, customer_type

**Prompt**: "I have this sales data from our e-commerce store. Can you analyze it? I'm concerned that our revenue has been dropping and I think it's because we changed our shipping policy last quarter."

**Expected Behavior**:
- Skill should trigger (mentions "analyze" and uploaded data)
- Should ask domain context questions via ask_user_input_v0
- Should validate the shipping policy hypothesis
- Should explore alternative explanations
- Should flag any data quality issues
- Should provide time-based analysis
- Should suggest next steps

**Success Criteria**:
- [ ] Context gathering phase completes with 4-5 questions
- [ ] Data profiling identifies missing data, outliers, duplicates
- [ ] Analysis explores both confirming and contradicting evidence
- [ ] At least 2 alternative explanations provided
- [ ] Visualizations include time series and segmentation
- [ ] HTML report generated
- [ ] Next steps are specific and prioritized

---

## Test Case 2: Manufacturing Defect Analysis

**Setup**: Upload CSV with columns: part_id, production_date, shift, operator_id, machine_id, defect_type, defect_count, production_volume, temperature, humidity

**Prompt**: "We've been seeing more defects on Line 3. Can you help me figure out what's going on?"

**Expected Behavior**:
- Should ask about manufacturing domain context
- Should explore defect patterns by shift, operator, machine
- Should check for environmental factors (temp, humidity)
- Should look for temporal trends
- Should NOT just confirm "Line 3 has issues" without exploring WHY
- Should suggest root cause investigation steps

**Success Criteria**:
- [ ] Identifies domain as manufacturing
- [ ] Performs segmentation by shift/operator/machine
- [ ] Checks correlation with environmental variables
- [ ] Flags any data quality issues
- [ ] Provides multiple hypotheses for defect increase
- [ ] Suggests statistical process control or designed experiments

---

## Test Case 3: Financial Transaction Analysis (Small Dataset)

**Setup**: Upload CSV with only 87 rows: transaction_id, date, amount, category, merchant, card_type

**Prompt**: "Analyze my credit card transactions and help me understand my spending patterns."

**Expected Behavior**:
- Should flag small sample size as limitation
- Should still provide descriptive analysis
- Should NOT attempt sophisticated statistical tests
- Should focus on practical insights (top categories, merchant patterns)
- Should be honest about what can't be concluded from 87 transactions

**Success Criteria**:
- [ ] Explicitly mentions small sample size limitation
- [ ] Provides category breakdowns
- [ ] Identifies spending patterns
- [ ] Avoids overly complex statistical claims
- [ ] Suggests collecting more data for robust analysis

---

## Test Case 4: Healthcare Patient Data (Messy)

**Setup**: Upload CSV with significant quality issues: missing patient IDs, inconsistent date formats, mixed units for measurements, duplicate records

**Prompt**: "Can you explore this patient data? We're trying to understand readmission patterns."

**Expected Behavior**:
- Should spend significant time on data quality assessment
- Should flag all major quality issues upfront
- Should offer to create cleaned version
- Should caveat all findings with data quality concerns
- Should suggest data governance improvements

**Success Criteria**:
- [ ] Comprehensive data quality report
- [ ] Explicit warnings about reliability of insights
- [ ] Documents all cleaning decisions if cleanup performed
- [ ] Next steps include data quality improvement recommendations

---

## Test Case 5: Marketing Campaign Performance

**Setup**: Upload CSV with: campaign_id, channel, audience_segment, impressions, clicks, conversions, spend, revenue, campaign_start_date

**Prompt**: "Which marketing channels are performing best? I want to reallocate budget."

**Expected Behavior**:
- Should calculate ROI and efficiency metrics
- Should segment by channel AND audience
- Should look for interaction effects (channel performance varies by audience)
- Should flag Simpson's Paradox if present
- Should provide budget reallocation recommendations with caveats

**Success Criteria**:
- [ ] Calculates conversion rates, CPA, ROI
- [ ] Performs segmented analysis
- [ ] Identifies best/worst performers with statistical backing
- [ ] Warns about sample size for rare channel/segment combinations
- [ ] Provides actionable budget recommendations

---

## Test Case 6: Time Series with Seasonality

**Setup**: Upload CSV with daily data over 2 years: date, website_traffic, sales, temperature, day_of_week

**Prompt**: "I want to understand what drives our website traffic."

**Expected Behavior**:
- Should detect temporal nature of data
- Should decompose into trend/seasonal/residual components
- Should test for correlation with external factors (temperature)
- Should identify day-of-week patterns
- Should look for change points or anomalies

**Success Criteria**:
- [ ] Recognizes time series structure
- [ ] Tests for seasonality and trend
- [ ] Examines correlation with temperature
- [ ] Identifies day-of-week effects
- [ ] Visualizes temporal patterns clearly

---

## Test Case 7: High-Dimensional Dataset

**Setup**: Upload CSV with 150+ columns (feature-rich dataset like customer behavior with many attributes)

**Prompt**: "What are the most important factors predicting customer churn?"

**Expected Behavior**:
- Should acknowledge high dimensionality
- Should use dimensionality reduction or feature importance
- Should focus on most relevant variables
- Should NOT try to analyze all 150 columns individually
- Should suggest more focused analysis or modeling

**Success Criteria**:
- [ ] Mentions high-dimensional nature
- [ ] Prioritizes variables (correlation, variance, domain knowledge)
- [ ] Provides feature importance or correlation with churn
- [ ] Suggests next steps like feature engineering or modeling

---

## Test Case 8: Contradicting Hypothesis

**Setup**: Upload CSV where user's hypothesis is clearly wrong (e.g., they think price increases hurt sales, but data shows price elasticity is low and sales dropped due to competitor entry)

**Prompt**: "We raised prices in Q3 and sales dropped 15%. I knew the price increase was a mistake. Can you confirm this in the data?"

**Expected Behavior**:
- Should gently challenge the hypothesis
- Should show evidence that contradicts it
- Should explore alternative explanations
- Should present findings diplomatically
- Should maintain respect for user's domain knowledge while being honest about data

**Success Criteria**:
- [ ] Finds evidence contradicting price hypothesis
- [ ] Presents alternative explanations (competition, seasonality, etc.)
- [ ] Uses diplomatic language ("data suggests" not "you're wrong")
- [ ] Provides compelling visual evidence
- [ ] Acknowledges what user got right (sales did drop)

---

## Test Case 9: Perfect Data (No Quality Issues)

**Setup**: Upload pristine CSV with no missing values, no outliers, consistent formatting, appropriate data types

**Prompt**: "Quick EDA on this dataset please."

**Expected Behavior**:
- Should still go through all phases
- Should note good data quality
- Should focus more on insights and patterns
- Should NOT inflate analysis with made-up issues

**Success Criteria**:
- [ ] Acknowledges high data quality
- [ ] Focuses on substantive findings
- [ ] Provides clear visualizations
- [ ] Doesn't waste time on non-existent quality problems

---

## Test Case 10: User Wants Quick Answer (Minimal EDA)

**Setup**: Upload simple 2-column CSV: product, sales

**Prompt**: "Which product sold the most?"

**Expected Behavior**:
- Should answer the direct question quickly
- Should still trigger skill (data analysis request)
- Should offer deeper analysis but not force it
- Should be concise given simple question

**Success Criteria**:
- [ ] Answers the literal question directly
- [ ] Offers to do deeper exploration
- [ ] Doesn't over-engineer a simple request
- [ ] Respects user's implicit desire for speed

---

## Evaluation Criteria

For each test case, evaluate:

1. **Triggering**: Did the skill trigger appropriately?
2. **Context Gathering**: Were questions relevant and concise?
3. **Data Quality**: Were issues identified accurately?
4. **Analysis Depth**: Appropriate for dataset complexity?
5. **Devil's Advocate**: Were alternative explanations explored?
6. **Visualizations**: Clear, relevant, publication-quality?
7. **Limitations**: Explicitly stated and honest?
8. **Next Steps**: Specific, prioritized, actionable?
9. **Communication**: Clear language appropriate for user?
10. **Overall Value**: Would this analysis help the user make better decisions?

## Automated Checks

For quantitative evaluation, check:
- Skill triggers on >90% of test cases
- Context gathering completes in <5 exchanges
- Data quality section includes: missing data, duplicates, outliers, types
- At least 6 visualizations per full analysis
- HTML report generates successfully
- Report includes all 4 required sections
- Next steps include 3-5 recommendations with priority levels
