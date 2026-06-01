from django.db import models


class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)  # ✅ ADD THIS
    uploaded_file = models.FileField(upload_to='uploads/', null=True, blank=True)

    def __str__(self):
        return self.title
 