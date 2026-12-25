# from django.db import models

# # Create your models here.
# class Category(models.Model):
#     c_name=models.CharField(max_length=120)
#     c_img=models.ImageField(upload_to="media", blank=True, null=True)
    
#     def __str__(self):
#             return self.c_name
    
    
# class Product(models.Model):
#     name=models.CharField(max_length=120)
#     price=models.IntegerField()
#     desc=models.CharField(max_length=100)
#     qty=models.IntegerField()
#     img1=models.ImageField(upload_to="media" , blank=True, null=True)
#     img2=models.ImageField(upload_to="media" , blank=True, null=True)
#     img3=models.ImageField(upload_to="media" , blank=True, null=True)
#     cat=models.ForeignKey(Category,on_delete=models.CASCADE)
#     # created_at=models.DateField(auto_created=True,default=True,null=True)
#     created_at=models.DateField(auto_now_add=True)
    
#     def __str__(self):
#         return self.name

# class Banner(models.Model):
#     b_img1=models.ImageField(upload_to="media" , blank=True, null=True)
#     b_img2=models.ImageField(upload_to="media" , blank=True, null=True)
#     b_img3=models.ImageField(upload_to="media" , blank=True, null=True)
    
#     def __str__(self):
#          return str(self.b_img1)

from django.db import models


# Category Model
class Category(models.Model):
    c_name = models.CharField(max_length=120)
    c_img = models.ImageField(
        upload_to="media",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.c_name


# Product Model
class Product(models.Model):
    name = models.CharField(max_length=120)
    price = models.IntegerField()
    desc = models.CharField(max_length=100)
    qty = models.IntegerField()

    img1 = models.ImageField(
        upload_to="media",
        blank=True,
        null=True
    )

    img2 = models.ImageField(
        upload_to="media",
        blank=True,
        null=True
    )

    img3 = models.ImageField(
        upload_to="media",
        blank=True,
        null=True
    )

    cat = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    created_at = models.DateField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


# Banner Model
class Banner(models.Model):
    b_img1 = models.ImageField(
        upload_to="media",
        blank=True,
        null=True
    )

    b_img2 = models.ImageField(
        upload_to="media",
        blank=True,
        null=True
    )

    b_img3 = models.ImageField(
        upload_to="media",
        blank=True,
        null=True
    )

    def __str__(self):
        return str(self.b_img1)