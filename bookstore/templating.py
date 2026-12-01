from jinja2 import Markup, contextfilter, escape


@contextfilter
def highlight(context, text, term):
    """Wraps each occurrence of term in a highlight tag, escaping everything else."""
    if not term:
        return escape(text)
    tag = context.get("highlight_tag", "mark")
    escaped_text = str(escape(text))
    escaped_term = str(escape(term))
    return Markup(escaped_text.replace(escaped_term, f"<{tag}>{escaped_term}</{tag}>"))


def register_filters(app):
    app.jinja_env.filters["highlight"] = highlight
