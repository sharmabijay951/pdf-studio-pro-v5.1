PDF Studio Pro v5.0 (Mobile + Desktop Final Build)
==================================================

Option A — PC + Phone dono par turant chalayein (Same Wi-Fi / Mobile Hotspot):
1. Terminal me `pdf-studio-pro-v5.0` folder ke andar chalayein:
   python3 start-server.py
2. Terminal me "Phone par kholein : http://192.168.x.x:8090" likha aayega — wahi link phone ke Chrome me kholein.

Option B — Direct Phone par bina PC ke chalayein (Termux / Python):
1. Phone me folder extract karein aur terminal me chalayein:
   python -m http.server 8090
2. Phone ke Chrome me http://localhost:8090 kholein (Install App / Offline PWA bhi chalega).

Option C — Permanent App ki tarah Phone me Install karein (GitHub Pages — Best):
1. Is folder ki files ko ek GitHub repo me upload karein aur Settings -> Pages enable karein.
2. Jo https://... link milega, use phone ke Chrome me kholkar Menu -> "Add to Home screen / Install app" kar lein.
