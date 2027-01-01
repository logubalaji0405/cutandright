from django.db import migrations, models
import django.db.models.deletion

def move_legacy_projects(apps, schema_editor):
    Editor = apps.get_model("agents", "Editor")
    Project = apps.get_model("agents", "Project")
    Like = apps.get_model("agents", "Like")
    Comment = apps.get_model("agents", "Comment")
    for editor in Editor.objects.all():
        old_image = getattr(editor, "project_image", None)
        old_video = getattr(editor, "project_video", None)
        old_description = getattr(editor, "project_description", None)
        has_engagement = Like.objects.filter(editor_id=editor.pk).exists() or Comment.objects.filter(editor_id=editor.pk).exists()
        if old_image or old_video or old_description or has_engagement:
            project = Project.objects.create(editor_id=editor.pk, title="Previous Project",
                description=old_description or "", image=old_image or "", video=old_video or "")
            Like.objects.filter(editor_id=editor.pk, project__isnull=True).update(project_id=project.pk)
            Comment.objects.filter(editor_id=editor.pk, project__isnull=True).update(project_id=project.pk)


def restore_legacy_projects(apps, schema_editor):
    """Restore the first separated project to the legacy Editor fields on rollback."""
    Editor = apps.get_model("agents", "Editor")
    Project = apps.get_model("agents", "Project")
    for editor in Editor.objects.all():
        project = Project.objects.filter(editor_id=editor.pk).order_by("created_at", "pk").first()
        if project:
            editor.project_image = project.image.name if project.image else None
            editor.project_video = project.video.name if project.video else None
            editor.project_description = project.description or ""
            editor.save(update_fields=["project_image", "project_video", "project_description"])


class Migration(migrations.Migration):
    dependencies = [("agents", "0002_comment_like")]
    operations = [
        migrations.CreateModel(name="Project", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=150)),
            ("description", models.TextField(blank=True)),
            ("image", models.ImageField(blank=True, null=True, upload_to="projects/images/")),
            ("video", models.FileField(blank=True, null=True, upload_to="projects/videos/")),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("editor", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="projects", to="agents.editor")),
        ], options={"ordering": ["-created_at"]}),
        migrations.AddField(model_name="like", name="project",
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="likes", to="agents.project")),
        migrations.AddField(model_name="comment", name="project",
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="comments", to="agents.project")),
        migrations.RunPython(move_legacy_projects, restore_legacy_projects),
        migrations.RemoveField(model_name="editor", name="project_image"),
        migrations.RemoveField(model_name="editor", name="project_video"),
        migrations.RemoveField(model_name="editor", name="project_description"),
    ]
