<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B92

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1203 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1203-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B91 Seguridad informática](../B91/README.md) · [↩ Volver a la guía del bloque B92](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B93 Auditoría de aleatoriedad →](../B93/README.md)**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B92](../../assets/diagramas/paginas/curriculum_b92_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python, con claves de prueba y datos ficticios.

### Pregunta 1

Un compañero dice: «Guardo el hash de cada archivo, así que nadie puede leerlos». ¿Qué error comete?

**Respuesta**: confunde hash con cifrado. El hash es una huella de longitud fija que sirve para detectar cambios; no oculta ni guarda el contenido, y de la huella no se recupera el archivo. Para confidencialidad hace falta cifrado. Además, el archivo original sigue a la vista donde esté. El hash solo permitiría comprobar que no cambió.

### Pregunta 2

El SHA-256 de «hola» y el de «hola.» difieren en 125 de sus 256 bits. ¿Qué propiedad ilustra y qué porcentaje es?

**Respuesta**: ilustra el efecto avalancha: un cambio mínimo en la entrada altera cerca de la mitad de los bits de la salida. El porcentaje es 125/256 = 0,488, es decir, 48,8 %. Verificación: el o-exclusivo de ambos resúmenes tiene 125 unos.

### Pregunta 3

Con 365 días posibles, ¿cuál es la probabilidad de que entre 23 personas haya al menos una coincidencia de cumpleaños? ¿Por qué importa para un hash?

**Respuesta**: es 0,5073. Se calcula como uno menos el producto de (365−i)/365 para i de 0 a 22. Importa porque la probabilidad de colisión crece con el número de **parejas**, no con el de elementos, y por eso las colisiones aparecen alrededor de la raíz cuadrada del número de resultados posibles. Un hash de 256 bits ofrece unos 128 bits de resistencia a colisiones. Verificación: `1 - prod((365-i)/365 for i in range(23))` da 0,5073.

### Pregunta 4

Un hash recortado a 16 bits tiene 65.536 resultados. ¿Aproximadamente cuántos elementos hacen falta para que la probabilidad de colisión se acerque a un medio?

**Respuesta**: unos 300. Se usa la aproximación 1,1774 por la raíz del número de resultados: la raíz de 65.536 es 256, y 1,1774 por 256 da cerca de 301. Con exactamente 300 elementos la probabilidad es 0,4961. Con solo 23 elementos es 0,0039.

### Pregunta 5

¿En qué se diferencian un MAC y una firma digital en cuanto a quién puede verificarlos y quién podría falsificarlos?

**Respuesta**: el MAC usa una clave compartida: quien puede verificar también podría fabricar etiquetas válidas, así que solo prueba origen entre quienes comparten la clave. La firma usa una clave privada para firmar y una pública para verificar: cualquiera verifica, pero solo el titular firma. Por eso solo la firma sirve para convencer a terceros, siempre que la clave pública esté bien atada a su titular.

### Pregunta 6

Un receptor acepta dos veces la misma orden con etiqueta válida, enviada por un tercero que la copió. ¿Falló el MAC? ¿Cómo se corrige?

**Respuesta**: el MAC no falló: la etiqueta era válida para ese mensaje. Falló el diseño, porque el mensaje no incluía nada que lo hiciera único. Se corrige incluyendo dentro de lo autenticado un contador, una marca de tiempo con tolerancia o un identificador único, y haciendo que el receptor recuerde los ya aceptados. Este fallo se llama ataque de repetición.

### Pregunta 7

¿Por qué se recomienda comparar etiquetas con `hmac.compare_digest` en lugar del operador de igualdad?

**Respuesta**: una comparación normal puede terminar en la primera diferencia, y el tiempo que tarda puede filtrar cuántos bytes iniciales coinciden. `compare_digest` está diseñada para tardar lo mismo sin importar dónde esté la diferencia. Es un ejemplo de que la seguridad también se pierde por detalles de implementación y no solo por el algoritmo.

### Pregunta 8

Calcula la entropía de una contraseña de 12 caracteres elegidos al azar entre 62 símbolos y la de una frase de cuatro palabras elegidas al azar de una lista de 7.776. ¿Cuál es más fuerte?

**Respuesta**: la contraseña tiene 12 por log2(62) = 71,45 bits. La frase tiene 4 por log2(7776) = 51,70 bits. Gana la contraseña por unos 20 bits, es decir, unas 2^20 (más de un millón) de veces más posibilidades. Cinco palabras darían 64,62 bits. La clave del cálculo es que la elección sea realmente uniforme y al azar. Verificación: `12*math.log2(62)` da 71,45 y `4*math.log2(7776)` da 51,70.

### Pregunta 9

Una persona usa la fecha y hora de arranque como semilla de un generador para crear claves. ¿Qué problema hay y qué haría en su lugar?

**Respuesta**: la semilla tiene muy poca entropía: el número de fechas y horas plausibles es pequeño, así que el espacio de búsqueda es reducido aunque el generador sea bueno. Además, el generador común no está diseñado para ser impredecible. Lo correcto es obtener los bytes de un CSPRNG del sistema operativo, por ejemplo con el módulo `secrets` de Python, que ya se alimenta de una fuente de entropía adecuada.

### Pregunta 10

Un sistema de flujo cifra dos mensajes con el mismo flujo de bytes. ¿Qué obtiene alguien que intercepta ambos textos cifrados?

**Respuesta**: al combinar los dos textos cifrados con o-exclusivo, el flujo se cancela y queda la combinación de los dos textos claros. En el ejemplo con `ATAQUE` y `RETIRO` salen los bytes 19, 17, 21, 24, 7 y 10 en ambos casos. Si uno de los mensajes tiene estructura previsible, se deduce el otro. Por eso el nonce no puede repetirse con la misma clave. Verificación: la comparación en Python da `True`.

### Pregunta 11

Se publica el compromiso `hash(nonce | valor)` de un sorteo. ¿Qué demuestra la revelación posterior y qué no?

**Respuesta**: demuestra que el valor revelado es el mismo que se fijó antes de publicar, porque cambiarlo exigiría una colisión. No demuestra que el valor fuera aleatorio, ni que se eligiera sin información sesgada, ni obliga a revelar: quien pierde con su valor puede abstenerse. Es evidencia limitada, y debe combinarse con otras medidas de proceso.

### Pregunta 12

¿Para qué sirve el nonce en un compromiso si el valor posible es solo «rojo» o «azul»?

**Respuesta**: sin nonce, cualquiera calcula el hash de «rojo» y el de «azul» y comprueba cuál coincide con el compromiso, descubriendo el valor. El nonce largo y aleatorio agranda el espacio de búsqueda y mantiene la ocultación. Con `nonce-0042|rojo` el hash empieza por `0860d79c` y con `nonce-0042|azul`, por `2079da71`.

### Pregunta 13

En un árbol de Merkle de cuatro registros, ¿qué hashes hay que entregar para probar la inclusión del primero y qué se hace con ellos?

**Respuesta**: se entregan el hash del segundo registro (H2) y el hash combinado del tercero y el cuarto (H23). Con el primer registro se calcula H1, luego H01 como hash de H1 con H2, y luego la raíz como hash de H01 con H23. Si coincide con la raíz publicada, el registro estaba incluido. En general la prueba crece con el logaritmo del número de registros: con mil millones, unos 30 hashes.

### Pregunta 14

Con los números de juguete n = 3233, e = 17 y d = 2753, cifra m = 65 y comprueba que se recupera. ¿Por qué no es seguro en la práctica?

**Respuesta**: 65 elevado a 17 módulo 3233 es 2790, y 2790 elevado a 2753 módulo 3233 vuelve a dar 65. No es seguro porque 3233 se factoriza a mano (61 por 53) y de ahí se obtiene d. Los sistemas reales usan primos enormes, rellenos específicos y bibliotecas revisadas; programar esto a mano es una mala idea. Verificación: `pow(65,17,3233)` da 2790 y `pow(2790,2753,3233)` da 65.

### Pregunta 15

En un intercambio con p = 23 y g = 5, Ana elige 6 y Bruno elige 15. ¿Qué valores públicos publican y cuál es el secreto común?

**Respuesta**: Ana publica 5^6 módulo 23 = 8 y Bruno publica 5^15 módulo 23 = 19. Ana calcula 19^6 módulo 23 = 2 y Bruno calcula 8^15 módulo 23 = 2. El secreto común es 2. Aun así, el intercambio no autentica: un intermediario podría hacer dos intercambios separados, por lo que se necesitan firmas y certificados.

### Pregunta 16

¿Por qué la firma digital no demuestra la identidad de una persona por sí sola?

**Respuesta**: solo demuestra que se usó una clave privada concreta. Para ligar esa clave a una persona u organización hace falta un certificado emitido por una autoridad de confianza o algún otro mecanismo de distribución confiable de claves públicas. Además, si la clave se robó, la firma sigue siendo matemáticamente válida. De ahí la importancia de la custodia, la revocación y la caducidad.

### Pregunta 17

Un equipo guarda la clave de cifrado en el código fuente del programa. Nombra dos riesgos y una mejora.

**Respuesta**: el código se copia, se comparte y se archiva, así que la clave se filtra con él; y cambiarla exige recompilar y redistribuir. Una mejora es guardarla en un almacén de secretos con control de acceso y registro de uso, y separar la clave que cifra los datos de la que protege a esa clave, para poder rotar la segunda sin recifrar todo.

### Pregunta 18

Explica la diferencia entre secreto, único y distinto en los valores criptográficos, con un ejemplo de cada uno.

**Respuesta**: un valor **secreto** no debe conocerlo nadie ajeno, como una clave privada. Un valor **único** no puede repetirse con la misma clave, como un nonce de cifrado autenticado, aunque no sea secreto. Un valor solo **distinto** de un mensaje a otro es, por ejemplo, la sal de una contraseña: se guarda a la vista pero debe ser diferente para cada usuario. Confundir las tres categorías lleva a proteger lo que no hace falta y descuidar lo que sí.

### Pregunta 19

¿Qué es la agilidad criptográfica y qué dos riesgos tiene un exceso de ella?

**Respuesta**: es la capacidad de cambiar de algoritmo sin rediseñar el sistema, etiquetando los datos con el algoritmo usado y separando la necesidad (un hash, una firma) de la implementación. Los riesgos del exceso son permitir configuraciones débiles por compatibilidad con lo antiguo, y dar a un atacante la posibilidad de forzar al sistema a elegir la opción más débil (ataque de degradación). Se mitiga con listas cerradas de algoritmos aceptados y políticas de retirada.

### Pregunta 20

¿Qué amenaza plantea la computación cuántica a los esquemas de clave pública, y qué a los simétricos? ¿Puede predecir un generador aleatorio seguro?

**Respuesta**: contra ciertos esquemas de clave pública, basados en factorización o logaritmo discreto, existen algoritmos cuánticos conocidos que los debilitarían si hubiera máquinas suficientemente grandes; contra los simétricos y los hashes la ventaja conocida es mucho menor y se compensa aumentando la longitud de la clave. Ni la computación cuántica ni la inteligencia artificial predicen un generador seguro con una semilla de buena calidad. Los nombres y estados de los estándares poscuánticos del NIST deben consultarse en su documentación oficial: consulta en línea no verificada.

### Pregunta 21

Una organización publica resultados de un sorteo ficticio con su firma digital. ¿Qué concluyes y qué no?

**Respuesta**: concluyes que quien tiene la clave privada firmó esos bytes y que no cambiaron después. No concluyes que el sorteo fuera imparcial, porque la firma no dice cómo se obtuvieron los números. Para hablar de imparcialidad hacen falta una fuente de aleatoriedad descrita, compromisos previos, buena gestión de claves y verificación independiente. La firma es necesaria, no suficiente.

<!-- pie:inicio -->
---

<div align="center">

**[← B91 Seguridad informática](../B91/README.md) · [↩ Volver a la guía del bloque B92](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · [B93 Auditoría de aleatoriedad →](../B93/README.md)**

**Define · calcula · simula · verifica · interpreta · duda**

**[Inicio](../../README.md)** · **[Currículo](../../curriculum/README.md)** · **[Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md)** ·
**[Glosario](../../docs/GLOSARIO.md)** · **[Fuentes](../../docs/FUENTES.md)** · **[Estado](../../docs/status.md)** ·
**[Cambios](../../CHANGELOG.md)** · **[Contribuir](../../CONTRIBUTING.md)** · **[Seguridad](../../SECURITY.md)** ·
**[Ayuda](../../SUPPORT.md)** · **[Licencias](../../LICENSING_AUDIT.md)**

<br>

Programa de estudio e investigación. No es un servicio de apuestas, de asesoría financiera ni de predicción de sorteos.

**¿Te resulta útil? ⭐ Dale una estrella al repositorio.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program?style=social)](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

Hecho con 📐 y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
