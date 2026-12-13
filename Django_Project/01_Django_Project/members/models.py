from django.db import models

class Member(models.Model):

    # First name with maximum 255 characters
    first_name = models.CharField(max_length=255)

    # Last name with maximum 255 characters
    last_name = models.CharField(max_length=255)

    def __str__(self):
        return self.first_name + " " + self.last_name