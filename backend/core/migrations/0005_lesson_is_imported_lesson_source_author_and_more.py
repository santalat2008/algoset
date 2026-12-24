from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_contest_problem_order_contest_rules_en_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='lesson',
            name='is_imported',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='lesson',
            name='source_author',
            field=models.CharField(blank=True, default='', max_length=200),
        ),
        migrations.AddField(
            model_name='lesson',
            name='source_license',
            field=models.CharField(blank=True, default='', max_length=100),
        ),
        migrations.AddField(
            model_name='lesson',
            name='source_url',
            field=models.URLField(blank=True, default='', max_length=500),
        ),
        migrations.AddField(
            model_name='topic',
            name='is_imported',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='topic',
            name='source_url',
            field=models.URLField(blank=True, default='', max_length=500),
        ),
    ]
