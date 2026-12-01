from django.shortcuts import render,redirect
from moviesapp.models import movie


def add_movie(request):
    if request.method == 'POST':
        name = request.POST['movie_name']
        actor = request.POST['actor']
        actress = request.POST['actress']
        date = request.POST['release_date']
        director = request.POST['director']
        producer = request.POST['producer']
        
        movie.objects.create(movie_name=name, actor=actor, actress=actress,
                             release_date=date, director=director, producer=producer)
        
        return redirect('movie_list')
    return render(request, 'add_movie.html')

def movie_list(request):
    movies = movie.objects.all()
    return render(request, 'list_movies.html', {'movies': movies})

def delete_movie(request,id):
    if request.method == 'POST':
        movie.objects.filter(id=id).delete()
    return redirect('movie_list')