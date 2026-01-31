from django.core.exceptions import PermissionDenied

def has_permission(code):
    def decorator(view):
        def wrapper(request , *args, **kwargs):
            if code not in request.user.has_perm(code, request.org):
                raise PermissionDenied()
            return view(request, *args,**kwargs)
        return wrapper 
    return decorator
