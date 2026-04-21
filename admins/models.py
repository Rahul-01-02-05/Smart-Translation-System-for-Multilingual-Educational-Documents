from django.contrib import admin
from users.models import UserRegistrationModel, TranslationHistory


# Register models in admin panel
admin.site.register(TranslationHistory)