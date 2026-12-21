from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login,logout


# Create your views here.



def register_view(request,):
    erored = None
    if request.method == 'POST':
        username = request.POST.get('username','')
        password = request.POST.get('password','')
        password2 = request.POST.get('password2','')
        
        
        if not username or not password:
            erored = 'username or password not empty'
            
        elif password != password2:
            erored = 'password not !='
        
        elif User.objects.filter(username =username).exists():
            erored = 'this username alredy get by another person'
            
        else:
            User.objects.create_user(username=username,password=password2)
            return redirect('login')
        
        
    return render(request,'account/register.html',{'error':erored})
        
        
        
        
        

def login_view(request):
    erored = ''
    if request.method == 'POST':
        username = request.POST.get('username','')
        password = request.POST.get('password','')
        
        user = authenticate(request, username=username, password=password)
        
        
        if user is not None:
            login(request, user)
            return redirect('list_doctor')
        erored = "username or password is wrong"

    return render(request, 'account/login.html', {'error': erored})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    return render(request, 'account/logout.html')
    