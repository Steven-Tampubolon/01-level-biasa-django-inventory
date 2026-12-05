from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name='Product', fields=[('id',models.BigAutoField(primary_key=True,serialize=False)),('sku',models.CharField(max_length=32,unique=True)),('name',models.CharField(max_length=120)),('quantity',models.PositiveIntegerField(default=0)),('reorder_level',models.PositiveIntegerField(default=5))])]
