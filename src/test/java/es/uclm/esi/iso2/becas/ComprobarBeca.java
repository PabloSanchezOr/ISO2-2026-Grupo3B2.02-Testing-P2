package es.uclm.esi.iso2.becas;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

/**
 * Compara una fila de las tablas del PDF con lo que hace el programa. La columna «esperado» lleva el
 * nombre de una constante de {@link TipoBeca} (por ejemplo RESIDENCIA) o el nombre simple de una
 * excepción (por ejemplo IllegalArgumentException o BecaAmbiguaException). Si el PDF pone
 * IllegalStateException, también vale BecaAmbiguaException, que la extiende.
 *
 * <p>El estudiante se crea dentro de la llamada, porque {@link Estudiante} valida los datos en su
 * constructor: si se creara antes, la excepción saldría fuera de assertThrows.
 *
 * <p>No acaba en «Test», así que Surefire no la ejecuta: solo la usan las clases de test.
 */
final class ComprobarBeca {

    private static final IBecaService SERVICIO = new BecaServiceImpl();

    private ComprobarBeca() {
    }

    static void comprobar(String caso, double notaMedia, double rentaFamiliar, double distanciaKm,
            double gradoDiscapacidad, int numeroHermanos, String esperado) {
        if (esperado.endsWith("Exception")) {
            assertThrows(claseDeExcepcion(esperado), () -> SERVICIO.determinarBeca(
                    new Estudiante(notaMedia, rentaFamiliar, distanciaKm, gradoDiscapacidad, numeroHermanos)), caso);
        } else {
            TipoBeca obtenida = SERVICIO.determinarBeca(
                    new Estudiante(notaMedia, rentaFamiliar, distanciaKm, gradoDiscapacidad, numeroHermanos));
            assertEquals(TipoBeca.valueOf(esperado), obtenida, caso);
        }
    }

    /** Busca la excepción primero en el paquete del programa y luego en java.lang. */
    @SuppressWarnings("unchecked")
    private static Class<? extends Throwable> claseDeExcepcion(String nombre) {
        for (String paquete : new String[] {"es.uclm.esi.iso2.becas.", "java.lang."}) {
            try {
                return (Class<? extends Throwable>) Class.forName(paquete + nombre);
            } catch (ClassNotFoundException e) {
                // se prueba el siguiente paquete
            }
        }
        throw new IllegalArgumentException("Excepción desconocida en el CSV: " + nombre);
    }
}
