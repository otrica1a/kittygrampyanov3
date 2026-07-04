from django.contrib import admin
from .models import UserProfile, XPTransaction

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'xp', 'level', 'last_level_up')
    search_fields = ('user__username',)

@admin.register(XPTransaction)
class XPTransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'reason', 'timestamp')
    list_filter = ('timestamp',)
    search_fields = ('user__username', 'reason')