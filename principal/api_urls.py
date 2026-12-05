
from rest_framework.routers import DefaultRouter
from .api_views import EquipoViewSet

router = DefaultRouter()

router.register('equipos', EquipoViewSet, basename='api-equipos')

urlpatterns = router.urls
