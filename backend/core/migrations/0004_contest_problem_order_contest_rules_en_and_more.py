import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0003_publicationrequest'),
    ]

    operations = [
        migrations.AddField(
            model_name='contest',
            name='problem_order',
            field=models.JSONField(blank=True, default=list),
        ),
        migrations.AddField(
            model_name='contest',
            name='rules_en',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='contest',
            name='rules_uz',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='topic',
            name='description_en',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='topic',
            name='description_uz',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='topic',
            name='related_problems',
            field=models.ManyToManyField(blank=True, related_name='topics', to='core.problem'),
        ),
        migrations.AddField(
            model_name='topic',
            name='visibility',
            field=models.CharField(choices=[('private', 'Private'), ('pending', 'Pending Public Approval'), ('public', 'Public'), ('rejected', 'Rejected')], default='public', max_length=20),
        ),
        migrations.AddField(
            model_name='topiccategory',
            name='is_active',
            field=models.BooleanField(default=True),
        ),
        migrations.AlterField(
            model_name='publicationrequest',
            name='request_type',
            field=models.CharField(choices=[('problem', 'Problem'), ('contest', 'Contest'), ('lesson', 'Lesson')], max_length=20),
        ),
        migrations.AlterField(
            model_name='topic',
            name='content_en',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AlterField(
            model_name='topic',
            name='content_uz',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.CreateModel(
            name='Lesson',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('slug', models.SlugField(unique=True)),
                ('title_uz', models.CharField(max_length=200)),
                ('title_en', models.CharField(max_length=200)),
                ('summary_uz', models.TextField(blank=True, default='')),
                ('summary_en', models.TextField(blank=True, default='')),
                ('content_uz', models.TextField(blank=True, default='')),
                ('content_en', models.TextField(blank=True, default='')),
                ('order', models.PositiveIntegerField(default=0)),
                ('visibility', models.CharField(choices=[('private', 'Private'), ('pending', 'Pending Public Approval'), ('public', 'Public'), ('rejected', 'Rejected')], default='private', max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('created_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='lessons_created', to=settings.AUTH_USER_MODEL)),
                ('related_problems', models.ManyToManyField(blank=True, related_name='lessons', to='core.problem')),
                ('topic', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lessons', to='core.topic')),
            ],
            options={
                'ordering': ['order', 'id'],
            },
        ),
        migrations.AddField(
            model_name='publicationrequest',
            name='lesson',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='publication_requests', to='core.lesson'),
        ),
        migrations.CreateModel(
            name='UserLessonProgress',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('is_completed', models.BooleanField(default=True)),
                ('completed_at', models.DateTimeField(auto_now=True)),
                ('lesson', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='user_progress', to='core.lesson')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lesson_progress', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'unique_together': {('user', 'lesson')},
            },
        ),
    ]
