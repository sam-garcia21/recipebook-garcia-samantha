from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import TemplateView
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView
from django.views.generic import CreateView

from .models import Recipe, RecipeImage
from .forms import RecipeForm, RecipeImageForm


class RecipeListView(ListView):
    model = Recipe
    template_name = "recipe_list.html"


class RecipeDetailView(LoginRequiredMixin, DetailView):
    login_url = '/accounts/login/'
    model = Recipe
    template_name = "recipe_detail.html"


class RecipeCreateView(LoginRequiredMixin, CreateView):
    login_url = '/accounts/login/'
    model = Recipe
    template_name = 'recipe_add.html'
    form_class = RecipeForm


class RecipeImageCreateView(LoginRequiredMixin, CreateView):
    login_url = '/accounts/login/'
    model = RecipeImage
    template_name = 'recipe_add.html'
    form_class = RecipeImageForm

    def get_success_url(self):
        return reverse_lazy('ledger:recipe_detail', kwargs={'pk': self.object.recipe.pk})
