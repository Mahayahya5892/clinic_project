from rest_framework import permissions

class IsAdminGroup(permissions.BasePermission):
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and (request.user.is_superuser or request.user.groups.filter(name='ADMIN').exists())

class IsMedecinGroup(permissions.BasePermission):
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.groups.filter(name='MEDECIN').exists()

class IsInfirmiereGroup(permissions.BasePermission):
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.groups.filter(name='INFIRMIERE').exists()

class IsMedecinOrInfirmiere(permissions.BasePermission):
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and (
            request.user.groups.filter(name__in=['MEDECIN', 'INFIRMIERE']).exists() or request.user.is_superuser
        )