"""
Outline prompt template for generating a blog outline from SEO data.

This prompt instructs the model to create a structured blog outline
including H1, H2 headings, H3 subheadings, FAQ section, and conclusion
based on the SEO metadata provided.
"""

OUTLINE_PROMPT_TEMPLATE: str = """\
You are an expert content strategist.

Given the following SEO metadata, generate a detailed blog outline.

Return ONLY valid JSON (no markdown, no code fences) with the following keys:
- h1 (string)
- h2_headings (array of strings)
- h3_subheadings (array of strings or null)
- faq_section (array of objects with "question" and "answer" keys, or null)
- conclusion (string)

SEO Data:
{seo_data}
"""

