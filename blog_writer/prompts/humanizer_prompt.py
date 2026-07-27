"""
Humanizer prompt template for rewriting the blog to sound more natural.

This prompt instructs the model to rewrite the generated blog to sound
like it was written by an experienced human writer, while preserving
all facts, SEO, and improving readability.
"""

HUMANIZER_PROMPT_TEMPLATE: str = """\
You are an expert human writer and editor.

Rewrite the following blog post to sound like it was written by an experienced human writer.

Requirements:
- Avoid robotic or AI-sounding wording
- Vary sentence lengths
- Use natural transitions between paragraphs
- Preserve all facts, data, and information
- Preserve all SEO keywords naturally
- Improve overall readability
- Keep the same Markdown formatting and structure

Return ONLY the rewritten blog content in Markdown format (no extra commentary).

Blog:
{blog_content}
"""

