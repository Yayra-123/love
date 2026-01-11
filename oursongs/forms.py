from django import forms
from .models import Song


class SongForm(forms.ModelForm):
    class Meta:
        model = Song
        fields = ['title', 'youtube_url']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Titre de la chanson',
                'class': 'input-title',
                'style': 'padding:10px; width:300px; border-radius:5px; border:none;'
            }),
            'youtube_url': forms.URLInput(attrs={
                'placeholder': 'Lien YouTube',
                'class': 'input-url',
                'style': 'padding:10px; width:300px; border-radius:5px; border:none;'
            }),
        }
