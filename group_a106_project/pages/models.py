from django.db import models

class Reference(models.Model):
    order = models.PositiveIntegerField(default=0)  # we set this manually
    authors = models.CharField(max_length=300)
    year = models.IntegerField()
    title = models.CharField(max_length=300)
    source = models.CharField(max_length=300)
    url = models.URLField(blank=True)

    class Meta:  # check django documentation to make sure this works
        ordering = ['order']

    def __str__(self):
        return f"[{self.order}] {self.title}"

class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    affiliation = models.CharField(   
        max_length=200,
        blank=True,
        help_text="Organisation or institution"
    )
    email = models.EmailField(blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Page(models.Model):
    title = models.CharField(max_length=60)
    permalink = models.CharField(max_length=12, unique=True)
    bodytext = models.TextField('Page Content', blank=True)
    authors = models.ManyToManyField(
        Author,
        related_name='pages',
        blank=True,
        help_text="Select one or more authors for this page"
)
    references = models.ManyToManyField('Reference', related_name='pages', blank=True)
    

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