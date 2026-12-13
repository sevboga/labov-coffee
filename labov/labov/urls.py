from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', include('main.urls')),
    path('eshop/', include('eshop.urls')),
    path('', include('register.urls')),
    path('staff/', include('staff.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('pr_mageiros_is_the_/admin/', admin.site.urls),
]

#helps for the adding photos while developing
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)