from django.urls import path
from . import views

urlpatterns = [
    # Homepage
    path('', views.home_view, name='home'),

    # Lab 5 CRUD
    path('branches/', views.branch_list, name='branch_list'),
    path('add/', views.add_branch, name='add_branch'),
    path('edit/<int:id>/', views.edit_branch, name='edit_branch'),
    path('delete/<int:id>/', views.delete_branch, name='delete_branch'),

    # Lab 6 Authentication
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('branches/', views.branch_list, name='branch_list'),
]