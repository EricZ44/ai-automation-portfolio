import unittest
from pathlib import Path
from unittest.mock import patch

import tunel_demo
from tunel_demo import run


class TunnelTest(unittest.TestCase):
    def test_authorization_and_rejections_over_loopback(self):
        with patch("tunel_demo.make_certificates", wraps=tunel_demo.make_certificates) as generate:
            result = run()
        directory = generate.call_args.args[0]
        self.assertFalse(directory.is_relative_to(Path(tunel_demo.__file__).resolve().parents[1]))
        self.assertFalse(directory.exists())
        self.assertEqual(result, {
            "consulta_autorizada": True,
            "cliente_sin_certificado_rechazado": True,
            "nombre_de_servidor_incorrecto_rechazado": True,
            "certificado_valido_con_rol_incorrecto_rechazado": True,
            "operacion_fuera_del_contrato_rechazada": True,
        })

    def test_cleanup_after_certificate_generation_failure(self):
        created = []

        def fail_after_write(directory):
            created.append(directory)
            (directory / "cleanup-check.txt").write_text("synthetic", encoding="ascii")
            raise RuntimeError("fallo controlado de prueba")

        with patch("tunel_demo.make_certificates", side_effect=fail_after_write):
            with self.assertRaisesRegex(RuntimeError, "fallo controlado"):
                run()
        self.assertEqual(len(created), 1)
        self.assertFalse(created[0].exists())

    def test_rejects_temporary_directory_under_checkout_before_generation(self):
        with (
            patch("tunel_demo.tempfile.gettempdir", return_value=Path(tunel_demo.__file__).parent),
            patch("tunel_demo.make_certificates") as generate,
        ):
            with self.assertRaisesRegex(RuntimeError, "temporal externo"):
                run()
            generate.assert_not_called()
