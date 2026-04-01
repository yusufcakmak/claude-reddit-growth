# Reddit Growth Skill

## Description
A comprehensive Reddit growth toolkit that helps developers, indie makers, and SaaS founders find the right subreddits, build karma organically, and create value-driven content for manual posting.

## Capabilities

### 1. Subreddit Discovery
Find the most relevant subreddits for your product or service.
- Analyzes product description and category to match communities
- Maps subreddit size, activity level, and relevance score
- Identifies niche vs. broad communities for staged growth
- Detects self-promotion policies and posting requirements

### 2. Karma Strategy
Understand what works in each subreddit before posting.
- Analyzes top-performing content patterns per subreddit
- Identifies optimal posting times and days
- Maps karma thresholds and account age requirements
- Recommends comment-first strategies for new accounts

### 3. Comment Drafting
Generate value-first comments ready for manual review and posting.
- Adapts tone and style to match subreddit culture
- Prioritizes genuine help over promotion
- Includes subtle product mentions only where naturally relevant
- Validates content against subreddit rules

### 4. Post Ideation
Create post ideas and drafts that fit community culture.
- Generates multiple post formats (text, question, discussion, resource)
- Matches subreddit-specific content preferences
- Suggests engaging titles based on top-performing patterns
- Drafts full post bodies with proper formatting

### 5. Subreddit Rules Analysis
Deep-dive into community guidelines before engaging.
- Parses subreddit rules, wiki, and sidebar content
- Identifies explicit and implicit posting restrictions
- Flags common ban triggers and moderation patterns
- Recommends safe engagement strategies

## Input Formats

### Product Context
```
Product: [name]
Description: [what it does]
Category: [SaaS, dev tool, mobile app, etc.]
Target Audience: [who uses it]
URL: [optional - product website]
```

### Subreddit Target
```
Subreddit: r/[name]
Goal: [karma building, awareness, feedback, etc.]
```

## Output Formats

All outputs are saved to `outputs/[product-name]/` directory.

- **Subreddit Audit**: Markdown table with subreddit name, subscribers, karma threshold, relevance score, content strategy
- **Karma Strategy**: Step-by-step roadmap with timeline and effort estimates
- **Content Drafts**: Ready-to-review posts and comments with subreddit context
- **Rules Summary**: Condensed rules with do's and don'ts

## Slash Commands

| Command | Description |
|---------|-------------|
| `/reddit-audit [product]` | Full subreddit map for your product |
| `/reddit-karma [subreddit]` | Karma strategy for a specific subreddit |
| `/reddit-post [subreddit] [topic]` | Draft posts/comments for review |

## Installation

### Claude Desktop (ZIP Upload)
1. Download or clone this repository
2. ZIP the `reddit-growth/` folder
3. Upload to Claude Desktop as a project skill
4. Use the slash commands in any conversation

### Claude Code CLI
1. Clone this repository into your project
2. The `.claude/` directory structure is auto-detected
3. Run `/reddit-audit [product]` to get started

## Best Practices

1. **Value First**: Every piece of content should genuinely help the community. Promotion is secondary.
2. **Respect the Culture**: Each subreddit has its own norms. Adapt, don't impose.
3. **Build Before You Promote**: Earn karma through helpful comments before sharing your product.
4. **Manual Posting Only**: All content is drafted for human review. Never automate posting.
5. **Transparency**: When mentioning your product, be upfront about your involvement.
6. **Long-term Thinking**: Reddit rewards consistent, genuine participation over quick wins.

## Limitations

- Does not access Reddit API directly — uses web-available information
- Cannot post, comment, or interact with Reddit on your behalf
- Karma estimates are approximations based on observable patterns
- Subreddit rules may change — always verify before posting
- Content drafts require human review and adaptation
- Cannot guarantee upvotes, karma gains, or post visibility

## Data Accuracy Notice
Subscriber counts, karma thresholds, and posting rules are based on
knowledge up to the skill's last update — not fetched in real time.
Always verify current subreddit rules by visiting the subreddit sidebar
before posting. Rules change frequently and vary by mod team.

For real-time data, consider connecting the Reddit API (requires OAuth
app registration at reddit.com/prefs/apps).

## Ethical Guidelines

- No vote manipulation or brigading
- No fake accounts or astroturfing
- No automated posting or commenting
- No misleading claims about products
- Respect Reddit's Terms of Service at all times
- Disclose affiliations when discussing your product
