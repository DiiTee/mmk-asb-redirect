# MmkASBRedirect — Smart redirector (Flask)
from flask import Flask, request, redirect, send_from_directory
import os

app = Flask(__name__, static_folder="")

@app.route('/')
def redirector():
    scanner = request.args.get('scanner')
    ca = request.args.get('ca')

    # if no params -> serve homepage index.html
    if not scanner or not ca:
        return send_from_directory(os.getcwd(), "index.html")

    ca = ca.strip()

    # ==== SOLANA ====
    if scanner == "solsniffer":
        return redirect(f"https://solsniffer.com/token/{ca}")
    if scanner == "solscan":
        return redirect(f"https://solscan.io/token/{ca}")
    if scanner == "rugcheck":
        return redirect(f"https://rugcheck.xyz/tokens/{ca}")
    if scanner == "honeypot":
        return redirect(f"https://honeypot.is/?address={ca}&chain=solana")
    if scanner == "orca":
        return redirect(f"https://www.orca.so/?inputMint={ca}")
    if scanner == "solsearch":
        return redirect(f"https://solscan.io/search?q={ca}")

    # ==== BNB / BSC ====
    if scanner == "bscscan":
        return redirect(f"https://bscscan.com/token/{ca}")
    if scanner == "pancakeswap":
        return redirect(f"https://pancakeswap.finance/swap?outputCurrency={ca}")
    if scanner == "honeypot":
        return redirect(f"https://honeypot.is/?address={ca}&chain=bsc")
    if scanner == "bscsearch":
        return redirect(f"https://bscscan.com/search?q={ca}")

    # ==== BASE ====
    if scanner == "basescan":
        return redirect(f"https://basescan.org/token/{ca}")
    if scanner == "uniswap":
        return redirect(f"https://app.uniswap.org/swap?outputCurrency={ca}&chain=base")
    if scanner == "honeypot":
        return redirect(f"https://honeypot.is/?address={ca}&chain=base")
    if scanner == "basesearch":
        return redirect(f"https://basescan.org/search?q={ca}")

    # fallback
    return redirect(f"https://www.google.com/search?q={ca}")

@app.route('/ping')
def ping():
    return "✅ MmkASBRedirect active"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)