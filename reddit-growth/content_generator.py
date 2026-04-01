"""
Content Generator Module
Drafts Reddit posts and comments with value-first approach.
All content is for MANUAL review and posting only — never automated.
"""

from dataclasses import dataclass, field


DISCLAIMER = (
    "> **Review before posting manually.**\n"
    "> Adapt this draft to your own voice and current context before posting."
)


@dataclass
class ProductContext:
    name: str
    description: str
    category: str
    target_audience: str
    url: str = ""
    key_features: list[str] = field(default_factory=list)
    differentiators: list[str] = field(default_factory=list)


@dataclass
class SubredditStyle:
    name: str
    tone: str = "casual"  # casual, technical, professional, meme-heavy
    avg_post_length: str = "medium"  # short, medium, long
    uses_markdown: bool = True
    common_formats: list[str] = field(default_factory=list)
    flair_required: bool = False
    typical_flair: list[str] = field(default_factory=list)


@dataclass
class ContentDraft:
    subreddit: str
    content_type: str  # post, comment
    title: str = ""
    body: str = ""
    tone: str = ""
    product_mention: bool = False
    suggested_flair: str = ""
    disclaimer: str = DISCLAIMER


# Subreddit style profiles
SUBREDDIT_STYLES = {
    "startups": SubredditStyle(
        name="startups",
        tone="candid",
        avg_post_length="long",
        common_formats=["story", "lessons-learned", "metrics-share", "ask"],
        flair_required=True,
        typical_flair=["SaaS", "Discussion", "I'll Start", "Resource"],
    ),
    "SaaS": SubredditStyle(
        name="SaaS",
        tone="professional",
        avg_post_length="medium",
        common_formats=["metrics", "strategy", "question", "tool-review"],
    ),
    "Entrepreneur": SubredditStyle(
        name="Entrepreneur",
        tone="professional",
        avg_post_length="medium",
        common_formats=["question", "discussion", "advice-request"],
    ),
    "webdev": SubredditStyle(
        name="webdev",
        tone="technical",
        avg_post_length="medium",
        common_formats=["question", "resource", "discussion", "showcase"],
        flair_required=True,
        typical_flair=["Discussion", "Showoff Saturday", "Resource", "Question"],
    ),
    "programming": SubredditStyle(
        name="programming",
        tone="technical",
        avg_post_length="medium",
        common_formats=["article", "discussion", "resource"],
    ),
    "SEO": SubredditStyle(
        name="SEO",
        tone="professional",
        avg_post_length="medium",
        common_formats=["case-study", "question", "strategy", "tool-review"],
    ),
    "shopify": SubredditStyle(
        name="shopify",
        tone="casual",
        avg_post_length="short",
        common_formats=["question", "help-request", "discussion", "showcase"],
    ),
    "indiehackers": SubredditStyle(
        name="indiehackers",
        tone="casual",
        avg_post_length="medium",
        common_formats=["milestone", "question", "resource", "discussion"],
    ),
}


def draft_comment(
    post_context: str,
    product_context: ProductContext | None = None,
    subreddit: str = "",
    include_product_mention: bool = False,
) -> ContentDraft:
    """
    Draft a value-first comment for an existing Reddit post.

    Args:
        post_context: Description of the post being replied to
        product_context: Optional product information for subtle mention
        subreddit: Subreddit name for tone matching
        include_product_mention: Whether to include a natural product mention

    Returns:
        ContentDraft with the comment body and metadata
    """
    style = SUBREDDIT_STYLES.get(subreddit, SubredditStyle(name=subreddit))

    # Build comment structure based on subreddit tone
    comment_parts = []

    if style.tone == "technical":
        comment_parts.append(
            "<!-- Technical subreddit: be precise, provide code/data when possible -->\n"
            "[Direct answer to the question or problem]\n\n"
            "[Technical details, steps, or code snippet]\n\n"
            "[Brief explanation of why this approach works]"
        )
    elif style.tone == "candid":
        comment_parts.append(
            "[Acknowledge the poster's situation with empathy]\n\n"
            "[Share relevant personal experience or data point]\n\n"
            "[Actionable advice based on what worked/didn't work]"
        )
    else:
        comment_parts.append(
            "[Helpful response that directly addresses the poster's need]\n\n"
            "[Supporting details, examples, or resources]\n\n"
            "[Follow-up question or encouragement]"
        )

    if include_product_mention and product_context:
        comment_parts.append(
            f"\n\n_Disclaimer: I work on {product_context.name}. "
            "Mentioning it because it's genuinely relevant here, "
            "but the advice above stands on its own._"
        )

    draft = ContentDraft(
        subreddit=subreddit,
        content_type="comment",
        body="\n".join(comment_parts),
        tone=style.tone,
        product_mention=include_product_mention,
    )

    return draft


def draft_post(
    subreddit: str,
    topic: str,
    product_context: ProductContext | None = None,
    post_type: str = "value",
) -> ContentDraft:
    """
    Draft a Reddit post for a specific subreddit and topic.

    Args:
        subreddit: Target subreddit name
        topic: Topic or theme for the post
        product_context: Optional product context for relevant mentions
        post_type: Type of post - "value" (pure value), "discussion", or "story"

    Returns:
        ContentDraft with title, body, and metadata
    """
    style = SUBREDDIT_STYLES.get(subreddit, SubredditStyle(name=subreddit))

    if post_type == "value":
        title = f"[Topic]: [Specific value proposition for the community]"
        body = _build_value_post(topic, style, product_context)
    elif post_type == "discussion":
        title = f"[Thought-provoking question about {topic}]"
        body = _build_discussion_post(topic, style, product_context)
    elif post_type == "story":
        title = f"[Compelling hook about {topic} experience]"
        body = _build_story_post(topic, style, product_context)
    else:
        title = f"[{topic}]"
        body = _build_value_post(topic, style, product_context)

    draft = ContentDraft(
        subreddit=subreddit,
        content_type="post",
        title=title,
        body=body,
        tone=style.tone,
        product_mention=product_context is not None and post_type != "value",
        suggested_flair=style.typical_flair[0] if style.typical_flair else "",
    )

    return draft


def adapt_tone(content: str, subreddit_style: SubredditStyle) -> str:
    """
    Adapt content tone to match a subreddit's culture.

    Args:
        content: Original content text
        subreddit_style: Target subreddit's style profile

    Returns:
        Tone-adapted content string
    """
    tone_instructions = {
        "technical": (
            "Adapt this content for a technical audience:\n"
            "- Use precise terminology\n"
            "- Include data or code examples where possible\n"
            "- Remove fluff and get to the point\n"
            "- Back claims with evidence\n"
        ),
        "casual": (
            "Adapt this content for a casual community:\n"
            "- Use conversational language\n"
            "- Add some personality\n"
            "- Keep it relatable\n"
            "- It's okay to be informal\n"
        ),
        "professional": (
            "Adapt this content for a professional audience:\n"
            "- Use clear, structured language\n"
            "- Include relevant metrics or examples\n"
            "- Be direct but not cold\n"
            "- Maintain credibility\n"
        ),
        "candid": (
            "Adapt this content for a candid community:\n"
            "- Be honest and transparent\n"
            "- Share real numbers and experiences\n"
            "- Don't sugarcoat challenges\n"
            "- Show vulnerability where appropriate\n"
        ),
    }

    instructions = tone_instructions.get(
        subreddit_style.tone,
        "Adapt this content to be helpful and genuine.\n",
    )

    return f"<!-- Tone adaptation guide for r/{subreddit_style.name} -->\n{instructions}\n---\n{content}"


def validate_subreddit_rules(
    content: str,
    rules: list[str],
    subreddit_name: str = "",
) -> dict:
    """
    Validate content against known subreddit rules.

    Args:
        content: The content to validate
        rules: List of subreddit rules to check against
        subreddit_name: Name of the target subreddit

    Returns:
        Dictionary with is_valid, warnings, and suggestions
    """
    warnings = []
    suggestions = []

    content_lower = content.lower()

    # Check for common rule violations
    if any(word in content_lower for word in ["check out my", "i just launched", "try my"]):
        warnings.append("Content contains direct promotional language which may violate self-promotion rules.")
        suggestions.append("Reframe promotional language as a personal experience or recommendation.")

    if any(word in content_lower for word in ["http://", "https://", "www."]):
        warnings.append("Content contains URLs. Some subreddits restrict or ban link posting.")
        suggestions.append("Check if the subreddit allows links. Consider putting URLs in comments instead.")

    if len(content) < 100:
        warnings.append("Content is very short. Some subreddits have minimum length requirements.")
        suggestions.append("Add more detail, context, or examples to provide genuine value.")

    if len(content) > 5000:
        warnings.append("Content is very long. Consider adding a TL;DR section.")
        suggestions.append("Add a TL;DR at the top or bottom summarizing key points.")

    # Check against provided rules
    for rule in rules:
        rule_lower = rule.lower()
        if "no self-promotion" in rule_lower and any(
            word in content_lower for word in ["my product", "my tool", "my app", "i built"]
        ):
            warnings.append(f"Rule violation risk: '{rule}' — content mentions personal product.")
            suggestions.append("Remove or reframe product mentions to comply with anti-promotion rules.")

        if "no links" in rule_lower and ("http" in content_lower or "www" in content_lower):
            warnings.append(f"Rule violation risk: '{rule}' — content contains links.")
            suggestions.append("Remove links or move them to a follow-up comment.")

    return {
        "subreddit": subreddit_name,
        "is_valid": len(warnings) == 0,
        "warnings": warnings,
        "suggestions": suggestions,
        "rules_checked": len(rules),
    }


def _build_value_post(
    topic: str,
    style: SubredditStyle,
    product_context: ProductContext | None,
) -> str:
    return (
        f"# [Compelling title about {topic}]\n\n"
        f"[Opening hook — state the problem or insight clearly in 1-2 sentences]\n\n"
        f"## Background\n"
        f"[Brief context: why this matters to r/{style.name} community]\n\n"
        f"## [Main Content Section]\n"
        f"[Detailed, actionable content — this is where the value lives]\n\n"
        f"- [Key point 1 with specific detail]\n"
        f"- [Key point 2 with specific detail]\n"
        f"- [Key point 3 with specific detail]\n\n"
        f"## Results / Takeaways\n"
        f"[Concrete outcomes or lessons — use numbers when possible]\n\n"
        f"## TL;DR\n"
        f"[2-3 sentence summary of the key value]\n\n"
        f"---\n"
        f"[Closing question to invite discussion]\n\n"
        f"{DISCLAIMER}"
    )


def _build_discussion_post(
    topic: str,
    style: SubredditStyle,
    product_context: ProductContext | None,
) -> str:
    body = (
        f"[Set up the context — what made you think about this topic]\n\n"
        f"[Share your current perspective or experience with {topic}]\n\n"
        f"[Present 2-3 specific points or questions for discussion]\n\n"
        f"1. [Discussion point 1]\n"
        f"2. [Discussion point 2]\n"
        f"3. [Discussion point 3]\n\n"
        f"[Invite responses — what has the community's experience been?]\n"
    )

    if product_context:
        body += (
            f"\n_For context, I'm building {product_context.name} "
            f"({product_context.description}), which is how I came across this topic. "
            f"Curious to hear what others think._\n"
        )

    body += f"\n{DISCLAIMER}"
    return body


def _build_story_post(
    topic: str,
    style: SubredditStyle,
    product_context: ProductContext | None,
) -> str:
    body = (
        f"[Hook — the most interesting or surprising part of the story]\n\n"
        f"## Background\n"
        f"[Set the scene — what were you trying to do and why]\n\n"
        f"## What Happened\n"
        f"[The journey — include specific details, numbers, and timeline]\n\n"
        f"## What I Learned\n"
        f"[Key takeaways — be specific and honest]\n\n"
        f"1. [Lesson 1 — the most important]\n"
        f"2. [Lesson 2 — the most surprising]\n"
        f"3. [Lesson 3 — what you'd do differently]\n\n"
        f"## What's Next\n"
        f"[Where you're headed and what questions remain]\n\n"
    )

    if product_context:
        body += (
            f"_Full disclosure: I'm the maker of {product_context.name}. "
            f"Sharing this because the lessons apply beyond my specific case._\n\n"
        )

    body += DISCLAIMER
    return body
