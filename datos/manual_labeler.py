import pandas as pd

# Labels with definitions
labels = [
    ("refuerzo positivo", "el profesor utiliza expresiones de validacion o aliento."),
    ("expectativas positivas", "el profesor expresa confianza en las capacidades del estudiante"),
    ("fomento de la participacion", "El profesor anima a participar, hacer preguntas o responder."),
    ("contenido de la clase", "El profesor entrega información o explica la materia."),
    ("otra interaccion", "Cualquier otra interacción que no encaje en las categorías anteriores.")
]

csv_in = "22_01_25_01_limpio.csv"
csv_out = "22_01_25_01_limpio.csv"  # overwrite same file

# Load CSV
df = pd.read_csv(csv_in)

# Add label column if missing
if "etiqueta" not in df.columns:
    df["etiqueta"] = ""

for i, row in df.iterrows():
    if pd.notna(row["etiqueta"]) and row["etiqueta"] != "":  # Skip already labeled rows
        continue

    print("\n--- Row", i, "---")
    print(row["text"])  # replace "text" with the correct column name

    print("\nChoose a label:")
    for j, (label, definition) in enumerate(labels):
        print(f"[{j}] {label} → {definition}")

    choice = input("Enter number (or ENTER to skip): ").strip()
    if choice.isdigit() and int(choice) < len(labels):
        df.at[i, "etiqueta"] = labels[int(choice)][0]  # save only label

    # Save progress every 10 rows
    if i % 10 == 0:
        df.to_csv(csv_out, index=False)
        print("Progress saved...")

# Save final
df.to_csv(csv_out, index=False)
print(f"✅ Labeling complete, saved to {csv_out}")
