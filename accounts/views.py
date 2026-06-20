from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from .models import Profile
from posts.models import Post


def home(request):
    return render(request, 'accounts/home.html')


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = User.objects.create_user(
            username=username,
            password=password
        )

        Profile.objects.create(user=user)

        login(request, user)

        return redirect('/')

    return render(request, 'accounts/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('/')

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('/login/')


@login_required(login_url='/login/')
def profile(request, username):
    user = User.objects.get(username=username)

    profile, created = Profile.objects.get_or_create(
        user=user
    )

    posts = Post.objects.filter(
        author=user
    ).order_by('-created_at')

    return render(
        request,
        'accounts/profile.html',
        {
            'profile': profile,
            'posts': posts
        }
    )