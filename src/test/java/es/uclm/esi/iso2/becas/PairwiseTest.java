package es.uclm.esi.iso2.becas;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvFileSource;

/**
 * Apartado 7 del PDF del Equipo 3 (ISO2-2026-Grupo3B2.02-Testing-P2.pdf, commit e8b1761): Pairwise,
 * con el algoritmo AETG (PW-001 … PW-133).
 * Los casos están en src/test/resources/becas-pairwise.csv, copiado de docs/paso2 del repositorio.
 */
@DisplayName("Apartado 7 · Pairwise (todos los pares de valores)")
class PairwiseTest {

    @DisplayName("Caso del PDF")
    @ParameterizedTest(name = "{0}: nota={1}, renta={2}, distancia={3}, discapacidad={4}, hermanos={5} -> {6}")
    @CsvFileSource(resources = "/becas-pairwise.csv", numLinesToSkip = 1)
    void casoDelPdf(String caso, double notaMedia, double rentaFamiliar, double distanciaKm,
            double gradoDiscapacidad, int numeroHermanos, String esperado) {
        ComprobarBeca.comprobar(caso, notaMedia, rentaFamiliar, distanciaKm, gradoDiscapacidad, numeroHermanos, esperado);
    }
}
