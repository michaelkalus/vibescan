from django import template

register = template.Library()


@register.filter
def md_cell(value):
    """Make external text safe for one markdown table cell (single line, no bare pipes)."""
    return " ".join(str(value).split()).replace("|", "\\|")
