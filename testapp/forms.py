from django import forms
from testapp.models import MovieModel

class MovieModelForm(forms.ModelForm):
    class Meta:
        model=MovieModel
        fields="__all__"