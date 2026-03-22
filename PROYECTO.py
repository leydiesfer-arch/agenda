import tkinter as tk
from tkinter import ttk, messagebox



def add_task():

    fecha, hora, info = e_fecha.get(), e_hora.get(), e_desc.get()

    if info.strip():
        tabla.insert("", "end", values=(fecha, hora, info))
        e_desc.delete(0, tk.END)
    else:
        messagebox.showwarning("error", "Olviaste la descripción")


def delete_task():
    item = tabla.selection()
    if item:
        if messagebox.askyesno("Confirmar", "¿Deseas borrar este evento?"):
            tabla.delete(item)
    else:
        messagebox.showwarning("Advertencia", "Selecciona primero algo")



app = tk.Tk()
app.title("Mi Agenda")
app.geometry("520x420")


form = tk.LabelFrame(app, text=" Detalles ", padx=10, pady=10)
form.pack(pady=10, padx=10, fill="x")

tk.Label(form, text="Fecha:").grid(row=0, column=0)
e_fecha = tk.Entry(form, width=12)
e_fecha.insert(0, "22/03/2026")
e_fecha.grid(row=0, column=1)

tk.Label(form, text="Hora:").grid(row=0, column=2, padx=5)
e_hora = tk.Entry(form, width=8)
e_hora.insert(0, "12:00")
e_hora.grid(row=0, column=3)

tk.Label(form, text="Tarea:").grid(row=1, column=0, pady=10)
e_desc = tk.Entry(form, width=40)
e_desc.grid(row=1, column=1, columnspan=3)


tabla = ttk.Treeview(app, columns=("f", "h", "d"), show="headings", height=8)
tabla.heading("f", text="Fecha")
tabla.heading("h", text="Hora")
tabla.heading("d", text="Descripción")
tabla.column("f", width=90, anchor="center")
tabla.column("h", width=70, anchor="center")
tabla.column("d", width=250)
tabla.pack(padx=10, fill="both", expand=True)


btns = tk.Frame(app, pady=15)
btns.pack()

tk.Button(btns, text="Añadir", bg="seagreen", fg="white", width=12, command=add_task).pack(side="left", padx=5)
tk.Button(btns, text="Borrar", bg="indianred", fg="white", width=12, command=delete_task).pack(side="left", padx=5)
tk.Button(btns, text="Cerrar", command=app.destroy).pack(side="left", padx=5)

app.mainloop()