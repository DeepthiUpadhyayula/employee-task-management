from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

@login_required
def home_redirect(request):
    role = request.user.role

    if role == 'ADMIN':
        return redirect('/admin/')
    elif role == 'MANAGER':
        return redirect('/analytics/')
    elif role == 'EMPLOYEE':
        return redirect('/tasks/employee/')
    else:
        return redirect('/login/')
