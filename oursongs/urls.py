from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Page de connexion Django
    path('login/', auth_views.LoginView.as_view(template_name='pages/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('deconnection', views.deconnection, name='deconnection'),

    # Pages du site
    path('', views.home, name='home'),
    path('add/', views.add_song, name='add_song'),
]
