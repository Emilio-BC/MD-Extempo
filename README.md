# NASA APOD ETL Pipeline (Medallion Architecture)

### API Elegida
Se utilizó la **NASA Astronomy Picture of the Day (APOD)**. Esta API es ideal para demostrar la arquitectura de medallón ya que entrega datos crudos de media (imágenes/videos) y metadatos científicos que requieren limpieza.

### Transformaciones Realizadas
1. **Estandarización**: Conversión de títulos a mayúsculas y control de valores nulos.
2. **Campo Derivado**: Generación de un `id_fecha` único para facilitar búsquedas y un resumen corto (`short_desc`) de la explicación original.
3. **Metadatos**: Inserción de `processed_at` (timestamp de procesamiento) y `source` para auditoría de datos.

### Instrucciones de Ejecución
1. Tener MongoDB corriendo (Docker/Local).
2. Ejecutar `python3 main.py`.
3. Revisar colecciones `raw_nasa` y `clean_nasa` en Mongo Express.
