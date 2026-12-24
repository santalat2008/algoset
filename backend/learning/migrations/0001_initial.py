import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('core', '0007_submission_async_statuses_drop_json_tests'),
        ('integrations', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Module',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('slug', models.SlugField(unique=True)),
                ('title', models.CharField(max_length=200)),
                ('order', models.PositiveIntegerField(default=0)),
            ],
            options={
                'ordering': ['track__order', 'order', 'id'],
            },
        ),
        migrations.CreateModel(
            name='Lesson',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('slug', models.SlugField(max_length=100, unique=True)),
                ('title', models.CharField(max_length=200)),
                ('order', models.PositiveIntegerField(default=0)),
                ('body_md', models.TextField(blank=True, default='')),
                ('body_html', models.TextField(blank=True, default='')),
                ('source_path', models.CharField(blank=True, default='', max_length=300)),
                ('is_published', models.BooleanField(default=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('module', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lessons', to='learning.module')),
            ],
            options={
                'ordering': ['module__track__order', 'module__order', 'order', 'id'],
            },
        ),
        migrations.CreateModel(
            name='Solve',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('points', models.PositiveIntegerField(default=0)),
                ('solved_at', models.DateTimeField(auto_now_add=True)),
                ('external_problem', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='solves', to='integrations.externalproblem')),
                ('problem', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='solves', to='core.problem')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='solves', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-solved_at'],
            },
        ),
        migrations.CreateModel(
            name='PointsLedger',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('delta', models.IntegerField()),
                ('reason', models.CharField(max_length=200)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='points_ledger', to=settings.AUTH_USER_MODEL)),
                ('solve', models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='ledger_entry', to='learning.solve')),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='Track',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('slug', models.SlugField(unique=True)),
                ('title', models.CharField(max_length=200)),
                ('description', models.TextField(blank=True, default='')),
                ('icon', models.CharField(default='code', max_length=50)),
                ('order', models.PositiveIntegerField(default=0)),
                ('is_published', models.BooleanField(default=True)),
                ('requires_track', models.ForeignKey(blank=True, help_text='This track opens only after the given track is fully completed.', null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='unlocks_tracks', to='learning.track')),
            ],
            options={
                'ordering': ['order', 'id'],
            },
        ),
        migrations.AddField(
            model_name='module',
            name='track',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='modules', to='learning.track'),
        ),
        migrations.CreateModel(
            name='UserLessonState',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('read_at', models.DateTimeField(blank=True, null=True)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('lesson', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='user_states', to='learning.lesson')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lesson_states', to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name='LessonProblem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('order', models.PositiveIntegerField(default=0)),
                ('is_required', models.BooleanField(default=True)),
                ('external_problem', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='lesson_links', to='integrations.externalproblem')),
                ('lesson', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lesson_problems', to='learning.lesson')),
                ('problem', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='lesson_links', to='core.problem')),
            ],
            options={
                'ordering': ['order', 'id'],
                'constraints': [models.CheckConstraint(condition=models.Q(models.Q(('external_problem__isnull', True), ('problem__isnull', False)), models.Q(('external_problem__isnull', False), ('problem__isnull', True)), _connector='OR'), name='lessonproblem_exactly_one_target'), models.UniqueConstraint(condition=models.Q(('problem__isnull', False)), fields=('lesson', 'problem'), name='uniq_lesson_internal_problem'), models.UniqueConstraint(condition=models.Q(('external_problem__isnull', False)), fields=('lesson', 'external_problem'), name='uniq_lesson_external_problem')],
            },
        ),
        migrations.AddConstraint(
            model_name='solve',
            constraint=models.UniqueConstraint(condition=models.Q(('problem__isnull', False)), fields=('user', 'problem'), name='uniq_user_internal_solve'),
        ),
        migrations.AddConstraint(
            model_name='solve',
            constraint=models.UniqueConstraint(condition=models.Q(('external_problem__isnull', False)), fields=('user', 'external_problem'), name='uniq_user_external_solve'),
        ),
        migrations.AddConstraint(
            model_name='solve',
            constraint=models.CheckConstraint(condition=models.Q(models.Q(('external_problem__isnull', True), ('problem__isnull', False)), models.Q(('external_problem__isnull', False), ('problem__isnull', True)), _connector='OR'), name='solve_exactly_one_target'),
        ),
        migrations.AddConstraint(
            model_name='userlessonstate',
            constraint=models.UniqueConstraint(fields=('user', 'lesson'), name='uniq_user_lesson_state'),
        ),
    ]
