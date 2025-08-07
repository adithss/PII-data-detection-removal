# Sensitive PII Data Detection and Removal API

## Overview
This API provides functionality to detect and remove sensitive Personally Identifiable Information (PII) data from various SaaS platforms. It can identify various types of PII data such as Aadhar card numbers, credit card numbers, email addresses, and more. Detected PII data can be either deleted, hashed, or masked, based on the user's preference.

## Features
- Detects various types of sensitive PII data including but not limited to:
  - Aadhar Card
  - Credit Card Numbers (CCN)
  - Email Addresses
  - Phone Numbers
  - Addresses
- Supports multiple actions on detected PII data:
  - Deletion: Completely removes the detected PII data.
  - Hashing: Converts the detected PII data into a hashed representation.
  - Masking: Replaces the detected PII data with a masked placeholder, preserving the original format.
- Easy integration with existing applications through a RESTful API.
- Customizable configuration options for sensitivity thresholds and action preferences.
- Scalable architecture to handle large volumes of data efficiently.

## Additional Services
- SaaS Platform: We are creating a Software as a Service (SaaS) platform to provide seamless integration and accessibility for our PII detection and removal services.
- Gmail Attachments: We are working on detecting sensitive information in Gmail attachments to ensure email security and privacy.
- Slack: We are developing capabilities to detect, delete, and redact sensitive information shared within Slack messages and files through a Slack bot.
- USB Software: We are developing software to prevent sensitive data from being uploaded from a device to a USB device, enhancing data security and preventing unauthorized data transfers.

## Dependencies
- `natural-language-processing`: For text analysis and PII detection.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
change