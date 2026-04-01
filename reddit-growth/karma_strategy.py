"""
Karma Strategy Module
Generates karma building strategies, content plans, and engagement roadmaps.
All strategies are for manual execution — no automated Reddit interaction.
"""

from dataclasses import dataclass, field


@dataclass
class ContentStrategy:
    subreddit: str
    content_types: list[str] = field(default_factory=list)
    posting_frequency: str = ""
    best_days: list[str] = field(default_factory=list)
    best_hours_utc: list[int] = field(default_factory=list)
    tone: str = ""
    topics: list[str] = field(default_factory=list)
    avoid: list[str] = field(default_factory=list)
    effort_score: float = 0.0


@dataclass
class KarmaRoadmap:
    target_subreddits: list[str] = field(default_factory=list)
    phases: list[dict] = field(default_factory=list)
    total_weeks: int = 0
    estimated_karma_gain: int = 0


# Content type effectiveness by subreddit category
CONTENT_EFFECTIVENESS = {
    "tech": {
        "high": ["detailed tutorials", "debugging solutions", "tool comparisons", "open source contributions"],
        "medium": ["discussion posts", "career advice", "code reviews", "project showcases"],
        "low": ["memes", "generic questions", "self-promotion"],
    },
    "business": {
        "high": ["revenue reports", "case studies", "failure stories", "strategy breakdowns"],
        "medium": ["questions about growth", "tool recommendations", "milestone celebrations"],
        "low": ["generic motivation", "product launches without context", "affiliate links"],
    },
    "marketing": {
        "high": ["data-driven case studies", "strategy teardowns", "A/B test results", "channel deep-dives"],
        "medium": ["tool reviews", "career discussions", "trend analysis"],
        "low": ["self-promotion", "generic tips", "course promotion"],
    },
    "general": {
        "high": ["helpful answers", "detailed guides", "personal experiences"],
        "medium": ["discussion starters", "resource sharing", "questions"],
        "low": ["self-promotion", "low-effort posts", "reposts"],
    },
}

# Subreddit category mapping
SUBREDDIT_CATEGORIES = {
    "programming": "tech", "webdev": "tech", "devtools": "tech",
    "coding": "tech", "learnprogramming": "tech", "selfhosted": "tech",
    "startups": "business", "Entrepreneur": "business", "smallbusiness": "business",
    "SaaS": "business", "microsaas": "business", "indiehackers": "business",
    "SEO": "marketing", "digital_marketing": "marketing",
    "content_marketing": "marketing", "GrowthHacking": "marketing",
    "marketing": "marketing", "socialmedia": "marketing",
}

# Optimal posting times (UTC) by subreddit type
POSTING_TIMES = {
    "tech": {"best_hours": [14, 15, 16], "best_days": ["Tuesday", "Wednesday", "Thursday"]},
    "business": {"best_hours": [13, 14, 15], "best_days": ["Monday", "Tuesday", "Wednesday"]},
    "marketing": {"best_hours": [14, 15, 16], "best_days": ["Tuesday", "Wednesday"]},
    "general": {"best_hours": [13, 14, 15, 16], "best_days": ["Monday", "Tuesday", "Wednesday", "Thursday"]},
}


def get_content_strategy(subreddit_name: str) -> ContentStrategy:
    """
    Generate a content strategy for a specific subreddit.

    Args:
        subreddit_name: Name of the subreddit (without r/ prefix)

    Returns:
        ContentStrategy with recommended content types, timing, and approach
    """
    category = SUBREDDIT_CATEGORIES.get(subreddit_name, "general")
    effectiveness = CONTENT_EFFECTIVENESS.get(category, CONTENT_EFFECTIVENESS["general"])
    timing = POSTING_TIMES.get(category, POSTING_TIMES["general"])

    strategy = ContentStrategy(
        subreddit=subreddit_name,
        content_types=effectiveness["high"] + effectiveness["medium"][:2],
        posting_frequency="2-3 comments per day, 1 post per week",
        best_days=timing["best_days"],
        best_hours_utc=timing["best_hours"],
        tone=_get_subreddit_tone(subreddit_name),
        topics=_get_trending_topics(category),
        avoid=effectiveness["low"],
    )

    strategy.effort_score = calculate_effort_score(subreddit_name)
    return strategy


def calculate_effort_score(subreddit_name: str) -> float:
    """
    Calculate the effort required to build karma in a subreddit.

    Scale: 1.0 (easy) to 10.0 (very difficult)

    Args:
        subreddit_name: Name of the subreddit

    Returns:
        Effort score as a float
    """
    # Base effort by category
    category = SUBREDDIT_CATEGORIES.get(subreddit_name, "general")
    base_scores = {
        "tech": 5.0,
        "business": 6.0,
        "marketing": 5.5,
        "general": 4.0,
    }
    score = base_scores.get(category, 5.0)

    # Adjust for known difficulty factors
    strict_subreddits = {"Entrepreneur", "programming", "startups"}
    easy_subreddits = {"SideProject", "IMadeThis", "AlphaAndBetaUsers", "indiehackers"}

    if subreddit_name in strict_subreddits:
        score += 2.0
    elif subreddit_name in easy_subreddits:
        score -= 2.0

    return round(max(1.0, min(10.0, score)), 1)


def find_hot_topics(subreddit_name: str) -> list[dict]:
    """
    Identify currently trending topics and recurring themes in a subreddit.

    Args:
        subreddit_name: Name of the subreddit

    Returns:
        List of topic dictionaries with name, frequency, and engagement_potential
    """
    category = SUBREDDIT_CATEGORIES.get(subreddit_name, "general")

    # Common evergreen topics by category
    topic_map = {
        "tech": [
            {"name": "Best practices and code quality", "frequency": "daily", "engagement_potential": "high"},
            {"name": "New framework/tool comparisons", "frequency": "weekly", "engagement_potential": "very high"},
            {"name": "Career advice and job market", "frequency": "daily", "engagement_potential": "high"},
            {"name": "Debugging and troubleshooting", "frequency": "daily", "engagement_potential": "medium"},
            {"name": "Side project showcases", "frequency": "weekly", "engagement_potential": "medium"},
        ],
        "business": [
            {"name": "Revenue milestones and metrics", "frequency": "weekly", "engagement_potential": "very high"},
            {"name": "Customer acquisition strategies", "frequency": "daily", "engagement_potential": "high"},
            {"name": "Pricing strategies", "frequency": "weekly", "engagement_potential": "high"},
            {"name": "Failure post-mortems", "frequency": "weekly", "engagement_potential": "very high"},
            {"name": "Tool and stack recommendations", "frequency": "daily", "engagement_potential": "medium"},
        ],
        "marketing": [
            {"name": "SEO strategy changes", "frequency": "weekly", "engagement_potential": "very high"},
            {"name": "Content marketing results", "frequency": "weekly", "engagement_potential": "high"},
            {"name": "Paid ads optimization", "frequency": "daily", "engagement_potential": "high"},
            {"name": "Social media algorithm updates", "frequency": "weekly", "engagement_potential": "high"},
            {"name": "Marketing tool reviews", "frequency": "weekly", "engagement_potential": "medium"},
        ],
        "general": [
            {"name": "How-to guides", "frequency": "daily", "engagement_potential": "high"},
            {"name": "Community discussions", "frequency": "daily", "engagement_potential": "medium"},
            {"name": "Resource recommendations", "frequency": "weekly", "engagement_potential": "medium"},
        ],
    }

    return topic_map.get(category, topic_map["general"])


def generate_karma_roadmap(
    target_subreddits: list[str],
    current_karma: int = 0,
    weeks_available: int = 8,
) -> KarmaRoadmap:
    """
    Generate a phased karma building roadmap across multiple subreddits.

    Args:
        target_subreddits: List of subreddit names to build karma in
        current_karma: User's current karma count
        weeks_available: How many weeks the user can dedicate

    Returns:
        KarmaRoadmap with phased approach and estimated karma gains
    """
    roadmap = KarmaRoadmap(
        target_subreddits=target_subreddits,
        total_weeks=weeks_available,
    )

    # Sort subreddits by effort (easiest first)
    sorted_subs = sorted(target_subreddits, key=lambda s: calculate_effort_score(s))

    # Phase 1: Observation and easy wins (Week 1-2)
    roadmap.phases.append({
        "name": "Observer & Commenter",
        "weeks": "1-2",
        "activities": [
            "Subscribe to all target subreddits and observe for patterns",
            f"Start commenting helpfully in easiest subreddits: {', '.join(sorted_subs[:3])}",
            "Identify top contributors and study their approach",
            "Note recurring questions you can answer with expertise",
        ],
        "target_karma": 50,
        "focus_subreddits": sorted_subs[:3],
    })

    # Phase 2: Active commenting (Week 3-4)
    roadmap.phases.append({
        "name": "Active Contributor",
        "weeks": "3-4",
        "activities": [
            "Comment 3-5 times daily with genuinely helpful responses",
            "Answer questions in detail — be the most helpful response",
            f"Expand to: {', '.join(sorted_subs[3:6]) if len(sorted_subs) > 3 else 'continue in current subreddits'}",
            "Start bookmarking topics for future original posts",
        ],
        "target_karma": 200,
        "focus_subreddits": sorted_subs[:6],
    })

    # Phase 3: Content creation (Week 5-6)
    roadmap.phases.append({
        "name": "Content Creator",
        "weeks": "5-6",
        "activities": [
            "Publish first original post in most comfortable subreddit",
            "Share a how-to guide, case study, or resource list",
            "Continue daily commenting to maintain presence",
            "Engage with responses to your posts — build relationships",
        ],
        "target_karma": 500,
        "focus_subreddits": sorted_subs[:6],
    })

    # Phase 4: Strategic growth (Week 7+)
    roadmap.phases.append({
        "name": "Strategic Grower",
        "weeks": f"7-{weeks_available}",
        "activities": [
            "Post original content weekly in 2-3 subreddits",
            "Begin naturally mentioning your product where relevant",
            "Cross-reference your posts when genuinely helpful",
            f"Expand to remaining subreddits: {', '.join(sorted_subs[6:]) if len(sorted_subs) > 6 else 'deepen presence in current communities'}",
        ],
        "target_karma": 1000,
        "focus_subreddits": sorted_subs,
    })

    roadmap.estimated_karma_gain = sum(
        phase["target_karma"] for phase in roadmap.phases
    )

    return roadmap


def _get_subreddit_tone(subreddit_name: str) -> str:
    tone_map = {
        "programming": "technical, precise, no-nonsense",
        "webdev": "technical but friendly, open to beginners",
        "startups": "candid, data-driven, story-focused",
        "Entrepreneur": "professional, advice-oriented",
        "SaaS": "metrics-focused, tactical, transparent",
        "smallbusiness": "practical, supportive, experience-based",
        "SEO": "data-driven, tactical, skeptical of hype",
        "indiehackers": "casual, supportive, builder-focused",
        "microsaas": "niche-focused, metrics-loving, helpful",
        "marketing": "strategic, results-oriented",
    }
    return tone_map.get(subreddit_name, "helpful and conversational")


def _get_trending_topics(category: str) -> list[str]:
    topics = {
        "tech": ["AI/LLM integration", "developer experience", "open source", "performance optimization"],
        "business": ["bootstrapping vs funding", "pricing strategies", "first 100 customers", "churn reduction"],
        "marketing": ["AI in marketing", "content distribution", "SEO changes", "community-led growth"],
        "general": ["productivity", "tools and resources", "learning paths", "project management"],
    }
    return topics.get(category, topics["general"])
