
from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import Equipo
from .serializers import EquipoSerializer


class EquipoViewSet(viewsets.ModelViewSet):

    queryset = Equipo.objects.all().order_by('-id')
    serializer_class = EquipoSerializer
    permission_classes = [AllowAny]
