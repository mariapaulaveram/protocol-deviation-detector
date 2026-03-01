import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("protocol_deviations.csv")
df_visitas = pd.read_csv("visitas.csv")
df_labs = pd.read_csv("laboratorio.csv")

sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle("Protocol Deviation Detection Report\nSimulated Clinical Trial — 80 Patients, 4 Sites", 
             fontsize=15, fontweight="bold")

# 1. Desviaciones por tipo
tipo_counts = df["deviation_type"].value_counts()
colors = ["#C0392B", "#E67E22", "#2980B9"]
axes[0,0].bar(tipo_counts.index, tipo_counts.values, color=colors)
axes[0,0].set_title("Deviations by Type")
axes[0,0].set_ylabel("Count")
axes[0,0].tick_params(axis='x', rotation=15)
for i, v in enumerate(tipo_counts.values):
    axes[0,0].text(i, v + 1, str(v), ha='center', fontweight='bold')

# 2. Desviaciones por sitio
sitio_tipo = df.groupby(["site", "deviation_type"]).size().unstack(fill_value=0)
sitio_tipo.plot(kind="bar", ax=axes[0,1], color=colors, edgecolor="white")
axes[0,1].set_title("Deviations by Site and Type")
axes[0,1].set_ylabel("Count")
axes[0,1].tick_params(axis='x', rotation=15)
axes[0,1].legend(fontsize=8)

# 3. Top pacientes con más desviaciones
top_pacientes = df["patient_id"].value_counts().head(10)
axes[1,0].barh(top_pacientes.index[::-1], top_pacientes.values[::-1], color="#8E44AD")
axes[1,0].set_title("Top 10 Patients by Number of Deviations")
axes[1,0].set_xlabel("Number of Deviations")
axes[1,0].axvline(x=df["patient_id"].value_counts().mean(), 
                   color="red", linestyle="--", label=f"Average: {df['patient_id'].value_counts().mean():.1f}")
axes[1,0].legend()

# 4. Labs fuera de rango por test
labs_fuera = df_labs[df_labs["out_of_range"] == True]
lab_counts = labs_fuera["lab_test"].value_counts()
axes[1,1].bar(lab_counts.index, lab_counts.values, color=sns.color_palette("Oranges_r", len(lab_counts)))
axes[1,1].set_title("Out-of-Range Lab Values by Test")
axes[1,1].set_ylabel("Count")
for i, v in enumerate(lab_counts.values):
    axes[1,1].text(i, v + 0.5, str(v), ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig("deviation_report.png", dpi=150, bbox_inches="tight")
plt.show()
print("Guardado: deviation_report.png")