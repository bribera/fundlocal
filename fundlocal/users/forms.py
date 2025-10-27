from .models import CustomUser
from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields =(
            'username', 'email', 'user_type', "commune",
            "telephone", "name_organisation"
        )
        widget = {
            'user_type': forms.Select(attrs={'class':'form-select'}),
            'commune':  forms.TextInput(attrs={'class':'form-input'}),
        }
        
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            for field_name, field in self.fields.items():
                if isinstance(field.widget, forms.TextInput):
                    field.widget.attrs['class'] = "mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-bue-500 focus:ring-blue-500"
                elif isinstance(field.widget, forms.EmailInput):
                    field.widget.attrs['class'] = "mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-bue-500 focus:ring-blue-500"
                elif isinstance(field.widget, forms.PasswordInput):
                    field.widget.attrs['class'] = "mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-bue-500 focus:ring-blue-500"
                    
class CustomUserChangeForm (UserChangeForm):
    class Meta:
        model = CustomUser
        fields = (
            'username', 'email', 'first_name', 'last_name', 
            'user_type', 'telephone', 'commune', 'bio', 
            'avatar', 'name_organisation', 'site_web'
        )

class ProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = (
            'first_name', 'last_name', 'email', 'telephone', 
            'commune', 'bio', 'avatar', 'name_organisation', 'site_web'
        )
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }