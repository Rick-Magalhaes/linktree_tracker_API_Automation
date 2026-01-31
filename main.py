from search import buscar_linktrees
from storage import salvar_links
from filtro import filtrar_perfis_linktree
from norm import normalizar_linktree
from state import carregar_start, salvar_start

def main():
    query = 'site:linktr.ee ("instagram" OR "insta") ("contato" OR "parcerias" OR "clique")'

    start = carregar_start()
    paginas_por_execucao = 5  # controla gasto da API

    for i in range(paginas_por_execucao):
        print(f"\n start={start}")

        links = buscar_linktrees(query, start=start)
        if not links:
            print("Sem mais resultados")
            break

        perfis = filtrar_perfis_linktree(links)
        perfis = [normalizar_linktree(p) for p in perfis]

        novos, _ = salvar_links(perfis)
        print(f"Novos perfis: {novos}")

        start += 10

        if novos == 0:
            print("Nenhum novo perfil, possivelmente esgotado")

    salvar_start(start)

if __name__ == "__main__":
    main()
