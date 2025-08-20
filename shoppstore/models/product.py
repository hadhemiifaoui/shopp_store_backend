from django.db import models


class Product(models.Model):
     name= models.CharField(max_length=200 , blank=True)
     desc = models.CharField(max_length=200 , blank=True)
     price = models.IntegerField()
     categ = models.CharField(max_length=40 , choices=[('shemise', 'shemise'), ('trensh_coat', 'trensh_coat') ,

                                                       ('pantalon', 'pantalon'), ('robe', 'robe') , ('moule', 'moule') ,
                                                       ('sac', 'sac') , ('heels', 'heels'), ('accessories', 'accessories')])
     image = models.ImageField(upload_to='products/', null=True, blank=True)

     created_at = models.DateField(auto_now_add=True)
     updated_at = models.DateField(auto_now=True)


