from django.urls import path
from . import views



url_patterns=[
    path('blog/',include('blog.urls')),
    path('',views.index,name='index'),
    paht('about/',views.about,name='about'),
   
]