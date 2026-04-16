def mostrar_reporte(datos):
    print("\n--- Reporte General ---")
    print("Producto | Norte | Centro | Oriente | Total")
    total_global = 0
    for cod, inv in datos["inventario"].items():
        nombre = datos["productos"][cod]["nombre"]
        n = inv.get("norte", 0)
        c = inv.get("centro", 0)
        o = inv.get("oriente", 0)
        total = n + c + o
        total_global += total
        print(f"{nombre} | {n} | {c} | {o} | {total}")
    print(f"TOTAL GLOBAL: {total_global}")
    if input("\nGuardar reporte en archivo? (s/n): ").lower() == "s":
        with open("reporte_inventario.txt", "w") as f:
            f.write("Reporte de Inventario\n\n")
            for cod, inv in datos["inventario"].items():
                nombre = datos["productos"][cod]["nombre"]
                n = inv.get("norte", 0)
                c = inv.get("centro", 0)
                o = inv.get("oriente", 0)
                f.write(f"{nombre}: Norte({n}) - Centro({c}) - Oriente({o}) - Total({n+c+o})\n")
        print("Reporte guardado.")

import json
import os
from datetime import datetime
from rutas import RUTA, BODEGAS, guardar_datos


def cargar_datos():
    try:
        with open(RUTA, "r") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return {"productos": {}, "inventario": {}, "historial": []}

def registrar_producto(datos):
    nombre = input("Nombre del producto: ").strip()
    proveedor = input("Proveedor: ").strip()
    nuevo_cod = str(len(datos["productos"]) + 1)
    datos["productos"][nuevo_cod] = {"nombre": nombre, "proveedor": proveedor}
    datos["inventario"][nuevo_cod] = {b: 0 for b in BODEGAS}
    guardar_datos(datos)
    print(f"Producto registrado. Codigo: {nuevo_cod}")

def ingresar_stock(datos):
    cod = input("Codigo del producto: ").strip()
    if cod not in datos["productos"]:
        print("Producto no encontrado.")
        return
    try:
        cantidad = int(input("Cantidad a ingresar: "))
        bodega = input(f"Bodega ({', '.join(BODEGAS)}): ").lower().strip()
        if bodega not in BODEGAS:
            print("Bodega no valida.")
            return
        descripcion = input("Descripcion: ").strip()
        datos["inventario"][cod][bodega] += cantidad
        datos["historial"].append({
            "cod_producto": cod, "bodega": bodega, "tipo": "Entrada",
            "cantidad": cantidad, "descripcion": descripcion
        })
        guardar_datos(datos)
        print("Stock actualizado.")
    except ValueError:
        print("Error: Cantidad invalida.")

def sacar_stock(datos):
    cod = input("Codigo del producto: ").strip()
    if cod not in datos["productos"]:
        print("Producto no encontrado.")
        return
    try:
        bodega = input(f"Bodega ({', '.join(BODEGAS)}): ").lower().strip()
        if bodega not in BODEGAS:
            print("Bodega no valida.")
            return
        cantidad = int(input("Cantidad a retirar: "))
        descripcion = input("Descripcion: ").strip()
        if datos["inventario"][cod][bodega] < cantidad:
            print(f"Stock insuficiente. Disponible: {datos['inventario'][cod][bodega]}")
            return
        datos["inventario"][cod][bodega] -= cantidad
        datos["historial"].append({
            "cod_producto": cod, "bodega": bodega, "tipo": "Salida",
            "cantidad": cantidad, "descripcion": descripcion
        })
        guardar_datos(datos)
        print("Retiro realizado.")
    except ValueError:
        print("Error: Cantidad invalida.")

def buscar_producto(datos):
    cod = input("Codigo del producto: ").strip()
    if cod in datos["productos"]:
        prod = datos["productos"][cod]
        inv = datos["inventario"][cod]
        print(f"\nDatos del Producto {cod}:")
        print(f"Nombre: {prod['nombre']}")
        print(f"Proveedor: {prod['proveedor']}")
        print("Stock por bodega:")
        for b in BODEGAS:
            print(f" - {b.capitalize()}: {inv[b]} unidades")
    else:
        print("Producto no encontrado.")

def historial_producto(datos):
    cod = input("Codigo del producto: ").strip()
    bodega = input(f"Bodega ({', '.join(BODEGAS)}): ").lower().strip()
    if bodega not in BODEGAS:
        print("Bodega no valida.")
        return
    print(f"\nMovimientos para {cod} en {bodega}:")
    movs = [m for m in datos["historial"] if m["cod_producto"] == cod and m["bodega"] == bodega]
    if movs:
        for m in movs:
            print(f"  Tipo: {m['tipo']} | Cantidad: {m['cantidad']} | {m['descripcion']}")
    else:
        print("No se encontraron movimientos.")

def mostrar_reporte(datos):
    print("\n--- Reporte General ---")
    print("Producto | Norte | Centro | Oriente | Total")
    total_global = 0
    for cod, inv in datos["inventario"].items():
        nombre = datos["productos"][cod]["nombre"]
        n = inv.get("norte", 0)
        c = inv.get("centro", 0)
        o = inv.get("oriente", 0)
        total = n + c + o
        total_global += total
        print(f"{nombre} | {n} | {c} | {o} | {total}")
    print(f"TOTAL GLOBAL: {total_global}")
    if input("\nGuardar reporte en archivo? (s/n): ").lower() == "s":
        with open("reporte_inventario.txt", "w") as f:
            f.write("Reporte de Inventario\n\n")
            for cod, inv in datos["inventario"].items():
                nombre = datos["productos"][cod]["nombre"]
                n = inv.get("norte", 0)
                c = inv.get("centro", 0)
                o = inv.get("oriente", 0)
                f.write(f"{nombre}: Norte({n}) - Centro({c}) - Oriente({o}) - Total({n+c+o})\n")
        print("Reporte guardado.")

def reporte_rotacion(datos):
    os.makedirs('reports', exist_ok=True)
    
    reporte_productos = []
    
    for cod, prod_info in datos["productos"].items():
        nombre = prod_info["nombre"]
        proveedor = prod_info["proveedor"]
        
        stock_total = sum(datos["inventario"][cod].values())
        stock_por_bodega = {b.capitalize(): datos["inventario"][cod][b] for b in BODEGAS}
        
        total_entradas = 0
        total_salidas = 0
        movimientos_producto = []
        
        for mov in datos["historial"]:
            if mov["cod_producto"] == cod:
                movimientos_producto.append(mov)
                if mov["tipo"] == "Entrada":
                    total_entradas += mov["cantidad"]
                elif mov["tipo"] == "Salida":
                    total_salidas += mov["cantidad"]
        
        rotacion_aproximada = 0
        if len(movimientos_producto) > 1:
            fechas = []
            for m in movimientos_producto:
                fechas.append(datetime.strptime(m.get("fecha", "2026-01-01"), "%Y-%m-%d"))
            fecha_min = min(fechas)
            fecha_max = max(fechas)
            dias = (fecha_max - fecha_min).days + 1
            if dias > 0:
                rotacion_aproximada = total_salidas / dias
        
        reporte_productos.append({
            "codigo": cod,
            "nombre": nombre,
            "proveedor": proveedor,
            "stock_total": stock_total,
            "stock_por_bodega": stock_por_bodega,
            "total_entradas": total_entradas,
            "total_salidas": total_salidas,
            "rotacion_aproximada": round(rotacion_aproximada, 4)
        })
    
    total_productos = len(reporte_productos)
    total_stock_sistema = sum(p["stock_total"] for p in reporte_productos)
    
    productos_con_movimiento = [p for p in reporte_productos if p["total_salidas"] > 0]
    
    top5_mayor_rotacion = sorted(productos_con_movimiento, key=lambda x: x["rotacion_aproximada"], reverse=True)[:5]
    top5_menor_rotacion = sorted(productos_con_movimiento, key=lambda x: x["rotacion_aproximada"])[:5]
    
    reporte_completo = {
        "productos": reporte_productos,
        "resumen_general": {
            "total_productos": total_productos,
            "total_stock_sistema": total_stock_sistema,
            "top_5_mayor_rotacion": [
                {"codigo": p["codigo"], "nombre": p["nombre"], "rotacion": p["rotacion_aproximada"]}
                for p in top5_mayor_rotacion
            ],
            "top_5_menor_rotacion": [
                {"codigo": p["codigo"], "nombre": p["nombre"], "rotacion": p["rotacion_aproximada"]}
                for p in top5_menor_rotacion
            ]
        }
    }
    
    ruta_archivo = os.path.join('reports', 'reporte_inventario_rotacion.json')
    with open(ruta_archivo, 'w', encoding='utf-8') as f:
        json.dump(reporte_completo, f, indent=2, ensure_ascii=False)
    
    print("=" * 60)
    print("RESUMEN DEL REPORTE DE INVENTARIO Y ROTACION")
    print("=" * 60)
    print(f"Total de productos: {total_productos}")
    print(f"Total stock del sistema: {total_stock_sistema}")
    print("\nTOP 3 MAYOR ROTACION:")
    for i, p in enumerate(top5_mayor_rotacion[:3], 1):
        print(f"  {i}. {p['nombre']} (Codigo: {p['codigo']}) - Rotacion: {p['rotacion_aproximada']:.4f}")
    print("\nTOP 3 MENOR ROTACION:")
    for i, p in enumerate(top5_menor_rotacion[:3], 1):
        print(f"  {i}. {p['nombre']} (Codigo: {p['codigo']}) - Rotacion: {p['rotacion_aproximada']:.4f}")
    print("=" * 60)
    print(f"Reporte guardado en: {ruta_archivo}")

def mostrar_reporte_detallado(datos):
    reporte_rotacion(datos)


