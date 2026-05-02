from django import template
from django.utils.safestring import mark_safe

register = template.Library()

@register.filter
def display_star_rating(rating):
    stars = '★★★★★'
    if rating is None or rating == 0:
        return mark_safe(f'<div class="star-rating"><div class="star-rating-bottom">{stars}</div></div>')
    
    percentage = (rating / 5) * 100
    return mark_safe(f'''
        <div class="star-rating">
            <div class="star-rating-top" style="width: {percentage}%">{stars}</div>
            <div class="star-rating-bottom">{stars}</div>
        </div>
    ''')