import tkinter as tk
from tkinter import messagebox, filedialog
import pathlib
from encrypt import encrypt_with_fernet, is_files_encrypt
from decrypt import decrypt_with_fernet
from cryptography.fernet import Fernet

# BASE = pathlib.Path("/home/user/Documents/folder_ransom")
BASE = pathlib.Path.cwd()

def encrypt():
    
    key = Fernet.generate_key()
    encrypt_with_fernet(BASE, key)
    keygen_variable.set(key)
    
    messagebox.showinfo("Éxito", "¡Archivos Encriptados!")
    boton_enc.config(state="disabled")
    
def load_key():
    file_path = filedialog.askopenfilename(
        initialdir=BASE,
        title="Seleccione Key",
        filetypes=(("Key files", "*.key"), ("Key Files", "*.*"))
    )
    
    if file_path:
        print(f"select file: {file_path}")
        try:
            with open(file_path, 'r') as file:
                content = file.read()
                keyload_variable.set(bytes(content, "utf-8"))
        except Exception as e:
            print(f"Error reading file: {e}")
    else:
        print("No file selected.")
    
def decrypt():
    """Función que verifica las credenciales de inicio de sesión."""
    contrasena = entrada_contrasena.get()
    key = bytes(contrasena, 'utf-8')
    
    status = decrypt_with_fernet(BASE, key=key)
    
    # Simulación de credenciales válidas
    if status:
        messagebox.showinfo("Éxito", "¡Archivos desencriptados!")
        # Puedes añadir aquí la lógica para abrir otra ventana o ejecutar otra función
    else:
        messagebox.showerror("Error", "Llave Invalida.")
        
    keygen_variable.set("")    
    keyload_variable.set("")
    boton_enc.config(state="normal")
    
window = tk.Tk()
x_ventana = int(window.winfo_screenwidth() / 2 - 500 / 2)
y_ventana = int(window.winfo_screenheight() / 2 - 170 / 2)
position = f"500x170+{x_ventana}+{y_ventana}"
window.title("Encryp/Decrypt")
# window.geometry("500x170")
window.geometry(position)

window.resizable(False, False)

keygen_variable = tk.StringVar()
keyload_variable = tk.StringVar()

# Crear un Frame para contener los widgets y centrarlo
frame = tk.Frame(window, padx=10, pady=10)
frame.pack(expand=True)    
    
myfont = ("Arial", 12, "normal")

# Etiquetas (Labels) y campos de entrada (Entry) para usuario y contraseña
boton_enc = tk.Button(frame, text="Encrypt", font=myfont, command=encrypt, state=is_files_encrypt(BASE), width=7)
boton_enc.grid(row=0, column=0)

entrada_keygen = tk.Entry(frame, state="readonly", width=40, font=myfont, textvariable=keygen_variable)
entrada_keygen.grid(row=0, column=1, padx=10, pady=10, ipadx=2, ipady=2)

boton_key = tk.Button(frame, text="Key", font=myfont, command=load_key, width=7)
boton_key.grid(row=1, column=0) # Alinea a la derecha (este)

entrada_contrasena = tk.Entry(frame, width=40, font=myfont, textvariable=keyload_variable) # Oculta los caracteres de la contraseña
entrada_contrasena.grid(row=1, column=1, padx=10, pady=10, ipadx=2, ipady=2)

# Botón de inicio de sesión
boton_dec = tk.Button(frame, text="Decrypt", command=decrypt, font=myfont)
boton_dec.grid(row=2, column=0, columnspan=2, pady=10)

window.mainloop()