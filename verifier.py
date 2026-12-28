"""Compare les prédictions de l'API à celles du notebook : python verifier.py URL"""
import json, sys, requests
url = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://localhost:8000"
for ex in json.load(open("artifacts/exemples.json")):
    p = requests.post(f"{url}/predict", json=ex["entree"], timeout=90).json()["probabilite"]
    assert abs(p - ex["probabilite"]) < 1e-5, (p, ex["probabilite"])
print("OK : API et notebook cohérents")
