from django.db import models


class Category(models.Model):
    name = models.CharField(unique=True, max_length=100)

    class Meta:
        db_table = 'categories'