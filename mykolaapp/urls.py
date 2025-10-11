from django.urls import path
from .views import t1
from .views import article_main
from .views import article

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',main),
    path('zxc/',t1),
    path('article/',article_main)
    path('article/<int:article_id>/',article),
    path('article/<int:article_id>/<slug:name>',article),

    
]
