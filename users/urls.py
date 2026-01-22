from django.conf.urls import url 
from . import views

urlpatterns = [
    url(r'^login/$',views.auth_login),
    url(r'^register/$',views.auth_register),
    url(r'^logout/$',views.auth_logout),
    url(r'^profil/$',views.profil),
]