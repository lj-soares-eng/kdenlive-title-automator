import xml.etree.ElementTree as ET
import sys
import os

def popular_textos(arquivo_kdenlive, arquivo_txt):
    if not os.path.exists(arquivo_kdenlive) or not os.path.exists(arquivo_txt):
        print("Erro: Verifique se ambos os arquivos existem.")
        return

    # Lê as frases do TXT
    with open(arquivo_txt, 'r', encoding='utf-8') as f:
        frases = [linha.strip() for linha in f if linha.strip()]
    
    tree = ET.parse(arquivo_kdenlive)
    root = tree.getroot()
    
    frase_idx = 0
    for producer in root.findall('producer'):
        if frase_idx >= len(frases):
            break
            
        is_title = False
        for prop in producer.findall('property'):
            if prop.get('name') == 'mlt_service' and prop.text == 'kdenlivetitle':
                is_title = True
                break
        
        if is_title:
            for prop in producer.findall('property'):
                if prop.get('name') == 'xmldata':
                    try:
                        inner_root = ET.fromstring(prop.text)
                        content_node = inner_root.find(".//content")
                        if content_node is not None:
                            texto_nova_frase = frases[frase_idx]
                            content_node.text = texto_nova_frase
                            prop.text = ET.tostring(inner_root, encoding='unicode')
                            print(f"Inserido no título {frase_idx+1}: {texto_nova_frase}")
                            frase_idx += 1
                    except Exception as e:
                        print(f"Erro ao processar dados do título: {e}")
                    break
                    
    output = f"populado_{arquivo_kdenlive}"
    tree.write(output, encoding='utf-8', xml_declaration=True)
    print(f"\nConcluído! {frase_idx} frases inseridas. Arquivo salvo como: {output}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python popular_titulos.py <projeto.kdenlive> <frases.txt>")
    else:
        popular_textos(sys.argv[1], sys.argv[2])
