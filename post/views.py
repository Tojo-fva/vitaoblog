from django.shortcuts import render,get_object_or_404,redirect
from .models import Articles
from django.contrib import messages
from .forms import ArticleForm
from category.models import Categories
from custom.models import Customs
from django.http  import HttpResponse
from django.contrib.auth.models import User

# Create your views here.

def authenticated(func):
    def wrapper():
            # traitement
        if request.user.is_authenticated:
            return func()
    return wrapper
  




def index(request):
    posts = Articles.objects.all().order_by('creation')
    categories  = Categories.objects.all()
    # category = Articles.objects.filter(category_id=categories.id).values()
    # categories = [
    #     {
    #         "titre": "Andron'ny tompo",
    #         "contenu": 1,
    #         "posts":["Evenements eschatologique","ny Loza7","ny hoavy manontolo"]
            
    #         },
    #     {
    #         "titre": "fahamarinana",
    #         "contenu": 2,
    #          "posts":["Evenements eschatologique","ny Loza7","ny hoavy manontolo"]
    #         }
        
            
        
    # ]
    tests = []

    
    for i,category in enumerate(categories):
        print(f'{category.id} == {i+1}')
        if category.id == i+1 :
            tests.append({"titre":category.titre,
                          "count":Articles.objects.filter(category_id = (i+1)).count(),
                          "posts": Articles.objects.filter(category_id = (i+1)).values()

             })



    # #acceder
    # for category in tests:
    #     print(f"{i}+{category['titre']}")
    #     for elem  in category['posts']:
    #         print(elem['titre'])
                

      

    return render(request,'posts/index.html',{"posts":posts,"categories":tests})

def show(request,id):
    post = get_object_or_404(Articles,id=id)
    
    custom = Customs.objects.filter(article_id=id)
  
    
    # print('custom_id:',custom)
    return render(request,'posts/show.html',{"post":post,"custom":custom})

def delete(request):
    if request.method == 'POST':
        print("suppression:",request.POST.get('id'))
        post = Articles.objects.filter(id=request.POST.get('id'))
        if post.delete():
            messages.success(request,'L\'Article a été bien supprimé !','alert alert-success')
            return redirect('/')

def edit(request,id):
    post = get_object_or_404(Articles,id=id)
    form = ArticleForm(request.POST or None,instance=post)
    if form.is_valid():
        form.save()
        messages.success(request,'L\'Article a été bien modifié !','alert alert-success')
        return redirect('/')

# @authenticated
def add(request):
   
    if request.user.is_authenticated:
       
        categories = Categories.objects.all()
        form = ArticleForm(request.POST or None)
    
        if form.is_valid():
            
            new_post = Articles(
                titre = form.cleaned_data['titre'],
                contenu = form.cleaned_data['contenu'],
                category_id = request.POST.get('category_id'),
                user = request.user
            )
            new_post.save()
            messages.success(request,'Votre insertion est avec succès !','alert alert-success')
            return redirect('/')
        elif not(form.is_valid()):
            messages.error(request,'Votre insertion est incorrect !','alert alert-danger')
            form = ArticleForm(request.POST or None)
        
    return render(request,'posts/add.html',{"form":form,"categories":categories})
