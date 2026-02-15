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
    highlighted = models.TextField()  # new
  
    def save(self, *args, **kwargs):
        """
        Use the `pygments` library to create a highlighted HTML
        representation of the book description.
        """
        # 1. Pick a lexer (e.g., 'python' or 'text')
        lexer = get_lexer_by_name('python')
        
        # 2. Set up the HTML formatter
        formatter = HtmlFormatter(style='friendly', full=True, linenos=True)
        
        # 3. Generate the highlighted HTML and store it
        self.highlighted = highlight(self.description, lexer, formatter)
        
        # 4. Call the real save method
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name 
