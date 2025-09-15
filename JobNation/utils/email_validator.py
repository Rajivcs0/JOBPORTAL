import requests
from email_validator import validate_email, EmailNotValidError

def validate_gmail(email):
    """
    Validate if the email is a real Gmail account
    """
    try:
        # First, validate email format
        validate_email(email)
        
        # Check if it's a Gmail address
        if not email.endswith('@gmail.com'):
            return False
        
        # For demo purposes, we'll consider all properly formatted Gmail addresses as valid
        # In a real application, you would use Gmail API or other services to verify
        return True
        
    except EmailNotValidError:
        return False
    except Exception:
        return False