# Dominio

## Definición

**Dominio** es una palabra con dos sentidos que el programa usa en lugares distintos:

- **Dominio de un problema o de un predicado** (`SE-P04-C002`, `SE-P04-C004`, `SE-P04-C008`): el conjunto de valores sobre el que se afirma algo. Un `para todo` exige cubrir el dominio declarado; un `existe` se demuestra con un testigo.
- **Dominio de negocio** (`SE-P28-C007`): un área del negocio con su propio lenguaje y su propio equipo.

La relación entre ambos es el hilo común: fijar dónde vale una afirmación o dónde viven unas reglas.

## Por qué importa

En el primer sentido, declarar el dominio es lo que distingue una prueba de una anécdota: «falló en un cliente» no es «falla para todos», y pasar de lo uno a lo otro cambia el cuantificador sin evidencia (`SE-P04-C002`). En el segundo, el dominio es la unidad natural para dividir equipos y servicios (`SE-P28-C007`): un límite que sigue el lenguaje del negocio es más estable que uno que sigue la tecnología.

## Cómo funciona

- **Lógica** (`SE-P04-C002`): un predicado depende de variables, por ejemplo `responde(host, prueba)`. El dominio dice qué hosts y qué pruebas cuentan. Solo se puede cubrir enumerando cuando es finito: la clase advierte que su enfoque solo alcanza dominios finitos y enumerables.
- **Pruebas** (`SE-P04-C004`, `SE-P04-C008`): enumerar un dominio pequeño completo da más garantía que unos cuantos ejemplos; buscar contraejemplos en un dominio acotado refuta un «es óptimo» afirmado tras tres casos.
- **Diseño** (`SE-P28-C007`): cada dominio de negocio tiene vocabulario propio, y la separación en servicios se discute en términos de esos dominios.

## Ejemplo

`SE-P04-C004`: una prueba con ejemplos pasa y otra con otros falla porque la muestra no era representativa; la corrección es enumerar un dominio pequeño completo, por ejemplo todos los arreglos de longitud 0 a 4 con valores de 0 a 2. Ilustración:

```python
from itertools import product
for xs in (list(p) for n in range(5) for p in product(range(3), repeat=n)):
    assert busca(xs) == referencia(xs)
```

## Errores y confusiones comunes

- **El bucle de búsqueda no termina en un borde.** Causa: la variante no decrece; corrección: ajustar la actualización y probar el dominio pequeño (`SE-P04-C004`).
- **«Es óptimo» tras tres casos.** Causa: muestra pequeña; corrección: buscar contraejemplos en un dominio acotado (`SE-P04-C008`).
- **Confundir los dos sentidos.** El dominio de un predicado no es un área de negocio.

## Límites y cuándo no aplica

La enumeración exhaustiva no escala a dominios infinitos o enormes (`SE-P04-C002`); allí se necesitan demostraciones o muestreo con sus límites declarados. Al trasladar un razonamiento a otro dominio se conserva la estructura del argumento, no los nombres, y hay que identificar qué supuesto pertenecía al caso original. Y un dominio de negocio mal delimitado produce servicios que no coinciden con ningún equipo.
