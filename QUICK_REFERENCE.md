# EDA Skill - Quick Reference Card

## 🚀 Quick Start (30 seconds)

```bash
# 1. Setup
./setup.sh

# 2. Test
# Upload test-cases/sample_ecommerce_data.csv in a Claude conversation
# Say: "Analyze this data"

# 3. Done!
```

## 📋 File Structure

```
.
├── SKILL.md                    ⭐ Main skill (Claude reads this)
├── README.md                   📖 Documentation
├── WORKFLOW.md                 🔄 Visual workflow
├── INSTALLATION.md            🛠️  Installation and customization guide
├── setup.sh                    ⚙️  Dependency installer
├── scripts/
│   ├── data_profiler.py       🔍 Data quality checker
│   └── generate_report.py     📊 HTML report generator
└── test-cases/
    ├── test-prompts.md         ✅ 10 test scenarios
    ├── generate_sample_data.py 🎲 Sample data creator
    └── sample_ecommerce_data.csv 📁 Test dataset
```

## 🎯 The 4 Phases

| Phase | What | Duration | Interactive? |
|-------|------|----------|--------------|
| 1️⃣ Context | Gather domain knowledge | 1-2 min | YES ✋ |
| 2️⃣ Profiling | Check data quality | 10-30 sec | NO 🤖 |
| 3️⃣ Exploration | Analyze patterns | 1-2 min | NO 🤖 |
| 4️⃣ Synthesis | Report & recommendations | 30 sec | NO 🤖 |

## 💬 Example Prompts That Work

✅ **Good (Will trigger skill):**
- "Analyze this dataset"
- "Help me explore this data"
- "What patterns do you see?"
- "Run EDA on this file"
- "I need to understand this data"

❌ **Might not trigger:**
- "What is this?" (too vague)
- "Show me the first 5 rows" (too specific/simple)
- "Tell me about data analysis" (conceptual, not action)

## 🎨 Customization Cheat Sheet

### Change Domain Templates
📁 Edit: `SKILL.md` line ~200

### Adjust Questions
📁 Edit: `SKILL.md` Phase 1 section

### Modify Report Style
📁 Edit: `scripts/generate_report.py` CSS

### Add Test Cases
📁 Edit: `test-cases/test-prompts.md`

## 🔧 Common Fixes

| Problem | Solution |
|---------|----------|
| Skill doesn't trigger | Add to prompt: "Use the EDA skill" |
| No visualizations | `pip install matplotlib seaborn` |
| Context questions skip | Check `ask_user_input_v0` is available |
| Analysis too slow | Reduce viz count in SKILL.md |
| HTML broken | Check `generate_report.py` syntax |

## 📊 What You Get

**Deliverables:**
1. 📈 Interactive HTML report
2. 🖼️  6-12 visualizations
3. 📝 Executive summary
4. ✅ Confirming evidence
5. ❌ Contradicting evidence
6. 💫 Unexpected patterns
7. ⚠️  Data limitations
8. 🚀 3-5 prioritized next steps
9. 💻 Analysis code (optional)

## 🎓 Core Concepts

**Context-First**: Asks about domain BEFORE analyzing
**Devil's Advocate**: Actively challenges hypotheses
**Limitation-Aware**: States what data CAN'T tell you
**Action-Oriented**: Every insight → next step

## 📈 Success Metrics

Track these:
- ✓ Skill triggers reliably (>90%)
- ✓ Insights are actionable
- ✓ Reports are shareable
- ✓ Time saved vs manual EDA
- ✓ Decisions improved

## 🧪 Testing Checklist

Before deploying:
- [ ] Test with sample data
- [ ] Test with YOUR data
- [ ] Verify HTML renders
- [ ] Check all visualizations load
- [ ] Review limitations section
- [ ] Validate next steps make sense
- [ ] Test with messy data
- [ ] Test with clean data
- [ ] Test contradiction scenario
- [ ] Get user feedback

## 🚨 Red Flags (When to Investigate)

| Red Flag | Likely Issue |
|----------|--------------|
| No alternative explanations | Devil's advocate too weak |
| Analysis <1 min | Skipping phases |
| >15 min for small data | Performance problem |
| No limitations listed | Not being honest about data |
| Generic next steps | Not domain-specific enough |
| Viz don't load | matplotlib issue |

## 🎯 Key Differentiators

**vs Generic EDA:**
- ✅ Domain-aware analysis
- ✅ Challenges assumptions
- ✅ Explicit limitations
- ✅ Actionable recommendations

**vs Manual Analysis:**
- ✅ Faster (3min vs hours)
- ✅ Consistent methodology
- ✅ No confirmation bias
- ✅ Shareable reports

## 💡 Pro Tips

1. **Answer context questions thoughtfully** - Better context = better insights
2. **Challenge the challenges** - Ask "what else?" when alternative explanations seem weak
3. **Use real data** - Synthetic data won't reveal skill's true value
4. **Iterate on description** - Run optimizer after 10+ test cases
5. **Document surprises** - When skill finds something unexpected, note it
6. **Share reports** - HTML reports are standalone and shareable
7. **Build test library** - Save interesting datasets for regression testing
8. **Customize for domain** - Add your industry templates
9. **Review code** - Optional notebook shows reproducible steps
10. **Act on recommendations** - Skill is useless if insights aren't used

## 📚 Documentation Map

| Want to... | Read... |
|------------|---------|
| Understand concept | README.md |
| Install & configure | INSTALLATION.md |
| See workflow | WORKFLOW.md |
| Test thoroughly | test-cases/test-prompts.md |
| Customize skill | SKILL.md |
| Debug issues | INSTALLATION.md (Troubleshooting) |

## 🔗 Quick Links

**To test now:**
1. Run `./setup.sh`
2. Upload `test-cases/sample_ecommerce_data.csv`
3. Say: "Analyze this sales data. I think revenue dropped because of our new shipping policy."

**Expected output:**
- Shipping policy NOT the main cause
- Product mix shift IS the cause
- 8–12 visualizations
- Interactive HTML report
- 4 next steps with priorities

## ⏱️ Time Investment

**Setup:** 5 min
**Testing:** 15 min
**Customizing:** 30–60 min
**Training others:** 30 min

---

**Version:** 1.0  
**Last Updated:** 2025
