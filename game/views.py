
from django.shortcuts import render, redirect, get_object_or_404
# Removed: from email import message (Conflict with local variable 'message')
# Removed: from django.contrib.messages.storage import session (Conflict with local variable 'session')
# Removed: from django.template import context (Conflict with local variable 'context')

from .models import GameSession


# from django.urls import reverse # Kept for now, but often not needed when using 'redirect'

def start_game(request):
    """Creates a new game session and redirects to the play view."""
    new_session = GameSession.objects.create()
    return redirect('play_game', session_id=new_session.id)


def play_game(request, session_id):
    """Displays the game interface and handles the user's guesses."""
    # 1. 'session' is defined here by fetching the GameSession object
    session = get_object_or_404(GameSession, id=session_id)
    # 2. 'message' is initialized here as None or set later in the POST block
    message = None

    if request.method == 'POST':
        try:
            guess = int(request.POST.get('guess'))
            result = session.make_guess(guess)
            session.save()

            if result == 'correct':
                message = f"🎉 **CORRECT!** You guessed the number {session.secret_number} in {session.attempts} attempts."
            elif result == 'low':
                message = "Too **low**! Try a higher number."
            else:
                message = "Too **high**! Try a lower number."

        except (ValueError, TypeError):
            message = "⚠️ Please enter a valid number."

    # 3. 'context' is defined here as a dictionary using the local variables
    context = {
        'session': session,
        'message': message,
        'range': '1 to 100',
    }

    return render(request, 'game/play.html', context)