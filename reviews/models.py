
from django.db import models
from django.contrib.auth.models import User
from projects.models import Project


class Review(models.Model):

    REVIEW_STATUS = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('needs_changes', 'Needs Changes'),
    ]

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    mentor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='mentor_reviews'
    )

    comments = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=REVIEW_STATUS,
        default='pending'
    )

    reviewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.project.title} - {self.status}"
