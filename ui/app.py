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
def choix(cle, label, options):
    return st.selectbox(label, options, format_func=FR.get)

with st.form("client"):
    d = {}
    st.header("1. Informations personnelles")
    d["age"] = st.number_input("Âge du client", 17, 100, 40)
    d["job"] = choix("job", "Profession", ["admin.", "blue-collar", "entrepreneur", "housemaid", "management",
                     "retired", "self-employed", "services", "student", "technician", "unemployed", "unknown"])
    d["marital"] = choix("marital", "Situation matrimoniale", ["married", "single", "divorced", "unknown"])
    d["education"] = choix("education", "Niveau d’études", ["university.degree", "high.school", "basic.4y",
                           "basic.6y", "basic.9y", "professional.course", "illiterate", "unknown"])
    st.divider()
    st.header("2. Situation financière")
    d["default"] = choix("default", "Défaut de crédit", YN)
    d["housing"] = choix("housing", "Prêt immobilier", YN)
    d["loan"] = choix("loan", "Prêt personnel", YN)
    st.divider()
    st.header("3. Dernier contact")
    d["contact"] = choix("contact", "Type de contact", ["cellular", "telephone"])
    d["month"] = choix("month", "Mois", ["may", "mar", "apr", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])
    d["day_of_week"] = choix("day_of_week", "Jour", ["mon", "tue", "wed", "thu", "fri"])
    st.divider()
    st.header("4. Campagnes marketing")
    d["campaign"] = st.number_input("Contacts pendant cette campagne", 1, 100, 1)
    d["pdays"] = st.number_input("Jours depuis le dernier contact (999 = jamais)", 0, 999, 999)
    d["previous"] = st.number_input("Contacts avant cette campagne", 0, 50, 0)
    d["poutcome"] = choix("poutcome", "Résultat de la campagne précédente", ["nonexistent", "failure", "success"])
    st.divider()
    st.header("5. Contexte économique")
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
