from django.core.exceptions import PermissionDenied


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.role != 'ADMIN':
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapper


def manager_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.role not in ['MANAGER', 'ADMIN']:
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapper


def employee_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.role not in ['EMPLOYEE', 'MANAGER', 'ADMIN']:
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapper
