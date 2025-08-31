from django.apps import AppConfig


class PropertiesConfig(AppConfig):
    """
    Configuration for the properties app.
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'properties'

    def ready(self):
        """
        Override ready() method to import signals when the app is ready.
        This ensures that signal handlers are connected when Django starts.
        """
        import properties.signals