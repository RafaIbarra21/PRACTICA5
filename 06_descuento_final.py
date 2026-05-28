from dotenv import load_dotenv
from supabase import create_client
import os


load_dotenv()

sb = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

response = (
    sb.table("productos")
    .select("id, nombre, precio, stock")
    .gt("stock", 10)
    .execute()
)

productos = response.data

for producto in productos:
    precio_actual = float(producto["precio"])
    precio_descuento = round(precio_actual * 0.90, 2)

    (
        sb.table("productos")
        .update({"precio": precio_descuento})
        .eq("id", producto["id"])
        .execute()
    )

    print(
        f"{producto['nombre']} | stock: {producto['stock']} | "
        f"precio anterior: {precio_actual} | precio nuevo: {precio_descuento}"
    )

print(f"Descuento aplicado a {len(productos)} productos con stock mayor a 10.")