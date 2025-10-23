import tkinter as tk
from tkinter import messagebox
import random

# Clase principal del juego del ahorcado
class JuegoAhorcado:
    def __init__(self, root):
        # Configuración inicial de la ventana principal
        self.root = root
        self.root.title("Juego del Ahorcado")  # Título de la ventana
        self.root.geometry("600x700")  # Tamaño de la ventana (ancho x alto)
        self.root.configure(bg="#0a192f")  # Color de fondo azul oscuro
        
        # Diccionario con palabras y sus pistas correspondientes
        self.palabras_pistas = {
            "PYTHON": "Lenguaje de programación popular",
            "COMPUTADORA": "Máquina electrónica para procesar datos",
            "ELEFANTE": "Mamífero grande con trompa",
            "GUITARRA": "Instrumento musical de cuerdas",
            "DINOSAURIO": "Reptil prehistórico extinto",
            "ASTRONAUTA": "Persona que viaja al espacio",
            "CHOCOLATE": "Dulce hecho de cacao",
            "MARIPOSA": "Insecto con alas coloridas",
            "VOLCAN": "Montaña que expulsa lava",
            "BIBLIOTECA": "Lugar con muchos libros",
            "TELESCOPIO": "Instrumento para ver objetos lejanos",
            "REFRIGERADOR": "Electrodoméstico que enfría alimentos"
        }
        
        # Variables del estado del juego
        self.palabra = ""  # Palabra actual a adivinar
        self.pista = ""  # Pista de la palabra actual
        self.letras_adivinadas = []  # Lista de letras que el jugador ha usado
        self.intentos = 6  # Número de intentos restantes (vidas)
        self.pistas_usadas = 0  # Contador de pistas usadas
        self.max_pistas = 2  # Máximo de pistas permitidas por juego
        
        # Crear todos los elementos visuales de la interfaz
        self.crear_interfaz()
        # Iniciar un nuevo juego
        self.nuevo_juego()
    
    def crear_interfaz(self):
        # TÍTULO DEL JUEGO
        titulo = tk.Label(self.root, text="🎮 JUEGO DEL AHORCADO 🎮", 
                         font=("Arial", 26, "bold"), bg="#0a192f", fg="#64ffda")
        titulo.pack(pady=20)  # Coloca el título con 20 píxeles de espacio vertical
        
        # CANVAS: Área de dibujo para el ahorcado
        self.canvas = tk.Canvas(self.root, width=200, height=250, bg="#172a45", 
                               highlightthickness=3, highlightbackground="#64ffda")
        self.canvas.pack(pady=10)  # 10 píxeles de espacio vertical
        
        # LABEL: Muestra los intentos restantes
        self.label_intentos = tk.Label(self.root, text=f"Intentos restantes: {self.intentos}", 
                                      font=("Arial", 15, "bold"), bg="#0a192f", fg="#ff6b9d")
        self.label_intentos.pack(pady=5)
        
        # LABEL: Muestra la palabra con letras adivinadas y guiones bajos
        self.label_palabra = tk.Label(self.root, text="", font=("Arial", 32, "bold"), 
                                     bg="#0a192f", fg="#ffd93d")
        self.label_palabra.pack(pady=20)
        
        # FRAME: Contenedor para la pista y botón de pista
        frame_pista = tk.Frame(self.root, bg="#0a192f")
        frame_pista.pack(pady=10)
        
        # LABEL: Muestra el texto de la pista cuando se usa
        self.label_pista = tk.Label(frame_pista, text="", font=("Arial", 13), 
                                   bg="#0a192f", fg="#c792ea", wraplength=500)
        self.label_pista.pack(side=tk.LEFT, padx=5)
        
        # BOTÓN: Para usar las pistas disponibles
        self.btn_pista = tk.Button(frame_pista, text="💡 Usar Pista", 
                                   command=self.mostrar_pista,  # Función que se ejecuta al hacer clic
                                   font=("Arial", 11, "bold"),
                                   bg="#c792ea", fg="#0a192f", cursor="hand2", 
                                   activebackground="#d4b0f7", padx=15, pady=8)
        self.btn_pista.pack(side=tk.LEFT, padx=5)
        
        # LABEL: Muestra las letras que ya has usado
        self.label_letras = tk.Label(self.root, text="Letras usadas: ", 
                                    font=("Arial", 12), bg="#0a192f", fg="#8892b0")
        self.label_letras.pack(pady=5)
        
        # FRAME: Contenedor para la entrada de letras
        frame_entrada = tk.Frame(self.root, bg="#0a192f")
        frame_entrada.pack(pady=15)
        
        # LABEL: Instrucción para el jugador
        tk.Label(frame_entrada, text="Ingresa una letra:", font=("Arial", 13, "bold"), 
                bg="#0a192f", fg="#ccd6f6").pack(side=tk.LEFT, padx=5)
        
        # ENTRY: Campo de texto donde el jugador escribe la letra
        self.entrada_letra = tk.Entry(frame_entrada, font=("Arial", 16, "bold"), width=5, 
                                     justify="center", bg="#172a45", fg="#64ffda",
                                     insertbackground="#64ffda", borderwidth=2, relief="solid")
        self.entrada_letra.pack(side=tk.LEFT, padx=5)
        # Al presionar Enter, ejecuta la función adivinar_letra
        self.entrada_letra.bind('<Return>', lambda e: self.adivinar_letra())
        
        # BOTÓN: Para adivinar la letra ingresada
        btn_adivinar = tk.Button(frame_entrada, text="✓ Adivinar", 
                                command=self.adivinar_letra,  # Función que verifica la letra
                                font=("Arial", 12, "bold"),
                                bg="#64ffda", fg="#0a192f", cursor="hand2",
                                activebackground="#80ffea", padx=15, pady=5)
        btn_adivinar.pack(side=tk.LEFT, padx=5)
        
        # BOTÓN: Para iniciar un nuevo juego
        btn_nuevo = tk.Button(self.root, text="🔄 Nuevo Juego", 
                             command=self.nuevo_juego,  # Reinicia el juego
                             font=("Arial", 13, "bold"),
                             bg="#ffd93d", fg="#0a192f", cursor="hand2", 
                             activebackground="#ffe066", padx=25, pady=8)
        btn_nuevo.pack(pady=15)
        
    def nuevo_juego(self):
        # Selecciona una palabra al azar del diccionario
        self.palabra = random.choice(list(self.palabras_pistas.keys()))
        # Obtiene la pista correspondiente a la palabra
        self.pista = self.palabras_pistas[self.palabra]
        # Reinicia la lista de letras adivinadas (vacía)
        self.letras_adivinadas = []
        # Reinicia los intentos a 6
        self.intentos = 6
        # Reinicia el contador de pistas usadas
        self.pistas_usadas = 0
        
        # Actualiza todos los elementos visuales
        self.actualizar_pantalla()
        # Dibuja la estructura del ahorcado (sin el muñeco)
        self.dibujar_ahorcado()
        # Limpia el campo de entrada de texto
        self.entrada_letra.delete(0, tk.END)
        # Coloca el cursor en el campo de entrada
        self.entrada_letra.focus()
        # Limpia el texto de la pista
        self.label_pista.config(text="")
        # Reactiva el botón de pista
        self.btn_pista.config(state=tk.NORMAL)
        
    def mostrar_pista(self):
        # Verifica si aún quedan pistas disponibles
        if self.pistas_usadas < self.max_pistas:
            self.pistas_usadas += 1  # Incrementa el contador de pistas usadas
            
            # Primera pista: Muestra la descripción de la palabra
            if self.pistas_usadas == 1:
                self.label_pista.config(text=f"Pista: {self.pista}")
            # Segunda pista: Revela una letra automáticamente
            elif self.pistas_usadas == 2:
                # Crea una lista con las letras que aún no han sido adivinadas
                letras_faltantes = [l for l in self.palabra if l not in self.letras_adivinadas]
                # Si hay letras sin adivinar
                if letras_faltantes:
                    # Elige una letra al azar de las faltantes
                    letra_revelada = random.choice(letras_faltantes)
                    # Agrega esa letra a las letras adivinadas
                    self.letras_adivinadas.append(letra_revelada)
                    # Muestra la letra revelada en el label de pista
                    self.label_pista.config(text=f"Pista: {self.pista}\n¡Letra revelada: {letra_revelada}!")
                    # Actualiza la pantalla para mostrar la nueva letra
                    self.actualizar_pantalla()
            
            # Si ya se usaron todas las pistas, desactiva el botón
            if self.pistas_usadas >= self.max_pistas:
                self.btn_pista.config(state=tk.DISABLED)
        
    def adivinar_letra(self):
        # Obtiene el texto del campo de entrada y lo convierte a mayúscula
        letra = self.entrada_letra.get().upper()
        # Limpia el campo de entrada
        self.entrada_letra.delete(0, tk.END)
        
        # Verifica que sea exactamente una letra (no número ni símbolo)
        if len(letra) != 1 or not letra.isalpha():
            messagebox.showwarning("Advertencia", "Por favor ingresa solo una letra")
            return  # Sale de la función sin hacer nada más
        
        # Verifica si la letra ya fue usada anteriormente
        if letra in self.letras_adivinadas:
            messagebox.showinfo("Información", "Ya has usado esta letra")
            return  # Sale de la función sin hacer nada más
        
        # Agrega la letra a la lista de letras adivinadas
        self.letras_adivinadas.append(letra)
        
        # Si la letra NO está en la palabra
        if letra not in self.palabra:
            self.intentos -= 1  # Resta un intento
            self.dibujar_ahorcado()  # Dibuja una parte más del muñeco
        
        # Actualiza todos los elementos visuales
        self.actualizar_pantalla()
        # Verifica si el jugador ganó o perdió
        self.verificar_juego()
        
    def actualizar_pantalla(self):
        # Variable para construir la palabra mostrada en pantalla
        palabra_mostrada = ""
        # Recorre cada letra de la palabra
        for letra in self.palabra:
            # Si la letra ya fue adivinada, la muestra
            if letra in self.letras_adivinadas:
                palabra_mostrada += letra + " "
            # Si no ha sido adivinada, muestra un guion bajo
            else:
                palabra_mostrada += "_ "
        
        # Actualiza el label con la palabra (con letras y guiones)
        self.label_palabra.config(text=palabra_mostrada)
        # Actualiza el contador de intentos restantes
        self.label_intentos.config(text=f"Intentos restantes: {self.intentos}")
        # Actualiza la lista de letras usadas (ordenada alfabéticamente)
        self.label_letras.config(text=f"Letras usadas: {', '.join(sorted(self.letras_adivinadas))}")
        
    def verificar_juego(self):
        # Verifica si todas las letras de la palabra han sido adivinadas
        if all(letra in self.letras_adivinadas for letra in self.palabra):
            # Muestra mensaje de victoria
            messagebox.showinfo("¡GANASTE! 🎉", f"¡Felicidades! La palabra era: {self.palabra}")
            # Inicia un nuevo juego automáticamente
            self.nuevo_juego()
        # Verifica si se acabaron los intentos
        elif self.intentos == 0:
            # Muestra mensaje de derrota
            messagebox.showinfo("PERDISTE 😢", f"La palabra era: {self.palabra}")
            # Inicia un nuevo juego automáticamente
            self.nuevo_juego()
    
    def dibujar_ahorcado(self):
        # Borra todo lo dibujado anteriormente en el canvas
        self.canvas.delete("all")
        
        # ESTRUCTURA FIJA (siempre visible):
        # Base horizontal
        self.canvas.create_line(10, 240, 150, 240, width=4, fill="#64ffda")
        # Poste vertical
        self.canvas.create_line(50, 240, 50, 20, width=4, fill="#64ffda")
        # Poste horizontal superior
        self.canvas.create_line(50, 20, 130, 20, width=4, fill="#64ffda")
        # Cuerda
        self.canvas.create_line(130, 20, 130, 50, width=3, fill="#ffd93d")
        
        # PARTES DEL MUÑECO (según los intentos restantes):
        # Con 5 intentos o menos: dibuja la cabeza
        if self.intentos <= 5:
            self.canvas.create_oval(115, 50, 145, 80, width=3, outline="#ff6b9d")
        # Con 4 intentos o menos: dibuja el cuerpo
        if self.intentos <= 4:
            self.canvas.create_line(130, 80, 130, 140, width=3, fill="#ff6b9d")
        # Con 3 intentos o menos: dibuja el brazo izquierdo
        if self.intentos <= 3:
            self.canvas.create_line(130, 100, 110, 120, width=3, fill="#ff6b9d")
        # Con 2 intentos o menos: dibuja el brazo derecho
        if self.intentos <= 2:
            self.canvas.create_line(130, 100, 150, 120, width=3, fill="#ff6b9d")
        # Con 1 intento o menos: dibuja la pierna izquierda
        if self.intentos <= 1:
            self.canvas.create_line(130, 140, 110, 170, width=3, fill="#ff6b9d")
        # Con 0 intentos: dibuja la pierna derecha y ojos X (perdiste)
        if self.intentos == 0:
            # Pierna derecha
            self.canvas.create_line(130, 140, 150, 170, width=3, fill="#ff6b9d")
            # Ojos en X (indican que perdiste)
            self.canvas.create_line(120, 60, 125, 65, width=3, fill="#ff0000")
            self.canvas.create_line(125, 60, 120, 65, width=3, fill="#ff0000")
            self.canvas.create_line(135, 60, 140, 65, width=3, fill="#ff0000")
            self.canvas.create_line(140, 60, 135, 65, width=3, fill="#ff0000")

# Punto de entrada del programa
if __name__ == "__main__":
    root = tk.Tk()  # Crea la ventana principal
    juego = JuegoAhorcado(root)  # Crea una instancia del juego
    root.mainloop()  # Mantiene la ventana abierta y esperando interacciones