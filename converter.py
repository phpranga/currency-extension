import re
import os
#import pyperclip
import requests
from flask import Flask, jsonify, request
from flask_cors import CORS


app = Flask(__name__)
CORS(app)  # Allows the Chrome extension to talk to this local server

@app.route("/")
def health_check():
    return "Service is running", 200

@app.route("/convert", methods=["POST"])
def convert_currency():
  data = request.json
  selected_text = data.get("text", "")

  # Extract numbers (handles commas and decimals like $1,250.50)
  match = re.search(r"\$?\s*([0-9,]+(?:\.[0-9]+)?)", selected_text)
  if not match:
    return jsonify({"error": "No valid number found"}), 400

  usd_amount = float(match.group(1).replace(",", ""))
  target_currency = "INR";

  # Fetch live USD exchange rate
  url = f"https://api.frankfurter.dev/v2/rate/USD/{target_currency}";
  response = requests.get(url).json();
  rate = response['rate'];
  converted_amount = round(usd_amount * rate, 2)
  result_text = f"₹{converted_amount:,.2f}"  # Change symbol if changing currency

  # Copy directly to clipboard
  # pyperclip.copy(result_text)
  #return jsonify({"result": result_text})

  return jsonify({
      "original": usd_amount,
      "converted": result_text,
      "status": "Copied to clipboard",
  })

if __name__ == "__main__":
  port = int(os.environ.get("PORT", 10000))
  app.run(host="0.0.0.0", port=port)
  #app.run(port=10000)