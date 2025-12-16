# 📧 Gmail Sender (gmailer)

A simple Python utility for sending emails via Gmail SMTP. Perfect for notifications, task completion alerts, and automated messaging.

## ✨ Features

- 🔐 Secure credential management via environment variables
- 📤 Simple command-line interface
- ⚡ Fast and lightweight
- 🛡️ Built-in validation and error handling
- 🎯 Easy to integrate into scripts and workflows

## 📋 Requirements

- Python 3.x
- Gmail account with App Password enabled

## 🔧 Setup

### 1. Enable Gmail App Password

1. Go to your Google Account settings
2. Navigate to Security → 2-Step Verification
3. Scroll to "App passwords"
4. Generate a new app password for "Mail"
5. Save the 16-character password

### 2. Configure Environment Variables

Add these to your `~/.bashrc` or `~/.bash_profile`:

```bash
export gmail_sender_email="your-email@gmail.com"
export gmail_sender_password="your-app-password"
export gmail_recipient_email="recipient@gmail.com"  # Optional default recipient
```

Then reload your shell:
```bash
source ~/.bashrc
```

## 🚀 Usage

### Command Line

```bash
# Basic usage (uses gmail_recipient_email from env)
python3 gmailer.py "Subject" "Message body"

# Specify custom recipient
python3 gmailer.py "Subject" "Message body" "custom@email.com"

# Make executable and use directly
chmod +x gmailer.py
./gmailer.py "Task Complete" "Your USB is ready!"
```

### From Python Scripts

```python
from gmailer import send_email

# Send notification
send_email(
    subject="Build Complete",
    body="Your project built successfully at " + datetime.now().isoformat()
)

# Send to specific recipient
send_email(
    subject="Alert",
    body="Something important happened!",
    to_email="someone@example.com"
)
```

### Integration Examples

**Shell script completion notification:**
```bash
#!/bin/bash
# your-script.sh

# Do some work...
echo "Processing..."

# Send email when done
python3 /ARCHIVE/Programming/gmailer/gmailer.py \
    "Script Complete" \
    "your-script.sh finished at $(date)"
```

**Cron job notification:**
```cron
0 2 * * * /path/to/backup.sh && python3 /ARCHIVE/Programming/gmailer/gmailer.py "Backup Complete" "Daily backup finished successfully"
```

## 🛠️ Error Handling

The script will exit with error code 1 and display helpful messages if:
- Gmail credentials are not set in environment
- No recipient email is specified
- SMTP connection fails
- Authentication fails

## 📝 License

MIT License - feel free to use and modify as needed!

## 🤝 Contributing

This is a simple utility script, but improvements are welcome! Feel free to fork and submit pull requests.

## 💡 Tips

- Use App Passwords, not your regular Gmail password
- Keep credentials in environment variables, never hardcode them
- Test with a simple message first to verify setup
- Check Gmail's sending limits if sending many emails

---

Made with ❤️ for simple, reliable email notifications
