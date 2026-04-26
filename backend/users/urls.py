from rest_framework.routers import DefaultRouter

from .views import UserViewSet

router = DefaultRouter()
# basename -> serve para gerar nomes internos das rotas ex: user-list, user-detail
router.register(r'users', UserViewSet, basename='user')


urlpatterns = router.urls

#o router cria rotas para viewsets