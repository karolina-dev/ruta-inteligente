import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder

# --- Cargar datos ---
df = pd.read_csv("data/rutas_transporte.csv")
print("📄 Datos cargados correctamente:")
print(df.head(), "\n")

# --- Codificar variables categóricas ---
label_encoders = {}
for column in ["origen", "destino", "linea", "congestion"]:
    le = LabelEncoder()
    df[column] = le.fit_transform(df[column])
    label_encoders[column] = le

# --- Dividir en variables predictoras (X) y variable objetivo (y) ---
X = df[["origen", "destino", "linea", "tiempo_min", "transbordos"]]
y = df["congestion"]

# --- Separar en entrenamiento y prueba ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# --- Entrenar el modelo ---
modelo = DecisionTreeClassifier(random_state=42)
modelo.fit(X_train, y_train)

# --- Realizar predicciones ---
y_pred = modelo.predict(X_test)

# --- Evaluar el modelo ---
print("🎯 Exactitud del modelo:", accuracy_score(y_test, y_pred))
print("\n📊 Reporte de clasificación:")
print(classification_report(y_test, y_pred))

# --- Ejemplo de predicción manual ---
ejemplo = pd.DataFrame({
    "origen": [label_encoders["origen"].transform(["A"])[0]],
    "destino": [label_encoders["destino"].transform(["B"])[0]],
    "linea": [label_encoders["linea"].transform(["L1"])[0]],
    "tiempo_min": [4],
    "transbordos": [0]
})

prediccion = modelo.predict(ejemplo)[0]
congestion_predicha = label_encoders["congestion"].inverse_transform([prediccion])[0]
print(f"\n🚍 Predicción para el trayecto A → B (L1, 4 min, sin transbordo): {congestion_predicha}")
def predecir_calidad_ruta(tiempo_min, transbordos, congestion):
    """
    Simula una predicción de calidad de la ruta con base en los parámetros dados.
    """
    # Regla simple basada en los datos del modelo
    if congestion == 'alta' or tiempo_min > 8:
        return 'alta'
    elif congestion == 'media' or (5 <= tiempo_min <= 8):
        return 'media'
    else:
        return 'baja'


