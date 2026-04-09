import pandas as pd
import numpy as np

# DataFrame inicial
datos_ventas = {
    'id_venta': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115],
    'sucursal': ['Norte', 'Sur', 'Centro', 'Norte', 'Centro', 'Sur', 'Norte', 'Sur', 'Centro', 'Norte', 'Sur', 'Centro', 'Norte', 'Norte', 'Sur'],
    'producto': ['Laptop', 'Mouse', 'Teclado', 'Laptop', 'Monitor', 'Teclado', 'Mouse', 'Monitor', 'Laptop', 'Mouse', 'Teclado', 'Monitor', 'Laptop', 'Monitor', 'Teclado'],
    'cantidad': [2, np.nan, 5, 1, 2, 4, np.nan, 3, 2, 5, 3, np.nan, 4, 1, 2],
    'precio_base': ['1200.50', '25.00', '45.00', '1200.50', '250.00', '45.00', '25.00', '250.00', '1200.50', '25.00', '45.00', '250.00', '1200.50', '250.00', '45.00'],
    'categoria': ['Computación', 'Accesorios', 'Accesorios', 'Computación', 'Periféricos', 'Accesorios', 'Accesorios', 'Periféricos', 'Computación', 'Accesorios', 'Accesorios', 'Periféricos', 'Computación', 'Periféricos', 'Accesorios'],
    'columna_basura': ['x', 'y', 'z', 'w', 'a', 'b', 'c', 'x', 'y', 'z', 'a', 'b', 'c', 'w', 'x']
}

df_ventas = pd.DataFrame(datos_ventas)

# RETO 1: Mantenimiento y Orden (Limpieza Inicial)



df_ventas = df_ventas.drop(columns=['columna_basura'])

df_ventas = df_ventas.rename(columns={'precio_base': 'precio_unitario'})

df_ventas = df_ventas.sort_values('id_venta', ascending=False)

print("=== RETO 1 ===")
print(df_ventas)

# RETO 2: Sondeo de Datos



sucursales_unicas = df_ventas['sucursal'].unique()
total_productos = df_ventas['producto'].nunique()

print("\n=== RETO 2 ===")
print("Sucursales únicas:", sucursales_unicas)
print("Total de productos distintos:", total_productos)


frecuencias_producto = df_ventas['producto'].value_counts()
print("\nFrecuencias por producto:")
print(frecuencias_producto)
print("Producto más vendido (moda):", frecuencias_producto.idxmax())


# RETO 3: Limpieza de Datos Profunda



df_ventas['cantidad'] = df_ventas['cantidad'].fillna(1)

df_ventas['precio_unitario'] = df_ventas['precio_unitario'].astype(float)

df_ventas['sucursal'] = df_ventas['sucursal'].astype('category')

print("\n=== RETO 3 ===")
print(df_ventas.dtypes)
print(df_ventas[['cantidad', 'precio_unitario']].head())

# RETO 4: Filtrado Inteligente


ventas_fuertes = df_ventas[df_ventas['precio_unitario'] > 150.0]
print("\n=== RETO 4 ===")
print("Ventas fuertes (precio > 150):")
print(ventas_fuertes)

filtro_norte = df_ventas[(df_ventas['sucursal'] == 'Norte') & (df_ventas['cantidad'] >= 2)]
print("\nVentas en Norte con cantidad >= 2:")
print(filtro_norte)


# RETO 5: Inteligencia de Datos (Agrupación y Fusión)



df_ventas['total_venta'] = df_ventas['cantidad'] * df_ventas['precio_unitario']


agrupado = df_ventas.groupby('sucursal')['total_venta'].agg(['sum', 'mean'])
print("\n=== RETO 5 ===")
print("Agrupación por sucursal:")
print(agrupado)

# Fusión de tablas
df_presupuestos = pd.DataFrame({
    'categoria': ['Computación', 'Accesorios', 'Periféricos'],
    'presupuesto_marketing': [5000, 1500, 2000]
})

df_integrado = df_ventas.merge(df_presupuestos, on='categoria', how='left')
print("\nDataFrame integrado (merge left):")
print(df_integrado)