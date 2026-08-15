from django.db import models


class Category(models.Model):
    name = models.CharField(unique=True, max_length=100)

    class Meta:
        db_table = 'categories'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.name = self.name.strip().title()
        super().save(*args, **kwargs)