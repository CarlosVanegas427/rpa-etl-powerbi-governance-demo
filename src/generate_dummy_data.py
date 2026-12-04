import os
from datetime import datetime, timedelta
import numpy as np
import pandas as pd


def generar_datos(n_rows: int = 5000, output_dir: str = "data/processed"):
  os.makedirs(output_dir, exist_ok=True)
  np.random.seed(42)

  # Dimensión Regiones (útil para demostrar Row-Level Security / RLS)
  dim_regiones = pd.DataFrame({
      "region_id": [1, 2, 3, 4],
      "region_nombre": [
          "Centro (Bogotá)",
          "Norte (Caribe)",
          "Occidente (Pacífico)",
          "Oriente",
      ],
      "gerente_email": [
          "gerente.centro@empresa.com",
          "gerente.norte@empresa.com",
          "gerente.occidente@empresa.com",
          "gerente.oriente@empresa.com",
      ],
  })

  # Tabla de Hechos: Operaciones, Automatización (RPA/IA) y SLA
  fechas_base = [
      datetime(2025, 1, 1) + timedelta(days=int(x))
      for x in np.random.randint(0, 700, size=n_rows)
  ]
  es_rpa = np.random.rand(n_rows) < 0.72

  fact_operaciones = pd.DataFrame({
      "transaccion_id": range(10001, 10001 + n_rows),
      "fecha": [f.strftime("%Y-%m-%d") for f in fechas_base],
      "region_id": np.random.choice(
          [1, 2, 3, 4], size=n_rows, p=[0.45, 0.20, 0.20, 0.15]
      ),
      "linea_negocio": np.random.choice(
          ["Banca & Riesgo", "Salud & Farma", "Telecomunicaciones"], size=n_rows
      ),
      "canal_procesamiento": np.where(
          es_rpa, "Automatizado (RPA/IA)", "Manual"
      ),
      "ingresos_usd": np.round(np.random.uniform(500, 15000, size=n_rows), 2),
      "tiempo_proceso_min": np.where(
          es_rpa,
          np.round(np.random.uniform(0.5, 3.0, size=n_rows), 2),
          np.round(np.random.uniform(15.0, 45.0, size=n_rows), 2),
      ),
      "estado_sla": np.random.choice(
          ["Cumplido", "Fuera de SLA"], size=n_rows, p=[0.94, 0.06]
      ),
  })

  dim_regiones.to_csv(f"{output_dir}/dim_regiones.csv", index=False)
  fact_operaciones.to_csv(f"{output_dir}/fact_operaciones.csv", index=False)
  print(f"Listo: se generaron {len(fact_operaciones)} filas en '{output_dir}'.")


if __name__ == "__main__":
  generar_datos()
