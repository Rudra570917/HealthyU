from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('tracker', '0018_planitem_description'),
    ]

    operations = [
        # First delete all existing UserChallengeLog records so we can change constraint safely
        migrations.RunSQL(
            sql="DELETE FROM tracker_userchallengelog;",
            reverse_sql=migrations.RunSQL.noop,
        ),
        # Add points_earned field
        migrations.AddField(
            model_name='userchallengelog',
            name='points_earned',
            field=models.IntegerField(default=0),
        ),
        # Remove old unique_together (user, challenge)
        migrations.AlterUniqueTogether(
            name='userchallengelog',
            unique_together=set(),
        ),
        # Add new unique_together (user, date)
        migrations.AlterUniqueTogether(
            name='userchallengelog',
            unique_together={('user', 'date')},
        ),
    ]
