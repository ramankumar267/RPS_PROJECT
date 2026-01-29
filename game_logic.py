def determine_winner(user, computer):
    """Returns 'tie', 'user', or 'computer'"""
    if user == computer:
        return "tie"
    
    # Winning conditions for the user
    win_conditions = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }
    
    if win_conditions[user] == computer:
        return "user"
    else:
        return "computer"