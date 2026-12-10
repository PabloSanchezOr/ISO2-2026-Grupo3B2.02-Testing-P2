package es.uclm.esi.iso2.becas;

import static org.junit.jupiter.api.Assertions.assertTrue;

import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

/**
 * No sale del PDF: JaCoCo mide también la clase de consola, y sin este test baja la cobertura del proyecto.
 * Está justificado en la página «Informe de pruebas» de la wiki.
 */
@DisplayName("Consola · Main")
class MainTest {

    @Test
    @DisplayName("Main muestra la beca del estudiante de ejemplo")
    void muestraElResultado() {
        PrintStream original = System.out;
        ByteArrayOutputStream salida = new ByteArrayOutputStream();
        System.setOut(new PrintStream(salida, true, StandardCharsets.UTF_8));
        try {
            Main.main(new String[0]);
        } finally {
            System.setOut(original);
        }
        String texto = salida.toString(StandardCharsets.UTF_8);
        assertTrue(texto.startsWith("Resultado: "), texto);
    }
}
