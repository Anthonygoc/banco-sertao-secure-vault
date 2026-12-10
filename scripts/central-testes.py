"""Central local de apoio acadêmico. Executar com python3 scripts/central-testes.py."""
import argparse
import csv
import hashlib
import json
import math
import os
import re
import shlex
import shutil
import textwrap
import socket
import ssl
import statistics
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from uuid import uuid4

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.text import Text
except ImportError:
    Console = None

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
OUT = Path("evidencias/falhas")
O = "/opt/homebrew/bin/openssl"
PUB = "ca/publica/"
LEAF = PUB + "etapas-03-04/"
ROOT_CA = PUB + "raiz.crt"
INTER = PUB + "intermediaria.crt"
HOST = "app.banco-sertao.lab"
BASE = "20dea3f0b63da0751126dd914e1223ad53cfed4a"
PROJECT = "banco-sertao-secure-vault"
BENCH = Path("evidencias/benchmarks/argon2-20261210T070601Z-617e89")
OK, FAIL, WAIT = "APROVADO", "REPROVADO", "PENDENTE"
TOPICS = {
    1: ("Certificado vencido e SAN incorreto", "Distinguir identidade e vigência. O SAN vincula a folha ao domínio e o intervalo de validade limita seu uso.", "Comparar curl, OpenSSL e navegador para ambas as folhas e após a correção. No Safari, registrar horário, porta e SHA-256 da folha exibida."),
    2: ("Restrições da CA intermediária · ausência de pathLen e keyUsage", "Avaliar a delegação. O uso de chave limita assinaturas e pathlen:0 impede uma CA subordinada adicional na cadeia válida.", "Documentar a comparação supervisionada entre clientes, as extensões e o reteste da cadeia restrita."),
    3: ("Revogação de certificado · cliente revogado", "Verificar como uma CRL assinada permite recusar uma identidade antes do vencimento.", "Registrar o intervalo entre revogação e recusa em /admin, o controle positivo e o reteste."),
    4: ("Protocolos e cifras TLS · versões legadas e CBC", "Conferir os parâmetros negociáveis. A política TLS limita o protocolo e os algoritmos usados no transporte.", "Vincular os relatórios comparativos do testssl.sh e a negociação após restaurar a política segura."),
    5: ("Segurança dos hashes · MD5 e SHA-256 sem salt", "Interpretar o custo do Argon2id. Memória e tempo encarecem tentativas e o salt individual distingue senhas iguais.", "Registrar as medições comparativas supervisionadas e o resultado após a correção."),
    6: ("Unicidade do nonce · repetição em AES-GCM", "Examinar o uso de AES-GCM. A segurança depende de nunca repetir o nonce com a mesma chave, inclusive ao cifrar DEKs com a KEK.", "Registrar a análise individual dos resultados do ensaio e a verificação após a correção."),
    7: ("Proteção de cookies e sessões · cookie desprotegido e token sem HMAC", "Conferir transporte, acesso ao cookie e autenticidade. Os atributos restringem o navegador e o HMAC permite detectar alteração do token.", "Registrar a observação supervisionada, os atributos no navegador com o valor oculto, a correção e o reteste."),
}
# Desfecho previsto pelo enunciado e controle a restaurar no ambiente isolado.
LESSONS = {
    1: ("Os clientes devem distinguir prazo expirado de nome incompatível.",
        "Apresentar a folha vigente com os dois SANs da ficha e a cadeia correta."),
    2: ("Comparar as decisões dos clientes para a cadeia permissiva. Registrar inclusive resultados iguais.",
        "Restaurar a intermediária com pathlen:0 e usos de chave de assinatura de certificados e CRLs."),
    3: ("Após a atualização da CRL, a identidade revogada deve perder acesso a /admin.",
        "Manter a revogação e a CRL vigente. Usar outra identidade válida no controle positivo."),
    4: ("O relatório do ensaio pode listar protocolos antigos e cifras fora da ficha.",
        "Restaurar TLS 1.3, os dois grupos e as duas suítes AES-GCM da ficha."),
    5: ("Hashes rápidos sem salt permitem mais tentativas por segundo e revelam entradas iguais.",
        "Usar Argon2id calibrado com salt individual e parâmetros armazenados no hash."),
    6: ("A repetição do nonce com a mesma chave compromete a confidencialidade das duas mensagens.",
        "Usar uma DEK aleatória por arquivo e um nonce novo em cada cifragem, inclusive no envelope."),
    7: ("Sem as proteções, a sessão pode ficar exposta e sua integridade deixa de ser verificável.",
        "Restaurar HTTPS, atributos do cookie, expiração e validação do HMAC antes da autorização."),
}
CHECKS = {
    "1a": "Cadeia, vigência, finalidade e SANs da folha pública do servidor",
    "1b": "Folha de 8443 autenticada e idêntica à folha pública",
    "2a": "Cadeia estrita e restrições de assinatura das CAs",
    "3a": "Clientes vigentes aceitos e descartável recusado por revogação",
    "4a": "Diretivas TLS do Nginx conforme a Ficha 03",
    "4b": "Página HTTPS em TLS 1.3 com HSTS e /admin protegido",
    "4c": "Recusa explícita do TLS 1.2 pelo servidor",
    "5a": "Perfil ativo igual à combinação medida mais próxima de 300 ms",
    "5b": "Cadastro, login e salts individuais na suíte Flask",
    "6a": "Fonte do cofre auditado preservada (DEK, nonces e envelope)",
    "6b": "Integridade, nonces da amostra e isolamento entre usuários na suíte",
    "7a": "Fonte auditada de HMAC-SHA-256 e comparação constante preservada",
    "7b": "Atributos de cookie, autenticação, expiração e logout na suíte",
    "8a": "Serviços locais app e nginx em execução",
    "9a": "Checkpoint em main, ancestralidade e arquivos protegidos íntegros",
}
FIX = "Ficha 03 · app.banco-sertao.lab e *.app.banco-sertao.lab · ECDSA P-384 em todas as identidades. Raiz 20 anos, intermediária 10 anos, servidor 1 ano e cliente 90 dias. TLS 1.3, secp256r1 e secp384r1, TLS_AES_128_GCM_SHA256 e TLS_AES_256_GCM_SHA384. Argon2id ~300 ms, 32–256 MiB e p=1."
TRACE = []
CACHE = {}


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def run(*args, timeout=15):
    TRACE.append(shlex.join(args))
    p = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True,
                       timeout=timeout, env={**os.environ, "LC_ALL": "C", "GIT_NO_REPLACE_OBJECTS": "1"})
    return p.returncode, (p.stdout + p.stderr).decode(errors="replace")


def require(value):
    if not value:
        raise ValueError


def good(*args):
    rc, output = run(*args)
    require(rc == 0)
    return output.strip()


def docker():
    # Fixar o socket Unix do Desktop evita contextos SSH/TCP ou proxies remotos.
    sock = Path.home() / ".docker/run/docker.sock"
    if not sock.is_socket():
        raise FileNotFoundError
    return ("docker", "--host", "unix://" + str(sock))


def services():
    lines = good(*docker(), "ps", "-a", "--filter", "label=com.docker.compose.project=" + PROJECT,
                 "--format", '{{.Label "com.docker.compose.service"}} {{.State}} {{.Status}}').splitlines()
    result = []
    for svc in ("app", "nginx"):
        states = [line.split()[1] for line in lines if line.startswith(svc + " ")]
        running = states == ["running"]
        unhealthy = any(re.search(r'\((unhealthy|health: starting)\)', line) for line in lines if line.startswith(svc + " "))
        result.append(running and not unhealthy)
    return result


def git_id(ref):
    return good("git", "rev-parse", "--verify", ref + "^{commit}")


def unchanged(*paths):
    good("git", "diff", "--quiet", "--no-ext-diff", BASE, "--", *paths)


def smoke():
    if "smoke" not in CACHE:
        # Um contêiner avulso usa apenas o código revisado, /tmp em RAM e a imagem local.
        unchanged("app")
        require(not good("git", "ls-files", "--others", "--exclude-standard", "--", "app"))
        args = (*docker(), "run", "--rm", "--pull=never", "--network=none", "--read-only",
                "--cap-drop=ALL", "--security-opt=no-new-privileges", "--tmpfs", "/tmp:rw,nosuid,nodev",
                "--mount", f"type=bind,src={ROOT}/app,dst=/app,readonly", "--entrypoint", "python",
                PROJECT + "-app:latest", "-B", "/app/smoke_test.py")
        rc, out = run(*args, timeout=90)
        CACHE["smoke"] = (rc, out, list(TRACE))
    rc, out, commands = CACHE["smoke"]
    TRACE[:] = commands
    if rc == 125:
        raise FileNotFoundError
    require(rc == 0 and "Todos os testes automatizados" in out)
    return out


def peer(port, context):
    with socket.create_connection(("127.0.0.1", port), timeout=4) as tcp:
        return context.wrap_socket(tcp, server_hostname=HOST)


def benchmark():
    groups = {}
    with BENCH.with_suffix(".csv").open() as source:
        for row in csv.DictReader(source):
            profile = tuple(int(row[x]) for x in ("m_kib", "t", "p"))
            times = groups.setdefault(profile, {})
            sample = int(row["amostra"])
            require(sample not in times)
            times[sample] = tuple(float(row[x]) for x in ("hash_ms", "verify_ms"))
            require(all(math.isfinite(v) and v > 0 for v in times[sample]))
    cfg = json.loads(Path("app/argon2-config.json").read_text())
    active = tuple(cfg[x] for x in ("m", "t", "p"))
    require(all(32768 <= m <= 262144 and t >= 1 and p == 1 and len(samples) >= 20
                for (m, t, p), samples in groups.items()))
    med = {k: tuple(map(statistics.median, zip(*v.values()))) for k, v in groups.items()}
    require(active == min(med, key=lambda k: abs(med[k][0] - 300)))
    h, v = med[active]
    selected = json.loads(BENCH.with_suffix(".json").read_text())["escolhido"]
    require(active == tuple(selected[x] for x in ("m", "t", "p")) and
            abs(h-selected["mediana_ms"]) < 0.001 and abs(v-selected["verify_mediana_ms"]) < 0.001)
    return f"{len(groups)} combinações. Perfil {active[0]//1024} MiB, t={active[1]}, p=1. Medianas de hash e verificação {h:.3f} e {v:.3f} ms."


def verify(key):
    chain = (O, "verify", "-x509_strict", "-CAfile", ROOT_CA, "-untrusted", INTER)
    server = LEAF + "servidor.crt"
    if key == "1a":
        good(*chain, "-purpose", "sslserver", "-verify_hostname", HOST, server)
        san = good(O, "x509", "-in", server, "-noout", "-ext", "subjectAltName")
        require(set(san.splitlines()[-1].strip().split(", ")) == {"DNS:"+HOST, "DNS:*."+HOST})
        return good(O, "x509", "-in", server, "-noout", "-dates")
    if key == "1b":
        ctx = ssl.create_default_context(cafile=ROOT_CA)
        with peer(8443, ctx) as conn:
            der = conn.getpeercert(binary_form=True)
        require(der == ssl.PEM_cert_to_DER_cert(Path(server).read_text()))
        return "Folha de 8443 confirmada. SHA-256 " + hashlib.sha256(der).hexdigest()
    if key == "2a":
        good(*chain, INTER)
        for ca in (ROOT_CA, INTER):
            ext = good(O, "x509", "-in", ca, "-noout", "-ext", "basicConstraints,keyUsage")
            require(all(s in ext for s in ("CA:TRUE", "Certificate Sign", "CRL Sign")))
            require(ca != INTER or "pathlen:0" in ext)
        return "Ambas assinam certificados e CRLs. A intermediária tem pathlen:0."
    if key == "3a":
        crls = ("-CRLfile", LEAF+"raiz.crl", "-CRLfile", LEAF+"intermediaria.crl", "-crl_check_all")
        for name in ("anthony", "leticia"):
            good(*chain, *crls, "-purpose", "sslclient", LEAF+name+".crt")
        rc, out = run(*chain, *crls, "-purpose", "sslclient", LEAF+"descartavel.crt")
        require(rc != 0 and re.search(r"error 23 at 0 depth lookup: certificate revoked", out))
        return "Duas identidades aceitas offline. Descartável rejeitado com erro 23."
    if key == "4a":
        unchanged("servidor/nginx/nginx.conf")
        config = Path("servidor/nginx/nginx.conf").read_text()
        for directive in ("ssl_protocols TLSv1.3;", "ssl_ecdh_curve prime256v1:secp384r1;",
                          "ssl_conf_command Ciphersuites TLS_AES_128_GCM_SHA256:TLS_AES_256_GCM_SHA384;"):
            require(directive in map(str.strip, config.splitlines()))
        return "Configuração do checkpoint com as duas curvas e as duas suítes da ficha."
    if key == "4b":
        import http.client
        ctx = ssl.create_default_context(cafile=ROOT_CA)
        ctx.minimum_version = ctx.maximum_version = ssl.TLSVersion.TLSv1_3
        for route, status in (("/", 200), ("/admin", 403)):
            with peer(8443, ctx) as conn:
                conn.sendall(f"GET {route} HTTP/1.1\r\nHost: {HOST}\r\nConnection: close\r\n\r\n".encode())
                with http.client.HTTPResponse(conn) as response:
                    response.begin()
                    require(response.status == status and re.search(r"\bmax-age=[1-9]\d*", response.getheader("Strict-Transport-Security", "")))
        return "TLS 1.3 autenticado. Início 200 e /admin sem identidade 403, ambos com HSTS."
    if key == "4c":
        rc, out = run(O, "s_client", "-connect", "127.0.0.1:8443", "-servername", HOST, "-tls1_2", "-brief")
        require(rc != 0 and "alert protocol version" in out.lower())
        return "Servidor respondeu com alerta de versão de protocolo."
    if key == "5a":
        return benchmark()
    if key in ("5b", "6b", "7b"):
        marker = {"5b":"PASS cadastro", "6b":"PASS AES-GCM", "7b":"PASS logout"}[key]
        require(marker in smoke())
        return "As asserções correspondentes passaram no banco descartável."
    if key in ("6a", "7a"):
        path = "app/services/" + ("cofre.py" if key == "6a" else "sessao.py")
        unchanged(path)
        return path + " idêntico à implementação revisada em docs/AUDITORIA.md."
    if key == "8a":
        require(all(services()))
        return "app e nginx em execução."
    good("git", "merge-base", "--is-ancestor", BASE, "refs/heads/main")
    good("git", "diff", "--quiet", BASE, "refs/heads/main", "--", "app", "ca", "servidor", "compose.yaml", "compose.override.yaml")
    good("git", "merge-base", "--is-ancestor", BASE, "HEAD")
    unchanged("app", "ca", "servidor", "compose.yaml", "compose.override.yaml")
    return "Checkpoint preservado na história de main e HEAD. Arquivos rastreados da aplicação, PKI e infraestrutura conferem."


def caderno(n):
    return next(Path("caderno").glob(f"falha-{n:02}-*.md"))


def manual_files(n):
    return sorted((OUT / "individual").glob(f"{n:02}-*.md"))


def identity():
    branch = good("git", "rev-parse", "--abbrev-ref", "HEAD")
    return branch, git_id("HEAD")


def execution(keys):
    CACHE.clear()
    branch, commit = identity()
    entries = []
    for key in keys:
        TRACE.clear()
        start = now()
        try:
            detail = verify(key)
            status = OK
        except (FileNotFoundError, ConnectionError, TimeoutError, subprocess.TimeoutExpired):
            status, detail = WAIT, "Pré-requisito local indisponível ou tempo esgotado."
        except (OSError, ValueError, KeyError, IndexError, TypeError, csv.Error):
            status, detail = FAIL, "O material lido ou a resposta recebida divergiu do critério."
        entries.append(dict(controle=key, inicio=start, fim=now(), criterio=CHECKS[key], estado=status,
                            observado=detail, comandos=list(TRACE)))
        print(color(status), key, detail.replace("\n", " · "))
    dest = OUT / "automacao" / (datetime.now().strftime("%Y%m%dT%H%M%S%f") + "-" + uuid4().hex[:8] + ".json")
    dest.parent.mkdir(parents=True, exist_ok=True)
    data = dict(operador="Central Python (execução automatizada)", branch=branch, commit=commit,
                hipotese="Inaplicável à conferência automática. Hipótese individual no caderno antes do ensaio.",
                correcao="Nenhuma intervenção", reteste="Cada nova execução gera outro registro.",
                evidencia="Critérios, observações e comandos externos abaixo. Verificações internas usam a biblioteca padrão.",
                resultados=entries)
    with dest.open("x") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("Registro gravado em", dest)


def recorded_runs():
    runs = []
    for path in (OUT / "automacao").glob("*.json"):
        try:
            data = json.loads(path.read_text())
            rows = {r["controle"]: r for r in data["resultados"]
                    if r["controle"] in CHECKS and r["estado"] in (OK, FAIL, WAIT)}
            if rows:
                end = max(datetime.fromisoformat(r["fim"]).astimezone() for r in rows.values())
                runs.append((end, path, data["commit"], rows))
        except (ValueError, KeyError, TypeError, OSError):
            print("Registro ilegível, excluído da contagem.", path.name)
    return sorted(runs)


def history(runs=None, commit=None):
    if runs is None:
        runs = recorded_runs()
    if commit is None:
        _, commit = identity()
    current = {}
    for _, path, origin, rows in runs:
        if origin == commit:
            current.update({k: (row, path) for k, row in rows.items()})
    return current


def color(status):
    if sys.stdout.isatty() and "NO_COLOR" not in os.environ:
        return "\033[" + {OK:"32", FAIL:"31", WAIT:"33"}[status] + "m" + status + "\033[0m"
    return status


def progress(current):
    passes = sum(row["estado"] == OK for row, _ in current.values())
    return f"{passes}/{len(CHECKS)} critérios defensivos comprovados ({100*passes/len(CHECKS):.1f}%)"


FIELDS = ("Horário e hipótese prévia", "Resultado esperado", "Data e horário da execução",
          "Comandos efetivamente executados (segredos mascarados)", "Resultado observado",
          "Evidência sanitizada", "Correção", "Horário, evidência e resultado do reteste", "Conclusão individual")


def individual_status(n):
    filled = set()
    for path in manual_files(n):
        # Só a presença dos campos é contabilizada. O conteúdo pessoal não é copiado.
        parts = re.split(r"^## (.+)$", path.read_text(errors="replace"), flags=re.MULTILINE)
        fields = dict(zip(parts[1::2], parts[2::2]))
        operator = re.search(r"^Operador selecionado: (Anthony|Letícia)$", parts[0], re.MULTILINE)
        if operator and all(fields.get(label, "").strip() for label in FIELDS):
            filled.add(operator.group(1))
    return filled


def manual_progress():
    counts = [len(individual_status(n)) for n in TOPICS]
    return (f"{sum(counts)}/14 registros individuais preenchidos · "
            f"{counts.count(2)}/7 experiências com registros dos dois integrantes. "
            "A revisão do conteúdo cabe à dupla.")


def individual(n):
    operator = input("Operador individual [1 Anthony, 2 Letícia, Enter para voltar] ").strip()
    if operator not in ("1", "2"):
        return
    name = {"1":"Anthony", "2":"Letícia"}[operator]
    dest = OUT / "individual" / f"{n:02}-{name}-{uuid4().hex[:8]}.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("x") as f:
        f.write(f"# Ficha individual em branco · {TOPICS[n][0]}\n\nOperador selecionado: {name}\n\n")
        f.write(f"Criação da ficha: {now()}\n\nPreencher antes do ensaio a hipótese, o horário e o resultado esperado. "
                f"Após a execução, completar os demais campos e vincular esta ficha em {caderno(n)}. "
                "Usar apenas evidências revisadas, com valores de cookies e segredos ocultos.\n")
        for label in FIELDS:
            f.write(f"\n## {label}\n\n")
    print("Ficha para preencher no editor antes da demonstração:", dest)


def identify_lab():
    # Apenas identifica a folha pública. A confiança é avaliada separadamente pelo navegador.
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    try:
        with peer(9443, ctx) as conn:
            der = conn.getpeercert(binary_form=True)
        instant = now()
        fingerprint = hashlib.sha256(der).hexdigest()
        match = "sem correspondência"
        print(instant, "· 127.0.0.1:9443 · SNI", HOST, "· SHA-256", fingerprint)
        for name in ("valido", "vencido", "san-errado"):
            f = Path("tmp/falha01") / (name + ".crt")
            if f.exists() and ssl.PEM_cert_to_DER_cert(f.read_text()) == der:
                match = name
                print("Coincidência com a folha pública", f)
                break
        else:
            print("Sem correspondência local identificada.")
        path = OUT / "observacoes" / (datetime.now().strftime("%Y%m%dT%H%M%S%f") + ".md")
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x") as record:
            record.write(f"# Experimento 01 · identificação da folha servida\n\n{instant} · Central Python "
                         f"(automação) · commit {git_id('HEAD')}\n\n"
                         f"Procedimento executado: opção 01/C, conexão TLS de leitura de certificado "
                         f"em 127.0.0.1:9443, SNI {HOST}. Comparação dos bytes DER com as folhas públicas locais.\n\n"
                         f"Resultado esperado: identificar a folha na conexão. Resultado observado: {match}. "
                         f"Evidência SHA-256: {fingerprint}.\n\nHipótese individual: inaplicável à identificação automática. "
                         "Correção: nenhuma. Reteste do Safari: pendente. A identificação vale apenas para esta conexão.\n")
        print("Observação gravada em", path)
    except (OSError, ValueError):
        print("Não foi possível identificar a folha apresentada em 9443.")


def summary(n):
    filled = individual_status(n)
    if filled:
        return ("Ficha com todos os campos preenchidos por operador selecionado: " + ", ".join(sorted(filled))
                + ". Conferir a cronologia, as evidências e a conclusão no caderno.")
    item = ciclo()[n - 1]
    return (f"Controle defensivo — {item['controle']}. {item['resultado']}\n"
            f"Experimento — {item['experimento']}. {item['pendencia']}")


def ciclo():
    for prefix in (Path("."), Path("tmp/release-candidata")):
        path = prefix / OUT / "ciclo/resultados.json"
        if path.is_file():
            items = json.loads(path.read_text())
            for item in items:
                item["evidencia"] = str(prefix / item["evidencia"])
            return sorted(items, key=lambda item: int(item["numero"]))
    return [dict(numero=n, controle="Sem registro do ciclo", experimento="Sem registro do ciclo",
                 resultado="Sem observação do ciclo disponível nesta cópia.",
                 pendencia=pending, evidencia="") for n, (_, _, pending) in TOPICS.items()]


def sources(n):
    paths = {
        1: [LEAF + "servidor.crt", *("tmp/falha01/" + x + ".crt" for x in ("valido", "vencido", "san-errado"))],
        2: [ROOT_CA, INTER],
        3: [LEAF + x for x in ("raiz.crl", "intermediaria.crl", "descartavel.crt")],
        4: ["servidor/nginx/nginx.conf", "caderno/etapa-05-servidor-web.md"],
        5: [BENCH.with_suffix(".csv"), BENCH.with_suffix(".json")],
        6: ["caderno/etapa-08-dados-em-repouso.md", "docs/AUDITORIA.md"],
        7: ["caderno/etapa-07-sessao.md", "docs/AUDITORIA.md"],
    }
    if n == 1:
        paths[n].extend(sorted((OUT / "observacoes").glob("*.md")))
    paths[n].append(ciclo()[n - 1]["evidencia"])
    return [str(p) for p in paths[n] if Path(p).is_file()]


DIDACTIC = {
    1: "O navegador confere duas coisas: se o certificado ainda vale e se identifica o endereço aberto.",
    2: "A raiz delega poderes à intermediária. As extensões do certificado dizem o que ela pode assinar.",
    3: "Um certificado pode perder a autorização enquanto ainda está no prazo. O servidor consulta uma lista assinada para saber disso.",
    4: "Cliente e servidor negociam como proteger a conexão. O servidor aceita apenas as combinações previstas na ficha.",
    5: "O banco guarda uma derivação da senha. Um valor aleatório por cadastro distingue senhas iguais. Memória e iterações tornam cada cálculo mais caro.",
    6: "O nonce é um valor usado uma vez por chave. O envelope protege a chave de cada arquivo e também precisa de um nonce próprio.",
    7: "O cookie acompanha o navegador após o login. A assinatura permite ao servidor detectar se o conteúdo da sessão foi alterado.",
}


def interactive():
    return sys.stdin.isatty() and sys.stdout.isatty()


def clear_screen():
    if interactive() and os.environ.get("TERM") != "dumb":
        print("\033[2J\033[H", end="", flush=True)


def erase_prompt():
    if interactive() and os.environ.get("TERM") != "dumb":
        print("\033[1A\033[2K", end="")


def pause():
    if interactive():
        input("Enter para voltar ao menu › ")


def panel(title, rows, banner=False):
    width = shutil.get_terminal_size((80, 24)).columns
    if Console and sys.stdout.isatty():
        console = Console(highlight=False, width=min(width, 110))
        table = Table.grid(padding=(0, 2), expand=True)
        stacked = width < 65
        if not stacked:
            table.add_column(style="bold #79cbae", max_width=42 if title == "Menu da central" else 30)
        table.add_column(ratio=1)
        for label, value in rows:
            style = "green" if value.startswith((OK, "Comprovado", "█")) else ""
            if value.startswith(("Sem ", "Pendente", "Parcialmente")):
                style = "yellow"
            if stacked:
                table.add_row(Text(label, style="bold #79cbae"))
                table.add_row(Text(value, style=style))
            else:
                table.add_row(Text(label), Text(value, style=style))
        console.print(Panel(table, title=Text(title, style="bold white" if banner else "bold #79cbae"),
                            title_align="left", border_style="blue" if banner else "#396b81",
                            style="white on #142b45" if banner else "", padding=(0, 1)))
        return
    if not interactive():
        print("\n" + title)
        for label, value in rows:
            print(f"{label}  {value}")
        return
    width = max(12, min(width, 110))
    interior = width - 4
    accent = "\033[1;32m" if "NO_COLOR" not in os.environ and os.getenv("TERM") != "dumb" else ""
    reset = "\033[0m" if accent else ""
    print("╭" + "─" * (width - 2) + "╮")
    for line in textwrap.wrap(title, interior):
        print(f"│ {accent}{line:<{interior}}{reset} │")
    print("├" + "─" * (width - 2) + "┤")
    label_width = min(42 if title == "Menu da central" else 36, max(len(label) for label, _ in rows))
    for label, value in rows:
        if width >= 65:
            lines = textwrap.wrap(value, interior - label_width - 2) or [""]
            lines = [f"{label if i == 0 else '':<{label_width}}  {line}" for i, line in enumerate(lines)]
        else:
            lines = textwrap.wrap(f"{label}  {value}", interior)
        for line in lines:
            print(f"│ {line:<{interior}} │")
    print("╰" + "─" * (width - 2) + "╯")


def bar(done, total):
    filled = round(10 * done / total)
    return "█" * filled + "░" * (10 - filled) + f"  {done}/{total}"


def show(n, consulta=False):
    clear_screen()
    title, concept, _ = TOPICS[n]
    objective, _, explanation = concept.rstrip(".").partition(". ")
    expected, correction = LESSONS[n]
    item = next(r for r in ciclo() if int(r["numero"]) == n)
    panel(f"{n:02}  {title}", [
        ("Objetivo", objective + "."), ("Como funciona", DIDACTIC[n]),
        ("Conceito de segurança", explanation + "." if explanation else "Revogação mediante CRL assinada."),
        ("Resultado esperado", expected)], banner=True)
    panel("Observações do ciclo acadêmico", [
        ("Resultado observado", item["resultado"]), ("Controle defensivo", item["controle"]),
        ("Experimento", item["experimento"]), ("Correção prevista", correction),
        ("Situação do reteste", "Consultar o registro de conclusão." if item["experimento"] == "Comprovado"
         else "Aceitação da folha válida confirmada em curl e OpenSSL. Conferência no Safari pendente."
         if n == 1 and item["experimento"] == "Parcialmente comprovado"
         else "Reteste supervisionado sem conclusão registrada."),
        ("Atividades supervisionadas pendentes", item["pendencia"])])
    keys = [k for k in CHECKS if k.startswith(str(n))]
    current = history()
    checks = []
    for k in keys:
        checks.append((k.upper(), CHECKS[k]))
        if k in current:
            row, path = current[k]
            checks.append((row["estado"], f"{row['observado']} · {row['fim']} · {path}"))
        else:
            checks.append(("Situação", "Sem registro neste commit."))
    panel("Verificações defensivas disponíveis · commit atual", checks)
    panel("Evidências disponíveis", [("Caderno", str(caderno(n)))] +
          [("Registro do ciclo" if path == item["evidencia"] else "Material", path) for path in sources(n)] +
          [("Ficha individual", str(f)) for f in manual_files(n)])
    if consulta:
        input("Enter para voltar ao menu › ")
        return
    choices = "V verificar · I criar ficha individual · Enter voltar"
    if n == 1:
        choices += " · C identificar certificado servido em 9443"
    while True:
        choice = input(choices + " › ").strip().lower()
        if choice in ("", "0", "00"):
            return
        if choice == "v":
            execution(keys)
        elif choice == "i":
            individual(n)
        elif n == 1 and choice == "c":
            identify_lab()
        else:
            erase_prompt()
            choices = "Opção inválida. V, I" + (", C" if n == 1 else "") + " ou Enter para voltar"
            continue
        pause()
        return


def report(consulta=False):
    current = history()
    if not current:
        print("Consulta ao relatório histórico. A data, a branch e o commit abaixo identificam a execução.")
        print((OUT / "relatorio.md").read_text().partition("## Experimentos e registros individuais")[0])
        print("Ciclo defensivo de 10/12/2026 · base ba98af0 · execução automatizada")
        for n, item in enumerate(ciclo(), 1):
            print(f"\n{n:02} · {TOPICS[n][0]}\n{summary(n)}\nEvidência · {item['evidencia']}")
        print(manual_progress())
        return
    branch, commit = identity()
    lines = ["# Banco Sertão — Secure Vault", "", "IFMT · Engenharia da Computação · Anthony e Letícia", "",
             FIX, "", f"Consolidação em {now()} · {branch} · {commit}", "",
             "## Construção", "", "Situação registrada em [STATUS](../../docs/STATUS.md) e na "
             "[auditoria técnica](../../docs/AUDITORIA.md). A conferência individual permanece em aberto.", ""]
    for line in Path("docs/STATUS.md").read_text().splitlines():
        parts = [part.strip() for part in line.split("|")]
        if len(parts) > 4 and parts[1] in "1 2 3 4 5 6 7 8".split():
            notebook = next(Path("caderno").glob(f"etapa-{int(parts[1]):02}-*.md"))
            lines.append(f"- {parts[1]}. {parts[2]} — {parts[3]}. [Caderno](../../{notebook})")
    lines.extend(["", "## Verificações defensivas", "", progress(current) + ".",
                  "Cada critério abaixo conta uma vez. Usa-se o último registro do commit indicado. "
                  "O horário identifica o estado observado. A porcentagem cobre apenas este inventário técnico.", ""])
    for k, name in CHECKS.items():
        if k not in current:
            lines.append(f"- **PENDENTE** · {name}. Sem execução registrada.")
        else:
            row, path = current[k]
            detail = row["observado"].replace("\n", " · ")
            lines.append(f"- **{row['estado']}** · {name}. {detail} [{row['fim']}]({path.relative_to(OUT)})")
    lines.extend(["", "## Experimentos e registros individuais", "", manual_progress(), ""])
    for n, (title, _, pending) in TOPICS.items():
        lines.extend([f"### {n:02} · {title}", "", summary(n), "", pending, "",
                      f"[Caderno da falha](../../{caderno(n)})", ""])
        lines.extend(["Material local disponível · " + ", ".join(f"`{p}` (somente no laboratório)" if p.startswith("tmp/") else f"[{p}](../../{p})" for p in sources(n)), ""])
        for f in manual_files(n):
            lines.extend([f"[Ficha individual para revisão]({f.relative_to(OUT)})", ""])
    lines.extend(["## Conclusão", "", "As verificações acima cobrem a versão segura e os artefatos públicos. "
                  "A validação acadêmica das sete experiências depende das evidências e conclusões pessoais de Anthony e Letícia. "
                  "A incorporação de código gerado à entrega aguarda decisão do professor. "
                  "[Declaração de uso de IA](../../docs/USO_DE_IA.md)", ""])
    if consulta:
        print("\n".join(lines))
        return
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "relatorio-atual.md"
    tmp = OUT / (uuid4().hex + ".tmp")
    tmp.write_text("\n".join(lines))
    tmp.replace(path)
    print("\n".join(lines), "\nRelatório salvo em", path)


def dashboard():
    branch, commit = identity()
    try:
        flags = services()
        services_text = " · ".join(f"{name} {'ativo' if active else 'indisponível'}"
                                   for name, active in zip(("app", "nginx"), flags))
    except (OSError, ValueError, subprocess.TimeoutExpired):
        services_text = "consulta local indisponível"
    panel("Banco Sertão — Secure Vault", [
        ("IFMT", "Engenharia da Computação · Anthony e Letícia · Ficha 03"),
        ("Ambiente local", f"{branch} · {commit[:7]} · {services_text}")], banner=True)
    runs = recorded_runs()
    full = next((run for run in reversed(runs) if len(run[3]) == len(CHECKS)), None)
    rows = []
    for label, run in (("Última execução defensiva", runs[-1] if runs else None), ("Última bateria completa", full)):
        if run:
            end, _, origin, results = run
            passed = sum(row["estado"] == OK for row in results.values())
            rows.append((label, f"{bar(passed, len(results))} aprovados · {end:%d/%m/%Y %H:%M:%S %z} · commit {origin[:7]}"))
        else:
            rows.append((label, "Sem registro"))
    current = history(runs, commit)
    current_text = "Sem execução registrada"
    if current:
        states = [r["estado"] for r, _ in current.values()]
        current_text = (f"{states.count(OK)} aprovados · {states.count(FAIL)} reprovados · "
                        f"{states.count(WAIT)} pendentes · {len(current)}/{len(CHECKS)} avaliados")
    rows.append((f"Commit atual · {commit[:7]}", current_text))
    experiments = ciclo()
    complete = sum(item["experimento"] == "Comprovado" for item in experiments)
    rows.extend([("Experimentos integrais", bar(complete, len(TOPICS)) + " comprovados no ciclo"),
                 ("Registros individuais", bar(sum(len(individual_status(n)) for n in TOPICS), 2 * len(TOPICS)) + " fichas preenchidas")])
    panel("Painel de acompanhamento", rows)
    options = [(f"{n:02}", title.split(" · ")[0]) for n, (title, _, _) in TOPICS.items()]
    options.extend([("08", "Bateria defensiva"), ("09", "Relatório consolidado"),
                    ("10", "Conferência da versão segura"), ("00", "Sair")])
    if interactive() and shutil.get_terminal_size().columns >= 76:
        half = (len(options) + 1) // 2
        entries = []
        for i, (key, title) in enumerate(options[:half]):
            right = "   ".join(options[i + half]) if i + half < len(options) else ""
            entries.append((key + "   " + title, right))
        panel("Menu da central", entries)
    else:
        panel("Menu da central", options)


def main():
    parser = argparse.ArgumentParser(description="Central de Testes · Banco Sertão")
    parser.add_argument("--consulta", action="store_true", help="navegar sem gerar registros ou iniciar verificações")
    consulta = parser.parse_args().consulta
    while True:
        clear_screen()
        dashboard()
        prompt = ("Consulta · " if consulta else "") + "Selecione uma opção › "
        while True:
            raw = input(prompt).strip()
            if re.fullmatch(r"0?[0-9]|10", raw):
                break
            erase_prompt()
            prompt = "Use um número de 0 a 10 › "
        choice = int(raw)
        if choice == 0:
            return
        if choice in TOPICS:
            show(choice, consulta)
            continue
        clear_screen()
        if choice == 9:
            report(consulta)
        elif consulta:
            keys = CHECKS if choice == 8 else ["9a"]
            panel("Consulta · " + ("Bateria defensiva" if choice == 8 else "Versão segura"),
                  [(k.upper(), CHECKS[k]) for k in keys])
        else:
            execution(CHECKS if choice == 8 else ["9a"])
        pause()


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nCentral encerrada.")
