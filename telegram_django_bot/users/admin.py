from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('telegram_id', 'username', 'full_name', 'is_active')
    search_fields = ('username', 'full_name', 'telegram_id')
