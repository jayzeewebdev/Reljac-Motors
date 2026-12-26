from django.urls import path

from accounts import views

urlpatterns = [
  path('register_user/', views.register_user, name='register_user'),
  path('user_login/', views.user_login, name='user_login'),
  
  #CRUD FUNCTIONS DONE HERE

  path('add_user/', views.add_user, name='add_user'),
  path('edit_user/<int:pk>/', views.edit_user, name='edit_user'),
  path('delete_user/<int:pk>/', views.delete_user, name='delete_user'),
  path('all_users/', views.all_users, name='all_users'),
  path('user_profile/<int:pk>/', views.user_profile, name='user_profile'),
  path('user_logout/', views.user_logout, name='user_logout'),
]