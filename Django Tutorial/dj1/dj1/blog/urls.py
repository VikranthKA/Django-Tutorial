from . import views
from django.urls import path.inlude

urlpatters = [
    path('', views.home,name='home'),
    # path('about/', views.about, name='about')
    # path('about/', views.about, name='about')
    path('',include('blog.urls'))
]