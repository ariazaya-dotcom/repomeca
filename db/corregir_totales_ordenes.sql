-- Recalcula el total de todas las órdenes a partir de sus detalles.
-- Ejecutar una sola vez sobre la base de datos existente (Aiven).

UPDATE ordenes_trabajo o
SET o.costo_total = (
    SELECT COALESCE(SUM(ds.subtotal), 0)
    FROM detalle_servicios ds
    WHERE ds.id_orden = o.id_orden
) + (
    SELECT COALESCE(SUM(dr.subtotal), 0)
    FROM detalle_repuestos dr
    WHERE dr.id_orden = o.id_orden
);
