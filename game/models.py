import random
from django.db import models

# 1. Helper Function MUST be defined here
def get_random_secret_number():
    """Returns a random integer between 1 and 100."""
    return random.randint(1, 100)

class GameSession(models.Model):
    # 2. Reference the helper function
    secret_number = models.IntegerField(default=get_random_secret_number)
    attempts = models.IntegerField(default=0)
    is_won = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Session {self.id} (Secret: {self.secret_number})"

    def make_guess(self, guess):
        """Processes a guess and updates the session state."""
        self.attempts += 1
        if guess == self.secret_number:
            self.is_won = True
            return "correct"
        elif guess < self.secret_number:
            return "low"
        else:
            return "high"