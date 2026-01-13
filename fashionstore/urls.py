from django.urls import path
from . import views
urlpatterns=[
    
    path('signup/', views.signup, name='signup'),
    path('', views.loginpage,name='loginpage' ),
    path('home/',views.home,name='home'),
    path('blog/<int:id>/', views.blog_detail, name='blog_detail'),
    path('view/',views.view_blog,name='view_blog'),
    path('add_blog/', views.add_blog, name='add_blog'),
    path('edit/<int:id>/', views.edit_blog, name='edit_blog'),
    path('delete/<int:id>/', views.delete_blog, name='delete_blog'),
    path('logout/', views.logout, name='logout'),
    path('block/<int:id>/', views.block_user, name='block_user'),
    path('unblock/<int:id>/', views.unblock_user, name='unblock_user'),
    path('post/',views.post_list,name='post_list'),
    path('users/', views.user_list, name='user_list'),

]




