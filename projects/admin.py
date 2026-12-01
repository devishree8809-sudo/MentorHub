from django.contrib import admin
from .models import Project, Checkpoint


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'student',
        'assigned_by',
        'technology',
        'status',
        'created_at'
    )

    list_filter = ('status', 'technology', 'created_at')

    search_fields = (
        'title',
        'student__username',
        'assigned_by__username',
        'technology'
    )

    ordering = ('-created_at',)
    date_hierarchy = 'created_at'
    list_per_page = 20

    list_select_related = ('student', 'assigned_by')

    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Project Information', {
            'fields': ('title', 'description', 'technology')
        }),
        ('Assignment Details', {
            'fields': ('student', 'assigned_by')
        }),
        ('Project Status', {
            'fields': ('status', 'created_at', 'updated_at')
        }),
    )


@admin.register(Checkpoint)
class CheckpointAdmin(admin.ModelAdmin):

    list_display = (
        'project',
        'name',
        'status',
        'mentor',
        'submitted_at',
        'reviewed_at'
    )

    list_filter = ('name', 'status', 'submitted_at', 'reviewed_at')

    search_fields = (
        'project__title',
        'project__student__username',
        'mentor__username',
        'student_submission',
        'mentor_feedback'
    )

    ordering = ('project', 'id')
    list_per_page = 20

    list_select_related = ('project', 'mentor')

    fieldsets = (
        ('Checkpoint Information', {
            'fields': ('project', 'name', 'status')
        }),
        ('Student Submission', {
            'fields': ('student_submission', 'submitted_at')
        }),
        ('Mentor Review', {
            'fields': ('mentor', 'mentor_feedback', 'reviewed_at')
        }),
    )