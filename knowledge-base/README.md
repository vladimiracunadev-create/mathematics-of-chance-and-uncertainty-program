# Base de conocimiento

SQLite local con tablas relacionales y procedencia. Búsqueda por texto en el portal. Índice vectorial real pendiente: interfaz futura para embeddings locales, fragmentos con source_id, licencia, hash y versión del modelo; no confundir coincidencia textual con embeddings. No transmitir documentos ni datos personales a terceros por defecto.

Ejemplo: `SELECT id,title FROM lesson WHERE title LIKE '%Bayes%';`
Resolver ID anterior: `SELECT target FROM lesson_alias WHERE id = 'B01-C02';`. Los identificadores activos se consultan en `lesson`; los bloques y conteos en `curriculum_block`.
