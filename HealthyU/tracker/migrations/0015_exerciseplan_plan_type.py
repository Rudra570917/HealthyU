# Generated migration for ExercisePlan plan_type field

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('tracker', '0014_userfitnessprofile'),
    ]

    operations = [
        migrations.AddField(
            model_name='exerciseplan',
            name='plan_type',
            field=models.CharField(
                choices=[('ready_made', 'Ready-Made Plan'), ('customized', 'Customized Plan')],
                default='customized',
                max_length=20
            ),
        ),
    ]
