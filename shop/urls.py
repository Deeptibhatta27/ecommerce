from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    # The Cinematic Home Page
    path('', views.HomeView.as_view(), name='index'),
    
    # JWT Authentication Endpoints
    path('api/register/', views.RegisterView.as_view(), name='register'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Cart logic
    path('api/add-to-cart/', views.AddToCartView.as_view(), name='add_to_cart'),
    path('api/cart-count/', views.CartCountView.as_view(), name='get_cart_count'),
]
