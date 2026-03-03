from django.db import models


class Page(models.Model):
    title = models.CharField(max_length=60)
    permalink = models.CharField(max_length=12, unique=True)
    bodytext = models.TextField('Page Content', blank=True)

    def __str__(self):
        return self.title


class Country(models.Model):
    name = models.CharField(max_length=100)
    currency = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Resource(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Price(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    year = models.IntegerField()

    def __str__(self):
        return f"{self.resource} in {self.country} ({self.year})"