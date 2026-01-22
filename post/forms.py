from django import forms
from .models import Articles

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Articles 
        fields = ('titre','contenu',)
    titre = forms.CharField(error_messages={"required":"vous devez renseigné le champ titre"},label="Titre",widget=forms.TextInput(attrs={"placeholder":"saisiz un titre","class":"form-control"}))
    contenu = forms.CharField(error_messages={"required":"vous devez ajouté le champ contenu"},label="Contenu",widget=forms.Textarea(attrs={"class":"form-control"}))
