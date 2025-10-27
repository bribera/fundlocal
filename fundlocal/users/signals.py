from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from .models import CustomUser

@receiver(post_save, sender=CustomUser)
def envoyer_email_bienvenue(sender, instance, created, **kwargs):
    """
    Envoie un email de bienvenue quand un nouvel utilisateur s'inscrit
    """
    if created and instance.email:
        try:
            subject = 'Bienvenue sur FundLocal !'
            html_message = render_to_string('users/emails/bienvenue.html', {
                'user': instance,
                'site_name': 'FundLocal'
            })
            plain_message = strip_tags(html_message)
            
            send_mail(
                subject=subject,
                message=plain_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[instance.email],
                html_message=html_message,
                fail_silently=True,  # Ne pas faire planter l'app si l'email échoue
            )
        except Exception as e:
            # Logger l'erreur mais ne pas interrompre le processus d'inscription
            print(f"Erreur envoi email bienvenue: {e}")

@receiver(pre_save, sender=CustomUser)
def mettre_a_jour_username(sender, instance, **kwargs):
    """
    S'assure que l'email est en minuscule et met à jour le username si nécessaire
    """
    if instance.email:
        instance.email = instance.email.lower()
    
    # Si c'est un nouvel utilisateur sans username, utiliser l'email
    if not instance.username and instance.email:
        instance.username = instance.email

@receiver(post_save, sender=CustomUser)
def creer_profil_associe(sender, instance, created, **kwargs):
    """
    Crée des objets associés selon le type d'utilisateur
    """
    if created:
        try:
            if instance.user_type == 'association':
                # Créer un profil association
                from projects.models import ProfilAssociation
                ProfilAssociation.objects.create(utilisateur=instance)
                
            elif instance.user_type == 'entreprise':
                # Créer un profil entreprise
                from projects.models import ProfilEntreprise
                ProfilEntreprise.objects.create(utilisateur=instance)
                
        except Exception as e:
            print(f"Erreur création profil associé: {e}")

@receiver(pre_save, sender=CustomUser)
def gerer_avatar_par_defaut(sender, instance, **kwargs):
    """
    Assigner un avatar par défaut selon le type d'utilisateur
    """
    if not instance.avatar:
        if instance.user_type == 'association':
            instance.avatar = 'avatars/default-association.png'
        elif instance.user_type == 'entreprise':
            instance.avatar = 'avatars/default-entreprise.png'
        elif instance.user_type == 'mairie':
            instance.avatar = 'avatars/default-mairie.png'
        else:
            instance.avatar = 'avatars/default-particulier.png'

@receiver(post_save, sender=CustomUser)
def notifier_admin_nouvel_utilisateur(sender, instance, created, **kwargs):
    """
    Notifier l'admin quand un nouvel utilisateur de type association/entreprise s'inscrit
    """
    if created and instance.user_type in ['association', 'entreprise', 'mairie']:
        try:
            subject = f'Nouvel {instance.get_user_type_display()} inscrit sur FundLocal'
            message = f"""
            Un nouveau {instance.get_user_type_display()} s'est inscrit:
            
            Nom: {instance.nom_organization or instance.get_full_name() or instance.username}
            Email: {instance.email}
            Commune: {instance.commune}
            Type: {instance.get_user_type_display()}
            
            Connectez-vous à l'admin pour plus de détails.
            """
            
            send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.ADMIN_EMAIL],
                fail_silently=True,
            )
        except Exception as e:
            print(f"Erreur notification admin: {e}")