
from django.contrib import admin
from django.urls import path
from ecommuteapp import views
from django.urls import path
from .views import chatbot

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index',),
    path('maps/', views.maps, name='maps',),
    path('service_providers/', views.service_providers, name='service_providers',),
    path('make_a_trip/', views.make_a_trip, name='make_a_trip',),
    path('chatbot/', chatbot, name='chatbot'),
]

