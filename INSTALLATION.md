# Installation & Customization Guide

## Installation

### Requirements

- [Claude Code](https://claude.ai/code) CLI
- Python 3.8+

### Steps

```bash
# 1. Clone or download the repo
git clone https://github.com/YOUR_USERNAME/eda-skill.git
cd eda-skill

# 2. Copy to your Claude skills directory
cp -r . ~/.claude/skills/exploratory-data-analysis/

# 3. Install Python dependencies
./setup.sh
# Or manually:
pip install pandas numpy matplotlib seaborn scipy
```

### Verify the install

```bash
python scripts/data_profiler.py test-cases/sample_ecommerce_data.csv
```

You should see a quick stats summary without errors.

---

## Testing the Skill

### Step 1 — Generate the sample dataset

```bash
python test-cases/generate_sample_data.py
```

This creates `test-cases/sample_ecommerce_data.csv` — 5,000+ e-commerce transactions with:
- Intentional quality issues (23% missing data, 0.8% duplicates, 23 outliers)
- A realistic hidden pattern: Q3 2024 revenue decline caused by product mix shift, NOT shipping policy

### Step 2 — Run a test conversation

Start a Claude Code conversation, upload `test-cases/sample_ecommerce_data.csv`, and say:

> "I have sales data from our e-commerce store. Can you analyze it? I'm concerned revenue has been dropping — I think it's because we changed our shipping policy last quarter."

### Expected behavior

1. Skill triggers and asks 4 context questions
2. Profiles data: finds missing `customer_id`, duplicates, and revenue outliers
3. Confirms revenue dropped in Q3 2024
4. Challenges the shipping hypothesis — finds product mix shift is the real driver
5. Generates an HTML report with 8–12 visualizations
6. Recommends 4 prioritized next steps

See `test-cases/test-prompts.md` for 10 full test scenarios covering different domains and edge cases.

---

## Customization

### Add a domain template

Edit `SKILL.md` Phase 3 (~line 170) and add a new section:

```markdown
#### Your Domain (e.g., "Education / Learning Analytics")
- Metric 1 (e.g., student engagement rates)
- Metric 2 (e.g., course completion rates)
- Key patterns to look for (e.g., drop-off points)
- Common pitfalls (e.g., self-selection bias in opt-in data)
```

### Adjust context questions

Edit Phase 1 of `SKILL.md` to change the number of questions, the options, or follow-up logic. Currently defaults to 4 questions.

### Change report styling

Edit the CSS block in `scripts/generate_report.py` (around line 39):

```css
/* Primary color (default blue) */
--primary-color: #3498db;

/* Font family */
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
```

### Tune devil's advocate aggressiveness

In `SKILL.md` Phase 3, find the "Devil's Advocate Component" section and adjust:

- **More aggressive:** `"ALWAYS find at least 3 alternative explanations with supporting statistics"`
- **Less aggressive:** `"Explore alternatives only when strong contradicting evidence is present"`

---

## Troubleshooting

| Problem | Solution |
|---|---|
| Skill doesn't trigger | Add to your prompt: "Use the EDA skill to analyze this" |
| No visualizations in report | Run `pip install matplotlib seaborn` |
| Context questions are skipped | Verify `ask_user_input_v0` tool is available in your Claude environment |
| Analysis is slow (>5 min) | Reduce viz count in SKILL.md or sample large datasets first |
| HTML report layout is broken | Run `python scripts/generate_report.py` standalone to check for errors |

---

## Advanced Patterns

### Multi-dataset comparison

Modify `SKILL.md` to detect multiple uploaded files, then:
1. Profile both datasets
2. Ask if the user wants comparison or independent analysis
3. If comparison: run Phase 3 on both, then highlight deltas in distributions, quality, and trends

### Reproducible notebook output

Phase 4 of the skill can optionally emit a Jupyter notebook with all analysis code. Prompt Claude: *"Also generate a reproducible notebook with all the code."*

### Standalone profiling

The data profiler runs independently of the skill:

```bash
python scripts/data_profiler.py path/to/data.csv --output profile.json
```

Output is a JSON file with `overview`, `quality`, and `statistics` sections you can feed into your own pipeline.
