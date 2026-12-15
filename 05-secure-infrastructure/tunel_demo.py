"""Canal mTLS de laboratorio para una única consulta ficticia en loopback."""

import json
import shutil
import socket
import ssl
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Event


BROKER_NAME = "relay-demo.test"
SERVICE_QUERY = b"demo-status\n"
BROKER_QUERY = b"service-status\n"
SERVICE_REPLY = b"demo-operativo\n"
DENIED = b"denied\n"
CONNECTOR_READY = b"connector-ready\n"
TIMEOUT = 8


def make_certificates(directory):
    openssl = shutil.which("openssl")
    if openssl is None:
        raise RuntimeError("Se requiere el comando openssl en PATH")

    def execute(*arguments):
        subprocess.run(
            [openssl, *arguments], cwd=directory, check=True,
            capture_output=True, timeout=TIMEOUT,
        )

    execute(
        "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "1",
        "-subj", "/CN=portfolio-demo-ca", "-keyout", "ca.key", "-out", "ca.crt",
        "-addext", "basicConstraints=critical,CA:TRUE",
        "-addext", "keyUsage=critical,keyCertSign,cRLSign",
        "-addext", "subjectKeyIdentifier=hash",
    )
    identities = {
        BROKER_NAME: "extendedKeyUsage=serverAuth\nsubjectAltName=DNS:relay-demo.test\n",
        "connector-demo": "extendedKeyUsage=clientAuth\n",
        "reader-demo": "extendedKeyUsage=clientAuth\n",
    }
    common_extensions = (
        "basicConstraints=critical,CA:FALSE\n"
        "keyUsage=critical,digitalSignature,keyEncipherment\n"
        "subjectKeyIdentifier=hash\n"
        "authorityKeyIdentifier=keyid:always\n"
    )
    for name, extensions in identities.items():
        execute(
            "req", "-new", "-newkey", "rsa:2048", "-nodes", "-subj", f"/CN={name}",
            "-keyout", f"{name}.key", "-out", f"{name}.csr",
        )
        extension_file = directory / f"{name}.ext"
        extension_file.write_text(common_extensions + extensions, encoding="ascii")
        execute(
            "x509", "-req", "-in", f"{name}.csr", "-CA", "ca.crt", "-CAkey", "ca.key",
            "-CAcreateserial", "-days", "1", "-extfile", extension_file.name,
            "-out", f"{name}.crt",
        )


def context(directory, server=False, identity=None):
    purpose = ssl.Purpose.CLIENT_AUTH if server else ssl.Purpose.SERVER_AUTH
    tls = ssl.create_default_context(purpose, cafile=str(directory / "ca.crt"))
    tls.minimum_version = ssl.TLSVersion.TLSv1_2
    tls.verify_mode = ssl.CERT_REQUIRED
    if identity is not None:
        tls.load_cert_chain(directory / f"{identity}.crt", directory / f"{identity}.key")
    return tls


def peer_name(connection):
    return next(
        (value for group in connection.getpeercert()["subject"]
         for key, value in group if key == "commonName"),
        None,
    )


def broker(listener, tls, ready):
    """El conector abre primero su canal y el intermediario autoriza una lectura."""
    raw, _ = listener.accept()
    with raw:
        raw.settimeout(TIMEOUT)
        with tls.wrap_socket(raw, server_side=True) as connector, connector.makefile("rb") as replies:
            if peer_name(connector) != "connector-demo" or replies.readline(64) != CONNECTOR_READY:
                raise RuntimeError("El canal del conector no se autenticó")
            ready.set()
            while True:
                incoming, _ = listener.accept()
                with incoming:
                    incoming.settimeout(TIMEOUT)
                    try:
                        requester = tls.wrap_socket(incoming, server_side=True)
                    except ssl.SSLError:
                        continue
                    with requester, requester.makefile("rb") as requests:
                        command = requests.readline(64)
                        if peer_name(requester) != "reader-demo" or command != SERVICE_QUERY:
                            requester.sendall(DENIED)
                            continue
                        connector.sendall(BROKER_QUERY)
                        requester.sendall(replies.readline(64))
                        return


def connect(address, tls, name=BROKER_NAME):
    raw = socket.create_connection(address, timeout=TIMEOUT)
    try:
        return tls.wrap_socket(raw, server_hostname=name)
    except BaseException:
        raw.close()
        raise


def connector_loop(address, tls):
    with connect(address, tls) as connection, connection.makefile("rb") as requests:
        connection.sendall(CONNECTOR_READY)
        if requests.readline(64) != BROKER_QUERY:
            raise RuntimeError("Consulta ajena a la demostración")
        connection.sendall(SERVICE_REPLY)


def request(address, tls, command=SERVICE_QUERY, name=BROKER_NAME):
    with connect(address, tls, name) as connection, connection.makefile("rb") as replies:
        connection.sendall(command)
        return replies.readline(64)


def run():
    repository = Path(__file__).resolve().parents[1]
    temporary_parent = Path(tempfile.gettempdir()).resolve()
    if temporary_parent.is_relative_to(repository):
        raise RuntimeError("La demostración requiere un directorio temporal externo al portfolio")

    with tempfile.TemporaryDirectory(prefix="portfolio-mtls-", dir=temporary_parent) as temporary:
        directory = Path(temporary)
        make_certificates(directory)
        connector = context(directory, identity="connector-demo")
        reader = context(directory, identity="reader-demo")
        anonymous = context(directory)
        edge = context(directory, server=True, identity=BROKER_NAME)

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
            listener.settimeout(TIMEOUT)
            listener.bind(("127.0.0.1", 0))
            listener.listen()
            address = listener.getsockname()
            with ThreadPoolExecutor(max_workers=2) as pool:
                ready = Event()
                service = pool.submit(broker, listener, edge, ready)
                outbound = pool.submit(connector_loop, address, connector)
                if not ready.wait(TIMEOUT):
                    for task in (outbound, service):
                        if task.done():
                            task.result()
                    raise RuntimeError("El conector no completó el inicio del laboratorio")
                wrong_role = request(address, connector) == DENIED
                wrong_operation = request(address, reader, b"other-operation\n") == DENIED
                no_certificate = False
                try:
                    no_certificate = request(address, anonymous) == b""
                except (ssl.SSLError, ConnectionError):
                    no_certificate = True
                wrong_hostname = False
                try:
                    request(address, reader, name="wrong-demo.test")
                except ssl.SSLCertVerificationError:
                    wrong_hostname = True
                accepted = request(address, reader) == SERVICE_REPLY
                outbound.result(timeout=TIMEOUT)
                service.result(timeout=TIMEOUT)
    return {
        "consulta_autorizada": accepted,
        "cliente_sin_certificado_rechazado": no_certificate,
        "nombre_de_servidor_incorrecto_rechazado": wrong_hostname,
        "certificado_valido_con_rol_incorrecto_rechazado": wrong_role,
        "operacion_fuera_del_contrato_rechazada": wrong_operation,
    }


if __name__ == "__main__":
    try:
        result = run()
    except (OSError, RuntimeError, subprocess.SubprocessError):
        print(json.dumps({"validacion_completada": False}))
        raise SystemExit(1) from None
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if all(result.values()) else 1)
