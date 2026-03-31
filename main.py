# Joao Vitor demenech ra: 1726111321

def validar_evolucao(sequencia_str):
    elementos_validos = {
        "Te", "Fa", "Ag", "El", "Ps", "Fo", "Vo", "Gr", "Dr"
    }

    caminho = [e.strip() for e in sequencia_str.split('|') if e.strip()]
    
    if len(caminho) < 2:
        return False, "A validação deve ocorrer com no mínimo 2 elementos."

    for el in caminho:
        if el not in elementos_validos:
            return False, f"Elemento '{el}' é inválido. Use apenas as siglas permitidas."

    for i in range(len(caminho) - 1):
        atual = caminho[i]
        proximo = caminho[i+1]
        
        if (atual == "Ag" and proximo == "El") or (atual == "El" and proximo == "Ag"):
            return False, f"Conflito: {atual} não pode evoluir para {proximo}."
        
        if atual == "Vo" and proximo != "Dr":
            return False, f"Restrição: {atual} só pode evoluir para Dr (Dragão)."
        
        if atual == "Fo" and proximo not in ["Vo", "Dr"]:
            return False, f"Restrição: {atual} só pode evoluir para Vo ou Dr."
        
        if atual == "Fa" and proximo == "Ps":
            return False, f"Incompatibilidade: {atual} não evolui para Psíquicos."

    return True, "Evolução válida! Professor Carvalho aprovou o mapeamento."


print("-" * 50)
print("   SISTEMA DE MAPEAMENTO POKÉMON   ")
print("-" * 50)
print("Elementos: Te, Fa, Ag, El, Ps, Fo, Vo, Gr, Dr")
print("Exemplo: Te|El|Fa|Gr|Dr")
print("Digite 'sair' para encerrar.")

while True:
    entrada_usuario = input("\nInsira a sequência de evolução: ")
    
    if entrada_usuario.lower() == 'sair':
        print("Encerrando sistema... Boa sorte em sua jornada, treinador!")
        break
        
    sucesso, mensagem = validar_evolucao(entrada_usuario)
    
    if sucesso:
        print(f"✅ SUCESSO: {mensagem}")
    else:
        print(f"❌ ERRO: {mensagem}")