from django.shortcuts import render
from .models import Post
from django.shortcuts import get_object_or_404
# Create your views here.

def home(request):
    post = Post.objects.all()
    return render(request, "app1/home.html", {"post":post})

def details(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    return render(request, "app1/details.html", {'post': post})