from datetime import datetime

ARQUIVO_GLOBAL = "all_links.txt"


def _gerar_nome_execucao(prefixo="run"):
    agora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return f"{prefixo}_{agora}.txt"


def salvar_links(links):
    #  carrega histórico global
    try:
        with open(ARQUIVO_GLOBAL, "r", encoding="utf-8") as f:
            existentes = set(l.strip() for l in f)
    except FileNotFoundError:
        existentes = set()

    links = set(links)  # remove duplicados da busca
    novos = [l for l in links if l not in existentes]

    #  salva no histórico global
    with open(ARQUIVO_GLOBAL, "a", encoding="utf-8") as f:
        for link in novos:
            f.write(link + "\n")

    #  salva só o resultado dessa execução
    arquivo_execucao = _gerar_nome_execucao()
    with open(arquivo_execucao, "w", encoding="utf-8") as f:
        for link in novos:
            f.write(link + "\n")

    return len(novos), arquivo_execucao
