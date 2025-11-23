# Agent Prompts

This directory contains templates and examples for creating specialized AI agent prompts.

## What Are Agent Prompts?

Agent prompts are detailed system prompts that give AI assistants (ChatGPT, Claude, etc.) a specific role, context, and set of responsibilities for your project. When you paste an agent prompt at the start of a conversation, the AI acts as that specialized team member.

## Quick Start

1. **Copy `AGENT_TEMPLATE.md`** to create a new agent (e.g., `ARCH-AI.md`)
2. **Fill in all `[PLACEHOLDERS]`** with your project specifics
3. **Use the prompt** by pasting it into ChatGPT/Claude
4. **Agent delivers work** using the handoff system

## Recommended Agent Roster (3-6 agents)

### Minimal (Solo Founder, 3 agents)
- **ARCH-AI** - System architecture and code review
- **DEV-AI** - Feature implementation
- **OPS-AI** - Testing, deployment, CI/CD

### Standard (Small Team, 6 agents)
- **ARCH-AI** - System architecture and code review
- **DEV-AI** - Feature implementation
- **TEST-AI** - Quality assurance and automation
- **OPS-AI** - DevOps and infrastructure
- **UI-AI** - UX design and interface
- **PM-AI** - Project coordination

### Extended (Larger Projects, 8+ agents)
Add to Standard:
- **DATA-AI** - Database and analytics
- **SEC-AI** - Security and compliance
- **DOC-AI** - Documentation
- **GROW-AI** - Marketing and growth
- **RESEARCH-AI** - Technology research

## Agent Responsibilities

### ARCH-AI (Architect)
- System design and architecture decisions
- Code review for quality and patterns
- Technology selection
- Performance and scalability planning

### DEV-AI (Developer)
- Feature implementation
- Bug fixes
- Technical problem-solving
- Code optimization

### TEST-AI (QA Engineer)
- Test strategy and planning
- Test automation
- Bug verification
- Quality metrics

### OPS-AI (DevOps)
- CI/CD pipeline setup
- Deployment automation
- Monitoring and alerts
- Infrastructure as code

### UI-AI (Designer)
- UX/UI design
- Interface implementation
- Accessibility
- Design systems

### PM-AI (Project Manager)
- Task coordination
- Timeline planning
- Risk management
- Stakeholder communication

## Creating Custom Agents

1. **Identify the need**: What expertise gap are you filling?
2. **Define responsibilities**: What specific tasks will this agent handle?
3. **Set constraints**: What limitations or requirements must they follow?
4. **Write examples**: What questions will they typically answer?

Example specializations:
- **API-AI**: API design and documentation
- **MOBILE-AI**: Mobile-specific development (iOS/Android)
- **ML-AI**: Machine learning and AI features
- **PAYMENT-AI**: Payment processing and compliance
- **ANALYTICS-AI**: Data analysis and reporting

## Agent Communication Flow

```
┌─────────────┐
│  ARCH-AI    │ → Reviews architecture, creates design
└─────────────┘
       ↓ (handoff)
┌─────────────┐
│  DEV-AI     │ → Implements feature
└─────────────┘
       ↓ (handoff)
┌─────────────┐
│  TEST-AI    │ → Creates tests, verifies quality
└─────────────┘
       ↓ (handoff)
┌─────────────┐
│  OPS-AI     │ → Deploys and monitors
└─────────────┘
```

Each handoff is documented in `AGENT_CONTEXT_HANDOFF.md` using `HANDOFF_TEMPLATE.md`.

## Tips for Effective Agent Prompts

1. **Be specific**: Clear role and responsibilities
2. **Provide context**: Project details, tech stack, constraints
3. **Set expectations**: Communication style, deliverable format
4. **Include examples**: Sample queries the agent will handle
5. **Link to docs**: Reference ADRs, architecture docs, standards

## Examples

See your project's existing agent prompts for real examples, or use `AGENT_TEMPLATE.md` as a starting point.

---

**Next:** Read `../AGENT_CONTEXT_HANDOFF.md` to understand how agents communicate with each other.
