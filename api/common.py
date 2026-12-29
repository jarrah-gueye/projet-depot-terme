"""Préparation partagée par le notebook et l'API."""
def preparer(df):
    X = df.drop(columns=["y", "duration"], errors="ignore").copy()
    jamais = X["pdays"] == 999
    X["deja_contacte"] = (~jamais).astype(int)
    X.loc[jamais, "pdays"] = 0
    return X
