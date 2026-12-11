# ISO2-2026-Grupo3B2.02-Testing-P2

# Problema 2 · Tipología de Beca

- **Asignatura:** Ingeniería del Software II (curso 2026/27) — UCLM · Grupo `3B2.02`
- **Paso 1 (implementación Maven en `develop`, principios SOLID):** Pareja 2 (Pedro de la Fuente Pintado y Pablo Sánchez Orozco).
- **Paso 2 (casos de prueba, PDF):** Equipo 3 (Javier, Marcos e Inés).
- **Paso 3 (tests JUnit, Surefire y JaCoCo en la rama `hotfix`):** Pareja 1 (Jorge y Carlos).

## Descripción del problema

A partir de la nota media, la renta familiar, la distancia al campus, el grado de discapacidad y el número de hermanos de un estudiante, el programa devuelve la beca que le corresponde (`TipoBeca`).

Reglas del enunciado:

| Beca | Requisitos |
| :--- | :--- |
| Excelencia | nota ≥ 8,5 y renta < 30.000 € |
| Residencia | 6,5 ≤ nota ≤ 8,4, renta < 20.000 € y distancia > 50 km |
| Familia Numerosa | nota ≥ 5,0, renta < 15.000 € y 3 o más hermanos |
| Inclusión | discapacidad ≥ 33 % y nota ≥ 5,0 |

## Estructura del proyecto

- `Estudiante`: datos del estudiante. Es inmutable y valida los rangos en el constructor.
- `TipoBeca`: enumerado con las becas posibles y `SIN_BECA`.
- `IBecaService`: contrato del servicio. El método a probar es `determinarBeca(Estudiante)`.
- `BecaServiceImpl`: lógica de negocio.
- `BecaAmbiguaException`: excepción propia para cuando se cumplen varias becas.
- `Main`: ejemplo de uso por consola.

## Decisiones de diseño

- **D-01 (validación en el constructor):** `Estudiante` lanza `IllegalArgumentException` si la nota no está en [0, 10], si renta, distancia o hermanos son negativos, o si la discapacidad no está en [0, 100]. Los límites son inclusivos: 0 y 10 son válidos, y 0 y 100 también.
- **D-02 (ambigüedades):** el enunciado dice que no puede haber ambigüedades. Si un estudiante cumple más de una beca, `determinarBeca` lanza `BecaAmbiguaException`, que extiende `IllegalStateException` y lleva la lista de becas en conflicto. No se elige una por prioridad.
  - Ejemplo: nota 9,0, renta 10.000 €, distancia 10 km, discapacidad 40 % y 1 hermano cumple Excelencia e Inclusión, y lanza la excepción.
- **D-03 (SOLID):** el contrato (`IBecaService`), la implementación (`BecaServiceImpl`) y la consola (`Main`) están separados para facilitar las pruebas.
- **D-04 (notas entre 8,4 y 8,5):** la nota no se redondea. Con una nota de 8,45 no se cumple Excelencia (< 8,5) ni Residencia (> 8,4). Esa nota deja sin esas dos becas a propósito; el estudiante todavía puede recibir Familia Numerosa o Inclusión si cumple sus requisitos, y si no cumple ninguna el resultado es `SIN_BECA`.
- **D-05 (límites exactos):** "menor", "inferior" y "supera" son comparaciones estrictas, y "mayor o igual", "igual o superior" y "entre" son inclusivas.
  - Quedan fuera: renta de exactamente 30.000 € (Excelencia), 20.000 € (Residencia) o 15.000 € (Familia Numerosa), y distancia de exactamente 50 km.
  - Quedan dentro: nota de 8,5 (Excelencia), 6,5 y 8,4 (Residencia), 5,0 (Familia Numerosa e Inclusión), 3 hermanos y discapacidad del 33 %.
- **D-06 (ninguna beca):** si no se cumple ninguna regla, se devuelve `TipoBeca.SIN_BECA`.
- **D-07 (estudiante nulo):** `determinarBeca(null)` lanza `NullPointerException`.

## Uso de IA

La Pareja 2 usó herramientas de IA como apoyo en este Paso 1.

- **Pedro de la Fuente** usó Claude (Anthropic, desde claude.ai) para los arreglos del 07/12 pedidos en la revisión de Jorge: el cambio del `artifactId`, el cierre del README con cómo compilar y ejecutar, las decisiones D-04 a D-07 y la excepción `BecaAmbiguaException` (commit `e99af0e`).
- **Pablo Sánchez** usó Claude (Anthropic, desde claude.ai) como apoyo durante este Paso 1, para implementar el programa y redactar el README. No usó otras herramientas de IA.

**Revisión:**
- Pedro aplicó los arreglos de la revisión de Jorge en `develop` y los llevó a `main` con una PR (commits `e99af0e` y `9dbd429`): cambió el `artifactId`, cerró el bloque de código del README, añadió cómo compilar y ejecutar y documentó las decisiones D-04 a D-07. Comprobó que el proyecto compila con `mvn clean compile` y que los ejemplos de la tabla del README dan el resultado indicado, y comentó el commit con los arreglos en el issue #77.
- Pablo revisó el código y el README propuestos antes de subirlos y comprobó que el programa compila y da los resultados de los ejemplos del README.
- Jorge Prado (Pareja 1) revisó el código del Paso 1 y pidió esos arreglos el 07/12.

## Compilación y ejecución

Requisitos: Java 17 y Apache Maven 3.x.

```bash
mvn clean compile
java -cp target/classes es.uclm.esi.iso2.becas.Main
```

El proyecto se empaqueta con `mvn package`. Los tests del Paso 3 (Pareja 1) están en `src/test`: `./mvnw clean verify site` (en Windows, `mvnw.cmd clean verify site`) ejecuta los 490 tests y genera los informes de Surefire y JaCoCo en `target/site`. Los informes generados se versionan solo en la rama `hotfix`.

## Ejemplos

| Nota | Renta (€) | Distancia (km) | Discapacidad (%) | Hermanos | Resultado |
| :-: | :-: | :-: | :-: | :-: | :--- |
| 9,0 | 22.000 | 15 | 0 | 1 | Excelencia |
| 7,0 | 18.000 | 60 | 0 | 0 | Residencia |
| 6,0 | 10.000 | 10 | 0 | 3 | Familia Numerosa |
| 5,5 | 40.000 | 10 | 33 | 0 | Inclusión |
| 8,45 | 40.000 | 10 | 0 | 0 | Sin beca |
| 9,0 | 10.000 | 10 | 40 | 1 | `BecaAmbiguaException` (Excelencia e Inclusión) |
| 8,5 | 30.000 | 10 | 0 | 0 | Sin beca (renta en el límite) |

## Documentación de la Parte Testing

- **Enunciado:** [`docs/enunciado/T2_ESP_2026-27v1.1.pdf`](docs/enunciado/T2_ESP_2026-27v1.1.pdf).
- **Paso 2 (Equipo 3):** los casos de prueba están en [`docs/ISO2-2026-Grupo3B2.02-Testing-P2.pdf`](docs/ISO2-2026-Grupo3B2.02-Testing-P2.pdf), y el material de apoyo (CSV de cada apartado y script `analisis_becas.py`), en [`docs/paso2/`](docs/paso2/LEEME.md).
- **Paso 3 (Pareja 1):** tests JUnit en `src/test` y en la rama `hotfix`, con los informes de Surefire y JaCoCo. Los resultados están en la página [Informe de pruebas](https://github.com/PabloSanchezOr/ISO2-2026-Grupo3B2.02-Testing-P2/wiki/Informe-de-pruebas) de la wiki.
- **Fallo encontrado:** el constructor de `Estudiante` aceptaba NaN ([issue #2](https://github.com/PabloSanchezOr/ISO2-2026-Grupo3B2.02-Testing-P2/issues/2)). Se corrigió en `hotfix` con la PR #4 y está también en `develop`.
