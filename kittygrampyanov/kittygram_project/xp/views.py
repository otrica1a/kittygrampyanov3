from rest_framework import viewsets, mixins, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model
from .models import UserProfile, XPTransaction
from .serializers import (UserProfileSerializer, XPTransactionSerializer,
                          LeaderboardEntrySerializer, AddXPSerializer)
from .permissions import IsStaffOrReadOnly

User = get_user_model()

class UserProfileViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return UserProfile.objects.all()
        return UserProfile.objects.filter(user=user)

    @action(detail=False, methods=['get'], url_path='me')
    def me(self, request):
        profile = UserProfile.objects.safe_get(request.user)
        serializer = self.get_serializer(profile)
        return Response(serializer.data)


class XPTransactionViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    serializer_class = XPTransactionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return XPTransaction.objects.filter(user=self.request.user)


class LeaderboardViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    serializer_class = LeaderboardEntrySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        profiles = UserProfile.objects.select_related('user').order_by('-xp')[:50]
        data = [
            {'id': p.user.id, 'username': p.user.username,
             'xp': p.xp, 'level': p.level}
            for p in profiles
        ]
        return data


class AddXPViewSet(viewsets.GenericViewSet):
    permission_classes = [IsStaffOrReadOnly]
    serializer_class = AddXPSerializer

    @action(detail=False, methods=['post'])
    def add(self, request):
        serializer = AddXPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user_id = serializer.validated_data['user_id']
        amount = serializer.validated_data['amount']
        reason = serializer.validated_data.get('reason', '')

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({'error': 'Пользователь не найден'},
                            status=status.HTTP_404_NOT_FOUND)

        profile = UserProfile.objects.safe_get(user)
        profile.add_xp(amount, reason)
        return Response({'status': f'Начислено {amount} XP пользователю {user.username}'},)
    