# Paso 2 · Material de los casos de prueba (Equipo 3)

Material de apoyo del PDF [`ISO2-2026-Grupo3B2.02-Testing-P2.pdf`](../ISO2-2026-Grupo3B2.02-Testing-P2.pdf). Los casos se diseñaron sobre el commit `9dbd429` de `develop`.

| Fichero | Qué es |
| :--- | :--- |
| `becas-combinatoria.csv` | Apartado 5: 288 combinaciones del conjunto de trabajo (`CB-001` … `CB-288`) |
| `becas-each-use.csv` | Apartado 6: each use (`EU-01` … `EU-23`) |
| `becas-pairwise.csv` | Apartado 7: pairwise con AETG (`PW-001` … `PW-133`) |
| `becas-decisiones.csv` | Apartado 8: cobertura de decisiones (`CD-02` … `CD-12`) |
| `becas-mcdc.csv` | Apartado 9: MC/DC (`MC-02` … `MC-32`) |
| `analisis_becas.py` | Script que calcula las tablas (`python analisis_becas.py`) |

## Para el Paso 3 (Pareja 1)

- Columnas: `caso,notaMedia,rentaFamiliar,distanciaKm,gradoDiscapacidad,numeroHermanos,esperado`.
- `esperado` es la constante de `TipoBeca` o el nombre de la excepción.
- Los casos de estudiante nulo (`EU-24`, `CD-01` y `MC-01`) no están en los CSV: son un test aparte que llama a `determinarBeca(null)` y espera `NullPointerException`.
- La validación está en el constructor: cread el `Estudiante` dentro de `assertThrows` en los casos que esperan una excepción.
- **`EU-15`, `EU-17`, `EU-19` y `EU-22` fallan en `9dbd429`:** el constructor acepta `NaN` y se devuelve `SIN_BECA`.
