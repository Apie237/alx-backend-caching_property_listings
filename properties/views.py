from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.cache import cache_page
from django.views.decorators.http import require_http_methods
from .models import Property
from .utils import get_all_properties, get_redis_cache_metrics


@cache_page(60 * 15)  # Cache for 15 minutes
@require_http_methods(["GET"])
def property_list(request):
    """
    View to display all properties with caching.
    
    This view is cached at the view level for 15 minutes using @cache_page.
    The underlying queryset is also cached using low-level caching in get_all_properties().
    """
    properties = get_all_properties()
    
    # Return JSON response for API usage
    if request.headers.get('Accept') == 'application/json':
        property_data = [
            {
                'id': prop.id,
                'title': prop.title,
                'description': prop.description,
                'price': str(prop.price),
                'location': prop.location,
                'created_at': prop.created_at.isoformat(),
            }
            for prop in properties
        ]
        return JsonResponse({'properties': property_data})
    
    # Return HTML template
    context = {
        'properties': properties,
        'total_count': len(properties)
    }
    return render(request, 'properties/property_list.html', context)


@require_http_methods(["GET"])
def cache_metrics(request):
    """
    View to display Redis cache metrics and analysis.
    """
    metrics = get_redis_cache_metrics()
    
    if request.headers.get('Accept') == 'application/json':
        return JsonResponse(metrics)
    
    context = {'metrics': metrics}
    return render(request, 'properties/cache_metrics.html', context)