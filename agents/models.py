from django.db import models


class Editor(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    bio = models.TextField()
    image = models.ImageField(upload_to="editors/")
    instagram = models.URLField()
    posts = models.CharField(max_length=20, default="0")
    followers = models.CharField(max_length=20, default="0")
    following = models.CharField(max_length=20, default="0")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name


class Project(models.Model):
    editor = models.ForeignKey(
        Editor, on_delete=models.CASCADE, related_name="projects"
    )
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="projects/images/", blank=True, null=True)
    video = models.FileField(upload_to="projects/videos/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Like(models.Model):
    # Keep editor FK to preserve existing records and compatibility.
    editor = models.ForeignKey(Editor, on_delete=models.CASCADE)
    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name="likes",
        blank=True, null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)


class Comment(models.Model):
    # Keep editor FK to preserve existing records and compatibility.
    editor = models.ForeignKey(Editor, on_delete=models.CASCADE)
    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name="comments",
        blank=True, null=True
    )
    name = models.CharField(max_length=100)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    subject = models.CharField(max_length=200, blank=True, null=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
class Feedback(models.Model):
    RATING_CHOICES = [
        (5, 'Excellent'),
        (4, 'Very Good'),
        (3, 'Good'),
        (2, 'Average'),
        (1, 'Needs Improvement'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    rating = models.IntegerField(choices=RATING_CHOICES)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.rating} Stars"

    class Meta:
        ordering = ['-created_at']