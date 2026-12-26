from django import forms

from .models import Application, Review


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = [
            "name",
            "phone",
            "instrument",
            "age",
            "application_type",
            "message",
        ]


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["name", "text", "rating"]
