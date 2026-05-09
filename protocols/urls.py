from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

app_name = 'protocols'

urlpatterns = [
    path('', views.home, name='home'),
    path('protocols/', views.protocol_list, name='protocol_list'),
    path('protocol/<int:pk>/', views.protocol_detail, name='protocol_detail'),
    path('search/', views.search, name='search'),
    path('about/', views.about, name='about'),
]
