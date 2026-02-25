# Análisis de Complejidad

## Promedio y desviación estándar

Este proyecto implementa dos enfoques para calcular promedio y desviación estándar de una secuencia de `n` números:

- Método iterativo (`calculate_avg_std_iter`)
- Método divide y vencerás (`calculate_avg_std_DYV`)

---

## 1) Método iterativo

El algoritmo recorre una sola vez la lista y acumula:

- $S = \sum x_i$
- $Q = \sum x_i^2$

Luego calcula:

- $\mu = S/n$
- $\sigma = \sqrt{Q/n - \mu^2}$

### Recurrencia

Si se modela recursivamente por reducción de 1 elemento:

$$
T(n) = T(n-1) + \Theta(1), \quad T(1)=\Theta(1)
$$

### Sobre Teorema Maestro

El Teorema Maestro clásico requiere forma:

$$
T(n)=aT(n/b)+f(n), \; b>1
$$

Aquí no se cumple (el subproblema es $n-1$, no $n/b$). Por tanto, **no aplica directamente**.

Resolviendo por expansión:

$$
T(n)=T(1)+(n-1)c=\Theta(n)
$$

### Complejidad final (iterativo)

- Tiempo: $\Theta(n)$
- Espacio extra: $\Theta(1)$

---

## 2) Método divide y vencerás

La función auxiliar divide el arreglo en dos mitades y combina en tiempo constante los resultados parciales:

- izquierda: $(n_1,S_1,Q_1)$
- derecha: $(n_2,S_2,Q_2)$
- combinación: $(n_1+n_2,\; S_1+S_2,\; Q_1+Q_2)$

### Recurrencia

$$
T(n)=2T(n/2)+\Theta(1), \quad T(1)=\Theta(1)
$$

### Teorema Maestro

Parámetros:

- $a=2$
- $b=2$
- $f(n)=\Theta(1)$

Cálculo:

$$
n^{\log_b a}=n^{\log_2 2}=n
$$

Comparación:

$$
f(n)=\Theta(1)=O\left(n^{1-\varepsilon}\right),\; \varepsilon=1
$$

Esto corresponde al **Caso 1** del Teorema Maestro, entonces:

$$
T(n)=\Theta(n)
$$

### Complejidad final (DYV)

- Tiempo: $\Theta(n)$
- Espacio extra (pila recursiva): $\Theta(\log n)$

---

## 3) Comparación general

| Método | Tiempo | Espacio | Comentario práctico |
|---|---|---|---|
| Iterativo | $\Theta(n)$ | $\Theta(1)$ | Menor sobrecarga constante |
| Divide y vencerás | $\Theta(n)$ | $\Theta(\log n)$ | Misma clase temporal, más costo por recursión |

---

## 4) Conclusión

Ambos algoritmos tienen costo temporal lineal en función de `n`. La diferencia importante está en memoria adicional y constantes ocultas:

- Iterativo: más simple y usualmente más rápido en Python.
- Divide y vencerás: correcto y elegante desde la perspectiva recursiva, con costo extra de pila.
