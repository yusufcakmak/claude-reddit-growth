---
description: Generate a karma building strategy for a specific subreddit
argument_name: args
---

# Karma Strategy: r/$ARGUMENTS

Parse the arguments: `$ARGUMENTS`
- First word = subreddit name (without r/ prefix)
- `--lang XX` = optional target language (e.g. `--lang de`) — if provided, all example comments must be written in that language

You are creating a karma building strategy for **r/[subreddit from args]**.
Target language for example content: **[language from --lang, or "English" if not specified]**

## Instructions

### Step 1: Subreddit Analysis
Research the subreddit to understand:
- Community size and activity level
- Posting rules and restrictions
- Karma and account age requirements
- Self-promotion policies
- Flair requirements
- Moderation strictness

### Step 2: Content Analysis
Identify what gets upvoted:
- Top post types (questions, guides, discussions, memes, resources)
- Common themes and recurring topics
- Title patterns that perform well
- Comment styles that earn karma
- Content that gets downvoted or removed

### Step 3: Timing Analysis
Determine optimal engagement windows:
- Most active days of the week
- Peak hours for posting
- Best times for commenting on new posts
- Any recurring themed days (e.g., "Feedback Friday")

### Step 4: Karma Roadmap
Create a phased plan:

**Phase 1: Observer (Week 1)**
- Lurk and learn the culture
- Identify top contributors and their patterns
- Note common questions and pain points

**Phase 2: Commenter (Weeks 2-3)**
- Engage with helpful comments on new posts
- Answer questions with detailed, actionable responses
- Share relevant experiences and insights
- Target: [estimated karma goal]

**Phase 3: Contributor (Weeks 4+)**
- Start posting original content
- Share valuable resources and guides
- Participate in community discussions
- Target: [estimated karma goal]

### Step 5: Example Content
Provide 3-5 example comments that would fit the subreddit's culture and earn karma. Each should:
- Address a real type of question/discussion seen in the subreddit
- Provide genuine value
- Match the subreddit's tone
- Not mention any product (pure karma building)

### Step 6: Compile Report
Save to `outputs/reddit-karma-$ARGUMENTS.md` with:
- Subreddit overview
- Rules summary
- Content strategy
- Timing recommendations
- Karma roadmap with phases
- Example comments
- Do's and don'ts specific to this subreddit

## Output Requirements
- Be specific to this subreddit — no generic Reddit advice
- Include real patterns observed from the community
- Flag any risks or common ban triggers
- Add "All content is for manual review and posting only" disclaimer
