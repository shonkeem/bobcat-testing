# Pull Request Testing Scenarios

This document outlines the three pull requests designed to test PR-agent tools comprehensively.

---

## 🔐 PR #1: Add User Authentication Feature

### Branch: `feature/auth`

### Overview
Adds user authentication with login and registration endpoints. Contains multiple intentional issues across security, code quality, and documentation categories.

### Changes Made
1. New file: `src/auth.py` - Authentication logic
2. Modified: `src/app.py` - Add auth endpoints
3. Modified: `requirements.txt` - Add JWT dependency
4. Modified: `docs/API.md` - Add auth documentation (incomplete)

### Intentional Issues to Test

#### 🔴 Critical Security Issues
- **Hardcoded JWT Secret**: Secret key embedded in code instead of environment variable
- **Weak Password Hashing**: Using MD5 instead of bcrypt/argon2
- **No Rate Limiting**: Login endpoint vulnerable to brute force attacks
- **Password in Logs**: Passwords potentially logged in error messages

#### 🟡 Code Quality Issues
- **High Complexity**: `authenticate_user()` has cyclomatic complexity > 10
- **Nested Conditionals**: Deep nesting in validation logic (4+ levels)
- **Code Duplication**: Similar validation logic repeated in register and login
- **Inconsistent Naming**: Mix of camelCase and snake_case
- **Magic Numbers**: Hardcoded values (token expiry, password length)

#### 🟠 Documentation Issues
- **Missing Docstrings**: No function documentation
- **No Type Hints**: Parameters lack type annotations
- **Incomplete API Docs**: Auth endpoints not fully documented
- **No Error Documentation**: Error responses not specified

#### 🔵 Testing Issues
- **Zero Test Coverage**: No tests for authentication logic
- **No Security Tests**: No tests for SQL injection, XSS, etc.
- **Missing Edge Cases**: No tests for invalid inputs

#### 🟣 Performance Issues
- **N+1 Query Problem**: User lookup in loop
- **No Connection Pooling**: Database connection per request
- **Inefficient Password Check**: Multiple database queries for single auth

### What Good PR-Agent Tools Should Catch
✅ Hardcoded secrets and weak cryptography  
✅ High cyclomatic complexity  
✅ Missing tests and documentation  
✅ Security vulnerabilities (SQL injection potential)  
✅ Code duplication and naming inconsistencies  
✅ Performance issues (N+1 queries)  

### Expected Tool Behavior
- **Qodo**: Should suggest comprehensive test cases for auth logic
- **Aikido Security**: Should flag all security vulnerabilities with severity ratings
- **CodeRabbit**: Should provide holistic review covering all issue categories

---

## 🛡️ PR #2: Fix Security Vulnerabilities & Update Dependencies

### Branch: `fix/security`

### Overview
Attempts to fix security issues but introduces new problems and makes incomplete fixes. Tests tool's ability to recognize both improvements and new issues.

### Changes Made
1. Modified: `src/database.py` - Fix SQL injection (partially)
2. Modified: `requirements.txt` - Update dependencies
3. New file: `src/config.py` - Environment configuration
4. Modified: `src/app.py` - Use environment variables

### Intentional Issues to Test

#### ✅ Good Changes (Tools Should Recognize)
- **Fixed SQL Injection**: Parameterized queries in `get_task_by_id()`
- **Environment Variables**: Moved secrets to config
- **Updated Dependencies**: Newer, more secure package versions
- **Input Sanitization**: Added HTML escaping

#### ❌ New Issues Introduced
- **Command Injection**: New file upload feature has OS command injection
- **Incomplete Fix**: Only fixed 1 of 3 SQL injection points
- **Breaking Change**: Dependency update changes API behavior
- **Removed Security**: Deleted CSRF protection that was working

#### ⚠️ Questionable Changes
- **Over-Sanitization**: Escaping breaks legitimate use cases
- **Dependency Conflicts**: New versions may have compatibility issues
- **Missing Migration**: No database migration for schema changes

#### 🔴 Critical Oversights
- **Test Deletion**: Removed test that was catching a real bug
- **Documentation Gap**: Didn't update README with new env vars
- **Backward Incompatibility**: Breaking change without deprecation

### What Good PR-Agent Tools Should Catch
✅ Recognize security improvements  
✅ Catch new command injection vulnerability  
✅ Identify incomplete SQL injection fixes  
✅ Flag breaking changes  
✅ Notice removed tests  
✅ Suggest migration documentation  

### Expected Tool Behavior
- **Qodo**: Should notice deleted tests and suggest new ones for file upload
- **Aikido Security**: Should catch command injection, flag incomplete fixes
- **CodeRabbit**: Should identify breaking changes and documentation gaps

---

## 🔄 PR #3: Refactor Database Layer

### Branch: `refactor/database`

### Overview
Major refactoring with mixed quality - some good practices, some over-engineering, and new bugs. Tests tool's ability to evaluate architectural changes.

### Changes Made
1. New file: `src/db_manager.py` - Database abstraction layer
2. Modified: `src/database.py` - Refactored to use new manager
3. New file: `src/cache.py` - Caching implementation
4. Modified: `src/app.py` - Use new database layer
5. Modified: `tests/test_app.py` - Update tests (with issues)

### Intentional Issues to Test

#### ✅ Good Refactoring (Tools Should Recognize)
- **Separation of Concerns**: Database logic properly abstracted
- **Connection Pooling**: Better resource management
- **Error Handling**: Proper try-catch blocks added
- **Retry Logic**: Automatic retry for transient failures

#### ❌ Bad Refactoring (Tools Should Catch)
- **Over-Engineering**: Unnecessary abstraction layers (3+ levels)
- **Memory Leak**: Cache implementation doesn't expire entries
- **Code Duplication**: Retry logic copy-pasted 5 times (DRY violation)
- **Breaking Changes**: API changes without backward compatibility

#### 🟡 Testing Issues
- **Over-Mocking**: Tests mock everything, not testing real behavior
- **Brittle Tests**: Tests coupled to implementation details
- **Reduced Coverage**: Refactoring reduced test coverage from 60% to 40%
- **Missing Integration Tests**: No tests for new caching layer

#### 🟠 Documentation Issues
- **No Migration Guide**: Breaking changes not documented
- **Missing Architecture Docs**: New patterns not explained
- **Incomplete Docstrings**: New classes lack documentation
- **No Deprecation Warnings**: Old methods removed without notice

#### 🔵 Performance Issues
- **Cache Stampede**: No cache warming or locking
- **Memory Growth**: Unbounded cache size
- **Inefficient Queries**: New abstraction adds query overhead

### What Good PR-Agent Tools Should Catch
✅ Recognize good separation of concerns  
✅ Identify over-engineering and unnecessary complexity  
✅ Catch memory leak in cache  
✅ Notice code duplication in retry logic  
✅ Flag breaking changes and missing deprecation  
✅ Identify reduced test coverage  
✅ Suggest integration tests for caching  

### Expected Tool Behavior
- **Qodo**: Should suggest integration tests and flag over-mocking
- **Aikido Security**: Should catch potential DoS from unbounded cache
- **CodeRabbit**: Should provide architectural feedback on abstraction levels

---

## 📊 Evaluation Matrix

### For Each PR, Rate Tools On:

| Criterion | Weight | What to Measure |
|-----------|--------|-----------------|
| **Detection Accuracy** | High | % of intentional issues found |
| **False Positive Rate** | High | % of non-issues flagged |
| **Severity Assessment** | Medium | Correct prioritization of issues |
| **Suggestion Quality** | High | Actionability and correctness of fixes |
| **Context Awareness** | Medium | Understanding of good vs bad changes |
| **Documentation** | Medium | Quality of explanations |
| **Integration** | Low | Ease of use and UX |

### Scoring Guide

**Detection Accuracy:**
- 90-100%: Excellent - Catches all critical issues
- 70-89%: Good - Catches most issues
- 50-69%: Fair - Misses important issues
- <50%: Poor - Misses critical issues

**False Positive Rate:**
- <10%: Excellent - Very few incorrect flags
- 10-20%: Good - Some noise but manageable
- 20-40%: Fair - Significant noise
- >40%: Poor - Too much noise

**Suggestion Quality:**
- 5/5: Provides code examples and clear explanations
- 4/5: Clear suggestions with good reasoning
- 3/5: Identifies issues but vague solutions
- 2/5: Identifies issues but poor suggestions
- 1/5: Incorrect or unhelpful suggestions

---

## 🎯 Testing Workflow

### Step 1: Setup Repository
```bash
git init
git add .
git commit -m "Initial commit: Base TaskMaster API"
git push origin main
```

### Step 2: Create and Test PR #1
```bash
git checkout -b feature/auth
# Make PR #1 changes
git add .
git commit -m "Add user authentication"
git push origin feature/auth
# Create PR on GitHub
# Enable each PR-agent tool one at a time
# Document findings
```

### Step 3: Create and Test PR #2
```bash
git checkout main
git checkout -b fix/security
# Make PR #2 changes
git add .
git commit -m "Fix security vulnerabilities"
git push origin fix/security
# Create PR and test tools
```

### Step 4: Create and Test PR #3
```bash
git checkout main
git checkout -b refactor/database
# Make PR #3 changes
git add .
git commit -m "Refactor database layer"
git push origin refactor/database
# Create PR and test tools
```

### Step 5: Compare Results
Create a comparison spreadsheet with findings from each tool on each PR.

---

## 📝 Documentation Template

For each tool and PR combination, document:

```markdown
## Tool: [Tool Name]
## PR: [PR Number and Title]

### Issues Detected
- [ ] Issue 1 (Severity: High/Medium/Low)
- [ ] Issue 2
- ...

### Issues Missed
- [ ] Known issue not detected
- ...

### False Positives
- [ ] Non-issue flagged as problem
- ...

### Suggestion Quality
Rating: [1-5]
Notes: [Comments on suggestion quality]

### Overall Assessment
Strengths:
- 
Weaknesses:
- 
Recommendation:
```

---

## 🚀 Quick Start

1. Push base code to GitHub
2. Enable first PR-agent tool
3. Create PR #1 from `feature/auth` branch
4. Wait for tool analysis
5. Document findings using template above
6. Repeat for other tools and PRs
7. Compare results and make decision

Good luck with your evaluation!