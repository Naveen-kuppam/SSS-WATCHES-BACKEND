from rest_framework import serializers
from .models import Watch


class WatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Watch
        fields = "__all__"



from .models import LoginHistory

class LoginHistorySerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = LoginHistory
        fields = ["id", "username", "login_time", "ip_address", "user_agent"]

# serializers.py
from rest_framework import serializers
from .models import Cart

class CartSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(source='watch.id')  
    name = serializers.CharField(source='watch.name')
    price = serializers.IntegerField(source='watch.price')
    oldPrice = serializers.IntegerField(source='watch.oldPrice', default=0)
    image = serializers.CharField(source='watch.image.url', default='')
    qty = serializers.IntegerField(source='quantity')

    class Meta:
        model = Cart
        fields = ['id', 'name', 'price', 'oldPrice', 'image', 'qty']


