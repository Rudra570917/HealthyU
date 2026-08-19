# Generated migration

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('tracker', '0017_alter_exerciseplan_plan_type'),
    ]

    operations = [
        migrations.AddField(
            model_name='planitem',
            name='description',
            field=models.TextField(blank=True, default=''),
        ),
    ]
