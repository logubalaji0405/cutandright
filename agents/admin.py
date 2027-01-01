from django.contrib import admin
from .models import Comment, Contact, Editor, Like, Project, Feedback

@admin.register(Editor)
class EditorAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "created_at")
    search_fields = ("name", "role")

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "editor", "created_at")
    list_filter = ("editor", "created_at")
    search_fields = ("title", "description", "editor__name")

admin.site.register(Contact)
admin.site.register(Like)
admin.site.register(Comment)


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'rating',
        'created_at',
        'is_approved',
    )

    list_filter = ('rating', 'is_approved', 'created_at')

    search_fields = ('name', 'email', 'message')

    list_editable = ('is_approved',)

    readonly_fields = ('created_at',)