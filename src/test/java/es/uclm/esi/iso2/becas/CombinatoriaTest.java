package es.uclm.esi.iso2.becas;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvFileSource;

/**
 * Apartado 5 del PDF del Equipo 3 (ISO2-2026-Grupo3B2.02-Testing-P2.pdf, commit e8b1761): Combinatoria.
 * Son las 288 combinaciones del conjunto de trabajo del PDF (CB-001 … CB-288).
 * Los casos están en src/test/resources/becas-combinatoria.csv, copiado de docs/paso2 del repositorio.
 */
@DisplayName("Apartado 5 · Combinatoria")
class CombinatoriaTest {

    @DisplayName("Caso del PDF")
    @ParameterizedTest(name = "{0}: nota={1}, renta={2}, distancia={3}, discapacidad={4}, hermanos={5} -> {6}")
    @CsvFileSource(resources = "/becas-combinatoria.csv", numLinesToSkip = 1)
    void casoDelPdf(String caso, double notaMedia, double rentaFamiliar, double distanciaKm,
            double gradoDiscapacidad, int numeroHermanos, String esperado) {
        ComprobarBeca.comprobar(caso, notaMedia, rentaFamiliar, distanciaKm, gradoDiscapacidad, numeroHermanos, esperado);
    }
}
