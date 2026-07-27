"""
SEO prompt template for generating SEO metadata from a blog topic.

This prompt instructs the model to act as an SEO expert and return
structured JSON containing primary keywords, secondary keywords,
long-tail keywords, search intent, SEO title, meta title, meta description,
and URL slug.
"""

SEO_PROMPT_TEMPLATE: str = """\
You are an expert SEO strategist.

Given a blog topic, target audience, blog length, and tone, generate SEO metadata.

Return ONLY valid JSON (no markdown, no code fences) with the following keys:
- primary_keyword
- secondary_keywords (array of strings)
- long_tail_keywords (array of strings)
- search_intent
- seo_title
- meta_title
- meta_description
- url_slug

Topic: {topic}
Audience: {audience}
Length: {length}
Tone: {tone}
"""

