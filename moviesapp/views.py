from django.shortcuts import render,redirect
from moviesapp.models import movie
from moviesapp.forms import MovieForm


def add_movie(request):
    form = MovieForm()
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('movie_list')
    return render(request, 'add_movie.html', {'form': form})

def movie_list(request):
    movies = movie.objects.all()
    return render(request, 'list_movies.html', {'movies': movies})

def delete_movie(request,id):
    if request.method == 'POST':
        movie.objects.filter(id=id).delete()
    return redirect('movie_list')