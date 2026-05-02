from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views.decorators.http import require_http_methods
from .models import Movie, Review
from .predict import predict_rating
from .forms import ReviewForm
from django.db.models import Avg
from django.db.models.functions import Coalesce

def movie_list(request):
    movies = Movie.objects.annotate(avg_rating=Avg('reviews__rating'))
    return render(request, 'movie_list.html', {'movies': movies})

# 추가된 부분
def sorted_movie_list(request):
    sort_by = request.GET.get('sort_by', 'rating')
    if sort_by == 'title':
        movies = Movie.objects.annotate(avg_rating=Avg('reviews__rating')).order_by('title')
    else:  # Default sorting by rating
        movies = Movie.objects.annotate(avg_rating=Avg('reviews__rating')).order_by('-avg_rating')
    
    html = render_to_string('movie_list_items.html', {'movies': movies})
    return JsonResponse({'html': html})


def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.movie = movie
            review.rating = predict_rating(form.cleaned_data['content'])
            review.save()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                html = render_to_string('review_item.html', {'review': review}, request=request)
                return JsonResponse({'html': html})
    else:
        form = ReviewForm()
    
    reviews = movie.reviews.all().order_by('-id')
    return render(request, 'movie_detail.html', {'movie': movie, 'reviews': reviews, 'form': form})


