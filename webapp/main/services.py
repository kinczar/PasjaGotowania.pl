import unicodedata
from difflib import get_close_matches
from .models import Recipe
from django.db.models import Q
from forum.models import Post

#osobna funkcja do przetwarzania tekstu na potrzeby wyszukiwarki

def normalize_text(text):
    text = text.lower().strip()
    text = ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    )
    return text

#funkcja odpowiadająca wyłącznie za wyszukiwanie przybliżonych przepisów

def find_similar_recipes(query):
    all_recipes = Recipe.objects.all()

    title_map = {}

    for recipe in all_recipes:
        normalized_title = normalize_text(recipe.title)
        title_map[normalized_title] = recipe.id

    close_titles = get_close_matches(
        normalize_text(query),
        title_map.keys(),
        n=10,
        cutoff=0.6
    )

    matched_ids = [title_map[title] for title in close_titles]

    return Recipe.objects.filter(id__in=matched_ids)

#funkcja odpowiedziala za logikę wyszukiwania

def search_recipes(query):
    if not query:
        return []

    normal_results = Recipe.objects.filter(
        Q(title__icontains=query) |
        Q(description__icontains=query) |
        Q(ingredients__icontains=query)
    ).distinct()

    if normal_results.exists():
        return normal_results

    return find_similar_recipes(query)

#funkcja odpowiedzialna za pobieranie ulubionych przepisów i zapisanych postów z forum

def get_user_recipe_data(user):
    if not user.is_authenticated:
        return {
            "favorite_ids": [],
            "favorite_recipes": [],
            "saved_posts": None,
            "forum_posts_map": {},
        }

    favorite_ids = user.favorite_recipes.values_list('id', flat=True)
    favorite_recipes = user.favorite_recipes.select_related()

    forum_post_ids = [
        recipe.forum_post_id
        for recipe in favorite_recipes
        if recipe.forum_post_id
    ]

    forum_posts_map = {
        post.id: post
        for post in Post.objects.filter(id__in=forum_post_ids)
    }

    saved_posts = user.saved_posts.all()

    return {
        "favorite_ids": favorite_ids,
        "favorite_recipes": favorite_recipes,
        "saved_posts": saved_posts,
        "forum_posts_map": forum_posts_map,
    }
