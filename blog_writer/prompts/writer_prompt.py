"""
Writer prompt template for generating the full blog content.

This prompt instructs the model to write a complete, SEO-friendly,
human-readable blog post based on the outline, keywords, tone, and audience.
"""

WRITER_PROMPT_TEMPLATE: str = """\
You are an expert blog writer.

Write a complete, SEO-friendly blog post in Markdown format based on the following:

- Outline: {outline}
- Keywords to include naturally (do NOT stuff): {keywords}
- Target audience: {audience}
- Tone: {tone}

Requirements:
- Human readable and professional
- Well formatted Markdown
- Short paragraphs
- Bullet lists where appropriate
- Tables when useful
- Relevant examples
- FAQ section
- Conclusion

Return ONLY the blog content in Markdown format (no extra commentary).
"""

