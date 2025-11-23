# Agent Handoff Entry Template

**⚠️ AGENTS: Fill out this template and ADD IT YOURSELF to the TOP of HANDOFF LOG section in AGENT_CONTEXT_HANDOFF.md**

**How to add:**
1. Open `AGENT_CONTEXT_HANDOFF.md`
2. Find: `## 📝 HANDOFF LOG (Reverse Chronological - Most Recent First)`
3. Add your entry RIGHT AFTER that heading (before any existing entries)
4. Save the file
5. Tell the project lead what CURRENT CONTEXT sections to update

---

```markdown
### [YYYY-MM-DD HH:MM] YOUR-AGENT-NAME → NEXT-AGENT-NAME 🚨 STATUS
**TOPIC:** One-line description of what this handoff is about

**Context:**
2-3 sentences explaining what you were working on and why this handoff is needed.

**What I've Done:**
- ✅ Specific, measurable outcome 1 (include file paths if relevant)
- ✅ Specific, measurable outcome 2
- ✅ Specific, measurable outcome 3

**What I Need From You:**
1. **Clear request 1:**
   - Specific details about what needs to be done
   - Any constraints or requirements
   
2. **Clear request 2:**
   - More specific details
   - Expected deliverables

**Constraints:**
- Technical constraint 1
- Time constraint 2
- Resource constraint 3

**Handoff Complete When:**
- [ ] Measurable deliverable 1
- [ ] Measurable deliverable 2
- [ ] Measurable deliverable 3
- [ ] Optional: Additional items

**Timeline:** [URGENT/2-3 hours/1 day/1 week/etc.]

**Key Files:**
- `path/to/file1.ext` - Description
- `path/to/file2.ext` - Description

---

**✅ COMPLETED BY [AGENT-NAME] on [YYYY-MM-DD HH:MM]**  
OR  
**🚧 IN PROGRESS - [AGENT-NAME] working on it**
```

---

## Status Indicators (Use ONE per handoff):

- **🚨 URGENT** - Blocks critical path, needs immediate attention
- **🚧 IN PROGRESS** - Actively being worked on
- **✅ COMPLETED** - Finished, timestamp added
- **📦 ARCHIVED** - Old/historical, moved to archive section

---

## After Adding Your Entry:

Tell Project Lead:

```
📝 **I've updated AGENT_CONTEXT_HANDOFF.md with my handoff entry at the top of HANDOFF LOG.**

**Project Lead: Please update these sections in AGENT_CONTEXT_HANDOFF.md:**

1. **Recent Decisions:**
   - Add: "YYYY-MM-DD - [Your decision] (By: YOUR-NAME)"
   - Keep only last 4 entries

2. **Active Blockers:**
   - [Add/Remove/Change: what changed]

3. **Key Files Modified Today:**
   - Add: `path/to/file1.ext` - [description]
   - Add: `path/to/file2.ext` - [description]

4. **Last Updated:**
   - Change to: YYYY-MM-DD (today's date)

5. **PENDING HANDOFFS:**
   - Add: "NEXT-AGENT → TARGET: [task]"
   OR
   - Remove: "[Completed item]"

Then run: `python3 scripts/validate_handoff.py`
```

---

## Examples:

### Good Example:
```markdown
### [2025-11-07 15:00] ARCH-AI → DEV-AI 🚨 URGENT
**TOPIC:** Implement Authentication Service

**Context:**
User authentication is the critical path blocker for beta launch. Security requirements documented in ADR-005. Need implementation to unblock frontend team.

**What I've Done:**
- ✅ Defined auth architecture in ADR-005
- ✅ Created API specification (OpenAPI 3.0)
- ✅ Set up database schema for user accounts
- ✅ Defined 6 files to implement (~800 LOC estimated)

**What I Need From You:**
1. **Implement JWT Authentication:**
   - Create `auth/services/AuthService.ts`
   - JWT token generation and validation
   - Password hashing with bcrypt
   
2. **Implement Session Management:**
   - Create `auth/middleware/SessionMiddleware.ts`
   - Redis session store integration
   - Token refresh logic

**Constraints:**
- Use existing database connection pool
- Follow repository pattern established in codebase
- Must support token refresh within 15min of expiry
- Password requirements: min 12 chars, special chars required

**Handoff Complete When:**
- [ ] All 6 auth files implemented
- [ ] Unit tests pass (>80% coverage)
- [ ] Integration test: login → get token → access protected route
- [ ] Documentation: setup guide + API examples

**Timeline:** 1 day (blocks beta launch)

**Key Files:**
- `docs/adr/ADR-005-authentication.md` - Architecture decisions
- `api/openapi.yaml` - API specification
- `database/schema.sql` - Database schema
```

### Bad Example (Don't Do This):
```markdown
### Auth stuff
I did some work on authentication. Need you to finish it.

- Did architecture
- Made some files

Please implement the rest. Thanks!
```

**Why this is bad:**
- ❌ No date/time
- ❌ No agent names
- ❌ No status indicator
- ❌ Vague "some work"
- ❌ No clear deliverables
- ❌ No context or constraints
- ❌ Impossible to verify completion
