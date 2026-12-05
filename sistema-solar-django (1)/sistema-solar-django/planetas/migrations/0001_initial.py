from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Planeta',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=50)),
                ('tipo', models.CharField(choices=[('rochoso', '🪨 Rochoso'), ('gasoso', '🎈 Gasoso'), ('anao', '🔹 Planeta anão')], max_length=20)),
                ('distancia', models.DecimalField(decimal_places=1, default=1, help_text='Distância média até o Sol, em milhões de km', max_digits=9)),
                ('luas', models.PositiveIntegerField(default=0)),
                ('gravidade', models.DecimalField(decimal_places=2, default=9.81, help_text='Gravidade na superfície, em m/s²', max_digits=5)),
                ('descricao', models.TextField(blank=True)),
                ('exploracoes', models.PositiveIntegerField(default=0)),
            ],
            options={
                'ordering': ['id'],
            },
        ),
    ]
