# === Dados Globais ===
# Lista principal com todos os contatos
contatos = []
# Controlador de IDs automáticos
id_atual = 1

# === Funções de Utilidade ===

def exibir_menu():
    """Mostra as opções disponíveis para o usuário."""
    print("\n📘 === MENU PRINCIPAL ===")
    print("1 → Adicionar novo contato")
    print("2 → Mostrar contatos salvos")
    print("3 → Procurar contato por nome")
    print("4 → Editar contato existente")
    print("5 → Remover contato")
    print("6 → Encerrar programa")
    print("=" * 35)
    return input("Escolha uma opção: ")

def localizar_contato(id_busca):
    """Retorna o contato com base no ID informado."""
    for pessoa in contatos:
        if pessoa["id"] == id_busca:
            return pessoa
    return None

def exibir_contato(pessoa):
    """Formata e retorna um contato como texto."""
    return f"ID: {pessoa['id']} | Nome: {pessoa['nome']} | Telefone: {pessoa['telefone']} | Email: {pessoa['email']}"

# === Funções CRUD ===

def adicionar_contato():
    """Registra um novo contato na lista."""
    global id_atual

    print("\n➕ Adicionar Contato")
    nome = input("Nome completo: ")
    telefone = input("Telefone: ")
    email = input("E-mail: ")

    novo = {
        "id": id_atual,
        "nome": nome,
        "telefone": telefone,
        "email": email
    }

    contatos.append(novo)
    id_atual += 1

    print(f"✅ Contato '{nome}' salvo com sucesso! (ID: {novo['id']})")

def mostrar_contatos():
    """Exibe todos os contatos cadastrados."""
    print("\n📋 Contatos Registrados:")
    if not contatos:
        print("Nenhum contato na agenda.")
        return

    for pessoa in contatos:
        print(exibir_contato(pessoa))

def procurar_contato():
    """Permite pesquisar contatos pelo nome."""
    termo = input("\n🔎 Digite o nome (ou parte dele): ").strip().lower()
    achados = [p for p in contatos if termo in p["nome"].lower()]

    if not achados:
        print("Nenhum resultado encontrado.")
        return

    print(f"{len(achados)} resultado(s) encontrado(s):")
    for pessoa in achados:
        print(exibir_contato(pessoa))

def editar_contato():
    """Atualiza dados de um contato existente."""
    try:
        id_editar = int(input("\nDigite o ID do contato que deseja alterar: "))
    except ValueError:
        print("❌ ID inválido — precisa ser um número!")
        return

    pessoa = localizar_contato(id_editar)
    if pessoa is None:
        print("❌ Contato não encontrado.")
        return

    print("Pressione Enter para manter o dado atual.")
    novo_nome = input(f"Nome ({pessoa['nome']}): ") or pessoa["nome"]
    novo_tel = input(f"Telefone ({pessoa['telefone']}): ") or pessoa["telefone"]
    novo_email = input(f"E-mail ({pessoa['email']}): ") or pessoa["email"]

    pessoa["nome"], pessoa["telefone"], pessoa["email"] = novo_nome, novo_tel, novo_email

    print(f"✅ Contato '{pessoa['nome']}' atualizado com sucesso!")

def remover_contato():
    """Exclui um contato pelo ID informado."""
    try:
        id_remover = int(input("\nInforme o ID do contato que deseja remover: "))
    except ValueError:
        print("❌ ID inválido — digite um número!")
        return

    pessoa = localizar_contato(id_remover)
    if pessoa is None:
        print("❌ Contato não encontrado.")
        return

    print("Contato selecionado:")
    print(exibir_contato(pessoa))
    confirma = input("Tem certeza que deseja excluir? (s/n): ").lower()

    if confirma in ("s", "sim"):
        contatos.remove(pessoa)
        print("✅ Contato removido com sucesso!")
    else:
        print("Operação cancelada.")

# === Função Principal ===

def iniciar_agenda():
    """Executa o sistema principal."""
    while True:
        opcao = exibir_menu()

        if opcao == "1":
            adicionar_contato()
        elif opcao == "2":
            mostrar_contatos()
        elif opcao == "3":
            procurar_contato()
        elif opcao == "4":
            editar_contato()
        elif opcao == "5":
            remover_contato()
        elif opcao == "6":
            print("\n👋 Saindo... Até logo!")
            break
        else:
            print("⚠️ Opção inválida, tente novamente.")

        input("\nPressione Enter para continuar...")

# === Execução ===
if __name__ == "__main__":
    iniciar_agenda()
 