from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0001_initial'),
    ]

    operations = [
        migrations.RunSQL(
            sql="ALTER TABLE `app_resume` DROP COLUMN `file`;",
            reverse_sql="ALTER TABLE `app_resume` ADD COLUMN `file` varchar(100) NOT NULL DEFAULT '';"
        ),
    ]
