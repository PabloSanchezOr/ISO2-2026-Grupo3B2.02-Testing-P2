package es.uclm.esi.iso2.becas;

public enum TipoBeca {
    EXCELENCIA("Beca de Excelencia (exención total + 1.000 €)"),
    RESIDENCIA("Beca de Residencia (exención total + ayuda alojamiento)"),
    FAMILIA_NUMEROSA("Beca de Familia Numerosa (exención total de tasas)"),
    INCLUSION("Beca de Inclusión (exención total + apoyo tecnológico)"),
    SIN_BECA("Sin beca asignada");

    private final String descripcion;

    TipoBeca(String descripcion) {
        this.descripcion = descripcion;
    }

    public String getDescripcion() {
        return descripcion;
    }
}
