# Workflow Examples

Real-world examples of multi-agent orchestration in action.

---

## Table of Contents

1. [Example 1: Feature Implementation (ARCH → DEV → OPS)](#example-1-feature-implementation)
2. [Example 2: Performance Optimization (OPS → DEV → ARCH)](#example-2-performance-optimization)
3. [Example 3: Bug Investigation (OPS → DEV → ARCH)](#example-3-bug-investigation)
4. [Example 4: Design Decision (UI → ARCH → DEV)](#example-4-design-decision)
5. [Example 5: Parallel Work (ARCH → DEV + UI → OPS)](#example-5-parallel-work)

---

## Example 1: Feature Implementation

**Scenario:** Add user authentication to your application

**Agents:** ARCH-AI → DEV-AI → OPS-AI

### Step 1: Architecture Design (ARCH-AI)

**Your Prompt:**
```markdown
Hey ARCH-AI,

I need to add JWT-based authentication to our app.

**Context:**
- Web app: React frontend, Node.js backend
- Database: PostgreSQL
- Current state: No authentication
- Requirements: Email/password login, JWT tokens, password reset

**Constraints:**
- Must scale to 10,000 users
- Security: OWASP compliant
- Budget: <$100/month infrastructure

Design the authentication architecture.
```

**ARCH-AI Response:**
```markdown
AUTHENTICATION ARCHITECTURE

COMPONENTS:
1. AuthService (backend)
   - JWT generation/validation
   - Password hashing (bcrypt, cost 12)
   - Token refresh logic

2. Database Schema
   - users table (id, email, password_hash, created_at)
   - sessions table (id, user_id, refresh_token, expires_at)

3. API Endpoints
   - POST /auth/register
   - POST /auth/login
   - POST /auth/refresh
   - POST /auth/logout
   - POST /auth/reset-password

4. Middleware
   - Authentication middleware for protected routes
   - Rate limiting: 5 attempts/minute per IP

SECURITY:
- Access tokens: 15 min expiry
- Refresh tokens: 7 days expiry
- HTTPS only
- CORS configured
- SQL injection prevention (parameterized queries)

COST ESTIMATE: $30/month (RDS db.t3.micro)

FILES TO CREATE:
- backend/services/AuthService.js
- backend/middleware/authenticate.js
- backend/routes/auth.js
- database/migrations/001_create_auth_tables.sql
- frontend/context/AuthContext.jsx
```

**Your Handoff (to AGENT_CONTEXT_HANDOFF.md):**
```markdown
### [2024-01-15 10:00] ARCH-AI → DEV-AI 🚨 URGENT
**TOPIC:** Implement JWT Authentication System

**Context:**
Building authentication for web app. Critical path for launch.

**What I've Done:**
- ✅ Designed auth architecture (JWT + PostgreSQL)
- ✅ Created database schema (users, sessions tables)
- ✅ Defined 5 API endpoints
- ✅ Specified security requirements (OWASP compliant)

**What I Need From You:**
1. **Implement Backend Auth:**
   - Create AuthService.js (JWT generation, password hashing)
   - Create auth routes (register, login, refresh, logout, reset)
   - Create authenticate middleware
   
2. **Implement Frontend Auth:**
   - Create AuthContext.jsx (React context for auth state)
   - Add login/register forms
   - Add protected route wrapper

**Constraints:**
- Token expiry: 15min (access), 7 days (refresh)
- Password: 12+ chars, bcrypt cost 12
- Rate limit: 5 attempts/min per IP
- Database: PostgreSQL (existing connection pool)

**Handoff Complete When:**
- [ ] All 5 endpoints working
- [ ] Unit tests pass (>80% coverage)
- [ ] Integration test: register → login → access protected route
- [ ] Frontend auth flow works

**Timeline:** 2 days

**Key Files:**
- Architecture doc: docs/auth-architecture.md
- Database schema: database/migrations/001_create_auth_tables.sql
```

### Step 2: Implementation (DEV-AI)

**Your Prompt:**
```markdown
Hey DEV-AI,

I'm picking up work from ARCH-AI on authentication.

[Paste the handoff entry from AGENT_CONTEXT_HANDOFF.md]

**Current Context:**
[Paste CURRENT CONTEXT section]

Please implement the backend authentication system.
```

**DEV-AI Response:**
```markdown
IMPLEMENTATION COMPLETE

BACKEND FILES CREATED:
1. backend/services/AuthService.js
   - registerUser(email, password)
   - loginUser(email, password)
   - refreshToken(refreshToken)
   - resetPassword(email)

2. backend/middleware/authenticate.js
   - verifyAccessToken(req, res, next)
   - Rate limiting middleware

3. backend/routes/auth.js
   - All 5 endpoints implemented

4. backend/tests/auth.test.js
   - 15 unit tests
   - Coverage: 87%

FRONTEND FILES CREATED:
1. frontend/context/AuthContext.jsx
   - Login, logout, register, refresh logic
   - Token storage in httpOnly cookies

2. frontend/components/LoginForm.jsx
3. frontend/components/RegisterForm.jsx
4. frontend/components/ProtectedRoute.jsx

INTEGRATION TEST:
✅ Register new user
✅ Login returns valid JWT
✅ Access protected route with token
✅ Token refresh works
✅ Logout clears session

READY FOR: Code review and testing
```

**Your Handoff:**
```markdown
### [2024-01-16 16:00] DEV-AI → OPS-AI 🚧 IN PROGRESS
**TOPIC:** Auth implementation complete - needs testing & deployment

**Context:**
Authentication system implemented per ARCH-AI spec.

**What I've Done:**
- ✅ Implemented all 5 auth endpoints
- ✅ Created AuthService with JWT + bcrypt
- ✅ Added auth middleware
- ✅ Frontend AuthContext + forms
- ✅ Unit tests: 15 tests, 87% coverage
- ✅ Integration tests passing

**What I Need From You:**
1. **Full Test Suite:**
   - Security testing (SQL injection, XSS attempts)
   - Load testing (1000 concurrent logins)
   - Edge cases (expired tokens, invalid formats)
   
2. **Deployment:**
   - Deploy to staging environment
   - Run smoke tests
   - Deploy to production if passing

**Constraints:**
- No downtime allowed
- Database migration must run before code deploy
- Must test rate limiting on real infrastructure

**Handoff Complete When:**
- [ ] Security tests pass
- [ ] Load tests pass (1000 users)
- [ ] Deployed to production
- [ ] Monitoring set up

**Timeline:** 1 day

**Key Files:**
- backend/services/AuthService.js (156 lines)
- backend/middleware/authenticate.js (78 lines)
- backend/routes/auth.js (124 lines)
- backend/tests/auth.test.js (287 lines)
```

### Step 3: Testing & Deployment (OPS-AI)

**Your Prompt:**
```markdown
Hey OPS-AI,

Picking up auth implementation from DEV-AI.

[Paste handoff entry]

Please run security tests and deploy to production.
```

**OPS-AI Response:**
```markdown
TESTING COMPLETE ✅

SECURITY TESTS:
✅ SQL injection attempts blocked
✅ XSS attempts sanitized
✅ Rate limiting working (5 attempts/min)
✅ HTTPS enforced
✅ CORS configured correctly

LOAD TESTS:
✅ 1000 concurrent logins: avg 234ms response
✅ Token refresh under load: avg 89ms
✅ Database connections stable (max 50/100 used)

DEPLOYMENT:
✅ Database migration applied to staging
✅ Staging smoke tests pass
✅ Database migration applied to production
✅ Production deployment complete (zero downtime)
✅ Health checks passing

MONITORING:
✅ CloudWatch alarms set
  - Failed login rate > 100/min
  - API latency > 500ms
  - Database connections > 80
  
✅ Grafana dashboard created
  - Login success rate
  - Token refresh rate
  - Average response times

PROJECT COMPLETE ✅

**Handoff Complete** - Auth system live in production
```

**Final Update to CURRENT CONTEXT:**
```markdown
### Recent Decisions (Last 4)
1. **2024-01-16 18:00** - Auth system deployed to production (By: OPS-AI)
2. **2024-01-16 16:00** - Auth implementation completed, 87% test coverage (By: DEV-AI)
3. **2024-01-15 10:00** - JWT auth architecture approved (By: ARCH-AI)

### Active Blockers
- ~~**Authentication system**~~ - ✅ COMPLETE
```

---

## Example 2: Performance Optimization

**Scenario:** Database queries are slow, affecting user experience

**Agents:** OPS-AI → DEV-AI → ARCH-AI

### Quick Flow

1. **OPS-AI**: Profile performance, identify bottleneck
   - Discovers: N+1 query problem in user dashboard
   - Handoff to DEV-AI with profiling data

2. **DEV-AI**: Implement solution
   - Adds eager loading + query optimization
   - Handoff to ARCH-AI for review

3. **ARCH-AI**: Review architecture impact
   - Validates solution doesn't break patterns
   - Approves for merge

**Handoff Chain:**
```
OPS-AI: "Dashboard loading 5s, need <500ms"
   ↓
DEV-AI: "Implemented eager loading, now 320ms"
   ↓
ARCH-AI: "Approved, maintains architecture"
   ↓
OPS-AI: "Deployed, monitoring confirms 320ms avg"
```

---

## Example 3: Bug Investigation

**Scenario:** Users report intermittent 500 errors

**Agents:** OPS-AI → DEV-AI → ARCH-AI

### Handoff Example

```markdown
### [2024-01-20 09:00] OPS-AI → DEV-AI 🚨 URGENT
**TOPIC:** Intermittent 500 errors in production

**Context:**
Users reporting 500 errors ~2% of requests. Urgent.

**What I've Done:**
- ✅ Analyzed logs: errors in /api/orders endpoint
- ✅ Pattern: Only during high traffic (>100 req/min)
- ✅ Error: "Connection pool exhausted"
- ✅ Current pool size: 10 connections

**What I Need From You:**
1. Investigate why pool exhausts under load
2. Recommend solution (increase pool? optimize queries?)
3. Implement fix

**Constraints:**
- Must fix today (affecting revenue)
- Current RDS: db.t3.small (2 vCPU, 2GB RAM)
- Budget: Can upgrade if needed

**Handoff Complete When:**
- [ ] Root cause identified
- [ ] Fix implemented
- [ ] Load tested at 200 req/min
- [ ] Deployed to production

**Timeline:** URGENT - 4 hours
```

---

## Example 4: Design Decision

**Scenario:** Redesign user dashboard for better UX

**Agents:** UI-AI → ARCH-AI → DEV-AI

### Flow

1. **UI-AI**: Design new dashboard layout
   - Creates wireframes + component spec
   - Handoff to ARCH-AI for tech feasibility

2. **ARCH-AI**: Validate architecture fit
   - Checks if design matches component library
   - Suggests API changes needed
   - Handoff to DEV-AI

3. **DEV-AI**: Implement components + APIs
   - Builds React components
   - Adds new API endpoints
   - Handoff to UI-AI for design QA

4. **UI-AI**: Design QA
   - Verifies implementation matches design
   - Suggests tweaks
   - Approves for launch

---

## Example 5: Parallel Work

**Scenario:** New feature requires frontend + backend simultaneously

**Agents:** ARCH-AI → (DEV-AI + UI-AI) → OPS-AI

### Parallel Handoffs

```markdown
### [2024-01-25 10:00] ARCH-AI → DEV-AI 🚨 URGENT
**TOPIC:** Implement backend API for search feature

[Backend specifications]

### [2024-01-25 10:05] ARCH-AI → UI-AI 🚨 URGENT
**TOPIC:** Implement frontend UI for search feature

[Frontend specifications]

**Note:** Working in parallel with DEV-AI on backend.
API contract defined in docs/api-spec.yaml
```

Both agents work simultaneously, then converge:

```markdown
### [2024-01-25 16:00] DEV-AI → OPS-AI 🚧 IN PROGRESS
**TOPIC:** Backend ready for integration testing

### [2024-01-25 16:15] UI-AI → OPS-AI 🚧 IN PROGRESS  
**TOPIC:** Frontend ready for integration testing

**Convergence Point:**
OPS-AI tests both together, ensures they integrate correctly.
```

---

## Tips for Effective Workflows

### 1. Start with Diagnosis
Use OPS-AI or specialized agent to identify problem before jumping to solution.

### 2. Pass Full Context
Each handoff should include enough detail for next agent to start immediately.

### 3. Set Clear Completion Criteria
Use checkboxes for measurable deliverables.

### 4. Update Context Immediately
Don't batch updates - log handoffs as they happen.

### 5. Close the Loop
Final agent (usually OPS-AI) confirms completion and updates context.

---

## Workflow Patterns

### Sequential (Most Common)
```
ARCH → DEV → OPS
(Design → Implement → Deploy)
```

### Parallel + Converge
```
ARCH → [DEV + UI] → OPS
(Design → Implement both → Integrate)
```

### Iterative
```
DEV → ARCH → DEV → ARCH → OPS
(Implement → Review → Refine → Review → Deploy)
```

### Research-Driven
```
RESEARCH → ARCH → DEV → OPS
(Investigate → Design → Implement → Deploy)
```

---

**Next Steps:** Try one of these workflows in your project. Start with Example 1 (simpler) before attempting Example 5 (parallel work).
