from django.shortcuts import render
from .forms import AutorForm, CategoriaForm, PostForm
from .models import Post


def index(request):
    return render(request, "blog/index.html")

def crear_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = AutorForm()

    return render(request, 'blog/autor_form.html', {'form': form})

def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = CategoriaForm()

    return render(request, 'blog/categoria_form.html', {'form': form})


def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = PostForm()

    return render(request, 'blog/post_form.html', {'form': form})

def buscar_post(request):
    return render(request, 'blog/buscar.html')


def resultados_busqueda(request):
    if request.GET['titulo']:
        titulo = request.GET['titulo']
        posts = Post.objects.filter(titulo__icontains=titulo)
        return render(request, 'blog/resultados.html', {'posts': posts})

    return render(request, 'blog/buscar.html')