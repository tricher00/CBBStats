from django import template

register = template.Library()

@register.filter
def format_school(value):
    # Strip gender suffix first for display
    value = remove_gender(value)
    if "-am-" in value or value.endswith("-am"):
        value = value.replace("-am", "-a&m")
    if "-at-" in value or value.endswith("-at"):
        value = value.replace("-at", "-a&t")
    return value.replace("-", " ").title()

@register.filter
def remove_gender(value):
    # Handle /men and /women suffixes (from sports-reference URLs)
    if value.endswith("/men"):
        return value[:-4]
    if value.endswith("/women"):
        return value[:-6]
    # Also handle -men and -women just in case
    if value.endswith("-men"):
        return value[:-4]
    if value.endswith("-women"):
        return value[:-6]
    return value