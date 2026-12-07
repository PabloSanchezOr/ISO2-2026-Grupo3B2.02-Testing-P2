# Decisiones de Diseño — Problema 2 (Asignación de Becas)

- **D-01 (Encapsulación y validación en constructor):** Se validan los rangos de entrada en el constructor de `Estudiante` lanzando `IllegalArgumentException` ante datos imposibles (notas fuera de [0,10], rentas/distancias/hermanos negativos o discapacidad fuera de [0,100]).
- **D-02 (Gestión de ambigüedades):** El enunciado establece que no puede haber ambigüedades. Si un perfil cumple simultáneamente los criterios de dos o más becas, el sistema lanza `BecaAmbiguaException` (subclase de `IllegalStateException`) indicando el conflicto.
- **D-03 (Arquitectura SOLID):** Se desacopla el contrato (`IBecaService`) de su implementación (`BecaServiceImpl`) y de la salida por consola (`Main`) para facilitar las pruebas unitarias de la Pareja 3.
- **D-04 (notas entre 8,4 y 8,5):** la nota no se redondea; con 8,45 no se cumple Excelencia ni Residencia.
- **D-05 (límites exactos):** comparaciones estrictas para "menor", "inferior" y "supera"; inclusivas para el resto. Renta de exactamente 30.000, 20.000 o 15.000 € y distancia de exactamente 50 km quedan fuera.
- **D-06 (ninguna beca):** se devuelve `TipoBeca.SIN_BECA`.
