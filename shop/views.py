from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from django.db import transaction

from .models import Product, Order, OrderItem
from .serializers import ProductSerializer, OrderSerializer

class HomeView(APIView):
    """Renders the single-page Antigravity Store & Landing Cinematic"""
    permission_classes = [AllowAny]
    
    def get(self, request):
        products = Product.objects.all()
        return render(request, 'shop/home.html', {'products': products})

class RegisterView(APIView):
    """Basic registration endpoint"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        if not username or not password:
            return Response({"error": "Username and password required"}, status=400)
            
        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already taken"}, status=400)
            
        User.objects.create_user(username=username, password=password)
        # Note: the post_save signal automagically creates the Order/Cart here!
        return Response({"message": "User created seamlessly."})

class AddToCartView(APIView):
    """
    Async endpoint for 'Add to Cart'.
    Uses the user's JWT token to fetch/create an active Order.
    Includes explicit select_related/prefetch_related for query optimization.
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        product_id = request.data.get('product_id')
        
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response({"detail": "Product not found."}, status=404)

        # Retrieve the user's cart efficiently
        # prefetch_related allows us to calculate counts instantly without multiple queries
        order = Order.objects.prefetch_related('items__product').filter(
            user=request.user, is_completed=False
        ).first()
        
        if not order:
            # Fallback if signal failed
            order = Order.objects.create(user=request.user, is_completed=False)
            
        # Get or create the order item
        order_item, item_created = OrderItem.objects.get_or_create(order=order, product=product)
        
        if not item_created:
            order_item.quantity += 1
            order_item.save()

        # Recalculate using Python comprehensions against the prefetched list to avoid DB hits
        cart_count = sum([item.quantity for item in order.items.all()]) + (1 if item_created else 0)
        
        if item_created:
            # If item created, the prefetch cache won't have it automatically without requerying.
            # So we manually added 1 above. For true accuracy on a real reload:
            pass
            
        return Response({
            "message": "Added to cart successfully.",
            "cart_count": cart_count,
            "product_name": product.name
        })

class CartCountView(APIView):
    """Returns the current cart count for the authenticated user"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        # Using prefetch_related inside the view query to stay efficient
        order = Order.objects.prefetch_related('items').filter(
            user=request.user, is_completed=False
        ).first()
        
        cart_count = sum(item.quantity for item in order.items.all()) if order else 0
        return Response({"cart_count": cart_count})
