<!-- cabecera:inicio -->
<div align="center">

# 📝 Autoevaluación — B108

**Mathematics of Chance and Uncertainty Program · 108 bloques · 2.743 clases previstas · 1052 clases desarrolladas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../../CHANGELOG.md) [![bloques](https://img.shields.io/badge/bloques-108-7c5cff?style=flat-square)](../../curriculum/README.md) [![previstas](https://img.shields.io/badge/previstas-2743-1f6feb?style=flat-square)](../../curriculum/README.md) [![desarrolladas](https://img.shields.io/badge/desarrolladas-1052-2e8b57?style=flat-square)](../../docs/status.md) [![idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=flat-square)](../../README.md) [![código](https://img.shields.io/badge/código-MIT-3fb950?style=flat-square)](../../LICENSE) [![contenido](https://img.shields.io/badge/contenido-CC_BY--NC--SA_4.0-7c5cff?style=flat-square)](../../LICENSE-CONTENT.md)

[🏠 Inicio](../../README.md) ·
[👋 Empieza](../../docs/EMPIEZA-AQUI.md) ·
[📚 Los 108 bloques](../../README.md#-los-108-bloques) ·
[📋 Currículo](../../curriculum/README.md) ·
[🧭 Rutas](../../docs/RUTAS_DE_APRENDIZAJE.md) ·
[📖 Documentación](../../docs/README.md) ·
[📚 Fuentes](../../docs/FUENTES.md) ·
[❓ FAQ](../../docs/PREGUNTAS_FRECUENTES.md)

**[← B107 Loterías de África y Oriente Medio](../B107/README.md) · [↩ Volver a la guía del bloque B108](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · último bloque ⛔**

</div>

---
<!-- cabecera:fin -->

<!-- figura:inicio -->
![Mapa de la página: Autoevaluación — B108](../../assets/diagramas/paginas/curriculum_b108_autoevaluacion.svg)
<!-- figura:fin -->

Responde primero por tu cuenta y solo después lee la respuesta. Las verificaciones numéricas se comprobaron con Python en doble precisión. Si tu versión difiere en las últimas cifras, anótalo: es parte del tema del bloque.

### Pregunta 1

¿Por qué en Python 0,1 más 0,2 no da exactamente 0,3? ¿Es un fallo del lenguaje?

**Respuesta**: no es un fallo. Ni 0,1, ni 0,2, ni 0,3 tienen escritura finita en binario, así que cada uno se guarda como su vecino guardable más cercano. Al sumar, los errores se combinan y el resultado cae en una marca vecina a la de 0,3. Pasa igual en cualquier lenguaje que siga el estándar IEEE 754. Verificación: `0.1 + 0.2` devuelve `0.30000000000000004` y la diferencia con 0,3 es unos 5,55 por diez a la menos diecisiete.

### Pregunta 2

Aproximas 1000 por 1001 y, en otro caso, 2 por 3. Calcula el error absoluto y el relativo de cada caso. ¿Cuál es peor?

**Respuesta**: en ambos el error absoluto es 1. El relativo es 1 entre 1000, es decir 0,001, en el primer caso, y 1 entre 2, es decir 0,5, en el segundo. El segundo es mucho peor porque el error es la mitad del valor. El error relativo es el que dice la proporción perdida.

### Pregunta 3

¿Qué dice el épsilon de máquina en doble precisión y por qué no basta para saber el hueco entre números grandes?

**Respuesta**: es la distancia entre uno y el siguiente número guardable, unos 2,2 por diez a la menos dieciséis. El hueco entre vecinos se duplica cada vez que el número se duplica, así que cerca de diez mil billones (1e16) el hueco es de dos unidades, no de 2,2 por diez a la menos dieciséis. Verificación: `1e16 + 1 == 1e16` es verdadero y `1e16 + 2` es `1.0000000000000002e+16`.

### Pregunta 4

Calcula uno menos coseno de x, entre x al cuadrado, con x igual a diez a la menos ocho, de forma directa y con la identidad del seno. ¿Qué ocurre y por qué?

**Respuesta**: la forma directa da 0,0 y la reescrita, dos veces el seno de x medios al cuadrado entre x al cuadrado, da 0,5, que es el valor correcto. Con x tan pequeño, el coseno se redondea a uno y la resta pierde todas las cifras: es cancelación. La forma reescrita no resta cantidades parecidas. Verificación: el cálculo directo devuelve `0.0` y el estable `0.5`.

### Pregunta 5

Un sistema tiene solución x e y iguales a 1 con segundo miembro (2; 2,0001), y al cambiar el 2,0001 por 2,0002 la solución pasa a x igual a 0 e y igual a 2. ¿Qué indica eso y puede arreglarlo un algoritmo mejor?

**Respuesta**: indica que el problema está mal condicionado: un cambio de una parte en veinte mil en el dato produce un cambio enorme en la solución. Ningún algoritmo lo arregla, porque la sensibilidad es del problema, no del método. El número de condición en norma infinito es de unos 40.004. Se arregla mejorando los datos o aceptando la incertidumbre.

### Pregunta 6

Sumas un millón de veces 0,1 con un bucle simple. ¿Qué obtienes y cómo mejorarías el resultado?

**Respuesta**: obtienes 100000,00000133, con un error absoluto de unos 1,3 por diez a la menos seis. Se mejora con suma compensada de Kahan o con la función de suma exacta de la biblioteca de matemáticas, y ambas devuelven 100000,0. La compensación guarda lo que se pierde en cada paso y lo reincorpora al siguiente. Verificación: el bucle da `100000.00000133288` y `math.fsum` da `100000.0`.

### Pregunta 7

Tienes los logaritmos de tres probabilidades: menos 1000, menos 1001 y menos 1002. Calcula el logaritmo de su suma. ¿Por qué falla el cálculo directo?

**Respuesta**: el resultado es aproximadamente menos 999,5924. El cálculo directo falla porque la exponencial de menos 1000 es cero para el ordenador (underflow), y el logaritmo de cero no existe. Con log-sum-exp se resta el máximo: quedan 0, menos 1 y menos 2, cuyas exponenciales suman 1,5032, y su logaritmo es 0,4076. Se suma el máximo: menos 1000 más 0,4076. Verificación: `-999.5923940355556`.

### Pregunta 8

Aplicas el método de Newton a x al cuadrado menos 2 empezando en 1. ¿Qué valor tienes tras cuatro pasos y cuántos pasos necesitaría la bisección en el intervalo de 1 a 2 para que su longitud baje de una millonésima?

**Respuesta**: tras cuatro pasos Newton da 1,4142135623746899, con un error de unos 1,6 por diez a la menos doce. La bisección necesita 20 pasos, porque la longitud inicial es 1 y dos elevado a veinte supera un millón. Newton converge mucho más deprisa, pero exige derivada y buen punto de partida; la bisección es lenta y segura.

### Pregunta 9

Calcula la integral del seno entre 0 y pi con 4 trapecios y con Simpson de 4 intervalos. ¿Cuál es el valor exacto y cuál método es mejor?

**Respuesta**: el valor exacto es 2. Con 4 trapecios se obtiene 1,8961 (error 0,104) y con Simpson de 4 intervalos, 2,00456 (error 0,0046). Simpson es bastante mejor con el mismo trabajo, porque sustituye la curva por parábolas y no por rectas. Con 16 trapecios, el trapecio da 1,99357.

### Pregunta 10

Aplicas el método de Euler a la ecuación en la que una cantidad decrece a una velocidad igual a sí misma, con valor inicial 1, hasta el instante 1, con 10, 100 y 1000 pasos. ¿Qué valores obtienes y qué orden tiene el método?

**Respuesta**: obtienes 0,34868, 0,36603 y 0,36770, frente al exacto 0,36788. Los errores son 0,0192, 0,00185 y 0,00018: cada vez que el paso se divide por diez, el error se divide por casi diez. Eso indica un método de primer orden, con error proporcional al paso.

### Pregunta 11

Aplicas Jacobi a cuatro x más y igual a 9 y x más tres y igual a 10, empezando en cero. ¿Qué valores hay tras el primer y el segundo paso, y por qué converge?

**Respuesta**: tras el primer paso, x vale 2,25 e y vale 3,3333. Tras el segundo, 1,4167 y 2,5833. La solución exacta es 1,5454 y 2,8182. Converge porque la matriz es diagonal dominante: el coeficiente de la diagonal, cuatro o tres, supera al otro de su fila, que es uno.

### Pregunta 12

Creas dos generadores aleatorios con la semilla 42 y pides dos números a cada uno. ¿Qué esperas y qué más debes anotar para que otra persona repita tu experimento?

**Respuesta**: esperas que ambos den la misma pareja, 0,6394267984578837 y 0,025010755222666936. Además de la semilla debes anotar la versión del lenguaje y de las bibliotecas, los parámetros, los datos y la máquina, porque otra versión puede producir otra secuencia y el orden de las operaciones paralelas puede alterar las últimas cifras. Reproducible no significa correcto: sirve para poder auditar.

### Pregunta 13

Escribes una prueba que exige que un resultado sea exactamente igual a 0,3. ¿Qué dos mejoras propones?

**Respuesta**: primera, comparar con tolerancia, absoluta, relativa o ambas, razonada a partir del error esperado, por ejemplo con una diferencia menor que diez a la menos nueve. Segunda, probar propiedades que deben cumplirse siempre, como que el resultado no cambie, salvo una diferencia mínima, al reordenar los términos de una suma. Una tolerancia fijada a ojo es un número mágico y debe explicarse.

<!-- pie:inicio -->
---

<div align="center">

**[← B107 Loterías de África y Oriente Medio](../B107/README.md) · [↩ Volver a la guía del bloque B108](README.md) · [📚 Todos los bloques](../../README.md#-los-108-bloques) · [🏠 README principal](../../README.md) · último bloque ⛔**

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
