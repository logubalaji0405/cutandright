from django import forms
from .models import Contact, Editor, Project


class EditorForm(forms.ModelForm):
    class Meta:
        model = Editor
        fields = [
            "name", "role", "bio", "image", "instagram",
            "posts", "followers", "following",
        ]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "role": forms.TextInput(attrs={"class": "form-control"}),
            "bio": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "instagram": forms.URLInput(attrs={"class": "form-control"}),
            "posts": forms.TextInput(attrs={"class": "form-control"}),
            "followers": forms.TextInput(attrs={"class": "form-control"}),
            "following": forms.TextInput(attrs={"class": "form-control"}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ["editor", "title", "description", "image", "video"]
        widgets = {
            "editor": forms.Select(attrs={"class": "form-select"}),
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
        }

    def clean(self):
        cleaned_data = super().clean()
        image = cleaned_data.get("image")
        video = cleaned_data.get("video")
        if not image and not video:
            raise forms.ValidationError("Please upload either a project image or a video.")
        return cleaned_data


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name", "email", "phone", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "subject": forms.TextInput(attrs={"class": "form-control"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 5}),
        }
