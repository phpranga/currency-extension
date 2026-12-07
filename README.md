# USD to INR Browser Extension Backend

A lightweight Python backend service for a browser extension that converts selected USD (`$`) dollar strings on any webpage into Indian Rupees (`₹`). It uses the [Frankfurter API](https://api.frankfurter.dev) for live currency exchange rates and exposes a local REST endpoint for both the browser extension and standalone API testing.

## Features

- **Text Selection Conversion:** Parses selected text from a webpage, extracts USD amounts, and converts them to INR.
- **Live Exchange Rates:** Fetches up-to-date USD to INR conversion rates from `https://api.frankfurter.dev`.
- **Local REST API:** Runs locally on port `5000` and accepts standard JSON `POST` requests, making it easy to integrate with a browser extension or test in any REST API client (Postman, Insomnia, cURL, etc.).

## Prerequisites

- Python 3.8+
- `pip` (Python package manager)
- *(Linux / Wayland users)* `wl-clipboard` if using clipboard copy features (`sudo apt install wl-clipboard`)

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd <your-project-folder>
   ```

2. **Install dependencies:**
   ```bash
   pip install flask requests pyperclip
   ```
   *(Or install from your requirements file if included: `pip install -r requirements.txt`)*

3. **Run the server:**
   ```bash
   python converter.py
   ```
   The backend server will start locally on port `5000`.

## API Usage

### Convert USD to INR

- **Endpoint:** `https://localhost:5000/convert`
- **Method:** `POST`
- **Headers:** `Content-Type: application/json`

#### Request Body
Send a JSON payload containing the selected text string:

```json
{
  "text": "\$1"
}
```

#### Example with cURL
```bash
curl -k -X POST https://localhost:5000/convert \
  -H "Content-Type: application/json" \
  -d '{"text": "\$1"}'
```

#### Example Response
```json
{
  "original": "\$1",
  "converted": "₹84.50"
}
```
*(Note: Actual converted values depend on the live exchange rate returned by `https://api.frankfurter.dev`.)*

## How It Works

1. You highlight a text string containing a USD amount (e.g., `$1`, `$25.99`) on a webpage.
2. The browser extension sends the selected string in a `POST` request to `https://localhost:5000/convert`.
3. The Python backend extracts the numeric USD value, queries `https://api.frankfurter.dev` for the latest USD to INR rate, formats the result in `₹`, and returns (or copies) the converted amount.
