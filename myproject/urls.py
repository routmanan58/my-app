from django.contrib import admin
from django.urls import path, include
from myapp import views
from django.urls import path 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index, name='index'),
    path('',include('myapp.urls')),
]
