import smtplib

smtp_server = "smtp.gmail.com"
smtp_port = 587
your_email = "kentlui2005@gmail.com"
app_password = "gxxn wphn qkqs vaew"  

name = "jm"
recipient_email = "j.m.mschoolmail@gmail.com"
subject = "Test Email"
body = f"Hi {name}!\n\nThis is a test email from Python.\n\n- Ken"

# full message with headers
message = f"Subject: {subject}\n\n{body}"

try:
    print(f"Attempting to send email to {recipient_email}...")
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls()  # upgrade the connection to secure
    server.login(your_email, app_password)
    server.sendmail(your_email, recipient_email, message)
    server.quit()
    print("✅ Email sent successfully!")

except Exception as e:
    print("❌ Error:", e)
