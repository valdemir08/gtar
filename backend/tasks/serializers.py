from rest_framework import serializers
from .models import Task, TaskStatus

"""
definições

Serializer é um componente do DRF que:

- converte o model em JSON  
- converte JSON em model
- valida dados de entrada
- intermédio entre base de dados e API

resumo:
Serializer -> ponte entre JSON e banco de dados + validação + controle do contrato da API.

"""

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        #campos disponíveis na API.
        # User é suprimido por questões de segurança
        # Campos fora de fields não fazem parte do contrato da API (entrada/saída).
        fields = [
            'id',
            'title',
            'description',
            'status',
            'created_at',
            'updated_at'
        ]
        #aparece no get, mas não pode ser enviado
        read_only_fields = ['id','created_at','updated_at',]

class TaskStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskStatus
        fields = [
            'id',
            'name',
            'position',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', ]