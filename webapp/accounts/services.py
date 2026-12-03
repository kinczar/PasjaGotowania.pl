from .forms import UserUpdateForm, ProfileUpdateForm

#Tworzenie i zwracanie obu formularzy potrzebnych do edycji profilu użytkownika

def create_profile_forms(user, data=None, files=None):
    user_form = UserUpdateForm(data, instance=user)

    profile_form = ProfileUpdateForm(
        data,
        files,
        instance=user.profile
    )

    return user_form, profile_form

#Zapisanie danych użytkownika, jego profilu oraz ewentualne usunięcie zdjęcia profilowego

def save_profile(user, user_form, profile_form, remove_picture=False):
    if remove_picture:
        user.profile.profile_picture = None
        user.profile.save()

    user_form.save()
    profile_form.save()
