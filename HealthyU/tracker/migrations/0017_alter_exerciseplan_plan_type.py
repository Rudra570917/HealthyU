# Generated migration to remove ready_made plan type

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('tracker', '0016_alter_exerciseplan_plan_type'),
    ]

    operations = [
        migrations.AlterField(
            model_name='exerciseplan',
            name='plan_type',
            field=models.CharField(
                choices=[
                    ('manual', 'Manual Plan'),
                    ('customized', 'Customized Plan')
                ],
                default='manual',
                max_length=20
            ),
        ),
    ]
