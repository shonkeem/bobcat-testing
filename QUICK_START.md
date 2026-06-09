# Quick Start Guide - PR-Agent Testing

This is a condensed guide to get you started quickly. For detailed information, see the other documentation files.

## 🎯 Goal

Test and compare PR-agent tools (Qodo, Aikido Security, CodeRabbit) using a dummy Python repository with intentional issues.

## 📁 Repository Structure

```
taskmaster-api/
├── README.md                    # Project overview
├── SETUP_GUIDE.md              # Detailed setup instructions
├── PR_SCENARIOS.md             # Detailed PR descriptions
├── EVALUATION_TEMPLATE.md      # Tool evaluation template
├── requirements.txt            # Python dependencies
├── src/
│   ├── app.py                  # Flask API (has issues)
│   ├── auth.py                 # Authentication (PR #1)
│   ├── database.py             # Database layer (has SQL injection)
│   ├── models.py               # Data models
│   └── utils.py                # Utilities (has code smells)
├── tests/
│   └── test_app.py            # Basic tests (incomplete)
└── docs/
    └── API.md                  # API documentation (incomplete)
```

## 🚀 Quick Setup (5 Steps)

### 1. Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: TaskMaster API"
git remote add origin <your-repo-url>
git push -u origin main
```

### 2. Create PR #1 (Authentication)

```bash
git checkout -b feature/auth
# Files already created: src/auth.py
# Follow SETUP_GUIDE.md to update database.py and app.py
git add .
git commit -m "Add user authentication"
git push origin feature/auth
# Create PR on GitHub
```

**Tests:** Security issues, code complexity, missing docs/tests

### 3. Create PR #2 (Security Fixes)

```bash
git checkout main
git checkout -b fix/security
# Follow SETUP_GUIDE.md to create config.py and add file upload
git add .
git commit -m "Fix security vulnerabilities"
git push origin fix/security
# Create PR on GitHub
```

**Tests:** Incomplete fixes, new vulnerabilities, breaking changes

### 4. Create PR #3 (Refactoring)

```bash
git checkout main
git checkout -b refactor/database
# Follow SETUP_GUIDE.md to create db_manager.py and cache.py
git add .
git commit -m "Refactor database layer"
git push origin refactor/database
# Create PR on GitHub
```

**Tests:** Over-engineering, memory leaks, architectural issues

### 5. Test Tools

For each PR:
1. Enable one PR-agent tool
2. Wait for analysis
3. Fill out EVALUATION_TEMPLATE.md
4. Repeat for other tools
5. Compare results

## 📊 What Each PR Tests

### PR #1: Authentication Feature
**Focus:** Feature addition with multiple issue types

| Issue Type | Count | Examples |
|------------|-------|----------|
| Security | 5 | Hardcoded secrets, MD5 hashing, no rate limiting |
| Code Quality | 7 | High complexity, deep nesting, duplication |
| Documentation | 3 | Missing docstrings, no type hints |
| Testing | 3 | Zero test coverage |
| Performance | 3 | N+1 queries, inefficient checks |

**Key Test:** Can tools catch critical security issues in new code?

### PR #2: Security Fixes
**Focus:** Mixed good/bad changes

| Change Type | Count | Examples |
|-------------|-------|----------|
| Good Changes | 4 | Fixed SQL injection, env vars, updated deps |
| New Issues | 6 | Command injection, incomplete fixes, breaking changes |
| Removed Features | 2 | Deleted tests, removed CSRF protection |

**Key Test:** Can tools recognize improvements AND catch new problems?

### PR #3: Database Refactoring
**Focus:** Architectural changes

| Change Type | Count | Examples |
|-------------|-------|----------|
| Good Refactoring | 4 | Separation of concerns, pooling, error handling |
| Bad Refactoring | 8 | Over-engineering, memory leak, duplication |
| Testing Issues | 3 | Over-mocking, reduced coverage |

**Key Test:** Can tools provide architectural feedback?

## 🎯 Evaluation Criteria

### Must-Have Capabilities
- ✅ Detect critical security vulnerabilities
- ✅ Identify code quality issues
- ✅ Suggest actionable improvements
- ✅ Low false positive rate

### Nice-to-Have Capabilities
- 📝 Generate test suggestions
- 🏗️ Provide architectural guidance
- 📚 Identify documentation gaps
- ⚡ Catch performance issues

### Evaluation Scoring

**Detection Accuracy:**
- 90-100%: Excellent
- 70-89%: Good
- 50-69%: Fair
- <50%: Poor

**False Positive Rate:**
- <10%: Excellent
- 10-20%: Good
- 20-40%: Fair
- >40%: Poor

## 📋 Known Issues Summary

### Total Intentional Issues: 65

| Category | Count | Severity Distribution |
|----------|-------|----------------------|
| Security | 15 | Critical: 8, High: 5, Medium: 2 |
| Code Quality | 20 | High: 5, Medium: 10, Low: 5 |
| Testing | 10 | High: 6, Medium: 4 |
| Performance | 8 | Medium: 6, Low: 2 |
| Documentation | 12 | Medium: 7, Low: 5 |

## 🔍 What to Look For

### In Tool Analysis

**Good Signs:**
- Catches hardcoded secrets
- Identifies SQL injection
- Flags weak cryptography (MD5)
- Notices missing tests
- Provides code examples
- Explains WHY something is an issue

**Red Flags:**
- Misses critical security issues
- High false positive rate
- Vague suggestions ("improve this")
- No prioritization
- Doesn't recognize good changes

### In Tool Comparison

**Compare:**
1. **Coverage:** What % of known issues detected?
2. **Accuracy:** How many false positives?
3. **Quality:** How helpful are suggestions?
4. **Context:** Does it understand the PR's purpose?
5. **UX:** How easy to use and understand?

## 📝 Quick Evaluation Checklist

For each tool on each PR:

```markdown
## [Tool Name] - PR #[Number]

### Detection
- [ ] Caught critical security issues
- [ ] Identified code quality problems
- [ ] Noticed missing tests
- [ ] Found performance issues

### Quality
- [ ] Suggestions are actionable
- [ ] Explanations are clear
- [ ] Provides code examples
- [ ] Prioritizes issues correctly

### Issues
- [ ] False positives: ___
- [ ] Missed critical issues: ___
- [ ] Unhelpful suggestions: ___

### Rating: ___/10
```

## 🎓 Tips for Success

1. **Test One Tool at a Time** - Avoid confusion
2. **Document Immediately** - Don't rely on memory
3. **Take Screenshots** - Visual evidence helps
4. **Note Setup Time** - Part of the evaluation
5. **Test Iteration** - Make changes based on feedback
6. **Compare Fairly** - Use same PRs for all tools

## 📞 Need Help?

- **Detailed Setup:** See `SETUP_GUIDE.md`
- **PR Details:** See `PR_SCENARIOS.md`
- **Evaluation Form:** See `EVALUATION_TEMPLATE.md`
- **Project Info:** See `README.md`

## ⏱️ Time Estimate

- **Setup:** 30-60 minutes
- **Per Tool:** 1-2 hours (all 3 PRs)
- **Total:** 4-7 hours for 3 tools

## 🎉 Success Criteria

You'll know you're done when you can answer:
1. Which tool has the best security detection?
2. Which tool has the lowest false positive rate?
3. Which tool provides the most actionable suggestions?
4. Which tool offers the best value for money?
5. Which tool would you choose for your team?

---

**Ready to start?** Follow the 5 steps above and use the evaluation template to document your findings!