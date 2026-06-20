from django.db import models
from django.contrib.auth.models import User


class Post(models.Model):
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    content = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.author.username} - {self.created_at}"


class Comment(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    content = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.author.username} commented on {self.post}"

class Like(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    class Meta:
        unique_together = ('post', 'user')


        def __str__(self):
            return f"{self.user.username} liked {self.post}"

            class Profile(models.Model):
                user = models.OneToOneField(
                    User,
                    on_delete=models.CASCADE
                )

                bio = models.TextField(blank=True)
                profile_picture = models.ImageField(
                    upload_to='profile_pictures/',
                    blank=True,
                    null=True
                )

                def __str__(self):
                    return f"{self.user.username}'s profile"