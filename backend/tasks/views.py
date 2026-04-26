
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .models import Task, TaskStatus
from .serializers import TaskSerializer, TaskStatusSerializer


#modelviewset já traz um set de tratamento para todas as requisições de um crud básico baseado no modelo

class TaskViewSet(ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # objeto que representa consulta ao banco
        queryset = Task.objects.filter(user=self.request.user)
        return queryset

    def perform_create(self, serializer):
        # O usuário é definido pelo backend com base no request autenticado.
        # Isso impede que o cliente defina o dono da tarefa via POST.
        # User vai como pâmetro adicional porque não está definido nos fields de serializer
        serializer.save(user=self.request.user)

class TaskStatusViewSet(ModelViewSet):
    serializer_class = TaskStatusSerializer
    permission_classes = [IsAuthenticated]



    def get_queryset(self):
        queryset = TaskStatus.objects.filter(user=self.request.user)
        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)