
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
