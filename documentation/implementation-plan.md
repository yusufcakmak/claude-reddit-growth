# Implementation Plan: Reddit Growth Skill

## Overview

This document outlines the technical architecture and implementation details of the Reddit Growth skill for Claude Code and Claude Desktop.

## Architecture

### Component Diagram

```
┌─────────────────────────────────────────────────┐
│                  User Interface                   │
│     /reddit-audit  /reddit-karma  /reddit-post   │
└──────────────────────┬──────────────────────────┘
                       │
              ┌────────▼────────┐
              │  reddit-master   │
              │  (orchestrator)  │
              └───┬─────────┬───┘
                  │         │
      ┌───────────▼──┐  ┌──▼───────────┐
      │  reddit-      │  │  reddit-      │
      │  researcher   │  │  writer       │
      └───────┬──────┘  └──────┬───────┘
              │                │
      ┌───────▼──────┐  ┌─────▼────────┐
      │  subreddit_   │  │  content_     │
      │  finder.py    │  │  generator.py │
      │  karma_       │  │              │
      │  strategy.py  │  │              │
      └──────────────┘  └──────────────┘
              │                │
              └────────┬───────┘
                       │
              ┌────────▼────────┐
              │    outputs/      │
              │  [product-name]/ │
              └─────────────────┘
```

### Data Flow

1. User invokes slash command with product/subreddit context
2. Command template loads and passes context to reddit-master agent
3. reddit-master delegates to researcher and/or writer agents
4. Agents use Python modules for data processing and content generation
5. Results are compiled and saved to outputs directory
6. User reviews and manually posts content

## Module Details

### subreddit_finder.py

**Purpose**: Discover and rank relevant subreddits for a product.

**Key Data Structures**:
- `SubredditInfo`: Dataclass holding subreddit metadata (name, subscribers, rules, scores)
- `CATEGORY_SUBREDDIT_MAP`: Static mapping of product categories to relevant subreddits
- `KNOWN_KARMA_THRESHOLDS`: Database of known posting requirements

**Functions**:
| Function | Input | Output | Description |
|----------|-------|--------|-------------|
| `find_subreddits` | product_description, category | List[SubredditInfo] | Matches product to relevant communities |
| `get_subreddit_rules` | subreddit_name | dict | Returns known rules and policies |
| `analyze_karma_threshold` | subreddit_name | dict | Analyzes posting requirements |
| `rank_by_opportunity` | List[SubredditInfo] | List[SubredditInfo] | Scores and sorts by opportunity |

**Scoring Algorithm**:
```
opportunity_score = relevance_score
                  + accessibility_bonus (based on karma threshold)
                  + policy_bonus (based on self-promo policy)
                  + tier_bonus (primary/secondary/tertiary)
```

### karma_strategy.py

**Purpose**: Generate karma building strategies and content roadmaps.

**Key Data Structures**:
- `ContentStrategy`: Strategy details for a specific subreddit
- `KarmaRoadmap`: Multi-phase roadmap across subreddits
- `CONTENT_EFFECTIVENESS`: What works in each subreddit category
- `POSTING_TIMES`: Optimal engagement windows by category

**Functions**:
| Function | Input | Output | Description |
|----------|-------|--------|-------------|
| `get_content_strategy` | subreddit_name | ContentStrategy | Full content plan for a subreddit |
| `calculate_effort_score` | subreddit_name | float | 1-10 effort rating |
| `find_hot_topics` | subreddit_name | List[dict] | Trending/evergreen topics |
| `generate_karma_roadmap` | target_subreddits, current_karma, weeks | KarmaRoadmap | Phased growth plan |

**Roadmap Phases**:
1. Observer & Commenter (Weeks 1-2): Lurk, learn, start commenting
2. Active Contributor (Weeks 3-4): Daily comments, expand subreddits
3. Content Creator (Weeks 5-6): First posts, engage with responses
4. Strategic Grower (Weeks 7+): Regular posting, natural product mentions

### content_generator.py

**Purpose**: Draft Reddit posts and comments with tone adaptation.

**Key Data Structures**:
- `ProductContext`: Product metadata for contextual content
- `SubredditStyle`: Tone and format profile per subreddit
- `ContentDraft`: Complete draft with metadata and disclaimer

**Functions**:
| Function | Input | Output | Description |
|----------|-------|--------|-------------|
| `draft_comment` | post_context, product_context, subreddit | ContentDraft | Value-first comment |
| `draft_post` | subreddit, topic, product_context, post_type | ContentDraft | Full post draft |
| `adapt_tone` | content, subreddit_style | str | Tone-adjusted content |
| `validate_subreddit_rules` | content, rules | dict | Rules compliance check |

**Post Types**:
- `value`: Pure value, no product mention
- `discussion`: Discussion starter with optional transparent context
- `story`: Experience/journey format with lessons

## Agent Specifications

### reddit-master
- **Model**: Sonnet
- **Tools**: Read, Write, Bash, WebFetch, Agent
- **Role**: Receives user commands, delegates to specialists, compiles outputs
- **Decision Logic**: Routes /audit to researcher→writer, /karma to researcher→writer, /post to researcher check→writer

### reddit-researcher
- **Model**: Sonnet
- **Tools**: Read, Write, WebFetch, Bash
- **Role**: Subreddit discovery, rules parsing, culture analysis
- **Web Access**: Uses WebFetch to access public subreddit pages

### reddit-writer
- **Model**: Sonnet
- **Tools**: Read, Write
- **Role**: Content drafting, tone adaptation, rules validation
- **Constraint**: Always appends review disclaimer to every draft

## Slash Command Specifications

### /reddit-audit [product-name]
1. Check for existing product context in outputs/
2. If missing, prompt user for product details
3. Run researcher: find 10-20 subreddits, analyze each
4. Run writer: create content strategy per subreddit
5. Compile full audit with subreddit map, strategies, roadmap
6. Save to `outputs/[product-name]/reddit-audit-[product-name].md`

### /reddit-karma [subreddit]
1. Run researcher: deep-dive into subreddit culture and rules
2. Run writer: create example comments and engagement templates
3. Compile karma strategy with phases, timing, examples
4. Save to `outputs/reddit-karma-[subreddit].md`

### /reddit-post [subreddit] [topic]
1. Check if subreddit research exists
2. If not, run quick researcher analysis
3. Run writer: generate 3 draft variations (value, discussion, comment)
4. Validate each draft against subreddit rules
5. Save to `outputs/reddit-post-[subreddit]-[topic].md`

## Future Enhancements

### Phase 2: Reddit API Integration
- Optional Reddit API access for real-time data (with user-provided credentials)
- Live subscriber counts, top posts, and comment analysis
- Karma tracking for the user's account

### Phase 3: Analytics
- Track which drafted content was actually posted
- Compare predicted vs. actual karma gains
- Optimize recommendations based on results

### Phase 4: Multi-Platform
- Extend to other communities (HackerNews, IndieHackers, ProductHunt)
- Cross-platform content adaptation
- Unified growth dashboard

## Security & Ethics

- No Reddit credentials are stored or required
- No automated posting capability (by design)
- All content includes manual review disclaimer
- No vote manipulation or brigading suggestions
- Subreddit rules are respected in all recommendations
- User affiliations are always disclosed in recommendations

## Testing Strategy

- Unit tests for scoring algorithms (opportunity score, effort score)
- Unit tests for content validation (rules checking)
- Integration tests for agent workflows (mock WebFetch responses)
- Manual testing of slash commands with various product types
