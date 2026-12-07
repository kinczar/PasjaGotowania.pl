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


