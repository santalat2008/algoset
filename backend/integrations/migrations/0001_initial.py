from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='ExternalProblem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('platform', models.CharField(choices=[('codeforces', 'Codeforces'), ('leetcode', 'LeetCode'), ('robocontest', 'Robocontest')], max_length=20)),
                ('external_id', models.CharField(help_text="Codeforces: '4A'; LeetCode: title slug; Robocontest: problem id", max_length=100)),
                ('title', models.CharField(max_length=300)),
                ('url', models.URLField(max_length=500)),
                ('difficulty', models.CharField(blank=True, default='', help_text='Easy/Medium/Hard (LeetCode) or empty', max_length=20)),
                ('rating', models.PositiveIntegerField(blank=True, help_text='Codeforces problem rating, if known', null=True)),
                ('tags', models.JSONField(blank=True, default=list)),
                ('hint_uz', models.TextField(blank=True, default='')),
            ],
            options={
                'ordering': ['platform', 'external_id'],
                'constraints': [models.UniqueConstraint(fields=('platform', 'external_id'), name='uniq_external_problem')],
            },
        ),
    ]
