"""
Tests para Gmail Manager
Ejecutar: python -m unittest test_storage -v
"""

import unittest
import tempfile
import shutil
import json
import os
from pathlib import Path
from unittest.mock import patch


class TestStorage(unittest.TestCase):
    """Tests para la clase Storage (persistencia de datos)"""

    def setUp(self):
        """Crea un directorio temporal y redirige APPDATA antes de cada test"""
        self.temp_dir = tempfile.mkdtemp()
        self.env_patcher = patch.dict(os.environ, {'APPDATA': self.temp_dir})
        self.env_patcher.start()

        from storage import Storage
        self.storage = Storage()

    def tearDown(self):
        """Limpia el directorio temporal y detiene el patch"""
        self.env_patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    # ------------------------------------------------------------------
    # Carga
    # ------------------------------------------------------------------

    def test_load_returns_empty_list_when_file_not_exists(self):
        """Sin archivo de datos devuelve lista vacía"""
        result = self.storage.load_accounts()
        self.assertEqual(result, [])

    def test_load_returns_empty_list_on_empty_json_array(self):
        """Archivo con array vacío devuelve lista vacía"""
        self.storage.file_path.write_text('[]', encoding='utf-8')
        result = self.storage.load_accounts()
        self.assertEqual(result, [])

    def test_load_returns_empty_list_on_corrupt_json(self):
        """JSON corrupto devuelve lista vacía sin lanzar excepción"""
        self.storage.file_path.write_text('{ esto no es json }', encoding='utf-8')
        result = self.storage.load_accounts()
        self.assertEqual(result, [])

    def test_load_returns_empty_list_on_wrong_structure(self):
        """JSON con estructura inesperada devuelve lista vacía"""
        self.storage.file_path.write_text('["a", "b"]', encoding='utf-8')
        result = self.storage.load_accounts()
        self.assertEqual(result, [])

    # ------------------------------------------------------------------
    # Guardado
    # ------------------------------------------------------------------

    def test_save_returns_true_on_success(self):
        """Guardado exitoso devuelve True"""
        result = self.storage.save_accounts(['test@gmail.com'])
        self.assertTrue(result)

    def test_save_creates_data_directory(self):
        """El directorio de datos se crea automáticamente al instanciar"""
        self.assertTrue(self.storage.data_dir.exists())

    def test_save_creates_json_file(self):
        """El archivo JSON se crea al guardar"""
        self.storage.save_accounts(['a@gmail.com'])
        self.assertTrue(self.storage.file_path.exists())

    def test_save_writes_correct_json_format(self):
        """El JSON guardado usa el formato {email: ...} esperado"""
        self.storage.save_accounts(['test@gmail.com'])
        data = json.loads(self.storage.file_path.read_text(encoding='utf-8'))
        self.assertEqual(data, [{'email': 'test@gmail.com'}])

    def test_save_overwrites_previous_data(self):
        """Guardar sobreescribe los datos anteriores"""
        self.storage.save_accounts(['viejo@gmail.com'])
        self.storage.save_accounts(['nuevo@gmail.com'])
        result = self.storage.load_accounts()
        self.assertEqual(result, ['nuevo@gmail.com'])

    # ------------------------------------------------------------------
    # Round-trip (guardar + cargar)
    # ------------------------------------------------------------------

    def test_roundtrip_single_account(self):
        """Guardar y cargar una cuenta produce el mismo resultado"""
        accounts = ['usuario@gmail.com']
        self.storage.save_accounts(accounts)
        self.assertEqual(self.storage.load_accounts(), accounts)

    def test_roundtrip_multiple_accounts(self):
        """Guardar y cargar múltiples cuentas produce el mismo resultado"""
        accounts = ['a@gmail.com', 'b@yahoo.es', 'c@outlook.com']
        self.storage.save_accounts(accounts)
        self.assertEqual(self.storage.load_accounts(), accounts)

    def test_roundtrip_preserves_order(self):
        """El orden de las cuentas se mantiene tras guardar y cargar"""
        accounts = ['z@gmail.com', 'a@gmail.com', 'm@gmail.com']
        self.storage.save_accounts(accounts)
        self.assertEqual(self.storage.load_accounts(), accounts)

    def test_roundtrip_empty_list(self):
        """Guardar lista vacía y cargar devuelve lista vacía"""
        self.storage.save_accounts([])
        self.assertEqual(self.storage.load_accounts(), [])

    def test_roundtrip_unicode_characters(self):
        """Emails con caracteres especiales o acentos se preservan"""
        accounts = ['ñoño@gmail.com', 'üser@correo.es']
        self.storage.save_accounts(accounts)
        self.assertEqual(self.storage.load_accounts(), accounts)


class TestEmailValidation(unittest.TestCase):
    """
    Tests para la lógica de validación de emails.
    Replica la condición de main.py para detectar regresiones.
    """

    def is_valid(self, email):
        """Misma lógica que main.py add_account / edit_account"""
        return '@' in email and '.' in email.split('@')[-1]

    def test_email_gmail_valido(self):
        self.assertTrue(self.is_valid('usuario@gmail.com'))

    def test_email_yahoo_valido(self):
        self.assertTrue(self.is_valid('usuario@yahoo.es'))

    def test_email_subdominio_valido(self):
        self.assertTrue(self.is_valid('user@mail.empresa.com'))

    def test_email_sin_arroba(self):
        self.assertFalse(self.is_valid('sinArrobagmail.com'))

    def test_email_sin_punto_en_dominio(self):
        self.assertFalse(self.is_valid('user@sinpunto'))

    def test_email_vacio(self):
        self.assertFalse(self.is_valid(''))

    def test_email_solo_arroba(self):
        self.assertFalse(self.is_valid('@'))

    def test_email_arroba_sin_dominio(self):
        self.assertFalse(self.is_valid('user@'))

    def test_email_solo_arroba_y_punto(self):
        self.assertTrue(self.is_valid('@.'))   # pasa la validación básica — limitación conocida


if __name__ == '__main__':
    unittest.main(verbosity=2)
