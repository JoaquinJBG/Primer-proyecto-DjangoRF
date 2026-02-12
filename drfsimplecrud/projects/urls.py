from rest_framework import routers
from .api import ProjectViewSet

router = routers.DefaultRouter() # esto crea las rutas automáticamente para las operaciones CRUD, basándose en el nombre de la vista y el modelo 

router.register('api/projects', ProjectViewSet, 'projects') # esto es para registrar la vista en el router, indicando la url que debe seguir(localhost8000/api/project), la vista y el nombre de la ruta

urlpatterns = router.urls # esto es para obtener las urls del router y asignarlas a urlpatterns, que es lo que Django espera para las urls de la aplicación
 