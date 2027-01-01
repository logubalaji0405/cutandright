from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ContactForm, EditorForm, ProjectForm
from .models import Comment, Editor, Like, Project


def home(request):
    editors = Editor.objects.all()
    return render(request, "home.html", {"editors": editors})


def editors(request):
    return render(request, "editors.html", {"editors": Editor.objects.all()})


def add_editor(request):
    if request.method == "POST":
        form = EditorForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("editors")
    else:
        form = EditorForm()
    return render(request, "add_editor.html", {"form": form})


def add_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("projects")
    else:
        form = ProjectForm()
    return render(request, "add_project.html", {"form": form})


def about(request):
    return render(request, "about.html")


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "contact.html", {"form": form})


def projects(request):
    project_list = Project.objects.select_related("editor").prefetch_related("likes", "comments")
    return render(request, "projects.html", {"projects": project_list})


@require_POST
def add_like(request, pk):
    project = get_object_or_404(Project, pk=pk)
    Like.objects.create(editor=project.editor, project=project)
    return JsonResponse({
        "success": True,
        "likes": project.likes.count(),
        "liked": True,
    })


@require_POST
def add_comment(request, pk):
    project = get_object_or_404(Project, pk=pk)
    name = (request.POST.get("name") or "").strip()
    comment_text = (request.POST.get("comment") or "").strip()

    if not name or not comment_text:
        return JsonResponse({"success": False, "error": "Name and comment are required."}, status=400)

    Comment.objects.create(
        editor=project.editor,
        project=project,
        name=name,
        comment=comment_text,
    )

    from django.utils.html import escape
    comments_html = ""
    for item in project.comments.order_by("-created_at"):
        comments_html += (
            '<div class="insta-comment">'
            f'<strong>{escape(item.name)}</strong><br>{escape(item.comment)}'
            '</div>'
        )

    return JsonResponse({"success": True, "comments": comments_html})

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Feedback

def submit_feedback(request):

    if request.method == "POST":

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        rating = request.POST.get('rating')
        message = request.POST.get('message', '').strip()

        if not all([name, email, rating, message]):
            messages.error(request, "Please fill in all fields.")
            return redirect('/#feedback')

        try:
            rating = int(rating)
            if rating not in range(1, 6):
                raise ValueError
        except (ValueError, TypeError):
            messages.error(request, "Please select a valid rating.")
            return redirect('/#feedback')

        Feedback.objects.create(
            name=name,
            email=email,
            rating=rating,
            message=message
        )

        messages.success(
            request,
            "Thank you! Your feedback has been submitted successfully."
        )

        return redirect('/#feedback')

    return redirect('/')