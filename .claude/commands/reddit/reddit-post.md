---
description: Draft posts and comments for a specific subreddit and topic
argument_name: args
---

# Reddit Post Drafts

Parse the arguments: `$ARGUMENTS`
- First word = subreddit name (without r/ prefix)
- `--lang XX` = optional target language for the post content (e.g. `--lang de` writes the post in German)
- Remaining words (excluding `--lang XX`) = topic or context

If `--lang` is specified, all post and comment drafts must be written in that language. Match the tone and vocabulary norms of that language's Reddit community, not a direct translation of English Reddit style.

## Instructions

### Step 1: Context Check
- Check if subreddit research exists in outputs/
- If product context exists, load it for reference
- If no context available, ask the user for:
  - What they want to communicate
  - Their product/project (if relevant)
  - Goal of the post (awareness, feedback, discussion, help)

### Step 2: Subreddit Fit
Before drafting, assess:
- Does this topic fit the subreddit's focus?
- Are there posting rules that affect the format?
- What flair should be used?
- Is this a promotional post or value-add content?

### Step 3: Draft 3 Variations

**Draft 1: Pure Value Post**
A post that provides genuine value with zero product mention. Focus entirely on helping the community.

**Draft 2: Discussion Starter**
A post that invites community input and discussion. Can include personal experience or product context if relevant and transparent.

**Draft 3: Comment Draft**
A comment that could be posted on an existing relevant thread. Helpful, concise, and naturally engaging.

### Step 4: Format Each Draft

For each draft include:
```
---
Subreddit: r/[name]
Type: [post/comment]
Suggested Flair: [if applicable]
Tone: [casual/technical/professional]
Product Mention: [yes/no]
---

**Title**: [for posts only]

[Content body]

---
> Review before posting manually.
> Adapt to your own voice and current subreddit context.
```

### Step 5: Rules Check
For each draft, verify:
- [ ] Meets minimum character/quality requirements
- [ ] Doesn't violate self-promotion rules
- [ ] Uses appropriate flair
- [ ] Tone matches community culture
- [ ] No misleading claims

### Step 6: Save Output
Save all drafts to `outputs/reddit-post-[subreddit]-[topic].md`

## Output Requirements
- All 3 drafts must be distinct in approach and tone
- Include the review disclaimer on every draft
- Flag any potential rule violations
- Suggest which draft is best for the user's likely goal
- Recommend when to post for best visibility
