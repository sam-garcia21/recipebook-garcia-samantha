from django.contrib import admin

from .models import Recipe, RecipeIngredient, Ingredient


class RecipeIngredientInline(admin.TabularInline):
    model = RecipeIngredient


class RecipeAdmin(admin.ModelAdmin):
    model = Recipe
    inlines = [RecipeIngredientInline]

    search_fields = ('name', 'author__name')

    list_display = ('name', 'author__name', 'created_on', 'updated_on')

    list_filter = ('name', 'author__name')

    fieldsets = [
        ('Details', {
            'fields': [
                'name',
            ]
        })
    ]


admin.site.register(Recipe, RecipeAdmin)

# Register your models here.
