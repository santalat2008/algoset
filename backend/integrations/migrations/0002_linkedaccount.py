import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('integrations', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='LinkedAccount',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('platform', models.CharField(choices=[('codeforces', 'Codeforces'), ('leetcode', 'LeetCode'), ('robocontest', 'Robocontest')], max_length=20)),
                ('handle', models.CharField(max_length=100)),
                ('status', models.CharField(choices=[('pending', 'Pending verification'), ('verified', 'Verified')], default='pending', max_length=10)),
                ('verification_token', models.CharField(blank=True, default='', max_length=64)),
                ('verification_started_at', models.DateTimeField(blank=True, null=True)),
                ('verified_at', models.DateTimeField(blank=True, null=True)),
                ('rating', models.IntegerField(blank=True, null=True)),
                ('max_rating', models.IntegerField(blank=True, null=True)),
                ('rated_contests', models.PositiveIntegerField(default=0)),
                ('solved_count', models.PositiveIntegerField(blank=True, null=True)),
                ('last_synced_at', models.DateTimeField(blank=True, null=True)),
                ('last_error', models.CharField(blank=True, default='', max_length=300)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='linked_accounts', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['platform'],
                'constraints': [models.UniqueConstraint(fields=('user', 'platform'), name='uniq_user_platform_account'), models.UniqueConstraint(condition=models.Q(('status', 'verified')), fields=('platform', 'handle'), name='uniq_verified_handle')],
            },
        ),
    ]
