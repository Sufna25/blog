from django.db import models

class User(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    password = models.CharField(max_length=100)
    is_admin = models.BooleanField(default=False)
    is_blocked = models.BooleanField(default=False) 

    def __str__(self):
        return self.username

class Blog(models.Model):
    title = models.CharField(max_length=200)
    content =models.TextField()
    image = models.ImageField(upload_to='blogs/')
    description = models.CharField(max_length=300, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True) 
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    def __str__(self):
        return self.title
