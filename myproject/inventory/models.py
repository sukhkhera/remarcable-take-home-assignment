from django.db import models

class Products(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    category = models.ForeignKey('Categories', on_delete=models.CASCADE)
    tags = models.ManyToManyField('Tags', blank=True, null=True)

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"

    def __str__(self):
            return self.name
    
class Tags(models.Model):
    name = models.CharField(max_length=50)

    class Meta:
            verbose_name = "Tag"
            verbose_name_plural = "Tags"

    def __str__(self):
            return self.name

class Categories(models.Model):
    name = models.CharField(max_length=50)
    verbose_name_plural = "Categories"

    class Meta:
            verbose_name = "Category"
            verbose_name_plural = "Categories"

    def __str__(self):
        return self.name