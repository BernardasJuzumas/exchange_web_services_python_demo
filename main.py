import os
import warnings
from dotenv import load_dotenv
from exchangelib import Credentials, Account, DELEGATE, Configuration
from exchangelib.protocol import BaseProtocol, NoVerifyHTTPAdapter

# Suppress urllib3 SSL warnings for demo purposes
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def main():
    # Load environment variables from .env file
    load_dotenv()
    
    # EWS Configuration from environment variables
    EWS_ENDPOINT = os.getenv('EWS_ENDPOINT')
    EWS_USERNAME = os.getenv('EWS_USERNAME')
    EWS_PASSWORD = os.getenv('EWS_PASSWORD')
    EWS_EMAIL = os.getenv('EWS_EMAIL')
    
    # Check if all required environment variables are loaded
    required_vars = {
        'EWS_ENDPOINT': EWS_ENDPOINT,
        'EWS_USERNAME': EWS_USERNAME,
        'EWS_PASSWORD': EWS_PASSWORD,
        'EWS_EMAIL': EWS_EMAIL
    }
    
    missing_vars = [var for var, value in required_vars.items() if not value]
    if missing_vars:
        print(f"❌ Error: Missing environment variables: {', '.join(missing_vars)}")
        print("Please ensure your .env file contains all required variables.")
        return
    
    print("Starting EWS Connection Test...")
    print(f"Endpoint: {EWS_ENDPOINT}")
    print(f"Username: {EWS_USERNAME}")
    print(f"Email: {EWS_EMAIL}")
    print("-" * 50)
    
    try:
        # Disable SSL verification for on-premise servers (common requirement)
        BaseProtocol.HTTP_ADAPTER_CLS = NoVerifyHTTPAdapter
        
        # Set up credentials
        print(f"Using endpoint: {EWS_ENDPOINT}")
        print(f"Trying authentication with username: {EWS_USERNAME}")
        
        # Try NTLM authentication (common for on-premise Exchange)
        credentials = Credentials(username=EWS_USERNAME, password=EWS_PASSWORD)
        
        # Configure the connection with NTLM auth
        config = Configuration(
            service_endpoint=EWS_ENDPOINT,
            credentials=credentials,
            auth_type='NTLM'
        )
        
        # Create account connection
        print("Connecting to Exchange server...")
        account = Account(
            primary_smtp_address=EWS_EMAIL,
            config=config,
            autodiscover=False,  # We're providing explicit endpoint
            access_type=DELEGATE
        )
        
        print("✓ Successfully connected to Exchange server!")
        
        # Access the inbox
        inbox = account.inbox
        print(f"✓ Accessed inbox: {inbox.name}")
        
        # Get the first email
        emails = inbox.all().order_by('-datetime_received')[:1]  # Get most recent email
        
        if not emails:
            print("No emails found in the inbox.")
            return
        
        first_email = list(emails)[0]
        
        # Extract email details
        sender = first_email.sender.email_address if first_email.sender else "Unknown"
        subject = first_email.subject or "No Subject"
        
        # Get body content (handle both text and HTML)
        body_content = ""
        if hasattr(first_email, 'text_body') and first_email.text_body:
            body_content = first_email.text_body
        elif hasattr(first_email, 'body') and first_email.body:
            body_content = str(first_email.body)
        else:
            body_content = "No body content available"
        
        # Limit body to first 200 characters
        body_preview = body_content[:200]
        if len(body_content) > 200:
            body_preview += "..."
        
        # Display results
        print("\n" + "=" * 60)
        print("FIRST EMAIL DETAILS:")
        print("=" * 60)
        print(f"Sender: {sender}")
        print(f"Subject: {subject}")
        print(f"Body (first 200 chars):")
        print(f"{body_preview}")
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error occurred: {str(e)}")
        print(f"Error type: {type(e).__name__}")
        
        # Provide some debugging info
        if "authentication" in str(e).lower() or "credentials" in str(e).lower():
            print("\n💡 Troubleshooting:")
            print("- Check your username and password")
            print("- Verify the email address is correct")
            print("- Ensure the account has proper permissions")
        elif "endpoint" in str(e).lower() or "server" in str(e).lower():
            print("\n💡 Troubleshooting:")
            print("- Verify the EWS endpoint URL is correct")
            print("- Check if the server is accessible from your network")
            print("- Confirm the Exchange server is running")

if __name__ == "__main__":
    main()
