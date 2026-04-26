from rest_framework import viewsets
from rest_framework.viewsets import ModelViewSet
from .models import User

from .serializers import UserSerializer

class UserViewSet(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    queryset = User.objects.all()
