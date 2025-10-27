from django.contrib import admin
from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser
from django.contrib.auth.admin import UserAdmin
# Register your models here.
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = CustomUser
    
    list_display = [
        'username', 'email', 'user_type', 'commune',  'is_staff',
        'date_joined', 
        ]
    list_filter = [
        'user_type', 'is_staff', 'is_active', 'commune', 'date_joined'
        ]
    fieldsets = UserAdmin.fieldsets + (
        ("Information supplémentaires", {'fields': ('user_type', 'telephone', 'commune', 'bio', 'avatar', 'name_organisation', 'site_web', 'email_verifie')}),
        )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Information supplémentaires", {'fields': ('user_type', 'telephone', 'commune', 'name_organisation')}),
        )
    search_fields = ('username', 'email', 'first_name', 'last_name', 'commune')
    ordering = ('username', 'email')
admin.site.register(CustomUser, CustomUserAdmin) 