; =====================================================
; Gmail Manager - Script de instalacion para Inno Setup
; =====================================================
; Requisitos:
;   1. Ejecuta build.bat primero para generar dist\gmail-manager.exe
;   2. Descarga Inno Setup: https://jrsoftware.org/isinfo.php
;   3. Abre este archivo con Inno Setup y compila (Build > Compile)
;   4. El resultado estara en la carpeta installer\
; =====================================================

[Setup]
AppName=Gmail Manager
AppVersion=1.0
AppPublisher=Francisco - DAW IES Jose Rodrigo Botet
AppVerName=Gmail Manager 1.0

; Instala en C:\Users\<usuario>\AppData\Local\Programs\GmailManager
; No requiere permisos de administrador
DefaultDirName={localappdata}\Programs\GmailManager
DefaultGroupName=Gmail Manager
PrivilegesRequired=lowest

; Salida
OutputDir=installer
OutputBaseFilename=GmailManager-Setup
Compression=lzma2
SolidCompression=yes

; Apariencia del instalador
WizardStyle=modern
WizardResizable=no

; Descomenta la siguiente linea si tienes un icono .ico:
; SetupIconFile=icon.ico

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
Name: "desktopicon"; Description: "Crear acceso directo en el escritorio"; GroupDescription: "Opciones adicionales:"; Flags: checked

[Files]
; El ejecutable principal (generado por build.bat)
Source: "dist\gmail-manager.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
; Acceso directo en el Menu Inicio
Name: "{userprograms}\Gmail Manager"; Filename: "{app}\gmail-manager.exe"
; Acceso directo en el Escritorio (opcional, segun tarea)
Name: "{userdesktop}\Gmail Manager"; Filename: "{app}\gmail-manager.exe"; Tasks: desktopicon

[Run]
; Ofrecer ejecutar la app al finalizar la instalacion
Filename: "{app}\gmail-manager.exe"; Description: "Abrir Gmail Manager ahora"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
; Limpiar carpeta si queda vacia al desinstalar
Type: dirifempty; Name: "{app}"
