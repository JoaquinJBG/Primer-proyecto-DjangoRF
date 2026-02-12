from .models import Project
from rest_framework import viewsets, permissions
from .serializers import ProjectSerializer

class ProjectViewSet(viewsets.ModelViewSet): # esto es para crear una vista que permita realizar operaciones CRUD sobre el modelo Project
    queryset = Project.objects.all() # esto es para obtener todos los proyectos
    permission_classes = [permissions.AllowAny] # esto es para permitir el acceso a cualquier usuario, sin necesidad de autenticación
    serializer_class = ProjectSerializer # esto indica el serializer que se va a usar