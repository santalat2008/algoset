import django.db.models.deletion
import notifications.models
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('integrations', '0003_externalcontest'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='NotificationPreference',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('telegram_chat_id', models.CharField(blank=True, default='', max_length=40)),
                ('telegram_link_code', models.CharField(blank=True, db_index=True, default='', max_length=40)),
                ('telegram_linked_at', models.DateTimeField(blank=True, null=True)),
                ('contest_reminders', models.BooleanField(default=True)),
                ('remind_minutes_before', models.PositiveIntegerField(default=60)),
                ('platforms', models.JSONField(blank=True, default=notifications.models.default_platforms)),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='notification_pref', to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name='NotificationLog',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('channel', models.CharField(default='telegram', max_length=20)),
                ('sent_at', models.DateTimeField(auto_now_add=True)),
                ('ok', models.BooleanField(default=True)),
                ('error', models.CharField(blank=True, default='', max_length=300)),
                ('contest', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='notification_logs', to='integrations.externalcontest')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='notification_logs', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-sent_at'],
                'constraints': [models.UniqueConstraint(fields=('user', 'contest', 'channel'), name='uniq_contest_reminder')],
            },
        ),
    ]
