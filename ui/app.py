import os, requests, streamlit as st
API = os.getenv("API_URL", "http://localhost:8000").rstrip("/")
st.title("Ce client va-t-il souscrire un dépôt à terme ?")
YN = ["no", "yes", "unknown"]
with st.form("client"):
    d = {"age": st.number_input("Âge", 17, 100, 40)}
    listes = {
        "job": ("Métier", ["admin.", "blue-collar", "entrepreneur", "housemaid", "management", "retired",
                           "self-employed", "services", "student", "technician", "unemployed", "unknown"]),
        "marital": ("Situation", ["married", "single", "divorced", "unknown"]),
        "education": ("Études", ["university.degree", "high.school", "basic.4y", "basic.6y", "basic.9y",
                                 "professional.course", "illiterate", "unknown"]),
        "default": ("Défaut de crédit", YN), "housing": ("Prêt immobilier", YN), "loan": ("Prêt personnel", YN),
        "contact": ("Contact", ["cellular", "telephone"]),
        "month": ("Mois", ["may", "mar", "apr", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]),
        "day_of_week": ("Jour", ["mon", "tue", "wed", "thu", "fri"]),
        "poutcome": ("Campagne précédente", ["nonexistent", "failure", "success"])}
    for k, (label, options) in listes.items():
        d[k] = st.selectbox(label, options)
    d["campaign"] = st.number_input("Contacts pendant cette campagne", 1, 100, 1)
    d["pdays"] = st.number_input("Jours depuis le dernier contact (999 = jamais)", 0, 999, 999)
    d["previous"] = st.number_input("Contacts avant cette campagne", 0, 50, 0)
    for k, v in {"emp.var.rate": 1.1, "cons.price.idx": 93.994, "cons.conf.idx": -36.4,
                 "euribor3m": 4.857, "nr.employed": 5191.0}.items():
        d[k] = st.number_input(k, value=v, format="%.3f")
    envoyer = st.form_submit_button("Prédire")
if envoyer:
    try:
        r = requests.post(f"{API}/predict", json=d, timeout=90)
        r.raise_for_status()
        res = r.json()
        st.metric("Probabilité (score du modèle)", f"{res['probabilite']:.1%}")
        st.write("Client à appeler en priorité" if res["prediction"] == "yes" else "Client non prioritaire")
    except requests.RequestException as e:
        st.error(f"Erreur de l'API : {e}")
