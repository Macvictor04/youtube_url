from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class LinkAnalyzer(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    description = models.TextField(blank=True, null=True)
    title = models.CharField(max_length=70, blank=True, null=True)
    category = models.CharField(max_length=20)
    youtube_url = models.URLField()
    video_id = models.CharField(max_length=20)
    hook_score = models.IntegerField(default=0)
    engagement_score = models.IntegerField(default=0)
    viral_score = models.IntegerField(default=0)
    views = models.BigIntegerField(default=0)
    likes = models.BigIntegerField(default=0)
    comments = models.BigIntegerField(default=0)
    channel = models.CharField(max_length=255,blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.youtube_url}"
    
class Profile(models.Model):
        user = models.OneToOneField(User, on_delete=models.CASCADE)
        img = models.ImageField(upload_to='profile/', null=True, blank=True)
        bio = models.TextField(blank=True, null=True)
        created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return f"{self.user.username}"

