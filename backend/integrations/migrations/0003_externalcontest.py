from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('integrations', '0002_linkedaccount'),
    ]

    operations = [
        migrations.CreateModel(
            name='ExternalContest',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('platform', models.CharField(choices=[('codeforces', 'Codeforces'), ('leetcode', 'LeetCode'), ('robocontest', 'Robocontest')], max_length=20)),
                ('external_id', models.CharField(max_length=100)),
                ('name', models.CharField(max_length=300)),
                ('start_time', models.DateTimeField(db_index=True)),
                ('duration_seconds', models.PositiveIntegerField(default=0)),
                ('url', models.URLField(max_length=500)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'ordering': ['start_time'],
                'constraints': [models.UniqueConstraint(fields=('platform', 'external_id'), name='uniq_external_contest')],
            },
        ),
    ]
