package es.uclm.esi.iso2.becas;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

public class BecaServiceImpl implements IBecaService {

    @Override
    public TipoBeca determinarBeca(Estudiante estudiante) {
        Objects.requireNonNull(estudiante, "El estudiante no puede ser nulo");

        List<TipoBeca> elegibles = new ArrayList<>();

        if (estudiante.getNotaMedia() >= 8.5 && estudiante.getRentaFamiliar() < 30000.0) {
            elegibles.add(TipoBeca.EXCELENCIA);
        }
        if (estudiante.getNotaMedia() >= 6.5 && estudiante.getNotaMedia() <= 8.4
                && estudiante.getRentaFamiliar() < 20000.0 && estudiante.getDistanciaKm() > 50.0) {
            elegibles.add(TipoBeca.RESIDENCIA);
        }
        if (estudiante.getNotaMedia() >= 5.0 && estudiante.getRentaFamiliar() < 15000.0
                && estudiante.getNumeroHermanos() >= 3) {
            elegibles.add(TipoBeca.FAMILIA_NUMEROSA);
        }
        if (estudiante.getGradoDiscapacidad() >= 33.0 && estudiante.getNotaMedia() >= 5.0) {
            elegibles.add(TipoBeca.INCLUSION);
        }

        if (elegibles.size() > 1) {
            throw new IllegalStateException("Ambigüedad detectada: el estudiante cumple requisitos para múltiples becas: " + elegibles);
        }

        return elegibles.isEmpty() ? TipoBeca.SIN_BECA : elegibles.get(0);
    }
}
