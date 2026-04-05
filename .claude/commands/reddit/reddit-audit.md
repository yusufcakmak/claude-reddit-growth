---
description: Generate a comprehensive subreddit audit and growth map for your product
argument_name: args
---

# Reddit Audit: $ARGUMENTS

Parse the arguments: `$ARGUMENTS`
- Everything before `--lang` = product name (e.g. `TankSnap`)
- `--lang XX` = optional ISO 639-1 language code to target non-English communities (e.g. `--lang de` for German, `--lang fr` for French, `--lang ja` for Japanese)
- If no `--lang` flag is present, default to English-language subreddits

Examples:
- `/reddit-audit TankSnap` → English audit
- `/reddit-audit TankSnap --lang de` → German-language subreddit audit
- `/reddit-audit TankSnap --lang fr` → French-language subreddit audit

---

You are performing a comprehensive Reddit audit for the product: **[product name from args]**
Target language: **[language derived from --lang flag, or "English (default)" if not specified]**

## Instructions

### Step 1: Gather Product Context
Check if a product context file exists at `outputs/[product-name]/product-context.md`. If not, ask the user to briefly describe:
- What the product does
- Who it's for (target audience)
- Product category (SaaS, dev tool, mobile app, etc.)
- Key differentiators

Save the context to `outputs/[product-name]/product-context.md` for future use.

### Step 1b: Language Scope
If a `--lang` flag was provided:
- **Focus exclusively on subreddits where the dominant language matches the target language.** Do not include English-language subreddits unless they are the only viable option and you flag this clearly.
- Note that non-English subreddits often have smaller subscriber counts but tighter communities and lower competition. Adjust opportunity scores accordingly.
- Include the target language in the output filename: `reddit-audit-[product]-[lang].md`

If no `--lang` flag was provided:
- Focus on English-language subreddits as normal.
- Output filename: `reddit-audit-[product].md`

### Step 2: Subreddit Discovery
Find 10-20 relevant subreddits across three tiers:

**Tier 1 — Primary (Direct Match)**
Subreddits where the target audience actively discusses problems your product solves.
*If language-targeted: prefer language-specific versions of these communities (e.g. r/aquaristik over r/Aquariums for German).*

**Tier 2 — Secondary (Adjacent Audience)**
Subreddits where the audience overlaps but the primary topic is broader.

**Tier 3 — Tertiary (Broad Reach)**
Large subreddits where relevant discussions occasionally surface.
*If language-targeted: include the main language-specific general communities (e.g. r/de, r/france, r/es) only if they permit niche hobby discussions.*

### Step 3: Analyze Each Subreddit
For every subreddit, document:
- Subscriber count and activity level
- Karma/account age requirements
- Self-promotion policy (strict / moderate / relaxed)
- Best content types (questions, guides, discussions, etc.)
- Content strategy recommendation
- Opportunity score (1-10)

### Step 4: Create Content Strategy
For each Tier 1 and Tier 2 subreddit, outline:
- 2-3 post ideas that would provide genuine value
- Comment strategy (what types of threads to engage with)
- Timeline recommendation (when to start posting vs. commenting)

### Step 5: Compile Report
Create the full audit report with:
- Executive summary
- Subreddit map (table format)
- Detailed analysis per subreddit
- 30-day karma building roadmap
- Content calendar suggestions

Save the output to `outputs/[product-name]/reddit-audit-[product-name].md` (English) or `outputs/[product-name]/reddit-audit-[product-name]-[lang].md` (language-targeted).

## Output Requirements
- Use markdown tables for the subreddit map
- Include opportunity scores and effort estimates
- Add "All content is for manual review and posting only" disclaimer
- Be honest about subreddits where the product would not be welcome
- If language-targeted: note at the top which language was targeted and explain any adjustments made to the strategy (e.g. smaller communities, different culture, different self-promotion norms)
