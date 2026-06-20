from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Post, Comment, Like
from django.shortcuts import get_object_or_404


@login_required(login_url='/login/')
def feed(request):
    posts = Post.objects.all().order_by('-created_at')

    return render(
        request,
        'posts/feed.html',
        {'posts': posts}
    )


@login_required(login_url='/login/')
def create_post(request):
    if request.method == 'POST':
        content = request.POST['content']

        Post.objects.create(
            author=request.user,
            content=content
        )

        return redirect('feed')

    return render(
        request,
        'posts/create_post.html'
    )



@login_required(login_url='/login/')
def add_comment(request, post_id):
    post = Post.objects.get(id=post_id)

    if request.method == 'POST':
        content = request.POST['content']

        Comment.objects.create(
            post=post,
            author=request.user,
            content=content
        )

    return redirect('feed')


#  FIXED: no indentation here
@login_required(login_url='/login/')
def like_post(request, post_id):
    post = Post.objects.get(id=post_id)

    like, created = Like.objects.get_or_create(
        post=post,
        user=request.user
    )

    if not created:
        like.delete()

    return redirect('feed')