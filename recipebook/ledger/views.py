from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView
from django.views.generic import CreateView

from .models import Recipe
from .forms import RecipeForm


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
