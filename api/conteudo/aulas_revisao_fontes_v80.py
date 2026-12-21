"""V80: 87 pontos de estudo com fonte conferida, caso e pergunta de recuperação.
São complementos editoriais de escopo declarado, não certificação integral.
Toda a camada é de leitura: não altera aulas, matrículas ou respostas.
"""
from pathlib import Path
import json

DATE = "2026-12-21"
SCOPE = "Ponto específico conferido em fonte primária ou documentação oficial; exemplo e verificação autorais. Não certifica a aula integral."
ROOT = Path(__file__).parent
REFERENCES = {
    "AGG": "https://www.postgresql.org/docs/current/tutorial-agg.html",
    "JOIN": "https://www.postgresql.org/docs/current/queries-table-expressions.html",
    "ISOLEVEL": "https://www.postgresql.org/docs/current/transaction-iso.html",
    "CONSTRAINT": "https://www.postgresql.org/docs/current/ddl-constraints.html",
    "PRIV": "https://www.postgresql.org/docs/current/ddl-priv.html",
    "SELECT": "https://www.postgresql.org/docs/current/sql-select.html",
    "NORM": "https://learn.microsoft.com/en-us/office/troubleshoot/access/database-normalization-description",
    "MODELS": "https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models",
    "TX": "https://www.postgresql.org/docs/current/tutorial-transactions.html",
    "INDEX": "https://www.postgresql.org/docs/current/indexes-intro.html",
    "AGGF": "https://www.postgresql.org/docs/current/functions-aggregate.html",
    "HTTP": "https://www.rfc-editor.org/rfc/rfc9110.html",
    "OWASP": "https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/",
    "GIT": "https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging",
    "CI": "https://docs.github.com/en/actions/get-started/continuous-integration",
    "UML": "https://www.omg.org/spec/UML/2.5.1/",
    "QUALITY": "https://www.iso.org/standard/78176.html",
    "OOP": "https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/tutorials/oop",
    "SWEBOK": "https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf",
    "ISTQB": "https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf",
    "DESIGN": "https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles",
    "MICRO": "https://learn.microsoft.com/en-us/azure/architecture/microservices/design/interservice-communication",
    "ALGO": "https://xlinux.nist.gov/dads/HTML/binarySearch.html",
    "ARP": "https://www.rfc-editor.org/rfc/rfc826.html",
    "CIDR": "https://www.rfc-editor.org/rfc/rfc4632.html",
    "DNS": "https://www.rfc-editor.org/rfc/rfc1034.html",
    "DNSREC": "https://www.rfc-editor.org/rfc/rfc1035.html",
    "PRIVATE": "https://www.rfc-editor.org/rfc/rfc1918.html",
    "NAT": "https://www.rfc-editor.org/rfc/rfc3022.html",
    "UDP": "https://www.rfc-editor.org/rfc/rfc768.html",
    "ICMP": "https://www.rfc-editor.org/rfc/rfc792.html",
    "TCP": "https://www.rfc-editor.org/rfc/rfc9293.html",
    "CONGEST": "https://www.rfc-editor.org/rfc/rfc5681.html",
    "SNMP": "https://www.rfc-editor.org/rfc/rfc2863.html",
    "SYSLOG": "https://www.rfc-editor.org/rfc/rfc5424.html",
    "IPFIX": "https://www.rfc-editor.org/rfc/rfc7011.html",
    "MAC": "https://www.rfc-editor.org/rfc/rfc9542.html",
    "P2P": "https://www.rfc-editor.org/rfc/rfc3021.html",
    "CISCO": "https://www.cisco.com/site/br/pt/learn/topics/small-business/networking-basics.html",
    "FRAME": "https://spg.xgslb-v3.cisco.com/c/en/us/td/docs/routers/ios-xe/lan-wan/lan-wan/m_lsw-conf-rout-vlan.pdf",
    "VLAN": "https://www.cisco.com/c/en/us/support/docs/lan-switching/inter-vlan-routing/14976-50.html",
    "VPN": "https://csrc.nist.gov/pubs/sp/800/77/r1/final",
    "FW": "https://csrc.nist.gov/pubs/sp/800/41/r1/final",
    "AD": "https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-domain-services",
    "ADPROTO": "https://learn.microsoft.com/en-us/windows/win32/ad/about-active-directory-domain-services",
    "SRV": "https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/verify-srv-dns-records-have-been-created",
    "WINSVC": "https://learn.microsoft.com/pt-br/powershell/module/microsoft.powershell.management/get-service",
    "WINACL": "https://learn.microsoft.com/en-us/windows-hardware/drivers/ifs/access-control-list",
    "UMASK": "https://man7.org/linux/man-pages/man2/umask.2.html",
    "CHMOD": "https://man7.org/linux/man-pages/man2/chmod.2.html",
    "THREAD": "https://man7.org/linux/man-pages/man7/pthreads.7.html",
    "SCHED": "https://man7.org/linux/man-pages/man7/sched.7.html",
    "SYSCALL": "https://man7.org/linux/man-pages/man2/syscalls.2.html",
    "ACL": "https://man7.org/linux/man-pages/man5/acl.5.html",
    "PAGES": "https://www.kernel.org/doc/html/latest/mm/page_tables.html",
    "SYSTEMD": "https://www.freedesktop.org/software/systemd/man/latest/systemctl.html",
    "CONTAINER": "https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/",
    "IMAGE": "https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-an-image/",
    "VOLUME": "https://docs.docker.com/engine/storage/volumes/",
    "CLOUD": "https://csrc.nist.gov/pubs/sp/800/145/final",
    "RAID": "https://www.ibm.com/docs/en/power6?topic=arrays-raid-level-summary",
    "MD": "https://docs.kernel.org/admin-guide/md.html",
    "CHECK": "https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/manage/enable-or-disable-checkpoints-in-hyper-v",
    "HYPER": "https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/overview",
    "P2V": "https://learn.microsoft.com/en-us/sysinternals/downloads/disk2vhd",
    "ECC": "https://docs.kernel.org/driver-api/edac.html",
    "SCHEDV": "https://learn.microsoft.com/windows-server/virtualization/hyper-v/manage/manage-hyper-v-scheduler-types",
    "CPU": "https://cdrdv2-public.intel.com/835754/253668-sdm-vol-3a.pdf"
}


def targets():
    rows = json.loads((ROOT / "access_alvos_fontes_v80.json").read_text(encoding="utf-8"))
    if len(rows) != 87 or len({r["t"] for r in rows}) != 87:
        raise ValueError("Manifesto V80 inválido.")
    return rows


def build():
    manifest = targets()
    result = {}
    seen = set()
    for name in ("banco", "engenharia", "redes", "sistemas"):
        for raw in (ROOT / f"access_fontes_v80_{name}.txt").read_text(encoding="utf-8").splitlines():
            if not raw.strip():
                continue
            idx_s, codes, ref, title, explanation, question, answer = (x.strip() for x in raw.split("|"))
            idx = int(idx_s)
            if not 1 <= idx <= len(manifest) or idx in seen:
                raise ValueError(f"Alvo V80 duplicado/ausente: {idx}")
            if len(explanation) < 130 or len(answer) < 20 or not question.endswith("?"):
                raise ValueError(f"Revisão incompleta: {title}")
            urls = [REFERENCES[code] for code in codes.split(",")]
            if not all(url.startswith("https://") for url in urls):
                raise ValueError("Referência V80 inválida.")
            seen.add(idx)
            result[manifest[idx-1]["t"]] = {
                "title": title, "reference": ref, "urls": urls,
                "explanation": explanation, "question": question, "answer": answer,
                "date": DATE, "scope": SCOPE,
            }
    if len(result) != 87 or seen != set(range(1, 88)):
        raise ValueError("Revisão V80 incompleta.")
    return result


NOTES_V80 = build()
