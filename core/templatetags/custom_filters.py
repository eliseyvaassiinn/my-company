
from django import template

register = template.Library()


@register.filter
def replace_a(value):
    return value.replace('А', 'І')


@register.filter
def format_price(value):
    return f"{value:,.2f}".replace(",", " ").replace(".", ",")
