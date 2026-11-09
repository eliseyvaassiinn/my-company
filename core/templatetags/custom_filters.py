from django import template

register = template.Library()


@register.filter
def replace_a(value):
    return value.replace('А', 'І')