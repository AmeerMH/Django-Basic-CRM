from .views import *
from django.urls import path

urlpatterns = [
    path('', home, name='home'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('signup/', signup_view, name='signup'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('add-customer/', add_customer, name='add_customer'),
    path('update-customer/<int:customer_id>/', update_customer, name='update_customer'),
    path('delete-customer/<int:customer_id>/', delete_customer, name='delete_customer'),
    path('profile/', profile_view, name='profile'),
]