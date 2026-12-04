from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve

urlpatterns = [
    # Панель администратора
    path('admin/', admin.site.urls),

    # Приложение пользователей (b2b-аккаунты)
    path('users/', include('users.urls', namespace='users')),

    # Приложение каталога (полностью управляет корнем сайта, включая /contacts/ и /info/)
    path('', include('catalog.urls', namespace='catalog')),

    # Раздача медиа и статики при DEBUG = False
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    re_path(r'^static/(?P<path>.*)$', serve, {'document_root': settings.STATIC_ROOT}),
]
