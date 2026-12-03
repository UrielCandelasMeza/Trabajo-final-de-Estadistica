# Trabajo final de Estadística

Proyecto del curso de Estadística (UPIICSA) centrado en el análisis de regresión y correlación lineal. Contiene la resolución de tres ejercicios aplicados, desarrollados en notebooks de Jupyter, junto con sus versiones exportadas en HTML y PDF como entregables.

## Contenido del repositorio

```text
.
├── main.py                    # Script de ejemplo: diagrama de dispersión y recta ajustada
├── pyproject.toml             # Configuración del proyecto y dependencias
├── uv.lock                    # Archivo de bloqueo de dependencias (uv)
├── .python-version            # Versión de Python (3.14)
├── src/
│   ├── ejercicio1.ipynb       # Regresión: temperatura vs. alcohol generado
│   ├── ejercicio2.ipynb       # Regresión: tiempo vs. residuos de cloro
│   └── ejercicio3.ipynb       # Regresión: edad vs. percepción de inseguridad
├── html/
│   ├── ejercicio1.html
│   ├── ejercicio2.html
│   └── ejercicio3.html
└── pdf/
    ├── Actividad_Final_Estadistica.pdf   # Consigna de la actividad
    ├── AF_CMU_4NM41.pdf                  # Consigna adicional
    └── ejercicio1.pdf, ejercicio2.pdf, ejercicio3.pdf
```

## Ejercicios

Todos los ejercicios siguen el mismo enfoque: cálculo de medias muestrales, covarianza y varianza; estimación de la recta de mínimos cuadrados `ŷ = a + bx`; graficación del diagrama de dispersión con la recta ajustada; estimaciones puntuales; y cálculo e interpretación del coeficiente de correlación de Pearson y del coeficiente de determinación.

1. **Ejercicio 1 — Alcohol generado vs. temperatura.** Se ajusta una recta de regresión a 11 observaciones, se grafica, se estima la producción media de alcohol a 1.75 de temperatura y se despeja la temperatura correspondiente a 10.6 de alcohol.
2. **Ejercicio 2 — Residuos de cloro vs. tiempo.** Se pronostican los residuos de cloro (ppm) en una alberca a partir de las horas transcurridas tras el tratamiento, se estiman los valores a las 5 y 8 horas, se interpreta el error frente al valor observado y se analiza la validez de generalizar los resultados.
3. **Ejercicio 3 — Percepción de inseguridad vs. edad.** Se estudia la relación entre ambas variables a partir de un pre-test de 10 personas, se estiman valores para 25 y 70 años y se interpreta la fuerza de la relación lineal.

Los desarrollos completos, incluidas las interpretaciones, están en los notebooks de `src/`. Los archivos de `html/` y `pdf/` son copias listas para consultar o entregar.

## Requisitos

- Python 3.14 o superior (ver `.python-version`).
- [uv](https://docs.astral.sh/uv/) para gestionar el entorno y las dependencias.
- Dependencias principales: `numpy` y `matplotlib`. Para desarrollo: `ipykernel`.

## Instalación

```bash
uv sync
```

Esto crea el entorno virtual `.venv` e instala las dependencias registradas en `uv.lock`.

## Uso

**Ver el script de ejemplo** (genera un diagrama de dispersión con su recta de regresión):

```bash
uv run python main.py
```

**Trabajar con los ejercicios:** abre `src/ejercicio1.ipynb`, `src/ejercicio2.ipynb` o `src/ejercicio3.ipynb` en Jupyter o VS Code y selecciona el intérprete de `.venv` como kernel. Cada notebook contiene la consigna, los cálculos y la interpretación de resultados.

Para abrir las versiones ya exportadas, basta con abrir los archivos de `html/` en un navegador o los de `pdf/` en un lector de PDF.

**Regenerar una exportación** (opcional, requiere `nbconvert`):

```bash
uv run --with nbconvert jupyter nbconvert --to html --output ejercicio1 --output-dir html src/ejercicio1.ipynb
```

## Estructura metodológica

| Paso | Qué se calcula |
| --- | --- |
| Medias | `X̄` e `Ȳ` |
| Covarianza y varianza | `Cov(X,Y)` y `Sx²`, con divisor `n` |
| Recta ajustada | `b = Cov(X,Y) / Sx²`, `a = Ȳ − b·X̄` |
| Correlación | `r = Cov(X,Y) / (Sx·Sy)` y `R² = r²` |
| Predicción | Evaluar `ŷ = a + bx` o despejar `x = (ŷ − a) / b` |
