import os, requests, streamlit as st
API = os.getenv("API_URL", "http://localhost:8000").rstrip("/")
st.title("Ce client va-t-il souscrire un dépôt à terme ?")
YN = ["no", "yes", "unknown"]
FR = {"admin.": "Administratif", "blue-collar": "Ouvrier", "entrepreneur": "Entrepreneur",
      "housemaid": "Employé de maison", "management": "Cadre", "retired": "Retraité",
      "self-employed": "Indépendant", "services": "Services", "student": "Étudiant",
      "technician": "Technicien", "unemployed": "Sans emploi", "unknown": "Inconnu",
      "married": "Marié(e)", "single": "Célibataire", "divorced": "Divorcé(e)",
      "university.degree": "Diplôme universitaire", "high.school": "Lycée",
      "basic.4y": "Scolarité de base (4 ans)", "basic.6y": "Scolarité de base (6 ans)",
      "basic.9y": "Scolarité de base (9 ans)", "professional.course": "Formation professionnelle",
      "illiterate": "Non alphabétisé", "no": "Non", "yes": "Oui",
      "cellular": "Mobile", "telephone": "Téléphone fixe",
      "mar": "Mars", "apr": "Avril", "may": "Mai", "jun": "Juin", "jul": "Juillet", "aug": "Août",
      "sep": "Septembre", "oct": "Octobre", "nov": "Novembre", "dec": "Décembre",
      "mon": "Lundi", "tue": "Mardi", "wed": "Mercredi", "thu": "Jeudi", "fri": "Vendredi",
      "nonexistent": "Aucune", "failure": "Échec", "success": "Succès"}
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
        d[k] = st.selectbox(label, options, format_func=FR.get)
    d["campaign"] = st.number_input("Contacts pendant cette campagne", 1, 100, 1)
    d["pdays"] = st.number_input("Jours depuis le dernier contact (999 = jamais)", 0, 999, 999)
    d["previous"] = st.number_input("Contacts avant cette campagne", 0, 50, 0)
    for k, label, v in [("emp.var.rate", "Variation de l’emploi", 1.1),
                        ("cons.price.idx", "Indice des prix à la consommation", 93.994),
                        ("cons.conf.idx", "Indice de confiance des ménages", -36.4),
                        ("euribor3m", "Taux Euribor à 3 mois", 4.857),
                        ("nr.employed", "Nombre d’employés (indicateur économique)", 5191.0)]:
        d[k] = st.number_input(label, value=v, format="%.3f")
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
