"""
Script para tabular datos de cables desde JSON y guardar como CSV.
Lee data/cables.json, muestra tabla en consola y guarda como CSV.
"""
import json
import os
import pandas as pd
from pathlib import Path
from typing import Dict, Any


def flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
    """
    Aplana un diccionario anidado recursivamente.
    
    Args:
        d: Diccionario a aplanar
        parent_key: Prefijo para las claves
        sep: Separador entre niveles
    
    Returns:
        Diccionario aplanado
    """
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        elif isinstance(v, list):
            # Convertir listas a string para representación en tabla
            items.append((new_key, str(v)))
        else:
            items.append((new_key, v))
    return dict(items)


def load_cables_json(json_path: str) -> Dict[str, Any]:
    """Carga el archivo JSON de cables."""
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def process_cables(cables_data: Dict[str, Any]) -> pd.DataFrame:
    """
    Procesa los datos de cables y crea un DataFrame aplanado.
    
    Args:
        cables_data: Diccionario con datos de cables
    
    Returns:
        DataFrame con todos los cables procesados
    """
    rows = []
    for cable_name, cable_props in cables_data.items():
        row = {'nombre_cable': cable_name}
        flat_props = flatten_dict(cable_props)
        row.update(flat_props)
        rows.append(row)
    
    df = pd.DataFrame(rows)
    # Reordenar columnas para que 'nombre_cable' sea la primera
    cols = ['nombre_cable'] + [col for col in df.columns if col != 'nombre_cable']
    return df[cols]


def main():
    """Función principal."""
    # Ruta del archivo JSON
    script_dir = Path(__file__).parent
    json_path = script_dir / 'data' / 'cables.json'
    
    if not json_path.exists():
        print(f"❌ Error: No se encontró el archivo {json_path}")
        return
    
    print("📖 Cargando cables.json...")
    cables_data = load_cables_json(json_path)
    print(f"✅ Se encontraron {len(cables_data)} cables\n")
    
    print("🔧 Procesando y aplanando datos...")
    df = process_cables(cables_data)
    print(f"✅ DataFrame creado con {len(df)} filas y {len(df.columns)} columnas\n")
    
    # Mostrar tabla en consola
    print("=" * 200)
    print("TABLA DE CABLES")
    print("=" * 200)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.max_rows', None)
    pd.set_option('display.width', None)
    pd.set_option('display.max_colwidth', None)
    print(df.to_string(index=False))
    print("=" * 200)
    
    # Guardar como CSV en el directorio de trabajo actual
    csv_filename = 'cables_tabulado.csv'
    csv_path = Path.cwd() / csv_filename
    
    print(f"\n💾 Guardando CSV en: {csv_path}")
    df.to_csv(csv_path, index=False, encoding='utf-8')
    print(f"✅ Archivo guardado exitosamente: {csv_path}")
    
    # Mostrar resumen
    print(f"\n📊 Resumen:")
    print(f"   - Total de cables: {len(df)}")
    print(f"   - Total de columnas: {len(df.columns)}")
    print(f"   - Ubicación CSV: {csv_path}")


if __name__ == '__main__':
    main()
