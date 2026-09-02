from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # هنا بنوجه أي رابط بيبدأ بـ projects/ لملف الروابط بتاع التطبيق
    path('projects/', include('projects.urls')), 
]