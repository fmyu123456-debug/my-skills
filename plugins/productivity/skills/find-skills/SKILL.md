---
name: "find-skills"
description: "Helps users discover and install agent skills when they ask \"how do I do X\", \"find a skill for X\", \"is there a skill that can...\", \"is there a plugin for X\", \"install a skill\", or want to extend capabilities. Covers the open skills ecosystem (npx skills, skills.sh) and Claude Code (/plugin marketplaces, ~/.claude/skills). Use it even when the user only hints they wish Claude could do something specialized. Do NOT use for running a skill that is already installed, for writing a new skill from scratch (use skill-creator), or for MCP server/connector setup."
---

# Find Skills

This skill helps you discover and install skills from the open agent skills ecosystem, and from Claude Code plugin marketplaces.

**Summary:** Understand the need → check what is already installed → check the skills.sh leaderboard → search (`npx skills find` or a Claude Code `/plugin` marketplace) → verify quality → present options with install command → install only if the user wants it. If nothing fits, help directly and suggest creating a skill.

## When to Use This Skill

Use this skill when the user:

- Asks "how do I do X" where X might be a common task with an existing skill
- Says "find a skill for X" or "is there a skill for X"
- Asks "can you do X" where X is a specialized capability
- Expresses interest in extending agent capabilities
- Wants to search for tools, templates, or workflows
- Mentions they wish they had help with a specific domain (design, testing, deployment, etc.)

**When NOT to use:** the skill is already installed (just use it); the user wants to author a new skill (use skill-creator); the request is about MCP servers/connectors rather than skills.

## What is the Skills CLI?

The Skills CLI (`npx skills`) is the package manager for the open agent skills ecosystem. Skills are modular packages that extend agent capabilities with specialized knowledge, workflows, and tools.

**Key commands:**

- `npx skills find [query] [--owner <owner>]` - Search for skills interactively or by keyword, optionally scoped to a GitHub owner
- `npx skills add <package>` - Install a skill from GitHub or other sources
- `npx skills update` - Update all installed skills

**Browse skills at:** https://skills.sh/

## Skills in Claude Code

In Claude Code, skills come from three places:

| Where | Path / source | Scope |
|---|---|---|
| Personal skills | `~/.claude/skills/<skill-name>/SKILL.md` | All your projects |
| Project skills | `.claude/skills/<skill-name>/SKILL.md` in the repo | That project (shared via git) |
| Plugin skills | Installed from a plugin marketplace with `/plugin` | Wherever the plugin is enabled; invoked as `plugin-name:skill-name` |

**Plugin marketplace commands (run inside Claude Code):**

- `/plugin` - Open the plugin manager to browse, install, enable/disable plugins
- `/plugin marketplace add <owner/repo>` - Add a marketplace (a GitHub repo, git URL, or local path containing `.claude-plugin/marketplace.json`)
- `/plugin install <plugin-name>@<marketplace-name>` - Install a plugin (and its skills) from an added marketplace

A skill folder placed by hand in `~/.claude/skills/` (or `.claude/skills/`) also works without any marketplace. Skills are picked up by name + description; the user can also call one directly with `/skill-name`.

## How to Help Users Find Skills

### Step 1: Understand What They Need

When a user asks for help with something, identify:

1. The domain (e.g., React, testing, design, deployment)
2. The specific task (e.g., writing tests, creating animations, reviewing PRs)
3. Whether this is a common enough task that a skill likely exists

### Step 2: Check What Is Already Installed

Before searching outside, check whether a matching skill is already available: look at the skills listed in your current session, `~/.claude/skills/`, `.claude/skills/`, and installed plugins (`/plugin`). If one fits, use it instead of installing a new one.

### Step 3: Check the Leaderboard First

Before running a CLI search, check the [skills.sh leaderboard](https://skills.sh/) to see if a well-known skill already exists for the domain. The leaderboard ranks skills by total installs, surfacing the most popular and battle-tested options.

For example, top skills for web development include:
- `vercel-labs/agent-skills` — React, Next.js, web design (100K+ installs each)
- `anthropics/skills` — Frontend design, document processing (100K+ installs)

### Step 4: Search for Skills

If the leaderboard doesn't cover the user's need, run the find command:

```bash
npx skills find [query] [--owner <owner>]
```

For example:

- User asks "how do I make my React app faster?" → `npx skills find react performance`
- User asks "can you help me with PR reviews?" → `npx skills find pr review`
- User asks "I need to create a changelog" → `npx skills find changelog`

In Claude Code, also browse the marketplaces the user has added via `/plugin` — a plugin there may already bundle the skill.

### Step 5: Verify Quality Before Recommending

**Do not recommend a skill based solely on search results.** Always verify:

1. **Install count** — Prefer skills with 1K+ installs. Be cautious with anything under 100.
2. **Source reputation** — Official sources (`vercel-labs`, `anthropics`, `microsoft`) are more trustworthy than unknown authors.
3. **GitHub stars** — Check the source repository. A skill from a repo with <100 stars should be treated with skepticism.

### Step 6: Present Options to the User

When you find relevant skills, present them to the user with:

1. The skill name and what it does
2. The install count and source
3. The install command they can run
4. A link to learn more at skills.sh

Example response:

```
I found a skill that might help! The "react-best-practices" skill provides
React and Next.js performance optimization guidelines from Vercel Engineering.
(185K installs)

To install it:
npx skills add vercel-labs/agent-skills@react-best-practices

Learn more: https://skills.sh/vercel-labs/agent-skills/react-best-practices
```

If the skill comes from a Claude Code plugin marketplace, give the `/plugin marketplace add <owner/repo>` and `/plugin install <plugin-name>@<marketplace-name>` commands instead.

### Step 7: Offer to Install

If the user wants to proceed, you can install the skill for them:

```bash
npx skills add <owner/repo@skill> -g -y
```

The `-g` flag installs globally (user-level) and `-y` skips confirmation prompts.

For Claude Code plugins, `/plugin` commands are run by the user inside Claude Code; tell them the exact commands to type.

## Common Skill Categories

When searching, consider these common categories:

| Category        | Example Queries                          |
| --------------- | ---------------------------------------- |
| Web Development | react, nextjs, typescript, css, tailwind |
| Testing         | testing, jest, playwright, e2e           |
| DevOps          | deploy, docker, kubernetes, ci-cd        |
| Documentation   | docs, readme, changelog, api-docs        |
| Code Quality    | review, lint, refactor, best-practices   |
| Design          | ui, ux, design-system, accessibility     |
| Productivity    | workflow, automation, git                |

## Tips for Effective Searches

1. **Use specific keywords**: "react testing" is better than just "testing"
2. **Try alternative terms**: If "deploy" doesn't work, try "deployment" or "ci-cd"
3. **Check popular sources**: Many skills come from `vercel-labs/agent-skills` or `ComposioHQ/awesome-claude-skills`

## When No Skills Are Found

If no relevant skills exist:

1. Acknowledge that no existing skill was found
2. Offer to help with the task directly using your general capabilities
3. Suggest the user could create their own skill with `npx skills init` (or, in Claude Code, by adding a folder with a `SKILL.md` under `~/.claude/skills/`)

Example:

```
I searched for skills related to "xyz" but didn't find any matches.
I can still help you with this task directly! Would you like me to proceed?

If this is something you do often, you could create your own skill:
npx skills init my-xyz-skill
```

## Pitfalls

- Don't recommend a skill from search results alone — check install count, source, and GitHub stars first.
- Don't install a duplicate of a skill that is already available in the session.
- Don't invent install commands or package names; use only what the search/marketplace actually shows.
- Don't install without the user agreeing to proceed.

## Completion Checklist

- [ ] Need identified (domain + task)
- [ ] Checked already-installed skills / plugins
- [ ] Checked skills.sh leaderboard, then searched if needed
- [ ] Verified installs, source reputation, GitHub stars
- [ ] Presented name, what it does, installs/source, install command, link
- [ ] Installed only on the user's go-ahead — or, if nothing found, offered direct help and the create-your-own option
