from django.db import migrations

def create_profiles(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    UserProfile = apps.get_model('xp', 'UserProfile')
    for user in User.objects.all():
        UserProfile.objects.get_or_create(user=user)

def reverse_func(apps, schema_editor):
    pass  # не удаляем профили при откате

class Migration(migrations.Migration):
    dependencies = [
        ('xp', '0001_initial'),   # первая миграция, создавшая таблицы
    ]
    operations = [
        migrations.RunPython(create_profiles, reverse_func),
    ]