from django.db import models
from django.contrib.auth.models import User


class Project(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    ]

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='student_projects'
    )
    assigned_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_projects'
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    technology = models.CharField(max_length=200)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Checkpoint(models.Model):

    CHECKPOINT_CHOICES = [
        ('proposal', 'Proposal'),
        ('design', 'Design'),
        ('core_build', 'Core Build'),
        ('live_demo', 'Live Demo'),
        ('hidden_challenge', 'Hidden Challenge'),
        ('defense', 'Defense'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('needs_changes', 'Needs Changes'),
        ('rejected', 'Rejected'),
    ]

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='checkpoints'
    )

    name = models.CharField(
        max_length=30,
        choices=CHECKPOINT_CHOICES
    )

    student_submission = models.TextField(blank=True)

    mentor = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='checkpoint_reviews'
    )

    mentor_feedback = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    submitted_at = models.DateTimeField(null=True, blank=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['id']
        constraints = [
            models.UniqueConstraint(
                fields=['project', 'name'],
                name='unique_checkpoint_per_project'
            )
        ]

    def __str__(self):
        return f'{self.project.title} - {self.get_name_display()}'