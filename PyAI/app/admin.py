from django.contrib import admin
from .models import AppUser

@admin.register(AppUser)
class UserAdmin(admin.ModelAdmin):
    list_display = ('fullname', 'email', 'created_at')
    search_fields = ('fullname', 'email')
    list_filter = ('email',)
