import pandas as pd

df_visitas = pd.read_csv("visitas.csv")
df_labs = pd.read_csv("laboratorio.csv")

VENTANA_DIAS = 5

desviaciones = []

# ── 1. VISITAS FUERA DE VENTANA ──
fuera_ventana = df_visitas[
    df_visitas["days_deviation"].abs() > VENTANA_DIAS
].copy()
fuera_ventana["deviation_type"] = "Visit Out of Window"
fuera_ventana["detail"] = fuera_ventana["days_deviation"].apply(
    lambda x: f"{int(x):+d} days from expected date"
)
desviaciones.append(fuera_ventana[["patient_id", "site", "visit", "deviation_type", "detail"]])

# ── 2. VISITAS CON FECHA FALTANTE ──
fecha_faltante = df_visitas[df_visitas["actual_date"].isna()].copy()
fecha_faltante["deviation_type"] = "Missing Visit Date"
fecha_faltante["detail"] = "No date recorded for this visit"
desviaciones.append(fecha_faltante[["patient_id", "site", "visit", "deviation_type", "detail"]])

# ── 3. VALORES DE LAB FUERA DE RANGO ──
labs_fuera = df_labs[df_labs["out_of_range"] == True].copy()
labs_fuera["deviation_type"] = "Lab Value Out of Range"
labs_fuera["detail"] = labs_fuera.apply(
    lambda r: f"{r['lab_test']}: {r['value']} (normal {r['normal_min']}–{r['normal_max']})", axis=1
)
desviaciones.append(labs_fuera[["patient_id", "site", "visit", "deviation_type", "detail"]])

# ── 4. CONSOLIDAR ──
df_deviations = pd.concat(desviaciones, ignore_index=True)
df_deviations = df_deviations.sort_values(["site", "patient_id", "visit"]).reset_index(drop=True)

df_deviations.to_csv("protocol_deviations.csv", index=False)

print("=" * 55)
print("   PROTOCOL DEVIATION DETECTION REPORT")
print("=" * 55)
print(f"\nTotal deviations detected: {len(df_deviations)}")
print(f"\nBreakdown by type:")
print(df_deviations["deviation_type"].value_counts().to_string())
print(f"\nBreakdown by site:")
print(df_deviations["site"].value_counts().to_string())
print(f"\nPatients with most deviations:")
print(df_deviations["patient_id"].value_counts().head(5).to_string())
print("\nSaved: protocol_deviations.csv")