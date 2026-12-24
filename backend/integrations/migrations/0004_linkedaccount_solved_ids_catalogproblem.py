from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('integrations', '0003_externalcontest'),
    ]

    operations = [
        migrations.AddField(
            model_name='linkedaccount',
            name='solved_ids',
            field=models.JSONField(blank=True, default=list, help_text='Problem ids accepted on the platform'),
        ),
        migrations.CreateModel(
            name='CatalogProblem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('platform', models.CharField(choices=[('codeforces', 'Codeforces'), ('leetcode', 'LeetCode'), ('robocontest', 'Robocontest')], max_length=20)),
                ('external_id', models.CharField(max_length=100)),
                ('title', models.CharField(max_length=300)),
                ('url', models.URLField(max_length=500)),
                ('level', models.CharField(blank=True, choices=[('easy', 'Oson'), ('medium', "O'rtacha"), ('hard', 'Qiyin')], default='', max_length=10)),
                ('rating', models.PositiveIntegerField(blank=True, null=True)),
                ('tags', models.JSONField(blank=True, default=list)),
                ('solved_count', models.PositiveIntegerField(default=0, help_text='Accepted count reported by the platform')),
            ],
            options={
                'ordering': ['-solved_count', 'external_id'],
                'indexes': [models.Index(fields=['platform', 'level', '-solved_count'], name='catalog_browse_idx')],
                'constraints': [models.UniqueConstraint(fields=('platform', 'external_id'), name='uniq_catalog_problem')],
            },
        ),
    ]
