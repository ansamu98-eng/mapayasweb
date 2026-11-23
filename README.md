# Mapayas Skincare · página web

Página pública de Mapayas (catálogo "¿Qué hay para mi piel?", asesoría con la Dra. María Paula Campos, consejos y cómo comprar).

- El **ERP de Mapayas** manda el catálogo a la hoja pública *Mapayas – Catálogo web* (Google Sheets).
- El flujo `.github/workflows/actualizar-catalogo.yml` la lee cada 5 minutos y escribe `catalogo/catalogo.json`.
- Para forzar una actualización: cambiar `catalogo/.actualizar` y hacer push, o correr el flujo a mano en Actions.
- Fotos de productos: archivos en `fotos/` (ideal .webp de unos 800 px). En el ERP, el campo "Foto" del producto lleva el nombre del archivo.
- Número de WhatsApp: variable `WA_NUM` al inicio del script de `index.html`.
