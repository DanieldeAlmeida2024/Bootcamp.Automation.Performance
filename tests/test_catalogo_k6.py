"""Regressões dos checks de catálogo contra respostas HTTP locais."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from threading import Thread
import unittest


ROOT = Path(__file__).resolve().parents[1]
K6 = shutil.which("k6")


class ServidorCatalogo(ThreadingHTTPServer):
    request_queue_size = 32


@unittest.skipUnless(K6, "k6 não instalado neste ambiente")
class TestesCatalogoK6(unittest.TestCase):
    def verificar_rejeicao(self, script, corpo, check_status, check_catalogo):
        class Catalogo(BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(corpo)))
                self.end_headers()
                self.wfile.write(corpo)

            def log_message(self, *_args):
                pass

        with ServidorCatalogo(("127.0.0.1", 0), Catalogo) as servidor:
            thread = Thread(target=servidor.serve_forever, daemon=True)
            thread.start()
            try:
                with tempfile.TemporaryDirectory() as diretorio:
                    resumo = Path(diretorio) / "resumo.json"
                    resultado = subprocess.run(
                        [K6, "run", "--quiet", "--summary-export", str(resumo),
                         "-e", f"BASE_URL=http://127.0.0.1:{servidor.server_port}",
                         str(ROOT / "tests" / script)],
                        cwd=ROOT, capture_output=True, encoding="utf-8", timeout=30,
                    )
                    diagnostico = resultado.stdout + resultado.stderr
                    self.assertEqual(99, resultado.returncode, diagnostico)
                    self.assertNotIn("GoError", resultado.stderr)
                    checks = json.loads(resumo.read_text(encoding="utf-8"))["root_group"]["checks"]
                    self.assertGreater(checks[check_status]["passes"], 0)
                    self.assertEqual(0, checks[check_status]["fails"], diagnostico)
                    self.assertGreater(checks[check_catalogo]["fails"], 0, diagnostico)
            finally:
                servidor.shutdown()
                thread.join()

    def test_carga_rejeita_objeto_com_length_cinco(self):
        self.verificar_rejeicao(
            "live.js", b'{"length":5}',
            "GET /api/cars: status 200", "GET /api/cars: exatamente cinco carros",
        )

    def test_consulta_registra_falha_de_check_em_json_malformado(self):
        self.verificar_rejeicao(
            "test-consulta.js", b'{malformado',
            "GET retorna 200", "GET retorna cinco veículos",
        )
