from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'bio', 'get_full_name',
                    'birth_date', 'gender', 'joined_date']
    list_filter = ['gender', 'joined_date']


# admin.site.register(Profile, ProfileAdmin)
