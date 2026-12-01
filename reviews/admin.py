from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = (
        'project',
        'mentor',
        'status',
        'reviewed_at'
    )

    list_filter = ('status', 'reviewed_at')

    search_fields = (
        'project__title',
        'project__student__username',
        'mentor__username',
        'comments'
    )

    ordering = ('-reviewed_at',)
    date_hierarchy = 'reviewed_at'
    list_per_page = 20

    list_select_related = ('project', 'mentor')

    readonly_fields = ('reviewed_at',)

    fieldsets = (
        ('Review Details', {
            'fields': ('project', 'mentor', 'status')
        }),
        ('Mentor Feedback', {
            'fields': ('comments',)
        }),
        ('Review Date', {
            'fields': ('reviewed_at',)
        }),
    )