"""Move legacy Problem.sample_test_cases / hidden_test_cases JSON into TestCase rows.

After this migration, TestCase rows on a ProblemVersion are the only source of
test data. Problems that already have versions keep them (their JSON was a
copy written at publish time). Problems without any version get a published
version 1 built from the JSON.
"""

from django.db import migrations


def forwards(apps, schema_editor):
    Problem = apps.get_model("core", "Problem")
    ProblemVersion = apps.get_model("core", "ProblemVersion")
    TestCase = apps.get_model("core", "TestCase")

    for problem in Problem.objects.all().iterator():
        if ProblemVersion.objects.filter(problem_id=problem.id).exists():
            continue
        samples = problem.sample_test_cases or []
        hidden = problem.hidden_test_cases or []
        if not samples and not hidden:
            continue
        version = ProblemVersion.objects.create(
            problem_id=problem.id,
            version_number=1,
            status="published",
            is_published=True,
            execution_mode="function",
            function_signature={},
            starter_templates={"python3": problem.starter_code or ""},
            statement_uz=problem.statement_uz,
            statement_en=problem.statement_en,
            created_by_id=problem.author_id,
        )
        order = 1
        for item, is_sample in [(c, True) for c in samples] + [(c, False) for c in hidden]:
            if not isinstance(item, dict):
                continue
            TestCase.objects.create(
                version_id=version.id,
                input_data=str(item.get("input", "")),
                expected_output=str(item.get("output", "")),
                explanation=str(item.get("explanation", "")),
                is_sample=is_sample,
                order=order,
            )
            order += 1


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0005_lesson_is_imported_lesson_source_author_and_more"),
    ]

    operations = [
        migrations.RunPython(forwards, migrations.RunPython.noop),
    ]
