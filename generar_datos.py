import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)

# --- PARÁMETROS DEL ENSAYO ---
N_PACIENTES = 80
SITIOS = ["Site_BA_001", "Site_BA_002", "Site_CBA_001", "Site_ROS_001"]
VISITAS = {
    "Screening":   0,
    "Baseline":    7,
    "Week_4":      35,
    "Week_8":      63,
    "Week_12":     91,
    "Week_16":     119,
    "End_of_Study":147
}
VENTANA_DIAS = 5  # +/- días permitidos por protocolo

# Rangos normales de laboratorio
LAB_RANGOS = {
    "hemoglobin":    (12.0, 17.5),
    "platelets":     (150,  400),
    "creatinine":    (0.6,  1.2),
    "ALT":           (7,    56),
    "glucose":       (70,   100)
}

registros_visitas = []
registros_labs = []

fecha_inicio_ensayo = datetime(2023, 1, 15)

for i in range(1, N_PACIENTES + 1):
    paciente_id = f"PAT-{i:03d}"
    sitio = random.choice(SITIOS)
    fecha_screening = fecha_inicio_ensayo + timedelta(days=random.randint(0, 60))

    for visita, dia_esperado in VISITAS.items():
        fecha_esperada = fecha_screening + timedelta(days=dia_esperado)

        # Introducir desviaciones en ~20% de las visitas
        desviacion = random.randint(-10, 10) if random.random() < 0.2 else random.randint(-3, 3)
        fecha_real = fecha_esperada + timedelta(days=desviacion)

        # ~5% de visitas con dato faltante
        dato_faltante = random.random() < 0.05

        registros_visitas.append({
            "patient_id":       paciente_id,
            "site":             sitio,
            "visit":            visita,
            "expected_date":    fecha_esperada.strftime("%Y-%m-%d"),
            "actual_date":      None if dato_faltante else fecha_real.strftime("%Y-%m-%d"),
            "days_deviation":   None if dato_faltante else desviacion,
        })

        # Laboratorio solo en algunas visitas
        if visita in ["Baseline", "Week_4", "Week_8", "Week_12", "End_of_Study"] and not dato_faltante:
            for lab, (min_val, max_val) in LAB_RANGOS.items():
                # ~8% de valores fuera de rango
                if random.random() < 0.08:
                    valor = round(random.choice([
                        random.uniform(min_val * 0.5, min_val * 0.95),
                        random.uniform(max_val * 1.05, max_val * 1.5)
                    ]), 2)
                    fuera_rango = True
                else:
                    valor = round(random.uniform(min_val, max_val), 2)
                    fuera_rango = False

                registros_labs.append({
                    "patient_id":    paciente_id,
                    "site":          sitio,
                    "visit":         visita,
                    "lab_test":      lab,
                    "value":         valor,
                    "normal_min":    min_val,
                    "normal_max":    max_val,
                    "out_of_range":  fuera_rango
                })

df_visitas = pd.DataFrame(registros_visitas)
df_labs = pd.DataFrame(registros_labs)

df_visitas.to_csv("visitas.csv", index=False)
df_labs.to_csv("laboratorio.csv", index=False)

print(f"Generados {len(df_visitas)} registros de visitas")
print(f"Generados {len(df_labs)} registros de laboratorio")
print("\nPrimeras filas visitas:")
print(df_visitas.head())