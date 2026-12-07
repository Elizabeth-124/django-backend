from django.contrib import admin
from django.urls import include, path
from pages.views import (about_view, home_view, contact_view, project_view, modules_list_view, module_detail_view,)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('about/', about_view, name='about'),
    path('projects/', project_view, name='projects'),
    path('contact/', contact_view, name='contact'),
    path('modules/', modules_list_view, name='modules_list'),
    path('modules/<int:module_id>/', module_detail_view, name='module_detail'),
    path('courses/', include('courses.urls')),
]
    
