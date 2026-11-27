# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Mujeres en Costa Rica que cuidan su piel. Llegan a la página en cuatro situaciones distintas, y todas importan:

- **Siguen a Mapayas o a @dracampos.skin en Instagram** y entran a ver qué hay disponible y a qué precio.
- **Tienen un problema de piel** (acné, manchas, sensibilidad, poros, resequedad) y no saben qué comprar.
- **Buscan un producto puntual** que ya conocen (por ejemplo, un CeraVe o un The Ordinary) y quieren saber quién lo tiene en Costa Rica.
- **Ya hicieron la asesoría** y vuelven para recomprar su rutina.

Casi siempre entran desde el celular, desde Instagram o un link de WhatsApp.

## Product Purpose

Mapayas Skincare es el negocio de la Dra. María Paula Campos: vende skincare original de marcas internacionales y da asesorías de piel personalizadas. La página tiene dos trabajos con **el mismo peso**:

1. Mostrar el catálogo con disponibilidad real, para que la clienta escoja y pida por WhatsApp.
2. Vender la asesoría con la Dra. Campos.

El éxito es que la clienta encuentre rápido lo que su piel necesita y escriba por WhatsApp para comprar o para agendar.

## Positioning

Lo que otra tienda de importados no puede copiar con honestidad:

- **Respaldo profesional real.** Detrás está una farmacéutica con máster en dermocosmética que recomienda y acompaña. No es una revendedora.
- **Trato cercano.** La atención es personal por WhatsApp, como tener una amiga experta.
- **Originales y variedad.** Todo es original, incluidas marcas que cuesta conseguir en Costa Rica.

## Operating Context

- La compra no pasa por un carrito. La clienta escoge en la web y escribe por **WhatsApp**: link wa.me/message/WQPQCRWTFQXCH1. El número directo está pendiente.
- **Pagos:** SINPE Móvil, transferencia o efectivo contra entrega.
- **Envíos:** ₡3.000 dentro de la GAM y ₡3.500 fuera de la GAM, a todo el país.
- **Asesoría:** incluye valoración, rutina a la medida y seguimiento. Su costo se rebaja de los productos que la clienta compre después.
- **Catálogo:** se alimenta solo desde el ERP de Mapayas (Google Sheet a catalogo/catalogo.json, cada 5 minutos). La página no se edita a mano para cambiar productos ni precios.
- **Fotos de producto:** salen de las páginas oficiales de cada marca (fotos/fuentes.json, procesadas con scripts/fotos.py). Algunas marcas no tienen foto oficial, como OLU y SNTE.
- **Hosting:** página estática en GitHub Pages (repositorio `mapayasweb`, pendiente de crear). Dominio sugerido: mapayasskincare.cr, pendiente de comprar.

## Capabilities and Constraints

- HTML, CSS y JS estáticos, sin framework ni build. Todo vive en index.html.
- Filtros por necesidad de piel, categoría y marca, más búsqueda, sobre un catálogo de unos 200 productos.
- Los nombres de producto vienen del Excel o del ERP y pueden ser largos o desordenados. La página tiene que verse bien igual.
- La página tiene que verse bien **con y sin foto** de producto.
- **El pago a cuotas NO se menciona en la web.** Se ofrece solo en privado por WhatsApp.

## Brand Commitments

- Nombre: **Mapayas** (Mapayas Skincare). Logos en assets/: logo.svg, logo-blanco.svg, icono.svg y sello.svg (el sello circular).
- Color de marca: naranja #D07214 (oscuro #A85A0F).
- Instagram: @mapayasskincare.cr (tienda) y @dracampos.skin (perfil profesional de la Dra. Campos).
- **Voz:** se le habla a la clienta de **usted**. Cercano pero respetuoso, como habla una profesional de salud que también es de confianza.
- **Evitar:**
  - Promesas milagrosas. Nada de "elimina manchas en 7 días" ni antes y después.
  - Que parezca una tienda genérica de importados.
  - Que se sienta clínica o fría como un consultorio.

## Evidence on Hand

- Catálogo real con precios y disponibilidad desde el ERP.
- Credenciales de la Dra. María Paula Campos: farmacéutica, M. Sc. en Dermocosmética.
- Consejos de skincare escritos en su voz (sección "Aprenda").
- **No hay todavía:**
  - foto de la Dra. Campos (hoy se usa un "MP" de relleno);
  - testimonios de clientas;
  - cifras de clientas atendidas.

  Nada de eso se inventa. Va solo cuando lo den.

## Product Principles

1. **Primero la necesidad de la piel, después la marca.** La clienta que no sabe qué comprar tiene que poder empezar por su problema.
2. **El conocimiento de la Dra. es el diferenciador.** Tiene que sentirse en toda la página, no solo en la sección de asesoría.
3. **Todo camino termina en WhatsApp.** Comprar, preguntar o agendar es un toque.
4. **Honestidad antes que promesa.** Disponibilidad real, precios claros y cero resultados garantizados.
5. **Cálida y experta a la vez.** Ni tienda genérica ni consultorio frío.
