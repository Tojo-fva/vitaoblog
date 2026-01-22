from django.contrib.auth import login,logout,authenticate
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .formulaire import RegisterForm,LoginForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required 
from post.models import Articles
from django.http  import HttpResponse
from .models import Profile

# Create your views here.


def auth_login(request):
    form  =  LoginForm(request.POST or None)
    if form.is_valid():
        username = form.cleaned_data['username']
        password = form.cleaned_data['password']
        user = authenticate(username = username,password= password)
        if user:
            login(request,user)
            messages.success(request,'vous êtes connecté !','alert alert-success')
            return redirect('/')
        else:
            messages.error(request,'Identifiant incorrect !','alert alert-danger')
            return redirect('/auth/login/')
    return render(request,'users/login.html',{'form':form})


def auth_register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        username = form.cleaned_data['username']
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']
        if(User.objects.create_user(username,email,password)):
            user = authenticate(username=username,password=password)
            if(user):
                login(request,user)
                # create profile
                new_profile = Profile(
                    user = user,
                    avatar = 'profiles/default.png'
                )
                new_profile.save()
                messages.success(request,'vous êtes authentifié!','alert alert-success')
                return redirect('/')
   
    
    return render(request,'users/register.html',{'form':form})

def auth_logout(request):
    logout(request)
    messages.success(request,'vous êtes bien déconnecté','alert alert-success')
    return redirect('/auth/login/')


# @login_required
def profil(request):
    posts = Articles.objects.all()
    return render(request,'users/profil.html',{"posts":posts})



 