# Projet ADM : MLP et service de prédiction (sujet 6)
1. **Entraîner** : ouvrir `notebook.ipynb` (Colab ou local, Python 3.12), avec `api/common.py` et `bank-additional-full.csv` accessibles, puis tout exécuter. Sur Colab, déposer `common.py` dans `api/`. Télécharger ensuite le dossier `artifacts/` dans le projet.
2. **API** : `docker build -t depot-api .` puis `docker run -p 8000:8000 depot-api`. Documentation : http://localhost:8000/docs
3. **Interface** : `pip install -r ui/requirements.txt` puis `streamlit run ui/app.py`
4. **Vérifier** : `python verifier.py http://localhost:8000`
5. **Déployer** : pousser sur GitHub (avec `artifacts/`). API : service web Docker (ex. Render). Interface : Streamlit Community Cloud, fichier `ui/app.py`, secret `API_URL = "https://..."`.

**Consignes de test** : ouvrir l'interface, garder les valeurs par défaut, cliquer sur « Prédire ». Le premier appel peut être lent.
