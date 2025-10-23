from django.db import models

class FAQ(models.Model):
    # The actual student question/intent
    question_text = models.CharField(max_length=255, unique=True)
    
    # A list of keywords the bot should look for (comma-separated)
    keywords = models.TextField(help_text="Comma-separated keywords for matching")
    
    # The final answer the bot gives
    answer_text = models.TextField()

    # Optional image path (for buildings, hostels, etc.)
    image = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.question_text
