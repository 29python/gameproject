from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # アプリのURL
    path('', include(('gameapp.urls', 'gameapp'), namespace='gameapp')),
    path('accounts/', include(('accounts.urls', 'accounts'), namespace='accounts')),
]