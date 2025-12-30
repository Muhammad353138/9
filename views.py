from rest_framework import generics, mixins, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .serializers import UserSerializer, WarehouseSerializer, ProductSerializer
from .models import CustomUser, Warehouse, Product
from .permissions import SupplierOnlyPermission, ConsumerOnlyPermission

class RegisterView(generics.CreateAPIView):
    """
    Регистрация нового пользователя
    """
    serializer_class = UserSerializer
    permission_classes = (AllowAny,)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

class WarehouseViewSet(ModelViewSet):
    """
    Управление складами (CRUD)
    Доступ только для поставщиков
    """
    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer
    permission_classes = [IsAuthenticated, SupplierOnlyPermission]

class ProductViewSet(ModelViewSet):
    """
    Управление товарами (CRUD)
    Доступ только для поставщиков
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, SupplierOnlyPermission]

class ConsumeProduct(mixins.UpdateModelMixin, generics.GenericAPIView):
    """
    Метод потребления товара потребителем
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, ConsumerOnlyPermission]

    def put(self, request, pk=None):
        instance = self.get_object()  # Получаем объект товара
        if instance.quantity <= 0:
            return Response({"error": "Недостаточно товара на складе."}, status=status.HTTP_400_BAD_REQUEST)
        instance.quantity -= 1
        instance.save()
        return Response({"message": "Товар успешно изъят."})

class SupplyProduct(mixins.UpdateModelMixin, generics.GenericAPIView):
    """
    Метод пополнения запасов товара поставщиком
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, SupplierOnlyPermission]

    def patch(self, request, pk=None):
        instance = self.get_object()  # Получаем объект товара
        data = {"quantity": instance.quantity + int(request.data["amount"])}
        serializer = self.get_serializer(instance, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)