"""
Subreddit Finder Module
Discovers and analyzes relevant subreddits for a given product or service.
All analysis is for manual review — no automated Reddit interaction.
"""

from dataclasses import dataclass, field


@dataclass
class SubredditInfo:
    name: str
    subscribers: int = 0
    description: str = ""
    relevance_score: float = 0.0
    karma_threshold: int = 0
    account_age_days: int = 0
    self_promo_policy: str = "unknown"  # strict, moderate, relaxed, unknown
    tier: str = "tertiary"  # primary, secondary, tertiary
    opportunity_score: float = 0.0
    rules: list[str] = field(default_factory=list)
    best_content_types: list[str] = field(default_factory=list)
    notes: str = ""


# Subreddit category mappings for common product types
CATEGORY_SUBREDDIT_MAP = {
    "saas": [
        "SaaS", "startups", "EntrepreneurRideAlong", "indiehackers",
        "microsaas", "smallbusiness", "Entrepreneur", "growmybusiness",
    ],
    "dev_tool": [
        "programming", "webdev", "devtools", "coding", "learnprogramming",
        "selfhosted", "opensource", "sideproject",
    ],
    "mobile_app": [
        "androidapps", "iOSProgramming", "AppBusiness", "startups",
        "IndieApps", "Apple", "Android",
    ],
    "ecommerce": [
        "ecommerce", "shopify", "dropship", "FulfillmentByAmazon",
        "Entrepreneur", "smallbusiness", "juststart",
    ],
    "ai_ml": [
        "artificial", "MachineLearning", "LocalLLaMA", "ChatGPT",
        "OpenAI", "singularity", "ArtificialIntelligence",
    ],
    "seo": [
        "SEO", "bigseo", "TechSEO", "juststart", "blogging",
        "digital_marketing", "content_marketing",
    ],
    "design": [
        "design", "web_design", "UI_Design", "userexperience",
        "graphic_design", "UXDesign",
    ],
    "marketing": [
        "marketing", "digital_marketing", "content_marketing",
        "socialmedia", "GrowthHacking", "PPC", "copywriting",
    ],
}

# Known karma thresholds (approximate, may change)
KNOWN_KARMA_THRESHOLDS = {
    "startups": {"karma": 10, "account_age_days": 7},
    "Entrepreneur": {"karma": 10, "account_age_days": 3},
    "programming": {"karma": 0, "account_age_days": 0},
    "webdev": {"karma": 0, "account_age_days": 0},
    "SaaS": {"karma": 5, "account_age_days": 7},
    "smallbusiness": {"karma": 0, "account_age_days": 2},
    "SEO": {"karma": 0, "account_age_days": 0},
    "shopify": {"karma": 0, "account_age_days": 0},
    "indiehackers": {"karma": 0, "account_age_days": 0},
}


def find_subreddits(
    product_description: str,
    category: str,
    additional_keywords: list[str] | None = None,
) -> list[SubredditInfo]:
    """
    Find relevant subreddits for a product based on its description and category.

    Args:
        product_description: Brief description of what the product does
        category: Product category (saas, dev_tool, mobile_app, ecommerce, ai_ml, seo, design, marketing)
        additional_keywords: Extra keywords to match against subreddit topics

    Returns:
        List of SubredditInfo objects sorted by relevance score
    """
    subreddits = []

    # Get base subreddits from category mapping
    category_key = category.lower().replace(" ", "_").replace("-", "_")
    base_subreddits = CATEGORY_SUBREDDIT_MAP.get(category_key, [])

    # Always include general startup/business subreddits
    general_subreddits = ["startups", "SideProject", "IMadeThis", "AlphaAndBetaUsers"]

    all_names = list(dict.fromkeys(base_subreddits + general_subreddits))

    for name in all_names:
        info = SubredditInfo(name=name)

        # Assign tier based on position in category map
        if name in base_subreddits[:3]:
            info.tier = "primary"
            info.relevance_score = 8.0 + (3 - base_subreddits.index(name)) * 0.5
        elif name in base_subreddits:
            info.tier = "secondary"
            info.relevance_score = 5.0 + max(0, 7 - base_subreddits.index(name)) * 0.3
        else:
            info.tier = "tertiary"
            info.relevance_score = 3.0

        # Apply known karma thresholds
        thresholds = KNOWN_KARMA_THRESHOLDS.get(name, {})
        info.karma_threshold = thresholds.get("karma", 0)
        info.account_age_days = thresholds.get("account_age_days", 0)

        subreddits.append(info)

    return sorted(subreddits, key=lambda s: s.relevance_score, reverse=True)


def get_subreddit_rules(subreddit_name: str) -> dict:
    """
    Get known rules and policies for a subreddit.

    Args:
        subreddit_name: Name of the subreddit (without r/ prefix)

    Returns:
        Dictionary with rules, self_promo_policy, and posting_guidelines
    """
    # Common rules patterns across subreddits
    common_rules = {
        "startups": {
            "self_promo_policy": "moderate",
            "rules": [
                "No direct links to your product without context",
                "Share stories and lessons, not just launches",
                "Flair posts appropriately",
                "No affiliate links",
            ],
            "posting_guidelines": "Focus on the journey and lessons learned. "
            "Product mentions should be secondary to the story.",
        },
        "SaaS": {
            "self_promo_policy": "moderate",
            "rules": [
                "Product promotion allowed in designated threads",
                "Provide value in every post",
                "No spam or repeated promotion",
            ],
            "posting_guidelines": "Share metrics, strategies, and real experiences. "
            "The community values transparency and data.",
        },
        "Entrepreneur": {
            "self_promo_policy": "strict",
            "rules": [
                "No self-promotion posts",
                "No links to your own content/products",
                "Provide value and ask questions",
                "Use the weekly promotion thread for self-promo",
            ],
            "posting_guidelines": "Pure value-add only. Use the weekly thread for any promotion.",
        },
    }

    return common_rules.get(subreddit_name, {
        "self_promo_policy": "unknown",
        "rules": ["Check subreddit sidebar for specific rules"],
        "posting_guidelines": "Review the subreddit's rules and culture before posting.",
    })


def analyze_karma_threshold(subreddit_name: str) -> dict:
    """
    Analyze karma and account requirements for posting in a subreddit.

    Args:
        subreddit_name: Name of the subreddit (without r/ prefix)

    Returns:
        Dictionary with karma_required, account_age_days, comment_karma_needed,
        and difficulty rating
    """
    thresholds = KNOWN_KARMA_THRESHOLDS.get(subreddit_name, {})

    karma_req = thresholds.get("karma", 0)
    age_req = thresholds.get("account_age_days", 0)

    # Calculate difficulty
    if karma_req == 0 and age_req == 0:
        difficulty = "easy"
    elif karma_req <= 10 and age_req <= 7:
        difficulty = "moderate"
    elif karma_req <= 50 and age_req <= 30:
        difficulty = "challenging"
    else:
        difficulty = "hard"

    return {
        "subreddit": subreddit_name,
        "karma_required": karma_req,
        "account_age_days": age_req,
        "comment_karma_needed": max(karma_req, 1),
        "difficulty": difficulty,
        "recommendation": _get_threshold_recommendation(difficulty),
    }


def _get_threshold_recommendation(difficulty: str) -> str:
    recommendations = {
        "easy": "You can start posting immediately. Focus on quality over speed.",
        "moderate": "Spend 1-2 weeks commenting helpfully before posting. Build genuine karma.",
        "challenging": "Plan for 2-4 weeks of active commenting. Engage authentically with the community.",
        "hard": "This subreddit requires significant karma. Start with easier communities and build up.",
    }
    return recommendations.get(difficulty, "Review the subreddit requirements before posting.")


def rank_by_opportunity(subreddits: list[SubredditInfo]) -> list[SubredditInfo]:
    """
    Rank subreddits by opportunity score (combination of relevance, accessibility, and potential).

    Args:
        subreddits: List of SubredditInfo objects to rank

    Returns:
        Sorted list with updated opportunity_score values
    """
    for sub in subreddits:
        # Base score from relevance
        score = sub.relevance_score

        # Adjust for accessibility (lower karma threshold = higher opportunity)
        if sub.karma_threshold == 0:
            score += 2.0
        elif sub.karma_threshold <= 10:
            score += 1.0
        elif sub.karma_threshold <= 50:
            score += 0.0
        else:
            score -= 1.0

        # Adjust for self-promotion policy
        policy_scores = {
            "relaxed": 1.5,
            "moderate": 0.5,
            "strict": -1.0,
            "unknown": 0.0,
        }
        score += policy_scores.get(sub.self_promo_policy, 0.0)

        # Tier bonus
        tier_bonus = {"primary": 1.0, "secondary": 0.5, "tertiary": 0.0}
        score += tier_bonus.get(sub.tier, 0.0)

        sub.opportunity_score = round(max(0.0, min(10.0, score)), 1)

    return sorted(subreddits, key=lambda s: s.opportunity_score, reverse=True)
