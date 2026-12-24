from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0006_move_json_testcases_to_versions'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='problem',
            name='hidden_test_cases',
        ),
        migrations.RemoveField(
            model_name='problem',
            name='sample_test_cases',
        ),
        migrations.AddField(
            model_name='submission',
            name='judged_at',
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AlterField(
            model_name='submission',
            name='status',
            field=models.CharField(choices=[('Pending', 'Pending'), ('Running', 'Running'), ('Accepted', 'Accepted'), ('Wrong Answer', 'Wrong Answer'), ('Runtime Error', 'Runtime Error'), ('Time Limit Exceeded', 'Time Limit Exceeded'), ('Memory Limit Exceeded', 'Memory Limit Exceeded'), ('Compilation Error', 'Compilation Error'), ('Internal Error', 'Internal Error')], default='Pending', max_length=30),
        ),
    ]
