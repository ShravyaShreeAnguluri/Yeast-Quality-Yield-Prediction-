from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.signin, name='signin'),
    path('signup',views.signup,name='signup'),
    path('home', views.homepage, name='homepage'),
    path('about', views.about, name='about'),
    path('process', views.process, name='process'),
    path('index', views.index, name='index'),
    path('predict/', views.predict_view, name='predict_view'),
    path('predicthome',views.predicthome, name='predicthome'),
]
