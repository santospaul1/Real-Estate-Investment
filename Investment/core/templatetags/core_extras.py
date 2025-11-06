import json
from django import template

register = template.Library()

@register.filter
def pluck(items, key):
    """Extract a list of specific keys from a list of dicts."""
    if not items:
        return json.dumps([])
    return json.dumps([i.get(key, 0) for i in items])
