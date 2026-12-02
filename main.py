import os

# Pemenang turnamen internal (125 karakter, gate 1-199):
# angka konkret 400/401 memberi skala yang mudah dibayangkan, SPF 100
# jadi penangkal yang terukur, dan ajakan beli eksplisit "take noon back"
# menutup teks dengan perintah yang kuat.
TEXT = "The sun has killed you 400 times. SPF 100 makes it 401 attempts, zero successes: buy the bottle, vampire, and take noon back."

def main():
    # Penulisan entry.txt: direktori diambil dari MAKEFUN_OUTPUT_DIR
    # (default "/output"); gate karakter bounty 1-199 — TEXT 125 karakter,
    # jadi lolos tanpa pemotongan.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
