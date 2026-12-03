from django.db import models
from django.contrib.auth.models import User
from cloudinary.models import CloudinaryField

class Recipe(models.Model):
    forum_post_id = models.IntegerField(null=True, blank=True, unique=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    ingredients = models.TextField()
    instructions = models.TextField()
    prep_time = models.PositiveIntegerField(null=True, blank=True)
    calories = models.PositiveIntegerField(null=True, blank=True)
    servings = models.PositiveIntegerField(null=True, blank=True)
    image = CloudinaryField('image', blank=True, null=True)
    favorites = models.ManyToManyField(User, related_name='favorite_recipes', blank=True)

    def __str__(self):
        return self.title

#Sprawdzenie bezpośrednio, czy dany przepis znajduje się w ulubionych konkretnego użytkownika

    def is_favorite(self, user):
        return self.favorites.filter(id=user.id).exists()

#Usunięcie przepisu z ulubionych użytkownika (jeżeli został wcześniej dodany) lub dodanie go do ulubionych

    def toggle_favorite(self, user):
        if self.is_favorite(user):
            self.favorites.remove(user)
        else:
            self.favorites.add(user)

