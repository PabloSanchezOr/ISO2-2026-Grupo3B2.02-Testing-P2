package es.uclm.esi.iso2.becas;

public class Main {
    public static void main(String[] args) {
        IBecaService service = new BecaServiceImpl();
        Estudiante ejemplo = new Estudiante(9.0, 22000.0, 15.0, 0.0, 1);
        System.out.println("Resultado: " + service.determinarBeca(ejemplo).getDescripcion());
    }
}
