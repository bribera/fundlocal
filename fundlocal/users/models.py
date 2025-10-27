from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.urls import reverse


class CustomUser(AbstractUser):
    TYPE_CHOICES = [
        ('particulier', 'Particulier'),
        ("association", "Association"),
        ("entreprise", "Entreprise"),
        ("mairie", "Mairie")
    ]
    user_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='Particulier')
    telephone = models.CharField(max_length=20, blank=True)
    commune = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars', blank=True)
    email_verifie = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        related_name='custom_user_groups',
        help_text='The groups this user belongs to.',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        related_name='custom_user_permissions',
        help_text='Specific permissions for this user.',
    )

    
    # Champs spécifiques aux associations/entreprises
    name_organisation = models.CharField(max_length=200, blank=True)
    site_web = models.URLField(blank=True)
    
    def __str__(self):
        if self.name_organisation:
            return f"{self.name_organisation} ({self.get_user_type_display()})"
        return f"{self.username} ({self.get_user_type_display()})"
    
    def get_absolute_url(self):
        return reverse('profile', kwargs={'username': self.username})
    
    
    
   