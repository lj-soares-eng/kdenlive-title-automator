import xml.etree.ElementTree as ET
import sys
import os

def renomear_titulos(arquivo_kdenlive, prefixo="title"):
    if not os.path.exists(arquivo_kdenlive):
        print(f"Erro: Arquivo '{arquivo_kdenlive}' não encontrado.")
        return

    tree = ET.parse(arquivo_kdenlive)
    root = tree.getroot()
    
    count = 1
    for producer in root.findall('producer'):
        is_title = False
        # Verifica se o produtor é um título do Kdenlive
        for prop in producer.findall('property'):
            if prop.get('name') == 'mlt_service' and prop.text == 'kdenlivetitle':
                is_title = True
                break
        
        if is_title:
            for prop in producer.findall('property'):
                if prop.get('name') == 'kdenlive:clipname':
                    novo_nome = f"{prefixo}{count:03d}"
                    prop.text = novo_nome
                    print(f"Renomeando clip ID {producer.get('id')} para: {novo_nome}")
                    count += 1
                    break
                    
    output = f"renomeado_{arquivo_kdenlive}"
    tree.write(output, encoding='utf-8', xml_declaration=True)
    print(f"\nSucesso! Arquivo salvo como: {output}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python renomear_titulos.py <nome_do_projeto.kdenlive>")
    else:
        renomear_titulos(sys.argv[1])
