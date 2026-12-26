from django import forms

from . import models


class CategoryCreationForm(forms.ModelForm):
    class Meta:
        model = models.Category
        fields = '__all__'


class TagCreationForm(forms.ModelForm):
    class Meta:
        model = models.Tag
        fields = '__all__'


class ArticleCreationForm(forms.ModelForm):
    class Meta:
        model = models.Article
        exclude = ['created_date']
