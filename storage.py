"""
storage.py - Módulo para gestión de persistencia de cuentas de Gmail
"""

import json
import os
import sys
from pathlib import Path
from typing import List, Dict


class Storage:
    """Maneja la persistencia de cuentas de email en JSON"""
    
    def __init__(self):
        """Inicializa el storage y crea la estructura de carpetas"""
        # Obtener el directorio del script
        if getattr(sys, 'frozen', False):
            # Si está compilado como .exe
            app_dir = Path(sys.executable).parent
        else:
            # Si se ejecuta como script
            app_dir = Path(__file__).parent
        
        # Usar %APPDATA%\GmailManager para que funcione desde cualquier ruta de instalación
        appdata = os.environ.get('APPDATA')
        if appdata:
            self.data_dir = Path(appdata) / "GmailManager"
        else:
            self.data_dir = app_dir / "data"
        self.data_dir.mkdir(exist_ok=True)
        
        # Ruta del archivo JSON
        self.file_path = self.data_dir / "emails.json"
    
    def load_accounts(self) -> List[str]:
        """
        Carga las cuentas desde el archivo JSON
        
        Returns:
            List[str]: Lista de emails guardados
        """
        if not self.file_path.exists():
            return []
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Extraer solo los emails de la lista de diccionarios
                return [account['email'] for account in data]
        except (json.JSONDecodeError, KeyError, TypeError):
            return []
    
    def save_accounts(self, accounts: List[str]) -> bool:
        """
        Guarda las cuentas en el archivo JSON
        
        Args:
            accounts: Lista de emails a guardar
            
        Returns:
            bool: True si se guardó correctamente, False en caso de error
        """
        try:
            # Convertir lista de emails a formato compatible con Go
            data = [{'email': email} for email in accounts]
            
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error al guardar: {e}")
            return False
