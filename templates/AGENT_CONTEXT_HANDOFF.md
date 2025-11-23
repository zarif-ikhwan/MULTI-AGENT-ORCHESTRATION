# 🔄 Agent Context & Handoff System

**Purpose:** Enable AI agents to communicate context, decisions, and work-in-progress to each other without losing information in siloed conversations.

**Last Updated:** YYYY-MM-DD

---

## 📋 CURRENT CONTEXT (Update this section throughout the day)

### Active Work Stream
**What we're building:** [Brief description of current feature/project]  
**Current Phase:** [e.g., Stage 1 - MVP, Week 3 - Integration Phase]  
**Today's Primary Goal:** [One sentence - what must be done today]

### Recent Decisions (Last 4)
1. **YYYY-MM-DD HH:MM** - [Decision description] (By: AGENT-NAME)
2. **YYYY-MM-DD HH:MM** - [Decision description] (By: AGENT-NAME)
3. **YYYY-MM-DD HH:MM** - [Decision description] (By: AGENT-NAME)
4. **YYYY-MM-DD HH:MM** - [Decision description] (By: AGENT-NAME)

### Active Blockers
- **[BLOCKER NAME]** - [Brief description, who's addressing it]
- **[BLOCKER NAME]** - [Brief description, who's addressing it]

### Key Files Modified Today
- `path/to/file1.ext` - [What changed and why]
- `path/to/file2.ext` - [What changed and why]

---

## 🤝 AGENT HANDOFFS (Use these for passing work)

### Template: Agent A → Agent B

**FROM:** [AGENT-NAME]  
**TO:** [AGENT-NAME]  
**TIME:** [HH:MM]  
**TOPIC:** [Brief subject line]

**Context:**
[2-3 sentences of what you've been working on]

**What I've Done:**
- [Specific outcome 1]
- [Specific outcome 2]
- [Relevant files/code/links]

**What I Need From You:**
- [Specific request 1]
- [Specific request 2]

**Constraints/Considerations:**
- [Important limitation or requirement]
- [Performance/cost/time consideration]

**Handoff Complete When:**
- [ ] [Deliverable 1]
- [ ] [Deliverable 2]

---

## 📝 HANDOFF LOG (Reverse Chronological - Most Recent First)

*Agents: Add your handoffs here using the template above. Most recent entries go at the top.*

---

### [YYYY-MM-DD HH:MM] AGENT-NAME → AGENT-NAME 🚨 STATUS
**TOPIC:** [One-line description]

**Context:**
[Background and why this handoff is needed]

**What I've Done:**
- ✅ [Completed item 1]
- ✅ [Completed item 2]

**What I Need From You:**
1. **[Specific request]:**
   - [Details]
   - [Expected outcome]

**Constraints:**
- [Constraint 1]
- [Constraint 2]

**Handoff Complete When:**
- [ ] [Deliverable 1]
- [ ] [Deliverable 2]

**Timeline:** [URGENT/hours/days]

**Key Files:**
- `path/to/file` - [Description]

---

## 🧠 KNOWLEDGE SHARED (Discoveries, insights, gotchas)

### Technical Discoveries
- **YYYY-MM-DD:** [Discovery] - By AGENT-NAME
  - [Why it matters]
  - [How to use it]

### Process Improvements
- **YYYY-MM-DD:** [Improvement] - By AGENT-NAME
  - [What changed]
  - [Impact]

### Gotchas / Watch Out For
- **[TOPIC]:** [What to watch out for]
  - [When it happens]
  - [How to avoid/fix]

---

## 🎯 PENDING HANDOFFS (Next Actions)

Track work that's queued but not yet started:

- **AGENT-A → AGENT-B:** [Task description] - [Status: Waiting/Ready/Blocked]
- **AGENT-C → AGENT-D:** [Task description] - [Status: Waiting/Ready/Blocked]

---

## ⚠️ CRITICAL RULES FOR AGENTS

### When Receiving Work:
1. ✅ **READ FIRST:** Always read CURRENT CONTEXT section before starting
2. ✅ **CHECK HANDOFFS:** Look for your name in HANDOFF LOG and PENDING HANDOFFS
3. ✅ **UNDERSTAND BLOCKERS:** Check Active Blockers to avoid duplicating work
4. ✅ **ACKNOWLEDGE:** Confirm you understand the handoff before proceeding

### When Completing Work:
1. ✅ **USE TEMPLATE:** Fill out `HANDOFF_TEMPLATE.md` completely
2. ✅ **ADD TO LOG:** Place your entry at the TOP of HANDOFF LOG section
3. ✅ **BE SPECIFIC:** Include file paths, metrics, completion criteria
4. ✅ **UPDATE CONTEXT:** Tell project lead what sections need updating
5. ✅ **STATUS INDICATOR:** Always use one: 🚨 URGENT | 🚧 IN PROGRESS | ✅ COMPLETED | 📦 ARCHIVED

### Quality Standards:
- ❌ **NEVER:** Make vague handoffs ("did some work", "please finish")
- ❌ **NEVER:** Skip the template (consistency is critical)
- ❌ **NEVER:** Assume context - always provide background
- ✅ **ALWAYS:** Include measurable completion criteria
- ✅ **ALWAYS:** Timestamp and sign your work
- ✅ **ALWAYS:** Link to relevant files, PRs, issues, docs

---

## 📖 HOW TO USE THIS DOCUMENT

### For Project Lead:
1. **Keep this file open** in a split pane during work sessions
2. **Before each agent conversation:** Copy CURRENT CONTEXT section to provide context
3. **After agent delivers:** Verify they added handoff to HANDOFF LOG (top)
4. **Update CURRENT CONTEXT:** Per agent's instructions after each handoff
5. **Weekly maintenance:** Archive old handoffs (>7 days), validate with script

### For AI Agents:
1. **On every conversation start:** Read CURRENT CONTEXT section
2. **When completing work:** Fill `HANDOFF_TEMPLATE.md` and add to top of HANDOFF LOG
3. **When handing off:** Be explicit about Definition of Done
4. **Add insights:** Share discoveries in KNOWLEDGE SHARED section
5. **Follow rules:** See ⚠️ CRITICAL RULES FOR AGENTS above

### File Locations:
- **This file:** `AGENT_CONTEXT_HANDOFF.md` (your daily working document)
- **Template:** `HANDOFF_TEMPLATE.md` (copy when creating handoffs)
- **Validator:** `scripts/validate_handoff.py` (run weekly)
- **Pre-commit hook:** `scripts/pre-commit-handoff-check.sh` (optional)

---

## 📦 ARCHIVED HANDOFFS (Completed Work - Reference Only)

*Old handoffs moved here for historical reference. Last 7 days stay in active log.*

### [YYYY-MM-DD] Archive Marker - Week of [Date Range]

---

*End of Active Handoff Log. Add new entries at the TOP of HANDOFF LOG section above.*
