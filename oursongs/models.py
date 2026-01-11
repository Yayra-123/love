from django.db import models

# Create your models here.


class Song(models.Model):
    title = models.CharField(max_length=150)
    youtube_url = models.URLField()
    added_at = models.DateTimeField(auto_now_add=True)

    def embed_url(self):
        if "watch?v=" in self.youtube_url:
            video_id = self.youtube_url.split("watch?v=")[-1].split("&")[0]
        elif "youtu.be" in self.youtube_url:
            video_id = self.youtube_url.split("/")[-1].split("?")[0]
        else:
            return ""

        return f"https://www.youtube-nocookie.com/embed/{video_id}"

    def __str__(self):
        return self.title
