# Exchange Web Services (EWS) Python Demo

A minimal proof-of-concept implementation demonstrating how to connect to an on-premise Exchange server using Python and the `exchangelib` library.

## Overview

This demo showcases a specific implementation using **NTLM authentication** to connect to Exchange Web Services and retrieve the first email from a mailbox. It demonstrates basic connectivity and email reading functionality.

## Setup

1. **Install dependencies:**
   ```bash
   pip install exchangelib python-dotenv
   ```

2. **Configure environment variables:**
   - Copy the `.env.example` file to `.env`
   - Fill in your Exchange server credentials and settings

3. **Run the demo:**
   ```bash
   python main.py
   ```

## Features

- Connects to on-premise Exchange server via EWS
- Uses NTLM authentication (common for on-premise deployments)
- Retrieves and displays the first email's:
  - Sender address
  - Subject line  
  - First 200 characters of body content
- Includes basic error handling and troubleshooting tips

## Important Disclaimer

⚠️ **This is a sample implementation only** ⚠️

This code is provided as a demonstration and learning example. It is **NOT** intended for production use and lacks many features required for a robust, production-ready application.

Use this code as a starting point for understanding EWS connectivity, but ensure proper development practices when building production applications.

## Requirements

- Python 3.7+
- Access to an on-premise Exchange server
- Valid Exchange credentials with mailbox access permissions
