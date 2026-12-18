import os, smtplib
KEY = os.environ["STRIPE_SECRET_KEY"]
def send(to, amount):
    s = smtplib.SMTP("localhost")
    s.sendmail("me@example.com", to, f"Reminder: {amount} is overdue")
