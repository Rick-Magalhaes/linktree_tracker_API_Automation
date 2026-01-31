from urllib.parse import urlparse

BLOQUEADOS = (
    "help.linktr.ee",
    "linktr.ee/marketplace",
    "linktr.ee/blog"
)

def filtrar_perfis_linktree(links):
    perfis = []

    for link in links:
        if not link:
            continue

        parsed = urlparse(link)

        # bloqueia subdomínios de ajuda
        if parsed.netloc != "linktr.ee":
            continue

        caminho = parsed.path.strip("/")

        # ignora caminhos institucionais
        if caminho.startswith(("s/", "blog", "marketplace")):
            continue

        # perfil válido tem só um segmento
        if "/" in caminho:
            continue

        perfis.append(link)

    return perfis
