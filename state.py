def carregar_start(arquivo="state.txt"):
    try:
        with open(arquivo, "r") as f:
            return int(f.read().strip())
    except:
        return 0

def salvar_start(start, arquivo="state.txt"):
    with open(arquivo, "w") as f:
        f.write(str(start))
