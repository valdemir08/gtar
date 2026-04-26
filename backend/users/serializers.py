from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'name',
            'email',
            'created_at',
            'updated_at',
            'password',
        ]

        extra_kwargs = {
            "password": {"write_only": True}
        }

        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

    """
    # o create do serializer chama o create do manager padrão do django -> objects.Manager()
    
    o create padrão do serializer seria algo como

    def create(self, validated_data):
        return Model.objects.create(**validated_data)
        
        
    # como se trata de um user, o ideal é usar o create do manager de usuários django,
    # por isso esse método é sobrescrito para garantir a criação segura do user
    # já que create do manager padrão não aplica hash na senha
    
    """
