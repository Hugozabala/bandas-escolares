
import tkinter as tk
from tkinter import messagebox

class Participante:
    def __init__(self, nombre, institucion):
        self.nombre = nombre
        self.institucion = institucion

    def mostrar_info(self):
        return f"{self.nombre} - {self.institucion}"


class BandaEscolar(Participante):
    CATEGORIAS_VALIDAS = ["Primaria", "Básico", "Diversificado"]
    CRITERIOS_VALIDOS = ["ritmo", "uniformidad", "coreografía", "alineación", "puntualidad"]

    def __init__(self, nombre, institucion, categoria):
        super().__init__(nombre, institucion)
        self._categoria = None
        self._puntajes = {}
        self.set_categoria(categoria)

    def set_categoria(self, categoria):
        if categoria not in BandaEscolar.CATEGORIAS_VALIDAS:
            raise ValueError("Categoría inválida. Use: Primaria, Básico o Diversificado.")
        self._categoria = categoria

    def registrar_puntajes(self, puntajes: dict):

        if set(puntajes.keys()) != set(BandaEscolar.CRITERIOS_VALIDOS):
            raise ValueError("Faltan o sobran criterios de evaluación.")

        for criterio, valor in puntajes.items():
            if not (0 <= valor <= 10):
                raise ValueError(f"Puntaje inválido en {criterio}. Debe estar entre 0 y 10.")
        self._puntajes = puntajes


    def total(self):
        return sum(self._puntajes.values()) if self._puntajes \
            else 0


    def promedio(self):
        return self.total / len(self._puntajes) if self._puntajes\
            else 0

    def mostrar_info(self):
        base = super().mostrar_info() + f" | Categoría: {self._categoria}"
        if self._puntajes:
            return base + f" | Total: {self.total}"
        return base


class Concurso:
    def __init__(self, nombre, fecha):
        self.nombre = nombre
        self.fecha = fecha
        self._bandas = {}

    def inscribir_banda(self, banda: BandaEscolar):
        if banda.nombre in self._bandas:
            raise ValueError("Ya existe una banda con este nombre.")
        self._bandas[banda.nombre] = banda

    def registrar_evaluacion(self, nombre_banda, puntajes):
        if nombre_banda not in self._bandas:
            raise ValueError("La banda no está inscrita.")
        self._bandas[nombre_banda].registrar_puntajes(puntajes)

    def listar_bandas(self):
        return [b.mostrar_info() for b in self._bandas.values()]

    def ranking(self):
        return sorted(
            self._bandas.values(),
            key=lambda b: (b.total, b.promedio),
            reverse=True
        )


class ConcursoBandasApp:
    def __init__(self):
        self.concurso = Concurso("Concurso de Bandas - 15 de Septiembre", "2025-09-15")

        self.ventana = tk.Tk()
        self.ventana.title("Concurso de Bandas - Quetzaltenango")
        self.ventana.geometry("600x400")

        self.menu()

        tk.Label(
            self.ventana,
            text="Sistema de Inscripción y Evaluación de Bandas Escolares\nConcurso 14 de Septiembre - Quetzaltenango",
            font=("Arial", 12, "bold"),
            justify="center"
        ).pack(pady=30)

        self.ventana.mainloop()

    def menu(self):
        barra = tk.Menu(self.ventana)
        opciones = tk.Menu(barra, tearoff=0)
        opciones.add_command(label="Inscribir Banda", command=self.inscribir_banda)
        opciones.add_command(label="Registrar Evaluación", command=self.registrar_evaluacion)
        opciones.add_command(label="Listar Bandas", command=self.listar_bandas)
        opciones.add_command(label="Ver Ranking", command=self.ver_ranking)
        opciones.add_separator()
        opciones.add_command(label="Salir", command=self.ventana.quit)
        barra.add_cascade(label="Opciones", menu=opciones)
        self.ventana.config(menu=barra)

    def inscribir_banda(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Inscribir Banda")

        tk.Label(ventana, text="Nombre:").grid(row=0, column=0)
        tk.Label(ventana, text="Institución:").grid(row=1, column=0)
        tk.Label(ventana, text="Categoría:").grid(row=2, column=0)

        nombre = tk.Entry(ventana)
        institucion = tk.Entry(ventana)
        categoria = tk.Entry(ventana)

        nombre.grid(row=0, column=1)
        institucion.grid(row=1, column=1)
        categoria.grid(row=2, column=1)

        def guardar():
            try:
                banda = BandaEscolar(nombre.get(), institucion.get(), categoria.get())
                self.concurso.inscribir_banda(banda)
                messagebox.showinfo("Éxito", "Banda inscrita correctamente.")
                ventana.destroy()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(ventana, text="Inscribir", command=guardar).grid(row=3, columnspan=2)

    def registrar_evaluacion(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Registrar Evaluación")

        tk.Label(ventana, text="Nombre de la Banda:").grid(row=0, column=0)
        nombre = tk.Entry(ventana)
        nombre.grid(row=0, column=1)

        entradas = {}
        fila = 1
        for criterio in BandaEscolar.CRITERIOS_VALIDOS:
            tk.Label(ventana, text=criterio.capitalize() + ":").grid(row=fila, column=0)
            entradas[criterio] = tk.Entry(ventana)
            entradas[criterio].grid(row=fila, column=1)
            fila += 1

        def guardar():
            try:
                puntajes = {c: int(e.get()) for c, e in entradas.items()}
                self.concurso.registrar_evaluacion(nombre.get(), puntajes)
                messagebox.showinfo("Éxito", "Evaluación registrada.")
                ventana.destroy()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(ventana, text="Guardar", command=guardar).grid(row=fila, columnspan=2)

    def listar_bandas(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Listado de Bandas")

        listado = self.concurso.listar_bandas()
        for i, info in enumerate(listado, 1):
            tk.Label(ventana, text=f"{i}. {info}").pack(anchor="w")

    def ver_ranking(self):
        ventana = tk.Toplevel(self.ventana)
        ventana.title("Ranking Final")

        ranking = self.concurso.ranking()
        for i, banda in enumerate(ranking, 1):
            tk.Label(
                ventana,
                text=f"{i}. {banda.nombre} - {banda.institucion} | {banda._categoria} | Total: {banda.total}"
            ).pack(anchor="w")


if __name__ == "__main__":
    ConcursoBandasApp()

