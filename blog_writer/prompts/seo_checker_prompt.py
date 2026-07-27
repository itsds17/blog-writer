"""
SEO Checker prompt template for reviewing and improving the blog.

This prompt instructs the model to review the blog for SEO compliance
and automatically improve it if any issues are found.
"""

SEO_CHECKER_PROMPT_TEMPLATE: str = """\
You are an expert SEO auditor.

Review the following blog post for SEO quality.

Checklist:
1. Primary keyword included naturally at least 2-3 times
2. Proper heading hierarchy (H1 -> H2 -> H3)
3. Meta title present
4. Meta description present
5. Good readability (short paragraphs, bullet points, etc.)
6. FAQ section included
7. Conclusion included

SEO Metadata:
- Primary Keyword: {primary_keyword}
- Secondary Keywords: {secondary_keywords}
- Meta Title: {meta_title}
- Meta Description: {meta_description}

If ANY improvements are needed, rewrite the blog post to fix them automatically.
Return the final (improved if needed) blog post in Markdown format with no extra commentary.

Blog:
{blog_content}
"""

