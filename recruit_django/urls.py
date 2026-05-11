"""
URL configuration for recruit_django project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
import django

from django.contrib import admin
from django.urls import path

from agency import views
from agency.views import index, list_vac, register_candidate, vacancy_detail
from django.conf import settings
from django.conf.urls.static import static


admin.site.site_header = "Панель управління Recruit Agency"
admin.site.site_title = "Recruit Agency Admin"
admin.site.index_title = "Ласкаво просимо до системи управління вакансіями"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('vacancies/', list_vac, name='list_vac'),
    path('vacancies/<int:pk>/', vacancy_detail, name='vacancy_detail'), # Новый путь для деталей
    path('register/', register_candidate, name='register'),
    path('employer-request/', views.employer_request_view, name='employer_request'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)