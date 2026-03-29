# 📧 Gmail Manager - Gestor de Cuentas de Gmail (Python)

Aplicación de escritorio para Windows que permite gestionar y abrir múltiples cuentas de Gmail con un solo clic.

**Versión en Python** - Simple, rápida y fácil de modificar.

## 🚀 Características

- ✅ Interfaz gráfica intuitiva con Tkinter
- ✅ Añadir múltiples cuentas de Gmail
- ✅ Abrir todas las cuentas simultáneamente en ventanas separadas
- ✅ Abrir cuentas individuales seleccionadas
- ✅ Eliminar cuentas guardadas
- ✅ Persistencia de datos (las cuentas se guardan automáticamente)
- ✅ **Sin dependencias externas** - Tkinter viene incluido con Python
- ✅ **Código simple y fácil de entender**

## 📋 Requisitos Previos

**Solo necesitas Python 3.7 o superior**

1. Descarga Python desde: https://www.python.org/downloads/
2. Durante la instalación, **marca "Add Python to PATH"**
3. ¡Listo! Tkinter viene incluido

## 🚀 Instalación y Uso

### **Método 1: Ejecutar Directamente (Recomendado)**

1. **Extrae la carpeta** `gmail-manager-python` en tu Escritorio

2. **Doble clic en** `run.bat`
   - ¡Eso es todo! La aplicación se abrirá automáticamente

3. **O ejecuta desde terminal**:
   ```bash
   python main.py
   ```

### **Método 2: Crear Ejecutable .exe (Opcional)**

Si quieres crear un ejecutable para distribuir sin Python:

1. **Doble clic en** `build.bat`
   - Instalará PyInstaller automáticamente si no lo tienes
   - Creará el ejecutable en la carpeta `dist/`

2. **Resultado**: `dist/gmail-manager.exe`
   - **IMPORTANTE**: Copia la carpeta `data/` junto al ejecutable

## 📁 Estructura del Proyecto

```
gmail-manager-python/
│
├── main.py              # Aplicación principal con GUI Tkinter
├── storage.py           # Gestión de persistencia de datos
├── requirements.txt     # Dependencias (PyInstaller para build)
├── run.bat             # Script para ejecutar fácilmente
├── build.bat           # Script para crear ejecutable .exe
├── README.md           # Este archivo
├── data/               # Carpeta para almacenamiento de datos
│   └── emails.json     # Archivo con cuentas (se crea automáticamente)
└── dist/               # Carpeta con ejecutable (después de build)
    └── gmail-manager.exe
```

## 🎯 Uso de la Aplicación

1. **Ejecuta** la aplicación (`run.bat` o `python main.py`)

2. **Añadir cuentas**:
   - Haz clic en "➕ Insertar Nuevo Correo"
   - Introduce el email (ej: tucuenta@gmail.com)
   - Haz clic en "Aceptar"

3. **Abrir todas las cuentas**:
   - Haz clic en "📧 Abrir Todos los Correos"
   - Se abrirán todas las cuentas en ventanas separadas del navegador

4. **Abrir cuenta individual**:
   - Selecciona una cuenta de la lista
   - Haz clic en "🌐 Abrir Seleccionado"

5. **Eliminar cuenta**:
   - Selecciona una cuenta de la lista
   - Haz clic en "🗑️ Eliminar Seleccionado"
   - Confirma la eliminación

## 💾 Persistencia de Datos

Las cuentas se guardan automáticamente en `data/emails.json`. Este archivo se crea en la misma carpeta donde está el script.

**Ejemplo de emails.json**:
```json
[
  {
    "email": "cuenta1@gmail.com"
  },
  {
    "email": "cuenta2@gmail.com"
  },
  {
    "email": "cuenta3@gmail.com"
  }
]
```

**Formato compatible con la versión en Go** - puedes intercambiar el archivo `emails.json` entre ambas versiones.

## 🔧 Solución de Problemas

### Error: "python: command not found"
- Asegúrate de que Python está instalado
- Verifica que está en el PATH: `python --version`
- Reinstala Python marcando "Add Python to PATH"

### Error: "No module named 'tkinter'"
- En Windows, Tkinter viene incluido automáticamente
- Si usas Linux: `sudo apt-get install python3-tk`
- En macOS viene incluido con Python

### Las ventanas de Gmail no se abren
- Verifica que tienes un navegador predeterminado configurado
- Asegúrate de tener conexión a internet

### La aplicación no guarda las cuentas
- Verifica que la carpeta `data/` tenga permisos de escritura
- Comprueba que no estés ejecutando desde una carpeta protegida

## 🆚 Comparación: Python vs Go

| Característica | Python | Go |
|---------------|--------|-----|
| **Instalación** | ✅ Solo Python | ❌ Necesita GCC |
| **Líneas de código** | ✅ ~150 líneas | ~250 líneas |
| **Dependencias** | ✅ Ninguna (Tkinter incluido) | ❌ Necesita Fyne |
| **Velocidad de desarrollo** | ✅ Muy rápida | Más lenta |
| **Tamaño ejecutable** | ~30-50MB con PyInstaller | ~8-10MB |
| **Velocidad de ejecución** | Rápida (suficiente) | Más rápida |
| **Facilidad de modificar** | ✅ Muy fácil | Requiere recompilar |
| **Distribución** | Script directo o .exe | Solo .exe |

## ✨ Ventajas de la Versión Python

1. **Código más simple** - Fácil de entender y modificar
2. **Sin dependencias complicadas** - Tkinter viene incluido
3. **Desarrollo más rápido** - Cambias código y ejecutas sin compilar
4. **Ideal para aprender** - Código más legible
5. **Perfecto para prototipar** - Iteración rápida

## 📝 Personalización

Puedes modificar fácilmente:

- **Colores y estilos**: Edita la función `setup_style()` en `main.py`
- **Tamaño de ventana**: Cambia `self.root.geometry("600x450")`
- **Textos de botones**: Modifica los parámetros `text=` en `create_widgets()`
- **Funcionalidad**: El código es muy claro y comentado

## 🚀 Mejoras Futuras

Posibles mejoras que puedes implementar tú mismo:

- [ ] Categorías o grupos de cuentas
- [ ] Iconos personalizados para cada cuenta
- [ ] Atajos de teclado
- [ ] Tema oscuro/claro
- [ ] Exportar/importar lista de cuentas
- [ ] Búsqueda de cuentas
- [ ] Soporte para Outlook, Yahoo, etc.

## 💡 Código Ejemplo para Extender

### Añadir búsqueda de cuentas:
```python
def search_accounts(self, query):
    filtered = [email for email in self.accounts if query.lower() in email.lower()]
    self.display_filtered(filtered)
```

### Añadir categorías:
```python
# En storage.py, cambia la estructura:
{
    "email": "cuenta@gmail.com",
    "category": "Trabajo"
}
```

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso personal y educativo.

## 👨‍💻 Autor

Creado por Francisco - Estudiante DAW IES José Rodrigo Botet

**Versión Python** - Más simple, más rápida de desarrollar, igual de efectiva.

---

## 🆘 ¿Necesitas Ayuda?

Si tienes problemas o quieres añadir nuevas funcionalidades, ¡el código está bien comentado para que puedas modificarlo fácilmente!

**Tips para empezar a modificar**:
- `main.py` línea 15: Cambiar tamaño de ventana
- `main.py` línea 45: Cambiar estilo de botones
- `main.py` línea 150: Modificar URL de Gmail
- `storage.py` línea 18: Cambiar ubicación de datos
