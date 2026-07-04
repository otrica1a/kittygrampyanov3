from rest_framework.routers import DefaultRouter
from .views import UserProfileViewSet, XPTransactionViewSet, LeaderboardViewSet, AddXPViewSet

router = DefaultRouter()
router.register(r'profile', UserProfileViewSet, basename='profile')
router.register(r'history', XPTransactionViewSet, basename='xp-history')
router.register(r'leaderboard', LeaderboardViewSet, basename='leaderboard')
router.register(r'admin/xp', AddXPViewSet, basename='add-xp')

urlpatterns = router.urls