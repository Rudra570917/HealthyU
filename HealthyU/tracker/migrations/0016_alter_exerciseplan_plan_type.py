# Generated migration for ExercisePlan plan_type field update

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('tracker', '0015_exerciseplan_plan_type'),
    ]

    operations = [
        migrations.AlterField(
            model_name='exerciseplan',
            name='plan_type',
            field=models.CharField(
                choices=[
                    ('manual', 'Manual Plan'),
                    ('ready_made', 'Ready-Made Plan'),
                    ('customized', 'Customized Plan')
                ],
                default='manual',
                max_length=20
            ),
        ),
    ]
