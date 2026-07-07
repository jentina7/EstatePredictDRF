from rest_framework import permissions


class CheckUser(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.role == 'bayer':
            return False


class CheckOwnerProperty(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user == obj.seller


class OwnerForReviews(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.product.store.owner == request.user or request.user.user_role == 'buyer':
            return True
