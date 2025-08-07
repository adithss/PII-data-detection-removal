# Sensitive PII Data Detection and Removal API

## Overview
This API provides functionality to detect and remove sensitive Personally Identifiable Information (PII) data from text documents. It can identify various types of PII data such as social security numbers, credit card numbers, email addresses, and more. Detected PII data can be either deleted, hashed, or masked, based on the user's preference.

## Features
- Detects various types of sensitive PII data including but not limited to:
  - Aadhar Card
  - Credit Card Numbers (CCN)
  - Email Addresses
  - Phone Numbers
  - Addresses
- Supports multiple actions on detected PII data:
  - Deletion: Completely removes the detected PII data from the text.
  - Hashing: Converts the detected PII data into a hashed representation.
  - Masking: Replaces the detected PII data with a masked placeholder, preserving the original format.
- Easy integration with existing applications through a RESTful API.
- Customizable configuration options for sensitivity thresholds and action preferences.
- Scalable architecture to handle large volumes of text data efficiently.

## Dependencies
- `natural-language-processing`: For text analysis and PII detection.
  
## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
