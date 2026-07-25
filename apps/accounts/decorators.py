from functools import wraps

from django.core.exceptions import PermissionDenied


def role_required(*roles):
    """Restrict a view to users whose .role is one of `roles`.

    Raises PermissionDenied (-> Django's 403) rather than redirecting, so an
    authenticated user without access gets a clear "forbidden", not a silent
    bounce to login. Stack under @login_required so request.user is real.
    """

    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if request.user.role not in roles:
                raise PermissionDenied
            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator
