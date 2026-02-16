from django.db import models
from pygments import highlight  # new
from pygments.formatters.html import HtmlFormatter
from pygments.lexers import get_lexer_by_name

class Book(models.Model):
    name = models.CharField(max_length = 100)
    price = models.FloatField()
    author = models.CharField(max_length = 150)
    description = models.CharField(max_length = 500)
    #for authetication and associate user to book instance
      
    owner = models.ForeignKey("auth.User",related_name="Book", null=True, blank=True, on_delete=models.CASCADE)
#    This section is optional
# --------------------------------
   

    def __str__(self):
        return self.name 
