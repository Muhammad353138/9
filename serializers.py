from rest_framework import serializers
from .models import CustomUser, Warehouse, Product

class UserSerializer(serializers.ModelSerializer):
    """
    Сериализатор для пользователя
    """
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'password', 'username', 'user_type']
        extra_kwargs = {'password': {'write_only': True}}  # Пароль не возвращается клиенту

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = CustomUser(**validated_data)
        user.set_password(password)
        user.save()
        return user

class WarehouseSerializer(serializers.ModelSerializer):
    """
    Сериализатор для склада
    """
    class Meta:
        model = Warehouse
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    """
    Сериализатор для товара
    """
    class Meta:
        model = Product
        fields = '__all__'