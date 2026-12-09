# Ex02 Django ORM Web Application
# Date:5/12/2026
# AIM
To develop a Django application to store and retrieve data from a Swiggy/Zomato database using Object Relational Mapping(ORM).

# DESIGN STEPS
## STEP 1:
Clone the problem from GitHub

## STEP 2:
Create a new app in Django project

## STEP 3:
Enter the code for admin.py and models.py

## STEP 4:
Execute Django admin and create details for 10 Orders

# PROGRAM
```
models.py

from django.db import models

class ZomatoRestaurant(models.Model):

    restaurant_id = models.AutoField(primary_key=True)
    restaurant_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    cuisine = models.CharField(max_length=100)
    rating = models.FloatField()
    cost_for_two = models.IntegerField()
    online_order = models.BooleanField(default=True)

    def __str__(self):
        return self.restaurant_name


admins.py
from django.contrib import admin
from .models import ZomatoRestaurant

admin.site.register(ZomatoRestaurant)



```
# OUTPUT
<img width="1920" height="1080" alt="Screenshot 2026-12-09 205218" src="https://github.com/user-attachments/assets/bc7e52c4-e7ac-402b-bc8b-d4872723e5a9" />


# RESULT
Thus the program for creating a database using ORM hass been executed successfully
