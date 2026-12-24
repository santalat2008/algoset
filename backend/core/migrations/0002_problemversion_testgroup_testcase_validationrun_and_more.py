import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='ProblemVersion',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('version_number', models.PositiveIntegerField(default=1)),
                ('status', models.CharField(choices=[('draft', 'Draft'), ('validating', 'Validating'), ('ready_for_review', 'Ready for Review'), ('published', 'Published')], default='draft', max_length=25)),
                ('execution_mode', models.CharField(choices=[('function', 'Function-based'), ('standard_io', 'Standard I/O')], default='function', max_length=20)),
                ('function_signature', models.JSONField(default=dict, help_text="e.g. {'name': 'twoSum', 'params': [{'name': 'nums', 'type': 'list[int]'}], 'return_type': 'list[int]'}")),
                ('starter_templates', models.JSONField(default=dict, help_text="e.g. {'python3': '...', 'cpp': '...', 'java': '...', 'javascript': '...'}")),
                ('statement_uz', models.TextField(blank=True, default='')),
                ('statement_en', models.TextField(blank=True, default='')),
                ('input_description_uz', models.TextField(blank=True, default='')),
                ('output_description_uz', models.TextField(blank=True, default='')),
                ('constraints', models.TextField(blank=True, default='')),
                ('time_limit_ms', models.PositiveIntegerField(default=2000)),
                ('memory_limit_mb', models.PositiveIntegerField(default=256)),
                ('checker_type', models.CharField(choices=[('exact', 'Exact Match'), ('normalized', 'Normalized Whitespace'), ('float_tolerance', 'Floating Point Tolerance'), ('type_aware', 'Type-Aware (JSON)'), ('custom', 'Custom Python Checker')], default='exact', max_length=25)),
                ('float_tolerance', models.FloatField(default=1e-06)),
                ('custom_checker_code', models.TextField(blank=True, default='')),
                ('reference_solution', models.TextField(blank=True, default='')),
                ('reference_language', models.CharField(default='python3', max_length=20)),
                ('is_published', models.BooleanField(default=False)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('created_by', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='problem_versions_created', to=settings.AUTH_USER_MODEL)),
                ('problem', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='versions', to='core.problem')),
            ],
            options={
                'ordering': ['-version_number'],
                'unique_together': {('problem', 'version_number')},
            },
        ),
        migrations.CreateModel(
            name='TestGroup',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100)),
                ('order', models.PositiveIntegerField(default=0)),
                ('weight', models.PositiveIntegerField(default=100)),
                ('version', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='test_groups', to='core.problemversion')),
            ],
            options={
                'ordering': ['order', 'id'],
            },
        ),
        migrations.CreateModel(
            name='TestCase',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('input_data', models.TextField()),
                ('expected_output', models.TextField(blank=True, default='')),
                ('is_sample', models.BooleanField(default=False)),
                ('order', models.PositiveIntegerField(default=0)),
                ('explanation', models.TextField(blank=True, default='')),
                ('time_limit_override_ms', models.PositiveIntegerField(blank=True, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('version', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='test_cases', to='core.problemversion')),
                ('group', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='test_cases', to='core.testgroup')),
            ],
            options={
                'ordering': ['order', 'id'],
            },
        ),
        migrations.CreateModel(
            name='ValidationRun',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('reference_solution', models.TextField()),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('running', 'Running'), ('passed', 'Passed'), ('failed', 'Failed')], default='pending', max_length=20)),
                ('total_cases', models.PositiveIntegerField(default=0)),
                ('passed_cases', models.PositiveIntegerField(default=0)),
                ('summary', models.TextField(blank=True, default='')),
                ('starter_code_valid', models.BooleanField(default=True)),
                ('checker_valid', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('initiated_by', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='validations_initiated', to=settings.AUTH_USER_MODEL)),
                ('version', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='validation_runs', to='core.problemversion')),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='ValidationResult',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('case_order', models.PositiveIntegerField(default=0)),
                ('is_sample', models.BooleanField(default=False)),
                ('status', models.CharField(max_length=35)),
                ('runtime_ms', models.PositiveIntegerField(default=0)),
                ('actual_output', models.TextField(blank=True, default='')),
                ('expected_output', models.TextField(blank=True, default='')),
                ('error_message', models.TextField(blank=True, default='')),
                ('test_case', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='validation_results', to='core.testcase')),
                ('run', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='results', to='core.validationrun')),
            ],
            options={
                'ordering': ['case_order', 'id'],
            },
        ),
    ]
