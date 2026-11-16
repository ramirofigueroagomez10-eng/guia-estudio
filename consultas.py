1. Operaciones Básicas
Obtener todos los registros (all())
Devuelve una lista con todos los objetos de la tabla.
  
# SELECT * FROM products;
all_products = Products.query.all()
  
Obtener el primer resultado (first())
Devuelve el primer registro que coincide con la condición o None si no existe.

  # Buscar un producto por su ID
product = Products.query.filter_by(id=1).first()

  2. Filtrado de Datos
Filtrado simple (filter_by())
Ideal para comparaciones de igualdad directas usando argumentos por nombre. Puedes
pasar múltiples condiciones separadas por comas.

  from datetime import date
  # Buscar carritos activos creados en una fecha específica
   active_carts = Carts.query.filter_by(status="active", creation_date=date(2026, 6, 1)).all()

Filtrado avanzado (filter())
Permite usar operadores lógicos (>, <, ==, LIKE, etc.) y expresiones de SQLAlchemy.

# Productos con precio en un rango específico (entre 10 y 100)
products_in_range = Products.query.filter(
 Products.price >= 10.0,
 Products.price <= 100.0
).all()

3. Rangos de Fechas y Horas
Como en tu modelo Sales tienes campos de tipo date y time, puedes utilizar operadores de
comparación para filtrar por rangos temporales (por ejemplo, para reportes periódicos).

from datetime import date
start_date = date(2026, 1, 1)
end_date = date(2026, 12, 31)

# Ventas realizadas dentro de un rango de fechas
yearly_sales = Sales.query.filter(
 Sales.date >= start_date,
 Sales.date <= end_date
).all()


5. Agrupaciones, Agregaciones y Ordenamiento
Combina join, funciones matemáticas (func.sum), agrupamiento (group_by) y
ordenamiento descendente (desc) para obtener estadísticas complejas.
from sqlalchemy import func, desc
# Obtener los 5 productos más agregados a los carritos
top_products = (
 Products.query
 .join(CartItems)
 .group_by(Products.id)
 .order_by(func.sum(CartItems.quantity).desc())
 .limit(5)
 .all()
)





