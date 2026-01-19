from django import template
from Site.models import Team

register = template.Library()

@register.filter
def format_school(value):
    """Format school name for display (replace hyphens, handle A&M/A&T)"""
    # Strip gender suffix first for display
    value = remove_gender(value)
    if "-am-" in value or value.endswith("-am"):
        value = value.replace("-am", "-a&m")
    if "-at-" in value or value.endswith("-at"):
        value = value.replace("-at", "-a&t")
    return value.replace("-", " ").title()

@register.filter
def remove_gender(value):
    """Remove /men, /women, -men, or -women suffixes from school names"""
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

@register.filter
def format_conference(value):
    """Format conference abbreviation for display"""
    if value == "ivy":
        return "Ivy"
    elif value == "pac-12":
        return "Pac-12"
    if len(value) == 3 or len(value) == 4:
        return value.upper()    
    else:
        return value.replace("-", " ").title()

@register.filter
def get_school(team_id):
    """Get school name from team ID"""
    try:
        team = Team.objects.get(id=team_id)
        return team.name
    except Team.DoesNotExist:
        return ""
