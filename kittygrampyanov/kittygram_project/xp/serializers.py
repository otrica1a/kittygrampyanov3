from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import UserProfile, XPTransaction

User = get_user_model()

class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)

    class Meta:
        model = UserProfile
        fields = ('id', 'username', 'email', 'xp', 'level', 'last_level_up')
        read_only_fields = ('xp', 'level', 'last_level_up')


class XPTransactionSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = XPTransaction
        fields = ('id', 'username', 'amount', 'reason', 'timestamp')
        read_only_fields = ('id', 'user', 'timestamp')


class LeaderboardEntrySerializer(serializers.Serializer):
    id = serializers.IntegerField()
    username = serializers.CharField()
    xp = serializers.IntegerField()
    level = serializers.IntegerField()


class AddXPSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()
    amount = serializers.IntegerField(min_value=1, max_value=10000)
    reason = serializers.CharField(max_length=255, required=False, allow_blank=True)