import pandas as pd
import numpy as np 
df = pd.read_csv('precios-en-surtidor-resolucin-3142016.csv')
print(df)
print(df.info())

if "region" in df.columns:
   df['region']=df['region'].fillna('No especificado')
   
if "geojson" in df.columns:
    df = df.drop(columns=["geojson"])

df = df.dropna(subset=['latitud', 'longitud'])

df['indice_tiempo'] = pd.to_datetime(df['indice_tiempo'], errors='coerce')
df['anio_indice'] = df['indice_tiempo'].dt.year
df['mes_indice']  = df['indice_tiempo'].dt.month

df['fecha_vigencia'] = pd.to_datetime(df['fecha_vigencia'], errors='coerce')
df['anio_vigencia'] = df['fecha_vigencia'].dt.year
df['mes_vigencia']  = df['fecha_vigencia'].dt.month

df = df.drop(columns=['indice_tiempo', 'fecha_vigencia'])



columnas_eliminar = [
    "cuit",
    "empresa",
    "direccion",
    "empresabandera",
    "geojson"
]

df = df.drop(columns=columnas_eliminar, errors='ignore')

print("Columnas después de eliminar:")
print(df.columns)

print('cantidad e filas con valores nulos')
print(df.isnull().sum())

df = df.drop(columns=["idproducto", "idtipohorario", "idempresa", "idempresabandera"])


#df.to_csv('datos_limpio.csv', index=False)
