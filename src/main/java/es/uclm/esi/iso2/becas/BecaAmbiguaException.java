package es.uclm.esi.iso2.becas;

import java.util.List;

/**
 * Se lanza cuando un estudiante cumple los requisitos de más de una beca.
 * Extiende IllegalStateException para mantener la decisión D-02.
 */
public class BecaAmbiguaException extends IllegalStateException {

    private final List<TipoBeca> becasEnConflicto;

    public BecaAmbiguaException(List<TipoBeca> becasEnConflicto) {
        super("Ambigüedad detectada: el estudiante cumple requisitos para múltiples becas: " + becasEnConflicto);
        this.becasEnConflicto = List.copyOf(becasEnConflicto);
    }

    public List<TipoBeca> getBecasEnConflicto() {
        return becasEnConflicto;
    }
}
