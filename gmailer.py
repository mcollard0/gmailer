#!/usr/bin/env python3
"""
Simple Gmail sender utility
Reads credentials from environment variables and sends email
"""

import os;
import sys;
import smtplib;
from email.mime.text import MIMEText;
from email.mime.multipart import MIMEMultipart;
from datetime import datetime;



def send_email( subject, body, to_email=None ):
    """
    Send an email using Gmail SMTP
    
    Args:
        subject: Email subject line
        body: Email body content
        to_email: Recipient email (defaults to gmail_recipient_email env var)
    """
    # Get credentials from environment
    sender_email = os.getenv( 'gmail_sender_email' );
    sender_password = os.getenv( 'gmail_sender_password' );
    recipient_email = to_email or os.getenv( 'gmail_recipient_email' );
    
    # Validate credentials exist
    if not sender_email or not sender_password:
        print( "❌ ERROR: Gmail credentials not found in environment variables!" );
        print( "   Required: gmail_sender_email, gmail_sender_password" );
        print( "   Please set these in your ~/.bashrc or environment" );
        sys.exit( 1 );
    
    if not recipient_email:
        print( "❌ ERROR: No recipient email specified!" );
        print( "   Set gmail_recipient_email env var or pass as argument" );
        sys.exit( 1 );
    
    # Create message
    msg = MIMEMultipart();
    msg['From'] = sender_email;
    msg['To'] = recipient_email;
    msg['Subject'] = subject;
    
    # Add body
    msg.attach( MIMEText( body, 'plain' ) );
    
    try:
        # Connect to Gmail SMTP server
        print( f"📧 Connecting to Gmail SMTP server..." );
        server = smtplib.SMTP( 'smtp.gmail.com', 587 );
        server.starttls();
        
        # Login
        print( f"🔐 Logging in as {sender_email}..." );
        server.login( sender_email, sender_password );
        
        # Send email
        print( f"📤 Sending email to {recipient_email}..." );
        text = msg.as_string();
        server.sendmail( sender_email, recipient_email, text );
        server.quit();
        
        print( f"✅ Email sent successfully!" );
        return True;
        
    except Exception as e:
        print( f"❌ ERROR sending email: {e}" );
        sys.exit( 1 );


def main():
    """Main entry point for CLI usage"""
    if len( sys.argv ) < 3:
        print( "Usage: gmailer.py <subject> <body> [recipient_email]" );
        print( "\nExample:" );
        print( "  gmailer.py 'Task Complete' 'Your task has finished successfully!'" );
        sys.exit( 1 );
    
    subject = sys.argv[1];
    body = sys.argv[2];
    to_email = sys.argv[3] if len( sys.argv ) > 3 else None;
    
    send_email( subject, body, to_email );


if __name__ == "__main__":
    main();
