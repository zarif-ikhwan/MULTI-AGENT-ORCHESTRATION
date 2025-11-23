# MULTI-AGENT-ORCHESTRATION

> **Coordinate multiple AI agents to build software faster - without losing context between conversations.**

A lean, proven system for solo founders and small teams to orchestrate ChatGPT/Claude as specialized team members through structured handoffs and shared context.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🎯 What is This?

Instead of treating each AI conversation as a silo, this system enables AI agents to "communicate" by writing decisions and handoffs to a shared document. Each agent has a specialized role (architect, developer, QA, etc.) and passes work to the next agent with full context.

**Result:** Build complex software with AI assistance while maintaining coherence across conversations, decisions, and implementations.

---

## ⚡ Quick Start (5 Minutes)

### 1. Copy Templates to Your Project

```bash
# Copy the handoff system to your project
cp -r templates/AGENT_CONTEXT_HANDOFF.md ./
cp -r templates/HANDOFF_TEMPLATE.md ./
cp -r scripts/ ./
```

### 2. Create Your First Agent

```bash
# Copy agent template
cp templates/agent-prompts/AGENT_TEMPLATE.md ./ARCH-AI.md

# Edit ARCH-AI.md - fill in your project details
# Then paste it into ChatGPT/Claude to create your architect
```

### 3. Start Working

```markdown
Hey ARCH-AI,

I need help designing the authentication system. Here's the context:

**Project:** [Your app name]
**Tech stack:** [Your technologies]
**What I need:** Architecture for JWT authentication

[Agent responds with recommendations]
```

### 4. Agent Delivers Work

The agent will fill out a handoff using `HANDOFF_TEMPLATE.md` and tell you to add it to `AGENT_CONTEXT_HANDOFF.md`.

**That's it!** You now have coordinated AI assistance.

---

## 📖 Why Use This?

### Before (The Problem)
- ❌ Re-explaining context in every new AI chat
- ❌ Decisions scattered across conversations
- ❌ No way to pass work between specialized agents
- ❌ Losing track of what was decided and why

### After (The Solution)
- ✅ All agents read shared context document
- ✅ Decisions logged with timestamps and rationale
- ✅ Work flows smoothly between agents via handoffs
- ✅ Complete history of who did what and why

---

## 🏗️ How It Works

```
┌─────────────────────────────────────────┐
│  1. ARCH-AI designs system              │
│     └─ Logs decision + handoff          │
└─────────────────────────────────────────┘
                ↓
┌─────────────────────────────────────────┐
│  2. DEV-AI reads handoff                │
│     └─ Implements feature               │
│     └─ Logs completion + handoff        │
└─────────────────────────────────────────┘
                ↓
┌─────────────────────────────────────────┐
│  3. TEST-AI reads handoff               │
│     └─ Creates tests                    │
│     └─ Logs completion + handoff        │
└─────────────────────────────────────────┘
                ↓
┌─────────────────────────────────────────┐
│  4. OPS-AI reads handoff                │
│     └─ Deploys to production            │
│     └─ Logs completion                  │
└─────────────────────────────────────────┘
```

**Every handoff is documented in `AGENT_CONTEXT_HANDOFF.md` with:**
- Who passed work to whom
- What was completed
- What needs to be done next
- Clear definition of "done"
- Relevant files and links

---

## 📦 What's Included

```
MULTI-AGENT-ORCHESTRATION/
├── README.md                          # You are here
├── QUICKSTART.md                      # 10-minute tutorial
├── templates/
│   ├── AGENT_CONTEXT_HANDOFF.md      # Shared context document (daily working file)
│   ├── HANDOFF_TEMPLATE.md           # Template for agent deliveries
│   ├── agent-prompts/
│   │   ├── AGENT_TEMPLATE.md         # Create custom agents
│   │   └── README.md                 # Agent creation guide
│   ├── daily/
│   │   └── standup_template.md       # Daily coordination
│   └── weekly/
│       └── review_template.md        # Weekly review
├── scripts/
│   ├── validate_handoff.py           # Validate document structure
│   └── pre-commit-handoff-check.sh   # Git hook (optional)
└── docs/
    ├── QUICKSTART.md                 # Getting started guide
    ├── WORKFLOW_EXAMPLES.md          # Real-world examples
    └── BEST_PRACTICES.md             # Tips and patterns
```

---

## 🎭 Recommended Agent Roster

### Minimal Setup (3 agents for solo founders)
- **ARCH-AI** - System design, code review, architecture
- **DEV-AI** - Feature implementation, bug fixes
- **OPS-AI** - Testing, CI/CD, deployment

### Standard Setup (6 agents)
- **ARCH-AI** - System architecture
- **DEV-AI** - Implementation
- **TEST-AI** - Quality assurance
- **OPS-AI** - DevOps
- **UI-AI** - Design & UX
- **PM-AI** - Coordination

### Custom Agents
Create any specialized agents you need:
- DATA-AI (databases, analytics)
- SEC-AI (security, compliance)
- DOC-AI (documentation)
- ML-AI (machine learning)
- API-AI (API design)

---

## 🔄 Daily Workflow

### Morning (5 min)
1. Open `AGENT_CONTEXT_HANDOFF.md`
2. Review PENDING HANDOFFS
3. Check ACTIVE BLOCKERS
4. Update CURRENT CONTEXT for today's goal

### During Work (Throughout day)
1. Start conversation with agent (paste their prompt)
2. Provide context from `AGENT_CONTEXT_HANDOFF.md`
3. Agent completes work and provides handoff
4. Add handoff to top of HANDOFF LOG
5. Update CURRENT CONTEXT section

### Evening (5 min)
1. Mark completed handoffs as ✅ COMPLETED
2. Update **Last Updated** timestamp
3. Run `python3 scripts/validate_handoff.py` (optional)

**Total coordination overhead: ~15 minutes/day**

---

## 📊 Real Results

This system was used to build a production Android app with AI features:

- **32 tests implemented** (voice + RAG + integration)
- **100% test pass rate** maintained
- **6 agents coordinated** (ARCH, DEV, LAB, OPS, UI, GROW)
- **8 ADRs documented** (architecture decisions)
- **<60 min/day coordination** overhead
- **Zero context lost** between conversations

---

## 🚀 Getting Started

### Option A: Quick Start (5 minutes)
```bash
# 1. Copy core files to your project
cp templates/AGENT_CONTEXT_HANDOFF.md ./
cp templates/HANDOFF_TEMPLATE.md ./

# 2. Create your first agent
cp templates/agent-prompts/AGENT_TEMPLATE.md ./ARCH-AI.md
# Edit ARCH-AI.md with your project details

# 3. Start using it
# Paste ARCH-AI.md into ChatGPT → work → get handoff → log it
```

### Option B: Full Setup (20 minutes)
Read `docs/QUICKSTART.md` for detailed walkthrough with examples.

---

## 🛠️ Advanced Features

### Automated Validation
```bash
# Validate handoff document structure
python3 scripts/validate_handoff.py

# Install pre-commit hook (optional)
cp scripts/pre-commit-handoff-check.sh .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

### Architecture Decision Records (ADRs)
Document important decisions that affect architecture, cost, or UX:

```markdown
# ADR-001: Use PostgreSQL for Production Database

**Date:** 2024-01-15
**Status:** Accepted

**Context:** Need reliable ACID database for user data

**Decision:** Use PostgreSQL 15 on AWS RDS

**Consequences:** 
- Mature, reliable, well-supported
- Higher cost than MongoDB Atlas
- Easier to hire talent familiar with SQL
```

Link ADRs from handoffs to preserve decision rationale.

---

## 📚 Documentation

- **[QUICKSTART.md](docs/QUICKSTART.md)** - Complete getting started guide
- **[WORKFLOW_EXAMPLES.md](docs/WORKFLOW_EXAMPLES.md)** - Real handoff examples
- **[BEST_PRACTICES.md](docs/BEST_PRACTICES.md)** - Tips for effective coordination
- **[Agent Prompts Guide](templates/agent-prompts/README.md)** - Creating custom agents

---

## 🤝 Contributing

Contributions welcome! This system is actively used in production. If you find improvements or have suggestions:

1. Fork the repository
2. Create a feature branch
3. Submit a pull request

---

## 📜 License

MIT License - see [LICENSE](LICENSE) file for details.

---

## 🙏 Credits

Developed by [Zarif Ikhwan](https://github.com/zarif-ikhwan) while building the ARM-MOUNTED AI ASSISTANT project as a solo founder with AI agents as team members.

**Inspired by:**
- Architecture Decision Records (ADRs)
- Agile handoff practices
- Knowledge management systems
- The need for better AI collaboration tools

---

## 💬 Questions?

- **Issues:** [GitHub Issues](https://github.com/zarif-ikhwan/MULTI-AGENT-ORCHESTRATION/issues)
- **Discussions:** [GitHub Discussions](https://github.com/zarif-ikhwan/MULTI-AGENT-ORCHESTRATION/discussions)

---

## 🌟 Show Your Support

If this system helps you build software faster with AI, give it a ⭐ on GitHub!

---

**Built with 🤖 by humans orchestrating AI agents.**
