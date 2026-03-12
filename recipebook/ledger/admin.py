from django.contrib import admin

from .models import Recipe, RecipeIngredient, RecipeImage


class RecipeImageInline(admin.TabularInline):
    model = RecipeImage


class RecipeIngredientInline(admin.TabularInline):
    model = RecipeIngredient


class RecipeAdmin(admin.ModelAdmin):
    model = Recipe
    inlines = [RecipeIngredientInline, RecipeImageInline]

    search_fields = ('name', 'author__name')

    list_display = ('name', 'author__name', 'created_on', 'updated_on')

    list_filter = ('name', 'author__name')

    fieldsets = [
        ('Details', {
            'fields': [
                'name', 'author',
            ]
        })
    ]


admin.site.register(Recipe, RecipeAdmin)
