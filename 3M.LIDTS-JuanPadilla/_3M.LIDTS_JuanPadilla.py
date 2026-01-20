from cProfile import label
import tkinter as tk

def main():
    ventana = tk.Tk()
    ventana.title("Activida 01 - Programacion Avanzada")
    ventana.geometry("400x300")
    label = tk.Label(ventana, text="Hola Mundo") #agregue un poquito mas de mi parte con el simple "Hola Mundo"
    label.pack(pady=20)
    ventana.mainloop()

if __name__== "__main__":
        main()