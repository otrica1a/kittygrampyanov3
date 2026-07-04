from django.db import models, transaction
from django.core.validators import MinValueValidator
from django.contrib.auth import get_user_model
from django.utils import timezone
import math

User = get_user_model()

class UserProfileManager(models.Manager):
    def safe_get(self, user):
        profile, created = self.get_or_create(user=user)
        return profile

class UserProfile(models.Model):
    """ Профиль пользователя с опытом и уровнем.
        Связан с User один-к-одному.
    """

    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='profile'
    )
    xp = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    level = models.IntegerField(default=0)
    last_level_up = models.DateTimeField(null=True, blank=True)

    objects = UserProfileManager()

    class Meta:
        verbose_name = 'Профиль пользователя'
        verbose_name_plural = 'Профили пользователей'
        ordering = ['-xp']

    def __str__(self):
        return f'Профиль {self.user.username} (Уровень {self.level}, XP {self.xp})'

    def update_level(self):
        """
        Обновляет уровень пользователя на основе текущего XP.
        Формула: level = floor(sqrt(xp / 100))
        Можно легко изменить, сохранив совместимость.
        """

        new_level = int(math.sqrt(self.xp // 100)) if self.xp >= 100 else 0
        if new_level > self.level:
            self.level = new_level
            self.last_level_up = timezone.now()
            self.save(update_fields=['level', 'last_level_up'])
        elif new_level < self.level:
            self.level = new_level
            self.save(update_fields=['level'])

    @transaction.atomic
    def add_xp(self, amount, reason=''):
        """
        Начисляет опыт, обновляет уровень и создаёт запись в истории.
        """

        if amount <= 0:
            return

        profile = UserProfile.objects.select_for_update().get(pk=self.pk)

        profile.xp += amount
        profile.save(update_fields=['xp'])
        profile.update_level() 

        XPTransaction.objects.create(
            user=profile.user,
            amount=amount,
            reason=reason
        )

        self.xp = profile.xp
        self.level = profile.level
        self.last_level_up = profile.last_level_up


class XPTransaction(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='xp_transactions'
    )
    amount = models.PositiveIntegerField(verbose_name='Количество XP')
    reason = models.CharField(
        max_length=255,
        blank=True,
        verbose_name='Причина начисления'
    )
    timestamp = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата и время'
    )

    class Meta:
        verbose_name = 'Транзакция XP'
        verbose_name_plural = 'Транзакции XP'
        ordering = ['-timestamp']

    def __str__(self):
        return f'{self.user.username} +{self.amount} XP ({self.reason})'