from django.apps import AppConfig


class PythonSocialAuthConfig(AppConfig):
    default_auto_field = 'django.db.models.AutoField'
    # Full Python path to the application eg. 'django.contrib.admin'.
    name = 'social_django'
    # Last component of the Python path to the application eg. 'admin'.
    label = 'social_django'
    # Human-readable name for the application eg. "Admin".
    verbose_name = 'Python Social Auth'
