from main.models import Recipe

# Dodawanie i usuwanie polubień postów oraz komentarzy
def toggle_like(obj, user):
    if user in obj.likes.all():
        obj.likes.remove(user)
        liked = False
    else:
        obj.likes.add(user)
        liked = True

    return {
        "likes_count": obj.likes.count(),
        "liked": liked
    }


def prepare_ingredients(data):
    names = data.getlist("ingredients_name[]")
    amounts = data.getlist("ingredients_amount[]")
    units = data.getlist("ingredients_unit[]")

    ingredients_list = []

    for name, amount, unit in zip(names, amounts, units):
        if name:
            ingredients_list.append(f"{name} - {amount} {unit}")

    return ingredients_list


def prepare_recipe_data(post, data, ingredients_list):
    post.ingredients = "\n".join(ingredients_list)
    post.calories = data.get("calories") or None
    post.servings = data.get("servings") or None

    time_value = data.get("time_value")

    if time_value:
        post.time = f"{time_value} min"


def parse_preparation_time(time):
    if time:
        try:
            return int(str(time).replace(" min", "").strip())
        except ValueError:
            return None

    return None


def create_or_update_recipe(post):
    Recipe.objects.update_or_create(
        forum_post_id=post.id,
        defaults={
            "title": post.title,
            "description": post.body,
            "ingredients": post.ingredients or "",
            "instructions": post.body,
            "prep_time": parse_preparation_time(post.time),
            "calories": post.calories,
            "servings": post.servings,
            "image": post.image,
        }
    )


