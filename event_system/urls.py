from django.contrib import admin
from django.urls import path, include
from event.views import signup  
from django.views.generic import TemplateView  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('event.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/signup/', signup, name='signup'),
    path('home/', TemplateView.as_view(template_name='home.html'), name='home'),
    path('', TemplateView.as_view(template_name='home.html'), name='root'),  
]
