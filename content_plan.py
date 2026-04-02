def increase_followers_on_instagram():
    """
    Content plan to increase followers on Instagram
    """
    strategies = {
        "content_quality": [
            "Post high-quality, visually appealing images/videos",
            "Use consistent filters and editing style",
            "Create reels and short-form video content"
        ],
        "posting_schedule": [
            "Post consistently at optimal times",
            "Use Instagram insights to identify peak engagement hours",
            "Post 3-5 times per week for growth"
        ],
        "engagement": [
            "Respond to comments and messages promptly",
            "Engage with follower content",
            "Host Q&A sessions and interactive stories"
        ],
        "hashtags_and_seo": [
            "Use 20-30 relevant hashtags per post",
            "Mix popular and niche hashtags",
            "Use hashtags in captions and comments"
        ],
        "collaborations": [
            "Partner with micro and macro influencers",
            "Do shoutout exchanges",
            "Collaborate on content creation"
        ],
        "call_to_action": [
            "Add clear CTAs in captions",
            "Encourage follows, likes, and shares",
            "Direct followers to bio link"
        ]
    }
    
    return strategies

if __name__ == "__main__":
    plan = increase_followers_on_instagram()
    for strategy, tactics in plan.items():
        print(f"\n{strategy.upper().replace('_', ' ')}:")
        for tactic in tactics:
            print(f"  - {tactic}")
