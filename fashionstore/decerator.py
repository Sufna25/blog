from django.shortcuts import redirect
from .models import User
from django.http import HttpResponse
from functools import wraps


def verifyadmin(func):
    
    def wrapper(request,*args,**kwargs):
        user_id=request.session.get('user_id')
        
        if  not user_id:
            return redirect('loginpage')
        user=User.objects.get(id=user_id)
        if  not user.is_admin:
            return HttpResponse('only admin can access')
        return func(request,*args,**kwargs)
        
    return wrapper   

        





