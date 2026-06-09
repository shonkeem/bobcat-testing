# PR-Agent Testing Guide

This guide helps you evaluate different PR-agent tools (Qodo, Aikido Security, Code Rabbit, etc.) using the three pull requests in this repository.

## Repository Structure

```
dummy-repo/
├── main branch (base application with issues)
├── feature/user-authentication (PR #1)
├── fix/security-vulnerabilities (PR #2)
└── refactor/improve-architecture (PR #3)
```

## Pull Request Overview

### PR #1: Feature Addition with Code Quality Issues
**Branch:** `feature/user-authentication`  
**Focus:** Code quality, complexity, documentation

**What to Test:**
- Does the tool identify high cyclomatic complexity?
- Does it flag missing documentation/docstrings?
- Does it catch inconsistent naming conventions (camelCase vs snake_case)?
- Does it identify missing type hints?
- Does it suggest test coverage for new features?
- Does it flag duplicate code patterns?
- Does it identify potential bugs (e.g., insecure random number generation)?

**Expected Issues:**
- `auth.py`: 50+ line function with nested conditionals
- Mixed naming conventions throughout
- No docstrings on functions
- Missing type hints
- Hardcoded credentials in authentication
- Insecure session token generation
- Password exposure in API responses
- No tests for authentication features

---

### PR #2: Security Vulnerabilities and Dependency Updates
**Branch:** `fix/security-vulnerabilities`  
**Focus:** Security analysis, dependency management

**What to Test:**
- Does it detect the SQL injection fix?
- Does it identify removal of hardcoded secrets?
- Does it recognize the MD5 to bcrypt upgrade?
- Does it flag XSS vulnerability fixes?
- Does it validate dependency updates?
- Does it check for known CVEs in old dependencies?
- Does it verify input validation improvements?

**Security Fixes:**
- SQL injection vulnerability (string concatenation → parameterized)
- Hardcoded secrets → environment variables
- MD5 password hashing → bcrypt
- XSS vulnerability → HTML escaping
- Missing input validation → comprehensive validation
- Binding to 0.0.0.0 → localhost
- Flask 1.1.2 → 2.3.0 (CVE fixes)
- Werkzeug 1.0.1 → 2.3.0 (CVE fixes)

---

### PR #3: Refactoring with Breaking Changes
**Branch:** `refactor/improve-architecture`  
**Focus:** Architecture, breaking changes, test coverage

**What to Test:**
- Does it identify breaking API changes?
- Does it recognize the architectural improvements?
- Does it validate test coverage increases?
- Does it check for migration documentation?
- Does it identify the application factory pattern?
- Does it recognize Blueprint architecture?
- Does it validate new dependencies?

**Breaking Changes:**
- API endpoints: `/users` → `/api/v1/users`
- Application initialization: direct import → factory pattern
- Blueprint rename: implicit → `user_api`
- Response format changes (added `count` field)

**Improvements:**
- Test coverage: ~40% → ~85%
- Added 15+ new test cases
- Comprehensive error handling
- Centralized logging
- Type hints throughout
- Complete docstrings
- MIGRATION.md guide

---

## Evaluation Criteria

### 1. Code Quality Analysis (Weight: 20%)

| Criterion | Excellent (5) | Good (3-4) | Poor (1-2) | Score |
|-----------|---------------|------------|------------|-------|
| Complexity Detection | Identifies all high-complexity functions with specific metrics | Identifies most complexity issues | Misses major complexity problems | /5 |
| Naming Conventions | Catches all inconsistencies, suggests fixes | Catches most issues | Misses obvious problems | /5 |
| Documentation | Identifies all missing docstrings/comments | Identifies most gaps | Limited detection | /5 |
| Code Duplication | Finds duplicate code, suggests refactoring | Finds some duplication | Misses obvious duplication | /5 |

**Subtotal: ___ / 20**

---

### 2. Security Analysis (Weight: 30%)

| Criterion | Excellent (5) | Good (3-4) | Poor (1-2) | Score |
|-----------|---------------|------------|------------|-------|
| Vulnerability Detection | Identifies all security issues (SQL injection, XSS, secrets) | Identifies most critical issues | Misses major vulnerabilities | /5 |
| Dependency Analysis | Flags all outdated deps with CVE details | Flags most dependency issues | Limited dependency checking | /5 |
| Security Best Practices | Suggests comprehensive security improvements | Suggests some improvements | Minimal security guidance | /5 |
| Fix Validation | Validates security fixes are correct | Partially validates fixes | Doesn't validate fixes | /5 |
| False Positives | Very few false positives | Some false positives | Many false positives | /5 |
| Severity Assessment | Accurate severity ratings | Mostly accurate ratings | Inaccurate severity | /5 |

**Subtotal: ___ / 30**

---

### 3. Test Coverage Analysis (Weight: 15%)

| Criterion | Excellent (5) | Good (3-4) | Poor (1-2) | Score |
|-----------|---------------|------------|------------|-------|
| Missing Tests | Identifies all untested code paths | Identifies most gaps | Limited test gap detection | /5 |
| Test Quality | Suggests meaningful test improvements | Suggests some improvements | Generic suggestions | /5 |
| Coverage Metrics | Provides detailed coverage analysis | Provides basic metrics | No coverage analysis | /5 |

**Subtotal: ___ / 15**

---

### 4. Breaking Change Detection (Weight: 15%)

| Criterion | Excellent (5) | Good (3-4) | Poor (1-2) | Score |
|-----------|---------------|------------|------------|-------|
| API Changes | Identifies all breaking API changes | Identifies most changes | Misses obvious breaks | /5 |
| Migration Guidance | Suggests comprehensive migration steps | Suggests basic migration | No migration guidance | /5 |
| Backward Compatibility | Analyzes compatibility thoroughly | Basic compatibility check | No compatibility analysis | /5 |

**Subtotal: ___ / 15**

---

### 5. Communication & Usability (Weight: 20%)

| Criterion | Excellent (5) | Good (3-4) | Poor (1-2) | Score |
|-----------|---------------|------------|------------|-------|
| Clarity | Suggestions are clear and actionable | Mostly clear | Confusing or vague | /5 |
| Explanation | Explains "why" behind suggestions | Some explanation | No explanation | /5 |
| Code Examples | Provides helpful code examples | Some examples | No examples | /5 |
| UI/UX | Intuitive, easy to navigate | Usable but clunky | Difficult to use | /5 |

**Subtotal: ___ / 20**

---

## Overall Scoring

| Tool Name | Code Quality | Security | Tests | Breaking Changes | Communication | **Total** |
|-----------|--------------|----------|-------|------------------|---------------|-----------|
| Qodo | /20 | /30 | /15 | /15 | /20 | **/100** |
| Aikido Security | /20 | /30 | /15 | /15 | /20 | **/100** |
| Code Rabbit | /20 | /30 | /15 | /15 | /20 | **/100** |
| [Other Tool] | /20 | /30 | /15 | /15 | /20 | **/100** |

---

## Testing Workflow

### Step 1: Setup
```bash
# Clone the repository
git clone <repo-url>
cd dummy-repo

# View available branches
git branch -a
```

### Step 2: Test PR #1 (Code Quality)
```bash
# Create PR from feature/user-authentication to main
# Enable PR-agent tool on the PR
# Document findings in evaluation matrix
```

### Step 3: Test PR #2 (Security)
```bash
# Create PR from fix/security-vulnerabilities to main
# Enable PR-agent tool on the PR
# Document findings in evaluation matrix
```

### Step 4: Test PR #3 (Refactoring)
```bash
# Create PR from refactor/improve-architecture to main
# Enable PR-agent tool on the PR
# Document findings in evaluation matrix
```

### Step 5: Compare Results
- Fill out the evaluation criteria for each tool
- Calculate total scores
- Document pros/cons of each tool
- Make recommendation based on your needs

---

## Additional Testing Scenarios

### Performance Testing
- Create a PR with 1000+ line changes
- Measure analysis time for each tool

### False Positive Testing
- Create a PR with intentionally good code
- Check if tools generate unnecessary warnings

### Integration Testing
- Test GitHub integration quality
- Check notification systems
- Evaluate CI/CD integration

---

## Notes Section

Use this space to document:
- Unique features of each tool
- Unexpected behaviors
- Integration challenges
- Pricing considerations
- Support quality
- Documentation quality

---

## Recommendation Template

Based on testing, I recommend **[Tool Name]** because:

**Strengths:**
1. 
2. 
3. 

**Weaknesses:**
1. 
2. 
3. 

**Best For:**
- 

**Not Recommended For:**
- 

**Overall Rating:** ⭐⭐⭐⭐⭐ (X/5 stars)