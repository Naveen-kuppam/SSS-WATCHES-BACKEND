# Watches/views.py
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from rest_framework.decorators import api_view       
from rest_framework.response import Response
from rest_framework import status

from .models import Watch
from .serializers import WatchSerializer


# ------------------------------
# WATCH APIs
# ------------------------------
@api_view(["GET"])
def watch_list(request):
    watches = Watch.objects.all()
    serializer = WatchSerializer(watches, many=True)
    return Response(serializer.data)

@api_view(["GET"])
def watch_detail(request, id):
    try:
        watch = Watch.objects.get(pk=id)
    except Watch.DoesNotExist:
        return Response({"error": "Watch not found"}, status=status.HTTP_404_NOT_FOUND)
    serializer = WatchSerializer(watch)
    return Response(serializer.data)


# ------------------------------
# USER AUTH APIs
# ------------------------------
@api_view(['POST'])
def login_view(request):
    username = request.data.get("username")
    password = request.data.get("password")

    if not username or not password:
        return Response({"error": "Username and password required"}, status=400)

    user = authenticate(request, username=username, password=password)
    if user:
        login(request, user)
        return Response({"message": "Login successful"})
    else:
        return Response({"error": "Invalid credentials"}, status=400)


@api_view(['POST'])
def register_view(request):
    username = request.data.get("username")
    email = request.data.get("email")
    password1 = request.data.get("password1")
    password2 = request.data.get("password2")

    if not username or not email or not password1 or not password2:
        return Response({"error": "All fields are required"}, status=400)

    if password1 != password2:
        return Response({"error": "Passwords do not match"}, status=400)

    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists"}, status=400)

    if User.objects.filter(email=email).exists():
        return Response({"error": "Email already exists"}, status=400)

    try:
        validate_password(password1)
    except ValidationError as e:
        return Response({"error": list(e.messages)}, status=400)

    user = User.objects.create_user(username=username, email=email, password=password1)
    return Response({"message": "Registration successful"})

# views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Cart
from .serializers import CartSerializer

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def get_cart(request):
    cart = Cart.objects.filter(user=request.user)
    serializer = CartSerializer(cart, many=True)
    return Response(serializer.data)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def add_to_cart(request):
    product_id = request.data["product_id"]
    quantity = request.data.get("quantity", 1)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product_id=product_id
    )

    if not created:
        cart_item.quantity += quantity
    else:
        cart_item.quantity = quantity

    cart_item.save()
    return Response({"message": "Item added to cart"})
