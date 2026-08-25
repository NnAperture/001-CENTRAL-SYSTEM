from django.http import JsonResponse
import os

def require_api_key(view_func):
    def wrapper(request, *args, **kwargs):
        api_key = request.headers.get('X-API-Key') or request.GET.get('api_key')
        
        if api_key != :
            return JsonResponse(
                {'error': 'Invalid API key'}, 
                status=401
            )
        return view_func(request, *args, **kwargs)
    return wrapper