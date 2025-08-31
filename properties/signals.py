import logging
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
from .models import Property

logger = logging.getLogger('cache_metrics')


@receiver(post_save, sender=Property)
def invalidate_property_cache_on_save(sender, instance, created, **kwargs):
    """
    Signal handler to invalidate property cache when a Property is created or updated.
    
    Args:
        sender: The model class (Property)
        instance: The actual Property instance being saved
        created: Boolean indicating if this is a new instance
        **kwargs: Additional keyword arguments
    """
    cache_key = 'all_properties'
    cache.delete(cache_key)
    
    action = "created" if created else "updated"
    logger.info(f"Property {action}: '{instance.title}' - Cache invalidated for key: {cache_key}")


@receiver(post_delete, sender=Property)
def invalidate_property_cache_on_delete(sender, instance, **kwargs):
    """
    Signal handler to invalidate property cache when a Property is deleted.
    
    Args:
        sender: The model class (Property)
        instance: The actual Property instance being deleted
        **kwargs: Additional keyword arguments
    """
    cache_key = 'all_properties'
    cache.delete(cache_key)
    
    logger.info(f"Property deleted: '{instance.title}' - Cache invalidated for key: {cache_key}")