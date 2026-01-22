from django.conf.urls import url 
from . import views
urlpatterns = [
    url(r'^$',views.index),
    # url(r'^show/([0-9]+)$',views.show),
    # url(r'^delete/$',views.delete),
    # url(r'^add/$',views.add),
    
]