# Best Practices for Multi-Agent Orchestration

This guide contains proven patterns and tips for effective AI agent coordination.

---

## 🎯 General Principles

### 1. Start Small, Scale Up
- **Week 1:** Use 2-3 agents (ARCH, DEV, OPS)
- **Week 2-4:** Add specialized agents as needed
- **Don't create agents you won't use regularly**

### 2. Keep Handoffs Specific
**Bad:**
```markdown
Did some work on authentication. Please continue.
```

**Good:**
```markdown
### [2024-01-15 14:30] ARCH-AI → DEV-AI 🚨 URGENT
**TOPIC:** Implement JWT Authentication

**What I've Done:**
- ✅ Designed auth architecture (docs/auth-design.md)
- ✅ Created database schema (5 tables)
- ✅ Defined 8 API endpoints in OpenAPI spec

**What I Need:**
1. Implement AuthService.js with JWT generation
2. Create 8 API routes per spec
3. Add unit tests (target >80% coverage)

**Definition of Done:**
- [ ] All endpoints return correct status codes
- [ ] Tests pass
- [ ] Postman collection works end-to-end
```

### 3. Update CURRENT CONTEXT Daily
- First thing in morning: Set today's goal
- Throughout day: Add key decisions
- End of day: Update Last Updated timestamp

### 4. Archive Regularly
- Move handoffs >7 days old to ARCHIVED section
- Keep only last 5-7 active handoffs visible
- Prevents document from becoming overwhelming

---

## 📝 Handoff Quality Checklist

Every handoff should have:

- [ ] **Timestamp** - [YYYY-MM-DD HH:MM]
- [ ] **FROM → TO** - Clear agent names
- [ ] **Status Indicator** - 🚨 🚧 ✅ 📦
- [ ] **Context** - Why this work is needed (2-3 sentences)
- [ ] **What's Done** - Specific, measurable outcomes
- [ ] **What's Needed** - Clear requests with details
- [ ] **Constraints** - Technical, time, resource limitations
- [ ] **Definition of Done** - Checkboxes for completion
- [ ] **Timeline** - URGENT/hours/days/week
- [ ] **Key Files** - Relevant paths with descriptions

---

## 🤖 Agent-Specific Tips

### ARCH-AI (Architect)
**Use for:**
- System design decisions
- Code architecture reviews
- Technology selection
- Performance optimization planning

**Don't use for:**
- Writing implementation code (use DEV-AI)
- Testing strategies (use TEST-AI)
- Deployment (use OPS-AI)

**Best practices:**
- Always provide tech stack context
- Link to existing architecture docs
- Ask for trade-off analysis
- Request code examples for patterns

### DEV-AI (Developer)
**Use for:**
- Feature implementation
- Bug fixes
- Code optimization
- Algorithm design

**Don't use for:**
- Architecture decisions (use ARCH-AI)
- Infrastructure setup (use OPS-AI)
- UX design (use UI-AI)

**Best practices:**
- Provide ARCH-AI's design first
- Include relevant code snippets for context
- Specify coding standards
- Request tests alongside implementation

### OPS-AI (DevOps)
**Use for:**
- CI/CD pipeline setup
- Deployment automation
- Monitoring and alerting
- Infrastructure as code

**Don't use for:**
- Application code (use DEV-AI)
- Database schema (use ARCH-AI or DATA-AI)

**Best practices:**
- Specify cloud provider constraints
- Include budget limitations
- Request rollback strategies
- Ask for monitoring/alerting setup

### UI-AI (Designer)
**Use for:**
- UX flow design
- Component architecture
- Accessibility
- Visual design systems

**Don't use for:**
- Backend API design (use ARCH-AI)
- Business logic (use DEV-AI)

**Best practices:**
- Provide user personas
- Include brand guidelines
- Specify device targets
- Request design system components

---

## 🔄 Workflow Patterns

### Pattern 1: Sequential (Most Common)
```
ARCH-AI → DEV-AI → TEST-AI → OPS-AI
(Design → Implement → Test → Deploy)
```

**When to use:** Standard feature development

### Pattern 2: Parallel + Converge
```
ARCH-AI → [DEV-AI + UI-AI] → TEST-AI → OPS-AI
          (Both work in parallel, then converge)
```

**When to use:** Frontend + backend developed simultaneously

### Pattern 3: Iterative Review
```
DEV-AI → ARCH-AI → DEV-AI → ARCH-AI → TEST-AI
(Implement → Review → Refine → Review → Test)
```

**When to use:** Complex features needing multiple review cycles

### Pattern 4: Research-Driven
```
RESEARCH-AI → ARCH-AI → DEV-AI → OPS-AI
(Investigate → Design → Implement → Deploy)
```

**When to use:** New technology or unknown domain

---

## ⏰ Time Management

### Daily Rhythm (15 min coordination overhead)

**Morning (5 min):**
```markdown
1. Open AGENT_CONTEXT_HANDOFF.md
2. Check PENDING HANDOFFS - what's next?
3. Update CURRENT CONTEXT with today's goal
4. Note any new ACTIVE BLOCKERS
```

**Throughout Day:**
- Work with 1-2 agents
- Log handoffs immediately (don't batch)
- Update decisions as they happen

**Evening (5 min):**
```markdown
1. Mark completed handoffs ✅
2. Update Last Updated timestamp
3. Run validation (optional):
   python3 scripts/validate_handoff.py
```

**Weekly (15 min):**
```markdown
1. Archive handoffs >7 days old
2. Review Recent Decisions - any outdated?
3. Clean KNOWLEDGE SHARED section
4. Plan next week's priorities
```

---

## 🚫 Common Pitfalls

### 1. Vague Handoffs
**Problem:** "Work on the database stuff"
**Solution:** Be specific - which tables, what operations, clear completion criteria

### 2. Skipping Context
**Problem:** Agent gives generic advice unrelated to your project
**Solution:** Always paste CURRENT CONTEXT section when starting conversations

### 3. Too Many Agents
**Problem:** 10 agents, constant context-switching, nothing gets done
**Solution:** Start with 3, add more only when clear need emerges

### 4. Not Updating CURRENT CONTEXT
**Problem:** Agents work on wrong priorities
**Solution:** Update "Today's Primary Goal" every morning

### 5. Losing Handoffs
**Problem:** Agent provides handoff in chat, you forget to log it
**Solution:** Immediately copy handoff to AGENT_CONTEXT_HANDOFF.md before closing chat

### 6. No Definition of Done
**Problem:** Unclear when handoff is complete
**Solution:** Always include checkboxes for measurable deliverables

---

## 💡 Pro Tips

### Tip 1: Use ADRs for Big Decisions
When agents recommend major changes (new database, architecture pivot, etc.), document as Architecture Decision Record:

```markdown
# ADR-005: Switch from MongoDB to PostgreSQL

**Date:** 2024-01-15
**Status:** Accepted
**Decided by:** ARCH-AI + DATA-AI

**Context:**
MongoDB performance degrading at 100K users...

**Decision:**
Migrate to PostgreSQL 15...

**Consequences:**
+ Better query performance
+ ACID guarantees
- Migration effort (2 weeks)
- Team learning curve
```

Link ADR in handoff: "See ADR-005 for rationale"

### Tip 2: Create Agent Conversation Snippets
Save common prompts:

```markdown
# Quick Context Injection
Hey [AGENT-NAME],

Continuing from: [Last handoff topic]

**Current Context:**
[Paste CURRENT CONTEXT section]

**What I need:**
[Your specific request]
```

### Tip 3: Batch Similar Work
Instead of:
- ARCH-AI designs feature A
- DEV-AI implements A
- ARCH-AI designs feature B
- DEV-AI implements B

Do:
- ARCH-AI designs features A, B, C (one session)
- DEV-AI implements A, B, C (fewer context switches)

### Tip 4: Use Status Indicators Consistently
- 🚨 **URGENT** - Blocks critical path
- 🚧 **IN PROGRESS** - Currently being worked
- ✅ **COMPLETED** - Done and verified
- 📦 **ARCHIVED** - Historical reference

### Tip 5: Link Everything
In handoffs, always link to:
- Relevant code files
- Design documents
- PRs/commits
- Issues/tickets
- ADRs

Makes it easy to find context later.

---

## 📊 Measuring Success

### Healthy Metrics
- **Handoffs logged:** 3-5 per day
- **Coordination time:** <20 min/day
- **Context switches:** <4 agents/day
- **Handoff completion rate:** >80%
- **Recent Decisions count:** 3-4 (not 0, not 10)

### Warning Signs
- ⚠️ Handoffs missing context
- ⚠️ CURRENT CONTEXT not updated in >3 days
- ⚠️ >10 pending handoffs (bottleneck)
- ⚠️ Same blocker for >1 week
- ⚠️ Agents giving generic/unhelpful responses

---

## 🎓 Learning Resources

### Recommended Reading
- **Architecture Decision Records:** https://adr.github.io/
- **Agile Handoffs:** https://www.agilealliance.org/
- **Knowledge Management:** Zettelkasten method
- **Systems Thinking:** "Thinking in Systems" by Donella Meadows

---

## 🔧 Customization Ideas

### For Teams
- Add team member names to handoffs
- Create team-specific agents (Frontend-Team-AI, Backend-Team-AI)
- Use PENDING HANDOFFS for sprint planning

### For Solo Founders
- Combine agents (ARCH+DEV-AI for small projects)
- Use daily standups with 3 agents max
- Focus on shipping, not perfect process

### For Enterprises
- Separate handoff docs per team
- Cross-team handoffs via API integration
- Automated validation in CI/CD

---

**Questions or suggestions? Open an issue on GitHub!**
