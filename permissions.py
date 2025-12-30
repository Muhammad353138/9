from rest_framework.permissions import BasePermission

class SupplierOnlyPermission(BasePermission):
    """
    Разрешение доступно только поставщику
    """
    message = "Доступ запрещен для поставщика"
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_type == 'supplier'

class ConsumerOnlyPermission(BasePermission):
    """
    Разрешение доступно только потребителю
    """
    message = "Доступ запрещен для потребителя"
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_type == 'consumer'