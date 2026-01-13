from rest_framework.permissions import BasePermission

class IsFactory(BasePermission):
    def has_permission(self, request, view):
        return (
            isinstance(request.user, dict)
            and request.user.get("role") == "factory"
        )

class IsBuyer(BasePermission):
    def has_permission(self, request, view):
        return (
            isinstance(request.user, dict)
            and request.user.get("role") == "buyer"
        )
