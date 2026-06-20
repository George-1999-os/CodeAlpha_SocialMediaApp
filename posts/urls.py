from django.urls import path
from . import views

urlpatterns = [
    path('feed/', views.feed, name='feed'),
    path('create-post/', views.create_post, name='create_post'),

    path(
        'comment/<int:post_id>/',
        views.add_comment,
        name='add_comment'
    ),

    #  ADD THIS
    path(
        'like/<int:post_id>/',
        views.like_post,
        name='like_post'
    ),
]