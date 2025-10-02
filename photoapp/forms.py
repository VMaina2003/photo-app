from django import forms
from .models import Profile, Photo

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'profile_picture']
        widgets = {
            "bio": forms.Textarea(
                attrs={
                    "class": "w-full p-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500",
                    "rows": 4,
                    "placeholder": "Tell us a bit about yourself...",
                }
            ),
            "profile_picture": forms.FileInput(
                attrs={
                    "class": "w-full rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500",
                }
            ),
        }

class PhotoUploadForm(forms.ModelForm):
    tags = forms.CharField(
        required=False,
        help_text="Comma-separated tags",
        widget=forms.TextInput(
            attrs={
                "class": "pl-10 w-full p-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500",
                "placeholder": "e.g. nature, sunset, travel",
            }
        ),
    )

    class Meta:
        model = Photo
        fields = ["title", "description", "image", "tags"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "pl-10 w-full p-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500",
                    "placeholder": "Enter photo title",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "w-full p-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500",
                    "rows": 3,
                    "placeholder": "Write a short description...",
                }
            ),
            "image": forms.ClearableFileInput(
                attrs={
                    "class": "hidden",  # hide default file input (your template handles it with a custom label)
                }
            ),
        }
