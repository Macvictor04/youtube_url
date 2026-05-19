from django.db import models
from django.contrib.auth.models import User
class Channel(models.Model):
     channel_id = models.CharField(max_length=250, null=True, blank=True, unique=True)
     channel_title = models.CharField(max_length=500, blamk=True, null=True)
     subscriber_count = models.IntegerField(default=0)
     last_updated = models.DateTimeField(auto_now=True)

     def __str__(self):
          return f"{self.channel_title}"

# Create your models here.
class LinkAnalyzer(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    description = models.TextField(blank=True, null=True)
    title = models.CharField(max_length=70, blank=True, null=True)
    category = models.CharField(max_length=20)
    youtube_url = models.URLField()
    video_id = models.CharField(max_length=20)
    title_hook_score = models.FloatField(default=0.0)
    engagement_rate = models.FloatField(default=0.0)
    velocity_vph = models.FloatField(default=0.0)
    performance_multiplier = models.FloatField(default=1.0)
    views = models.BigIntegerField(default=0)
    likes = models.BigIntegerField(default=0)
    comments = models.BigIntegerField(default=0)
    channel = models.ForeignKey(Channel, on_delete=models.CASCADE)
    duration_seconds = models.IntegerField(default=0)
    published_at = models.DateTimeField()
    analyzed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.youtube_url}"
    
class Profile(models.Model):
        user = models.OneToOneField(User, on_delete=models.CASCADE)
        img = models.ImageField(upload_to='profile/', null=True, blank=True)
        bio = models.TextField(blank=True, null=True)
        created_at = models.DateTimeField(auto_now_add=True)
        is_premium = models.BooleanField(default=False)
        stripe_customer_id = models.CharField(max_length=256, blank=True, null=True)
        subscription_status = models.CharField(max_length=100, default='free')
        search_this_month = models.IntegerField(default=0)
        last_search_date = models.DateTimeField(auto_now=True)

        def __str__(self):
            return f"{self.user.username} - {self.subscription_status}"

