import tkinter as tk
from tkinter import messagebox


class InsercionApp:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Método de Inserción - Registro de Listas")
        self.ventana.geometry("950x750")
        self.ventana.configure(bg="#17122B")

        self.registros = []
        self.registro_actual = None
        self.animacion = False

        self.crear_interfaz()

    def crear_interfaz(self):

        titulo = tk.Label(
            self.ventana,
            text="ORDENAMIENTO POR INSERCIÓN",
            font=("Arial", 22, "bold"),
            bg="#17122B",
            fg="white"
        )
        titulo.pack(pady=15)

        # Entrada de números
        tk.Label(
            self.ventana,
            text="INGRESA LOS NÚMEROS SEPARADOS POR COMAS:",
            font=("Arial", 11, "bold"),
            bg="#17122B",
            fg="white"
        ).pack()

        self.entrada = tk.Entry(
            self.ventana,
            font=("Arial", 14),
            justify="center",
            width=35
        )
        self.entrada.pack(pady=10)

        # Botón cargar
        tk.Button(
            self.ventana,
            text="CARGAR LISTA",
            bg="#00E5FF",
            fg="black",
            font=("Arial", 11, "bold"),
            command=self.cargar_lista
        ).pack(pady=5)

        # Historial
        tk.Label(
            self.ventana,
            text="REGISTRO DE LISTAS",
            font=("Arial", 14, "bold"),
            bg="#17122B",
            fg="white"
        ).pack(pady=8)

        self.lista_registros = tk.Listbox(
            self.ventana,
            font=("Arial", 11),
            width=75,
            height=7,
            bg="#29213F",
            fg="white",
            selectbackground="#8E44AD"
        )
        self.lista_registros.pack(pady=5)

        self.lista_registros.bind(
            "<<ListboxSelect>>",
            self.seleccionar_registro
        )

        # Paneles de listas
        paneles = tk.Frame(self.ventana, bg="#17122B")
        paneles.pack(pady=20)

        panel_original = tk.Frame(paneles, bg="#29213F", padx=20, pady=20)
        panel_original.grid(row=0, column=0, padx=15)

        panel_proceso = tk.Frame(paneles, bg="#29213F", padx=20, pady=20)
        panel_proceso.grid(row=0, column=1, padx=15)

        tk.Label(
            panel_original,
            text="LISTA ORIGINAL",
            font=("Arial", 13, "bold"),
            bg="#29213F",
            fg="#00E5FF"
        ).pack()

        self.texto_original = tk.Label(
            panel_original,
            text="Esperando lista...",
            font=("Arial", 16, "bold"),
            bg="#29213F",
            fg="white",
            wraplength=300
        )
        self.texto_original.pack(pady=20)

        tk.Label(
            panel_proceso,
            text="LISTA EN PROCESO",
            font=("Arial", 13, "bold"),
            bg="#29213F",
            fg="#39FF14"
        ).pack()

        self.texto_proceso = tk.Label(
            panel_proceso,
            text="Esperando ordenamiento...",
            font=("Arial", 16, "bold"),
            bg="#29213F",
            fg="white",
            wraplength=300
        )
        self.texto_proceso.pack(pady=20)

        # Estado
        self.estado = tk.Label(
            self.ventana,
            text="Estado: esperando una lista",
            font=("Arial", 12, "bold"),
            bg="#17122B",
            fg="white"
        )
        self.estado.pack(pady=15)

        # Resultado
        self.resultado = tk.Label(
            self.ventana,
            text="RESULTADO: ---",
            font=("Arial", 16, "bold"),
            bg="#17122B",
            fg="#39FF14"
        )
        self.resultado.pack(pady=10)

        # Botones
        botones = tk.Frame(self.ventana, bg="#17122B")
        botones.pack(pady=20)

        tk.Button(
            botones,
            text="EJECUTAR",
            bg="#39FF14",
            fg="black",
            font=("Arial", 11, "bold"),
            width=15,
            command=self.ejecutar
        ).grid(row=0, column=0, padx=7)

        tk.Button(
            botones,
            text="SIGUIENTE PASO",
            bg="#FF00FF",
            fg="white",
            font=("Arial", 11, "bold"),
            width=15,
            command=self.siguiente_paso
        ).grid(row=0, column=1, padx=7)

        tk.Button(
            botones,
            text="REINICIAR",
            bg="#FF1744",
            fg="white",
            font=("Arial", 11, "bold"),
            width=15,
            command=self.reiniciar
        ).grid(row=0, column=2, padx=7)

    # Crear los pasos del método de inserción
    def ordenar_pasos(self, numeros):

        lista = numeros.copy()
        pasos = []

        for i in range(1, len(lista)):
            clave = lista[i]
            j = i - 1

            while j >= 0 and lista[j] > clave:
                lista[j + 1] = lista[j]
                j -= 1

            lista[j + 1] = clave
            pasos.append(lista.copy())

        return pasos

    # Cargar una nueva lista
    def cargar_lista(self):

        if self.animacion:
            return

        texto = self.entrada.get().strip()

        if not texto:
            messagebox.showwarning(
                "Aviso",
                "Ingresa algunos números."
            )
            return

        try:
            numeros = [int(n.strip()) for n in texto.split(",")]
        except ValueError:
            messagebox.showerror(
                "Error",
                "Escribe solamente números enteros separados por comas."
            )
            return

        registro = {
            "original": numeros.copy(),
            "pasos": self.ordenar_pasos(numeros),
            "paso_actual": 0,
            "terminado": False
        }

        self.registros.append(registro)

        numero = len(self.registros)

        self.lista_registros.insert(
            tk.END,
            f"Registro {numero}: {numeros} - Pendiente"
        )

        self.lista_registros.selection_clear(0, tk.END)
        self.lista_registros.selection_set(numero - 1)
        self.lista_registros.activate(numero - 1)

        self.registro_actual = numero - 1
        self.mostrar_registro()

        self.entrada.delete(0, tk.END)

    # Seleccionar un registro del historial
    def seleccionar_registro(self, evento=None):

        if self.animacion:
            return

        seleccion = self.lista_registros.curselection()

        if not seleccion:
            return

        self.registro_actual = seleccion[0]
        self.mostrar_registro()

    # Mostrar los datos del registro seleccionado
    def mostrar_registro(self):

        if self.registro_actual is None:
            return

        registro = self.registros[self.registro_actual]

        self.texto_original.config(
            text=str(registro["original"])
        )

        paso = registro["paso_actual"]

        if paso == 0:
            actual = registro["original"]
        else:
            actual = registro["pasos"][paso - 1]

        self.texto_proceso.config(text=str(actual))

        if registro["terminado"]:
            self.estado.config(text="Estado: ordenamiento terminado")
            self.resultado.config(
                text=f"RESULTADO: {actual}"
            )
        else:
            self.estado.config(
                text=f"Estado: paso {paso} de {len(registro['pasos'])}"
            )
            self.resultado.config(text="RESULTADO: En proceso")

    # Actualizar el nombre del registro
    def actualizar_historial(self, indice):

        registro = self.registros[indice]

        estado = "Ordenado" if registro["terminado"] else "Pendiente"

        texto = (
            f"Registro {indice + 1}: "
            f"{registro['original']} - {estado}"
        )

        self.lista_registros.delete(indice)
        self.lista_registros.insert(indice, texto)

    # Avanzar un paso
    def siguiente_paso(self):

        if self.registro_actual is None:
            messagebox.showwarning(
                "Aviso",
                "Primero carga una lista."
            )
            return

        registro = self.registros[self.registro_actual]

        if registro["terminado"]:
            return

        if not registro["pasos"]:
            registro["terminado"] = True
        else:
            registro["paso_actual"] += 1

            if registro["paso_actual"] >= len(registro["pasos"]):
                registro["terminado"] = True

        self.mostrar_registro()
        self.actualizar_historial(self.registro_actual)

    # Ejecutar todos los pasos
    def ejecutar(self):

        if self.registro_actual is None:
            messagebox.showwarning(
                "Aviso",
                "Primero carga una lista."
            )
            return

        registro = self.registros[self.registro_actual]

        if registro["terminado"]:
            return

        if not registro["pasos"]:
            registro["terminado"] = True
            self.mostrar_registro()
            self.actualizar_historial(self.registro_actual)
            return

        self.animacion = True
        self.animar_paso()

    def animar_paso(self):

        registro = self.registros[self.registro_actual]

        if registro["paso_actual"] < len(registro["pasos"]):

            registro["paso_actual"] += 1
            self.mostrar_registro()

            self.ventana.after(900, self.animar_paso)

        else:
            registro["terminado"] = True
            self.animacion = False

            self.mostrar_registro()
            self.actualizar_historial(self.registro_actual)

    # Reiniciar el registro seleccionado
    def reiniciar(self):

        if self.registro_actual is None:
            messagebox.showwarning(
                "Aviso",
                "Selecciona un registro primero."
            )
            return

        if self.animacion:
            return

        registro = self.registros[self.registro_actual]

        registro["paso_actual"] = 0
        registro["terminado"] = False

        self.mostrar_registro()
        self.actualizar_historial(self.registro_actual)


# Ejecutar programa
if __name__ == "__main__":
    ventana = tk.Tk()
    app = InsercionApp(ventana)
    ventana.mainloop()