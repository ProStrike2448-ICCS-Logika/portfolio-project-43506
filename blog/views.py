from django.forms import BaseModelForm
from django.http import HttpRequest, JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic
from rest_framework import generics

from . import forms, models, serializers


class IndexView(generic.RedirectView):
    pattern_name = 'blog:index'


class CategoryCreateView(generic.CreateView):
    form_class = forms.CategoryCreationForm
    template_name = 'blog/category_create_form.html'

    def get_success_url(self) -> str:
        return self.request.GET.get('next') or reverse_lazy('blog:article-create')

    def form_valid(self, form: BaseModelForm):
        self.object = form.save()
        if self.request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'pk': self.object.pk, 'name': self.object.name})
        return super().form_valid(form)


class TagCreateView(generic.CreateView):
    form_class = forms.TagCreationForm
    template_name = 'blog/tag_create_form.html'

    def get_success_url(self) -> str:
        return self.request.GET.get('next') or reverse_lazy('blog:article-create')

    def form_valid(self, form: BaseModelForm):
        self.object = form.save()
        if self.request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'pk': self.object.pk, 'name': self.object.name})
        return super().form_valid(form)


class ArticleListView(generic.ListView):
    model = models.Article
    context_object_name = 'articles'
    template_name = 'blog/index.html'
    paginate_by = 2

    def get(self, request: HttpRequest):
        super().get(request)

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':  # AJAX
            return render(request, 'blog/article_list.html', context=self.get_context_data())

        return render(request, self.template_name, context=self.get_context_data())


class ArticleDetailView(generic.DetailView):
    model = models.Article
    context_object_name = 'article'
    template_name = 'blog/article_detail.html'


class ArticleCreateView(generic.CreateView):
    form_class = forms.ArticleCreationForm
    template_name = 'blog/article_create_form.html'


class ArticleUpdateView(generic.UpdateView):
    model = models.Article
    form_class = forms.ArticleCreationForm
    template_name = 'blog/article_update.html'


class ArticleDeleteView(generic.DeleteView):
    model = models.Article
    template_name = 'blog/article_delete.html'
    success_url = reverse_lazy('blog:index')


class ArticleListAPI(generics.ListCreateAPIView):
    queryset = models.Article.objects.all()
    serializer_class = serializers.ArticleSerializer


class ArticleDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = models.Article.objects.all()
    serializer_class = serializers.ArticleSerializer
