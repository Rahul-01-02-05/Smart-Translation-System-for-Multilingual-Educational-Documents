from django.contrib import admin
from .models import UserRegistrationModel

class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'loginid', 'email', 'mobile', 'status')
    list_editable = ('status',)   

admin.site.register(UserRegistrationModel, UserAdmin)