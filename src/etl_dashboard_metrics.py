import os
import pandas as pd


def run_etl(
    input_dir: str = "data/processed", output_dir: str = "data/processed"
):
  os.makedirs(output_dir, exist_ok=True)

  fact = pd.read_csv(f"{input_dir}/fact_operaciones.csv")
  dim_reg = pd.read_csv(f"{input_dir}/dim_regiones.csv")

  # 1. Limpieza y validación básica de calidad de datos
  fact["fecha"] = pd.to_datetime(fact["fecha"])
  fact["ingresos_usd"] = (
      pd.to_numeric(fact["ingresos_usd"], errors="coerce").fillna(0).clip(lower=0)
  )
  fact["tiempo_proceso_min"] = (
      pd.to_numeric(fact["tiempo_proceso_min"], errors="coerce")
      .fillna(0)
      .clip(lower=0)
  )
  fact = fact.drop_duplicates(subset=["transaccion_id"])

  # 2. Enriquecimiento con dimensión de regiones
  df = fact.merge(dim_reg, on="region_id", how="left")
  df["anio_mes"] = df["fecha"].dt.to_period("M").astype(str)
  df["cumple_sla_flag"] = (df["estado_sla"] == "Cumplido").astype(int)

  # 3. Tabla agregada para dashboard dummy
  resumen = (
      df.groupby(
          ["anio_mes", "region_nombre", "linea_negocio", "canal_procesamiento"],
          as_index=False,
      )
      .agg(
          total_transacciones=("transaccion_id", "count"),
          ingresos_totales_usd=("ingresos_usd", "sum"),
          tiempo_promedio_min=("tiempo_proceso_min", "mean"),
          tasa_cumplimiento_sla=("cumple_sla_flag", "mean"),
      )
      .round({
          "ingresos_totales_usd": 2,
          "tiempo_promedio_min": 2,
          "tasa_cumplimiento_sla": 4,
      })
  )

  resumen.to_csv(f"{output_dir}/dashboard_resumen.csv", index=False)

  # 4. Métrica ejecutiva de impacto de automatización (RPA vs Manual)
  tiempos_canal = df.groupby("canal_procesamiento")[
      "tiempo_proceso_min"
  ].mean()
  if "Manual" in tiempos_canal and "Automatizado (RPA/IA)" in tiempos_canal:
    ahorro_pct = (
        (tiempos_canal["Manual"] - tiempos_canal["Automatizado (RPA/IA)"])
        / tiempos_canal["Manual"]
    ) * 100
    print(f"Tiempo promedio Manual: {tiempos_canal['Manual']:.2f} min")
    print(
        f"Tiempo promedio RPA/IA: {tiempos_canal['Automatizado (RPA/IA)']:.2f}"
        " min"
    )
    print(f"Reducción de tiempo con RPA: {ahorro_pct:.1f}%")

  print(f"Archivo generado: {output_dir}/dashboard_resumen.csv")


if __name__ == "__main__":
  run_etl()
