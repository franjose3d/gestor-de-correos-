"""
Gmail Manager - Gestor de Cuentas de Gmail
Aplicación de escritorio para gestionar múltiples cuentas de Gmail
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import webbrowser
import urllib.parse
import sys
from pathlib import Path
from PIL import Image, ImageTk
from storage import Storage


class GmailManagerApp:
    """Aplicación principal de Gmail Manager"""
    
    def __init__(self, root):
        """
        Inicializa la aplicación
        
        Args:
            root: Ventana raíz de Tkinter
        """
        self.root = root
        self.root.title("Gmail Manager · MMDevs")
        self.root.geometry("600x490")
        self.root.resizable(True, True)

        # Inicializar storage y cargar cuentas
        self.storage = Storage()
        self.accounts = self.storage.load_accounts()

        # Cargar logo y establecer icono de ventana/barra de tareas
        self.logo_img = self._load_logo()
        if self.logo_img:
            self.root.iconphoto(True, self.logo_img)

        # Configurar estilo
        self.setup_style()

        # Crear interfaz
        self.create_widgets()
        
        # Centrar ventana
        self.center_window()
    
    def _resource_path(self, filename):
        """Ruta del recurso: funciona tanto en .py como en .exe compilado"""
        try:
            base = Path(sys._MEIPASS)
        except AttributeError:
            base = Path(__file__).parent
        return base / filename

    def _load_logo(self):
        """Carga el logo de MMDevs como PhotoImage de Tkinter"""
        try:
            img = Image.open(str(self._resource_path('icon.ico')))
            img = img.resize((64, 64), Image.LANCZOS)
            return ImageTk.PhotoImage(img)
        except Exception:
            return None

    def setup_style(self):
        """Configura el estilo visual de la aplicación"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar colores
        style.configure('TButton', 
                       padding=10, 
                       font=('Segoe UI', 10))
        style.configure('Title.TLabel', 
                       font=('Segoe UI', 14, 'bold'))
    
    def create_widgets(self):
        """Crea todos los widgets de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Cabecera: logo MMDevs + título
        header_frame = ttk.Frame(main_frame)
        header_frame.grid(row=0, column=0, pady=(0, 10), sticky=(tk.W, tk.E))
        header_frame.columnconfigure(1, weight=1)
        header_frame.rowconfigure(0, weight=1)
        header_frame.rowconfigure(1, weight=1)

        if self.logo_img:
            logo_label = ttk.Label(header_frame, image=self.logo_img)
            logo_label.grid(row=0, column=0, rowspan=2, padx=(0, 12), sticky=(tk.N, tk.S))
            logo_label.configure(anchor=tk.CENTER)

        title_label = ttk.Label(header_frame,
                               text="Gmail Manager",
                               style='Title.TLabel')
        title_label.grid(row=0, column=1, sticky=(tk.W, tk.S), pady=(4, 0))

        brand_label = ttk.Label(header_frame,
                               text="Gestor de Cuentas · by MMDevs",
                               font=('Segoe UI', 9),
                               foreground='#5B8DEF')
        brand_label.grid(row=1, column=1, sticky=(tk.W, tk.N))
        
        # Frame para la lista
        list_frame = ttk.LabelFrame(main_frame, 
                                    text="Cuentas Guardadas", 
                                    padding="5")
        list_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Listbox con scrollbar
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        self.listbox = tk.Listbox(list_frame, 
                                  yscrollcommand=scrollbar.set,
                                  font=('Segoe UI', 10),
                                  selectmode=tk.SINGLE,
                                  height=10)
        self.listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.config(command=self.listbox.yview)

        # Atajos de teclado y doble clic
        self.listbox.bind('<Double-Button-1>', lambda e: self.open_selected_account())
        self.listbox.bind('<Return>', lambda e: self.open_selected_account())
        self.listbox.bind('<Delete>', lambda e: self.delete_account())
        self.root.bind('<Control-n>', lambda e: self.add_account())
        
        # Frame para botones
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, sticky=(tk.W, tk.E))
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        button_frame.columnconfigure(2, weight=1)

        # Botones principales
        open_all_btn = ttk.Button(button_frame,
                                  text="📧 Abrir Todos los Correos",
                                  command=self.open_all_accounts)
        open_all_btn.grid(row=0, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=2)

        add_btn = ttk.Button(button_frame,
                            text="➕ Insertar Nuevo Correo  (Ctrl+N)",
                            command=self.add_account)
        add_btn.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=2)

        open_selected_btn = ttk.Button(button_frame,
                                      text="🌐 Abrir",
                                      command=self.open_selected_account)
        open_selected_btn.grid(row=2, column=0, sticky=(tk.W, tk.E), padx=(0, 1), pady=2)

        edit_btn = ttk.Button(button_frame,
                             text="✏️ Editar",
                             command=self.edit_account)
        edit_btn.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=1, pady=2)

        delete_btn = ttk.Button(button_frame,
                               text="🗑️ Eliminar",
                               command=self.delete_account)
        delete_btn.grid(row=2, column=2, sticky=(tk.W, tk.E), padx=(1, 0), pady=2)
        
        # Label de estado
        self.status_label = ttk.Label(main_frame,
                                     text=f"Total: {len(self.accounts)} cuentas",
                                     font=('Segoe UI', 9))
        self.status_label.grid(row=3, column=0, pady=(5, 0), sticky=tk.W)

        hint_label = ttk.Label(main_frame,
                              text="Doble clic o Enter para abrir · Supr para eliminar",
                              font=('Segoe UI', 8),
                              foreground='gray')
        hint_label.grid(row=4, column=0, pady=(1, 0), sticky=tk.W)

        # Separador
        ttk.Separator(main_frame, orient='horizontal').grid(
            row=5, column=0, sticky=(tk.W, tk.E), pady=(8, 4))

        # Footer MMDevs
        footer_frame = ttk.Frame(main_frame)
        footer_frame.grid(row=6, column=0, sticky=tk.W, pady=(0, 2))

        ttk.Label(footer_frame,
                 text="Creado por MMDevs · ",
                 font=('Segoe UI', 8),
                 foreground='#888888').grid(row=0, column=0)

        web_label = ttk.Label(footer_frame,
                             text="mmdevs.es",
                             font=('Segoe UI', 8, 'underline'),
                             foreground='#4A90D9',
                             cursor='hand2')
        web_label.grid(row=0, column=1)
        web_label.bind('<Button-1>', lambda e: webbrowser.open('https://mmdevs.es'))

        # Cargar cuentas en la lista
        self.refresh_list()
    
    def center_window(self):
        """Centra la ventana en la pantalla"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def refresh_list(self):
        """Refresca la lista de cuentas en el Listbox"""
        self.listbox.delete(0, tk.END)
        for email in self.accounts:
            self.listbox.insert(tk.END, email)
        self.status_label.config(text=f"Total: {len(self.accounts)} cuentas")
    
    def open_gmail(self, email):
        """
        Abre Gmail en el navegador con la cuenta especificada
        
        Args:
            email: Dirección de email a abrir
        """
        # Usar AccountChooser de Google para forzar la cuenta correcta
        gmail_url = (
            f"https://accounts.google.com/AccountChooser"
            f"?Email={urllib.parse.quote(email, safe='')}"
            f"&continue={urllib.parse.quote('https://mail.google.com/mail/', safe='')}"
        )
        webbrowser.open(gmail_url)
    
    def open_all_accounts(self):
        """Abre todas las cuentas guardadas en ventanas separadas del navegador"""
        if not self.accounts:
            messagebox.showinfo("Sin cuentas", 
                              "No hay cuentas de correo guardadas")
            return
        
        for email in self.accounts:
            self.open_gmail(email)
        
        messagebox.showinfo("Éxito", 
                          f"Se abrieron {len(self.accounts)} cuentas de Gmail")
    
    def add_account(self):
        """Añade una nueva cuenta de email"""
        email = simpledialog.askstring("Añadir Cuenta de Gmail", 
                                      "Introduce el email:",
                                      parent=self.root)
        
        if email and email.strip():
            email = email.strip()

            # Validar formato básico de email
            if '@' not in email or '.' not in email.split('@')[-1]:
                messagebox.showwarning("Email inválido",
                                      "Por favor, introduce un email válido (ej: nombre@gmail.com)")
                return

            # Verificar si ya existe
            if email in self.accounts:
                messagebox.showwarning("Cuenta existente", 
                                     "Esta cuenta ya está en la lista")
                return
            
            # Añadir a la lista
            self.accounts.append(email)
            
            # Guardar en disco
            if self.storage.save_accounts(self.accounts):
                self.refresh_list()
                messagebox.showinfo("Éxito", 
                                  "Cuenta añadida correctamente")
            else:
                messagebox.showerror("Error", 
                                   "No se pudo guardar la cuenta")
                self.accounts.pop()  # Revertir cambio
    
    def edit_account(self):
        """Edita la cuenta seleccionada"""
        selection = self.listbox.curselection()

        if not selection:
            messagebox.showinfo("Selecciona una cuenta",
                              "Por favor, selecciona una cuenta de la lista")
            return

        index = selection[0]
        old_email = self.accounts[index]

        new_email = simpledialog.askstring("Editar Cuenta",
                                          "Modifica el email:",
                                          initialvalue=old_email,
                                          parent=self.root)

        if new_email and new_email.strip():
            new_email = new_email.strip()

            if '@' not in new_email or '.' not in new_email.split('@')[-1]:
                messagebox.showwarning("Email inválido",
                                      "Por favor, introduce un email válido")
                return

            if new_email != old_email and new_email in self.accounts:
                messagebox.showwarning("Cuenta existente",
                                     "Esta cuenta ya está en la lista")
                return

            self.accounts[index] = new_email

            if self.storage.save_accounts(self.accounts):
                self.refresh_list()
                self.listbox.selection_set(index)
            else:
                messagebox.showerror("Error", "No se pudo guardar el cambio")
                self.accounts[index] = old_email

    def open_selected_account(self):
        """Abre la cuenta seleccionada en el navegador"""
        selection = self.listbox.curselection()
        
        if not selection:
            messagebox.showinfo("Selecciona una cuenta", 
                              "Por favor, selecciona una cuenta de la lista")
            return
        
        index = selection[0]
        email = self.accounts[index]
        self.open_gmail(email)
    
    def delete_account(self):
        """Elimina la cuenta seleccionada"""
        selection = self.listbox.curselection()
        
        if not selection:
            messagebox.showinfo("Selecciona una cuenta", 
                              "Por favor, selecciona una cuenta de la lista")
            return
        
        index = selection[0]
        email = self.accounts[index]
        
        # Confirmar eliminación
        confirm = messagebox.askyesno("Confirmar eliminación",
                                     f"¿Seguro que quieres eliminar?\n\n{email}")
        
        if confirm:
            self.accounts.pop(index)
            
            # Guardar cambios
            if self.storage.save_accounts(self.accounts):
                self.refresh_list()
                messagebox.showinfo("Éxito", 
                                  "Cuenta eliminada correctamente")
            else:
                messagebox.showerror("Error", 
                                   "No se pudo eliminar la cuenta")


def main():
    """Función principal de la aplicación"""
    root = tk.Tk()
    app = GmailManagerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
