
from django import forms
from .models import Profile


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile

        fields = [
            "avatar",
            "cover",
            "role",
            "bio",
            "skills",
        ]

        widgets = {
            "bio": forms.Textarea(
                attrs={
                    "rows": 3,
                    "maxlength": 200,
                    "placeholder": "Write something about yourself..."
                }
            ),

            "skills": forms.TextInput(
                attrs={
                    "placeholder": "Python, Django, SQL, Machine Learning"
                }
            ),
        }
