package es.uclm.esi.iso2.becas;

import static org.junit.jupiter.api.Assertions.assertThrows;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvFileSource;

/**
 * Apartado 6 del PDF del Equipo 3 (ISO2-2026-Grupo3B2.02-Testing-P2.pdf, commit e8b1761): Each use.
 * Los casos están en src/test/resources/becas-each-use.csv, copiado de docs/paso2 del repositorio.
 * El caso de estudiante nulo (EU-24) no está en el CSV: es el test de abajo.
 */
@DisplayName("Apartado 6 · Each use")
class EachUseTest {

    @DisplayName("Caso del PDF")
    @ParameterizedTest(name = "{0}: nota={1}, renta={2}, distancia={3}, discapacidad={4}, hermanos={5} -> {6}")
    @CsvFileSource(resources = "/becas-each-use.csv", numLinesToSkip = 1)
    void casoDelPdf(String caso, double notaMedia, double rentaFamiliar, double distanciaKm,
            double gradoDiscapacidad, int numeroHermanos, String esperado) {
        ComprobarBeca.comprobar(caso, notaMedia, rentaFamiliar, distanciaKm, gradoDiscapacidad, numeroHermanos, esperado);
    }

    @Test
    @DisplayName("EU-24: estudiante nulo -> NullPointerException")
    void estudianteNulo() {
        assertThrows(NullPointerException.class, () -> new BecaServiceImpl().determinarBeca(null));
    }
}
