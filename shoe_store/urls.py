from django.contrib import admin
from django.urls import path, include, include  # добавьте include
from django.contrib.auth import views as auth_views
from products.views import book_list  # изменено с product_list на book_list
from accounts.views import register_view, custom_logout

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', book_list, name='home'),  # изменено с product_list на book_list
    
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', custom_logout, name='logout'),
    path('register/', register_view, name='register'),
    
    # Если у вас есть отдельный urls.py для products
    path('books/', include('products.urls')),  # опционально
]
