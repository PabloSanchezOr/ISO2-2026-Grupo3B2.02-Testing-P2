# ISO2-2026-Grupo3B2.02-Testing-P2

# Problema 2 · Tipología de Beca (`ISO2-2026-Grupo3B2.02-Testing-P2`)

- **Asignatura:** Ingeniería del Software II (curso 2026/27) — UCLM · Grupo `3B2.02`
- **Paso 1 (Implementación Maven en `develop` bajo principios SOLID):** Realizado por **Pareja 2** (Pedro de la Fuente Pintado y Pablo Sánchez Orozco).

## Descripción del Problema

Sistema en Java que determina la tipología de beca asignada a un estudiante (`TipoBeca`) a partir de sus datos académicos, económicos y personales encapsulados en `Estudiante`.

## Estructura del Proyecto

- `es.uclm.esi.iso2.becas.Estudiante`: Modelo de datos inmutable con validación de rangos en constructor.
- `es.uclm.esi.iso2.becas.TipoBeca`: Enumerado con las modalidades de beca contempladas.
- `es.uclm.esi.iso2.becas.IBecaService`: Interfaz que define el contrato del servicio de asignación.
- `es.uclm.esi.iso2.becas.BecaServiceImpl`: Implementación de la lógica de negocio para determinar la beca.
- `es.uclm.esi.iso2.becas.Main`: Clase principal de demostración por consola.

## Decisiones de Diseño

- **D-01 (Encapsulación y validación en constructor):** Se validan los rangos de entrada en el constructor de `Estudiante` lanzando `IllegalArgumentException` ante datos imposibles (notas fuera de `[0, 10]`, rentas, distancias o hermanos negativos, o grado de discapacidad fuera de `[0, 100]`).
- **D-02 (Gestión de ambigüedades):** El enunciado establece que no puede haber ambigüedades en la asignación. Si un perfil cumple simultáneamente los requisitos de dos o más becas, `BecaServiceImpl` lanza `IllegalStateException` indicando el conflicto.
- **D-03 (Arquitectura SOLID):** Se desacopla el contrato (`IBecaService`) de su implementación (`BecaServiceImpl`) y de la salida por consola (`Main`) para facilitar el diseño de casos de prueba (Paso 2) y la automatización posterior con JUnit y JaCoCo (Paso 3).

## Compilación y Ejecución

Requisitos: **Java 17** y **Apache Maven 3.x**.

```bash
mvn clean compile
