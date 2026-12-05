# Decisiones de Diseño — Problema 2 (Asignación de Becas)

- **D-01 (Encapsulación y validación en constructor):** Se validan los rangos de entrada en el constructor de `Estudiante` lanzando `IllegalArgumentException` ante datos imposibles (notas fuera de [0,10], rentas/distancias/hermanos negativos o discapacidad fuera de [0,100]).
- **D-02 (Gestión de ambigüedades):** El enunciado establece que no puede haber ambigüedades. Si un perfil cumple simultáneamente los criterios de dos o más becas, el sistema lanza `IllegalStateException` indicando el conflicto.
- **D-03 (Arquitectura SOLID):** Se desacopla el contrato (`IBecaService`) de su implementación (`BecaServiceImpl`) y de la salida por consola (`Main`) para facilitar las pruebas unitarias de la Pareja 3.
