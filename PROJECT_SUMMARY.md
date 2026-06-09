# TaskMaster API - PR-Agent Testing Repository

## 📋 Project Overview

This repository is a **comprehensive testing ground** for evaluating PR-agent tools like Qodo, Aikido Security, and CodeRabbit. It contains a simple Python Flask API with **65 intentional issues** across security, code quality, testing, performance, and documentation categories.

## 🎯 Purpose

To provide a fair, consistent, and thorough way to compare different PR-agent tools by testing them against:
- **3 strategically designed pull requests**
- **Multiple issue categories** (security, quality, testing, etc.)
- **Mixed scenarios** (new features, fixes, refactoring)
- **Both good and bad code changes**

## 📦 What's Included

### Core Application Files
- **src/app.py** - Flask REST API with intentional issues
- **src/database.py** - Database layer with SQL injection vulnerabilities
- **src/models.py** - Simple data models
- **src/utils.py** - Utility functions with code smells
- **src/auth.py** - Authentication module (for PR #1)
- **tests/test_app.py** - Incomplete test suite

### Documentation Files
- **README.md** - Project overview and setup instructions
- **QUICK_START.md** - Fast-track guide (start here!)
- **SETUP_GUIDE.md** - Detailed step-by-step setup
- **PR_SCENARIOS.md** - Comprehensive PR descriptions
- **EVALUATION_TEMPLATE.md** - Tool evaluation form
- **PROJECT_SUMMARY.md** - This file

### Configuration Files
- **requirements.txt** - Python dependencies (some outdated)
- **.gitignore** - Git ignore patterns

## 🔀 Pull Request Strategy

### PR #1: Add User Authentication Feature
**Branch:** `feature/auth`  
**Focus:** Feature addition with multiple issue types  
**Issues:** 21 intentional problems

**Tests:**
- Security vulnerability detection (hardcoded secrets, weak crypto)
- Code complexity analysis (cyclomatic complexity > 10)
- Documentation gap identification
- Test coverage suggestions
- Performance issue detection (N+1 queries)

### PR #2: Fix Security Vulnerabilities & Update Dependencies
**Branch:** `fix/security`  
**Focus:** Mixed good/bad changes  
**Issues:** 12 intentional problems + 4 good changes

**Tests:**
- Recognition of improvements (fixed SQL injection)
- Detection of new vulnerabilities (command injection)
- Identification of incomplete fixes
- Breaking change detection
- Context awareness (security-focused PR)

### PR #3: Refactor Database Layer
**Branch:** `refactor/database`  
**Focus:** Architectural changes  
**Issues:** 15 intentional problems + 4 good changes

**Tests:**
- Architectural feedback quality
- Over-engineering detection
- Memory leak identification
- Code duplication detection
- Test quality assessment (over-mocking)

## 📊 Issue Distribution

### By Category
| Category | Count | Severity |
|----------|-------|----------|
| Security | 15 | 8 Critical, 5 High, 2 Medium |
| Code Quality | 20 | 5 High, 10 Medium, 5 Low |
| Testing | 10 | 6 High, 4 Medium |
| Performance | 8 | 6 Medium, 2 Low |
| Documentation | 12 | 7 Medium, 5 Low |
| **Total** | **65** | **13 Critical, 16 High, 29 Medium, 7 Low** |

### By Pull Request
| PR | Security | Quality | Testing | Performance | Docs | Total |
|----|----------|---------|---------|-------------|------|-------|
| #1 | 5 | 7 | 3 | 3 | 3 | 21 |
| #2 | 6 | 3 | 2 | 0 | 1 | 12 |
| #3 | 4 | 10 | 5 | 5 | 8 | 32 |

## 🎓 How to Use This Repository

### Quick Path (2-3 hours per tool)
1. Read **QUICK_START.md**
2. Push code to GitHub
3. Create the 3 PRs following the guide
4. Enable one PR-agent tool at a time
5. Fill out **EVALUATION_TEMPLATE.md** for each tool
6. Compare results

### Detailed Path (4-5 hours per tool)
1. Read all documentation files
2. Understand each intentional issue
3. Set up repository with branch protection
4. Create PRs with detailed descriptions
5. Test each tool thoroughly
6. Document findings comprehensively
7. Create comparison matrix

## 🔍 Evaluation Criteria

### Primary Metrics
1. **Detection Accuracy** (High Priority)
   - What % of known issues are detected?
   - Are critical issues caught?

2. **False Positive Rate** (High Priority)
   - How many non-issues are flagged?
   - Is the noise manageable?

3. **Suggestion Quality** (High Priority)
   - Are suggestions actionable?
   - Do they include code examples?
   - Are explanations clear?

### Secondary Metrics
4. **Context Awareness** (Medium Priority)
   - Does it recognize good changes?
   - Does it understand PR purpose?

5. **Documentation Quality** (Medium Priority)
   - Are comments well-formatted?
   - Is information organized?

6. **Integration Quality** (Low Priority)
   - How easy is setup?
   - Does it integrate smoothly with GitHub?

## 🎯 Success Criteria

A good PR-agent tool should:
- ✅ Catch **>80%** of critical security issues
- ✅ Maintain **<20%** false positive rate
- ✅ Provide **actionable** suggestions with examples
- ✅ Recognize **both** good and bad changes
- ✅ Prioritize issues by severity
- ✅ Integrate smoothly with GitHub

## 📈 Expected Outcomes

After testing, you should be able to answer:

1. **Which tool is best for security?**
   - Catches most vulnerabilities
   - Provides best remediation guidance

2. **Which tool is best for code quality?**
   - Identifies complexity and smells
   - Suggests refactoring improvements

3. **Which tool is most accurate?**
   - Lowest false positive rate
   - Highest detection accuracy

4. **Which tool is most helpful?**
   - Best suggestion quality
   - Most actionable feedback

5. **Which tool offers best value?**
   - Considering cost, features, and accuracy

## 🚀 Getting Started

### Absolute Minimum (30 minutes)
```bash
# 1. Push to GitHub
git init && git add . && git commit -m "Initial commit"
git remote add origin <your-repo-url>
git push -u origin main

# 2. Create PR #1
git checkout -b feature/auth
# (Make changes per SETUP_GUIDE.md)
git push origin feature/auth
# Create PR on GitHub

# 3. Enable a PR-agent tool and observe
```

### Recommended Approach (2-3 hours)
1. Read QUICK_START.md (10 min)
2. Set up repository (20 min)
3. Create all 3 PRs (30 min)
4. Test first tool on all PRs (60 min)
5. Document findings (30 min)
6. Repeat for other tools

## 💡 Pro Tips

1. **Test one tool at a time** - Avoid confusion from multiple tools commenting
2. **Document immediately** - Don't rely on memory
3. **Take screenshots** - Visual evidence helps comparison
4. **Note setup time** - It's part of the user experience
5. **Test iteration** - Make changes based on feedback to see if tools adapt
6. **Compare side-by-side** - Use same PRs for fair comparison

## 🎁 Bonus Features

### Additional Testing Ideas
- **Test tool learning:** Make changes based on feedback, see if it adapts
- **Test edge cases:** Add more complex scenarios
- **Test languages:** Create similar repos in other languages
- **Test scale:** Add more files to test performance
- **Test integration:** Try with CI/CD pipelines

### Customization Options
- Add more PRs for specific scenarios
- Adjust issue severity to match your priorities
- Add issues specific to your tech stack
- Create language-specific versions

## 📞 Support

### If You Get Stuck
1. Check **SETUP_GUIDE.md** for detailed instructions
2. Review **PR_SCENARIOS.md** for PR details
3. Use **EVALUATION_TEMPLATE.md** for structured evaluation
4. Refer to **QUICK_START.md** for quick reference

### Common Issues
- **Tool not triggering:** Check repository settings and permissions
- **Too many/few issues:** This is expected! Document for comparison
- **Conflicting suggestions:** Different tools have different philosophies

## 📝 Final Checklist

Before starting evaluation:
- [ ] Repository pushed to GitHub
- [ ] All 3 PRs created
- [ ] PR-agent tools installed/configured
- [ ] Evaluation template ready
- [ ] Time allocated for thorough testing

During evaluation:
- [ ] Test one tool at a time
- [ ] Document findings immediately
- [ ] Take screenshots
- [ ] Note both strengths and weaknesses
- [ ] Track false positives

After evaluation:
- [ ] Compare results across tools
- [ ] Calculate accuracy metrics
- [ ] Determine best tool for your needs
- [ ] Document final recommendation

## 🎉 What You'll Learn

By completing this evaluation, you'll gain:
- Deep understanding of PR-agent capabilities
- Knowledge of common code issues and how to fix them
- Experience with different tool approaches
- Data-driven tool selection criteria
- Best practices for code review automation

## 📄 License

MIT License - This is a test repository for educational purposes.

---

**Ready to start?** Head to **QUICK_START.md** and begin your evaluation!

**Questions?** All documentation is in this repository. Start with the file that matches your needs:
- Fast start → QUICK_START.md
- Detailed setup → SETUP_GUIDE.md
- PR details → PR_SCENARIOS.md
- Evaluation form → EVALUATION_TEMPLATE.md