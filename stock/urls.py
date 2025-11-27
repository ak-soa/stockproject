from django.urls import path
from . import views

app_name='stock'

urlpatterns=[
    path('',views.home,name='home'),
    path('index/',views.IndexView.as_view(),name='index'),
    path('base/',views.index,name='base'),
    path('home/',views.home,name='home_sub'),
    path('search/',views.search,name='search'),
    path('search_home/',views.search_home,name='search_home'),
    path('news/',views.news,name='news'),
    path('contact/',views.ContactView.as_view(),name='contact'),
]