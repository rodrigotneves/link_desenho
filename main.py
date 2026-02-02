from pathlib import Path

# ===== CONFIGURAÇÕES =====
PASTA_BASE = r"\\10.120.20.10\Departamento\R13\DESENHOS\CLIENTES"
ARQUIVO_TXT = "lista_desenhos.txt"
ARQUIVO_HTML = "desenhos.html"
# =========================

def montar_caminho(codigo):
    partes = codigo.split("-")

    nivel1 = partes[0]
    nivel2 = f"{partes[0]}-{partes[1]}"
    nivel3 = f"{partes[0]}-{partes[1]}-{partes[2]}"

    return Path(PASTA_BASE, nivel1, nivel2, nivel3, codigo)

def procurar_arquivos(pasta):
    ipts, iams = [], []

    if pasta.exists():
        for arquivo in pasta.iterdir():
            if arquivo.suffix.lower() == ".ipt":
                ipts.append(arquivo)
            elif arquivo.suffix.lower() == ".iam":
                iams.append(arquivo)

    return sorted(ipts), sorted(iams)

def botao_copiar(texto, label):
    return f"""
    <button onclick="copiar('{texto}')">{label}</button>
    """

def lista_html(arquivos):
    if not arquivos:
        return "<span style='color:#999'>Nenhum encontrado</span>"

    itens = ""
    for arq in arquivos:
        caminho = str(arq).replace("\\", "\\\\")
        itens += f"<li>{botao_copiar(caminho, arq.name)}</li>"

    return f"<ul>{itens}</ul>"

def gerar_html(registros):
    linhas = []

    for codigo, pasta, ipts, iams in registros:
        pasta_str = str(pasta).replace("\\", "\\\\")
        linhas.append(f"""
        <tr>
            <td>
                {botao_copiar(pasta_str, f"<strong>{codigo}</strong>")}
            </td>
            <td>{lista_html(ipts)}</td>
            <td>{lista_html(iams)}</td>
        </tr>
        """)

    return f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Desenhos Inventor</title>
<style>
    body {{ font-family: Arial, sans-serif; }}
    table {{ border-collapse: collapse; width: 100%; }}
    th, td {{ border: 1px solid #ccc; padding: 8px; vertical-align: top; }}
    th {{ background-color: #f2f2f2; }}
    ul {{ margin: 0; padding-left: 18px; }}
    button {{
        background: none;
        border: none;
        color: #0066cc;
        cursor: pointer;
        padding: 0;
        font-size: 14px;
    }}
    button:hover {{
        text-decoration: underline;
    }}
</style>

<script>
function copiar(texto) {{
    navigator.clipboard.writeText(texto)
        .then(() => {{
            alert("Caminho copiado para a área de transferência!");
        }})
        .catch(err => {{
            alert("Falha ao copiar: " + err);
        }});
}}
</script>
</head>
<body>

<h2>Lista de Desenhos Inventor</h2>

<table>
<tr>
    <th>DESENHO (copiar pasta)</th>
    <th>IPT (copiar caminho)</th>
    <th>IAM (copiar caminho)</th>
</tr>
{''.join(linhas)}
</table>

</body>
</html>
"""

def main():
    registros = []

    with open(ARQUIVO_TXT, "r", encoding="utf-8") as f:
        codigos = [linha.strip() for linha in f if linha.strip()]

    for codigo in codigos:
        pasta = montar_caminho(codigo)
        ipts, iams = procurar_arquivos(pasta)
        registros.append((codigo, pasta, ipts, iams))

    html = gerar_html(registros)

    with open(ARQUIVO_HTML, "w", encoding="utf-8") as f:
        f.write(html)

    print("HTML gerado com sucesso:", ARQUIVO_HTML)

if __name__ == "__main__":
    main()
