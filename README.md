# Reddit Growth Skill for Claude Code & Claude Desktop

A comprehensive Reddit growth toolkit that helps developers, indie makers, and SaaS founders find the right subreddits, build karma organically, and create value-driven content — all drafted for manual review and posting.

## Features

- **Subreddit Discovery** — Find the most relevant communities for your product
- **Karma Strategy** — Understand what works in each subreddit before engaging
- **Content Drafting** — Generate value-first posts and comments adapted to community culture
- **Rules Analysis** — Deep-dive into community guidelines to avoid bans
- **Multi-agent System** — Orchestrator, researcher, and writer agents working together

## Installation

### Claude Code (CLI)

```bash
# Clone the repository
git clone https://github.com/anthropics/claude-reddit-growth.git

# Navigate to your project
cd your-project

# Copy the skill files
cp -r claude-reddit-growth/.claude/ .claude/
cp -r claude-reddit-growth/reddit-growth/ reddit-growth/

# Start Claude Code — skills are auto-detected
claude
```

### Claude Desktop (ZIP Upload)

1. Download or clone this repository
2. ZIP the `reddit-growth/` folder (which contains `SKILL.md` and Python modules)
3. Open Claude Desktop → Settings → Skills
4. Upload the ZIP file
5. Start a new conversation and use the slash commands

## Usage

### `/reddit-audit [product-name]`

Generate a comprehensive subreddit map for your product, including karma thresholds, content strategies, and a 30-day roadmap.

```
/reddit-audit rankpulse
```

**Output includes:**
- Tiered subreddit map (primary, secondary, tertiary)
- Karma requirements and self-promotion policies per subreddit
- Content strategy per community
- 30-day karma building roadmap
- Content calendar

### `/reddit-karma [subreddit]`

Deep-dive into a specific subreddit's karma mechanics.

```
/reddit-karma shopify
```

**Output includes:**
- What content gets upvoted (and what doesn't)
- Optimal posting times and days
- Comment strategies that earn karma
- Example comments in the subreddit's tone
- Phase-by-phase karma building plan

### `/reddit-post [subreddit] [topic]`

Draft 3 ready-to-review content pieces for a specific subreddit and topic.

```
/reddit-post shopify ai-search-visibility
```

**Output includes:**
- Draft 1: Pure value post (no product mention)
- Draft 2: Discussion starter (transparent product context)
- Draft 3: Comment draft (for existing relevant threads)
- Rules compliance check for each draft
- Posting time recommendation

## Example Output

Here's a preview from a `/reddit-audit rankpulse` run:

| Subreddit | Subscribers | Tier | Relevance | Self-Promo | Opportunity |
|-----------|------------|------|-----------|------------|-------------|
| r/shopify | ~250K | 1 | 9/10 | Moderate | 9/10 |
| r/ecommerce | ~180K | 1 | 9/10 | Moderate | 8/10 |
| r/SEO | ~200K | 1 | 8/10 | Strict | 7/10 |
| r/SaaS | ~60K | 2 | 7/10 | Moderate | 7/10 |
| r/indiehackers | ~30K | 3 | 6/10 | Relaxed | 7/10 |

See [outputs/example/reddit-audit-rankpulse.md](outputs/example/reddit-audit-rankpulse.md) for the full example.

## Project Structure

```
.claude/
  agents/reddit/
    reddit-master.md      # Orchestrator agent
    reddit-researcher.md  # Subreddit research specialist
    reddit-writer.md      # Content drafting specialist
  commands/reddit/
    reddit-audit.md       # /reddit-audit slash command
    reddit-karma.md       # /reddit-karma slash command
    reddit-post.md        # /reddit-post slash command
  skills/reddit/
    SKILL.md              # Skill definition
reddit-growth/
  SKILL.md                # Standalone skill (for Claude Desktop)
  __init__.py             # Package exports
  subreddit_finder.py     # Subreddit discovery and analysis
  karma_strategy.py       # Karma building strategies
  content_generator.py    # Post and comment drafting
outputs/
  example/                # Example outputs
documentation/
  implementation-plan.md  # Technical implementation details
```

## Agent System

| Agent | Role | Tools |
|-------|------|-------|
| `reddit-master` | Orchestrates research and writing | Read, Write, Bash, WebFetch, Agent |
| `reddit-researcher` | Finds and analyzes subreddits | Read, Write, WebFetch, Bash |
| `reddit-writer` | Drafts posts and comments | Read, Write |

## Core Principles

1. **Manual Review Only** — All content is drafted for human review. Nothing is ever posted automatically.
2. **Value First** — Every piece of content should genuinely help the community. Promotion is always secondary.
3. **Respect the Culture** — Each subreddit has its own norms. The tool adapts to them, not the other way around.
4. **Organic Growth** — No vote manipulation, fake accounts, or astroturfing. Ever.
5. **Transparency** — Always recommend disclosing affiliations when mentioning your product.

## Contributing

Contributions welcome! Please ensure any changes maintain the value-first and manual-review-only principles.

## License

MIT
