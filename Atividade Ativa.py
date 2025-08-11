#Coffee Shops Tia Rosa

from datetime import datetime

# Definindo as Classes

# Primeira classe para clientes
class Cliente:
    codigo_cliente = 1 #Essa é uma linha para que seja gerado codigos individuais para cada cliente
    # desta forma ficará mais fácil tanto localizar quanto saber quantos clientes cadastrado.
    def __init__ (self, nome, telefone, email, cpf):
        self.codigo = Cliente.codigo_cliente
        self.nome = nome
        self.telefone = telefone
        self.email = email
        self.cpf = cpf
        Cliente.codigo_cliente += 1 # linha para incrementar toda vez que um cliente for cadastrado

    def __str__(self):
        return f"Cod: {self.codigo} | Cliente: {self.nome} | E-mail: {self.email} | Tel: {self.telefone}"

# Segunda classe para Gerenciamento de Clientes
#Nesta classe que será realizada a mágica do cadastro, edição e exclusão de cliente
class GerenciamentoDeCliente:
    def __init__ (self):
        self.clientes = []
    # Metodo para buscar cadastro de maneira centralizada (Sempre que for precisor localizar cadastro de um cliente essa função sera chamada)
    def buscar_cliente(self, codigo=None, telefone=None, email=None, cpf=None):
        if codigo is not None:
            for cliente in self.clientes:
                if cliente.codigo == codigo:
                    return cliente
        elif telefone is not None:
            for cliente in self.clientes:
                if cliente.telefone == telefone:
                    return cliente
        elif email is not None:
            for cliente in self.clientes:
                if cliente.email == email:
                    return cliente
        elif cpf is not None:
            for cliente in self.clientes:
                if cliente.cpf == cpf:
                    return cliente
        return None
    #Bloco para excluir um cadastro
    def excluir_cadastro(self, codigo=None, telefone=None, email=None, cpf=None):
        cliente_a_excluir = self.buscar_cliente(codigo, telefone, email, cpf)
        if cliente_a_excluir:
            self.clientes.remove(cliente_a_excluir)
            print(f"Cadastro de '{cliente_a_excluir.nome}' excluído com sucesso!")
        else:
            print("Nenhum cadastro encontrado com os critérios fornecidos.")
    
    #Bloco para edidar os dados cadastrados
    def editar_cadastro(self, codigo=None, telefone=None, email=None, cpf=None, novo_telefone=None, novo_email=None):
        cliente_a_editar = self.buscar_cliente(codigo, telefone, email, cpf)
        if cliente_a_editar:
            if novo_email is not None:
                cliente_a_editar.email = novo_email
                print(f"E-mail do cliente '{cliente_a_editar.nome}' Cód: {cliente_a_editar.codigo} alterado com sucesso.")
            if novo_telefone is not None:
                cliente_a_editar.telefone = novo_telefone
                print(f"Telefone do cliente '{cliente_a_editar.nome}' Cód: {cliente_a_editar.codigo} alterado com sucesso.")
            if novo_email is None and novo_telefone is None:
                print("Nenhuma alteração feita.")
        else:
            print("Cliente não encontrado.")
    #Bloco para adicionar um cadastro
    def adicionar_cliente(self, nome, telefone, email, cpf):
        novo_cadastro = Cliente(nome, telefone, email, cpf)
        self.clientes.append(novo_cadastro)
        print(f"Cliente '{nome}' (Cód: {novo_cadastro.codigo}) Adicionado com sucesso!")
        return novo_cadastro
    
    #Chamada de lista para verificar todos os cadastros
    def listar_clientes(self):
        if not self.clientes:
            print("Lista vazia.")
        else:
            print("\n#---# Lista de Clientes #---#")
            for cliente in self.clientes:
                print(cliente)
            print("#---------------------------#\n")

# Terceira Classe Estoque
#Definição do estoque e modo de exibição e manutenção do estoque.
class Estoque:
    codigo_produto = 1
    def __init__ (self, produto, unidade_medida, quantidade_minima, quantidade):
        self.codigoProduto = Estoque.codigo_produto
        self.produto = produto
        self.quantidadeMinima = quantidade_minima
        self.quantidade = quantidade
        self.unMedida = unidade_medida
        Estoque.codigo_produto += 1
    
    def __str__(self):
        # Formato de exibição Ex:Cód: 1 Produto: Café Arabe Grão | Qtd: 100 kg | Mín: 5 kg
        return f"Cód: {self.codigoProduto} | Produto: {self.produto} | Qtd: {self.quantidade} {self.unMedida} | Mín: {self.quantidadeMinima} {self.unMedida}"
    #Neste bloco adicionamos quantidade do produto 
    def adicionar_estoque(self, valor):
        if valor > 0: #linha para verificar que o valor seja maior do que 0
            self.quantidade += valor
            print(f"Estoque de {self.produto} atualizado para {self.quantidade} {self.unMedida}")
            #Estoque de Café Arabe Grão atualizado para 120 kg(No exemplo adicionamos 20kg monstrando o valor atualizado)
        else:
            print("Valor inválido. A quantidade a ser adicionada deve ser positiva.")
    #Neste bloco removemos a quantidade do produto desejado e tambem verficamos se temos estoque suficiente do produto
    def remover_estoque(self, valor):
        if valor > 0 and self.quantidade >= valor:
            self.quantidade -= valor
            print(f"Estoque de {self.produto} reduzido para {self.quantidade} {self.unMedida}")#Estoque de Copos Descartáveis 200ml reduzido para 30 unidades
        elif valor <= 0:
            print("Valor inválido. A quantidade a remover deve ser positiva.")
        else:
            print(f"Estoque insuficiente de {self.produto}. Disponível: {self.quantidade} {self.unMedida}")

# Quarta Classe Gerenciamento de estoque
#Aqui será onde iremos fazer o gereciamento como abastecer e adicionar novos produtos.
class GerenciamentoDeEstoque:
    def __init__(self):
        self.produtos = []
    
    def adicionar_item(self, produto, unidade_medida, quantidade_minima=0, quantidade=0):
        novo_produto = Estoque(produto, unidade_medida, quantidade_minima, quantidade)
        self.produtos.append(novo_produto)
        print(f"Item '{produto}' Cód {novo_produto.codigoProduto} adicionado ao estoque.")

    
    def registrar_consumo(self, codigo_item, quantidade):
        item = self.buscar_codigo(codigo_item)
        if item:
            item.remover_estoque(quantidade)
    
    
    def abastecer_estoque(self, codigo_item, quantidade):
        item = self.buscar_codigo(codigo_item)
        if item:
            item.adicionar_estoque(quantidade)

    # Lista todo o estoque
    def listar_itens(self):
        if not self.produtos:
            print("O estoque está vazio.")
        else:
            print("\n---#--- Estoque Coffee Shop ---#---")
            for item in self.produtos:
                print(item)
            print("-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-\n")
    
    # Verifica todo o estoque
    def verificar_estoque_baixo(self):
        baixo_estoque = [produto for produto in self.produtos if produto.quantidade < produto.quantidadeMinima]
        if not baixo_estoque:
            print("Nenhum item com estoque baixo.")
        else:
            print("\n---#--- Alerta! Alguns itens estão com Baixo estoque ---#---")
            for item in baixo_estoque:
                print(f">>> {item.produto} (Cód:{item.codigoProduto}) - Atual: {item.quantidade} {item.unMedida} - Mínimo: {item.quantidadeMinima} {item.unMedida}")
            print("-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-\n")

    # Metodo para buscar itens no estoque por codigo
    def buscar_codigo(self, codigo):
        for item in self.produtos:
            if item.codigoProduto == codigo:
                return item
        print(f"Erro: Nenhum produto encontrado com o código {codigo}")
        return None

# Quinta Classe Cardapio
class ItemCardapio:
    codigo_item_gerador = 1
    def __init__(self, nome, descricao, valor):
        self.nome = nome
        self.descricao = descricao
        self.valor = valor
        self.codigo = ItemCardapio.codigo_item_gerador
        ItemCardapio.codigo_item_gerador += 1

    def __str__(self):
        # Formato de exibição mais limpo
        return f"Cód: {self.codigo} - {self.nome} - R${self.valor:.2f}\nDescrição: {self.descricao}"

# Sexta Classe Gerenciamento do cardápio
class GerenciamentoDeCardapio:
    def __init__(self):
        self.itens = []

    def adicionar_item(self, nome, descricao, valor):
        novo_item = ItemCardapio(nome, descricao, valor)
        self.itens.append(novo_item)
        print(f"Item '{nome}' adicionado ao cardápio e gerou o Cód: {novo_item.codigo}.")
        return novo_item
    
    # 
    def listar_cardapio(self):
        if not self.itens:
            print("Ainda não há pratos a serem listados.")
        else:
            print("\n---#--- Cardápio Coffee Shops Tia Rosa ---#--- ")
            for item in self.itens:
                print(item)
                print("------------------------------------------")
            print("-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-\n")

    def buscar_codigo(self, codigo):
        for item in self.itens:
            if item.codigo == codigo:
                return item
        print(f"Erro: Nenhum item encontrado com o código {codigo}")
        return None
    #Aqui sera removido um item do cardapio
    def remover_item(self, codigo):
        excluir_item = self.buscar_codigo(codigo)
        if excluir_item:
            self.itens.remove(excluir_item)
            print(f"O item '{excluir_item.nome}' Código: {excluir_item.codigo} foi removido do cardápio com sucesso.")
        else:
            print("Item não encontrado.")

    #Neste bloco poderá ser feita edição, do nome, descrição ou valor do item.
    def editar_item(self, codigo, novo_nome=None, nova_descricao=None, novo_valor=None):
        item_a_editar = self.buscar_codigo(codigo)
        if item_a_editar:
            alteracao = False
            if novo_nome:
                item_a_editar.nome = novo_nome
                alteracao = True
            
            if nova_descricao:
                item_a_editar.descricao = nova_descricao
                alteracao = True
                
            if novo_valor:
                item_a_editar.valor = novo_valor
                alteracao = True
            
            if alteracao:
                print(f"O item '{item_a_editar.nome}' (Cód: {item_a_editar.codigo}) foi alterado com sucesso.")
            else:
                print("Nenhuma alteração feita.")
        else:
            print("Item não encontrado.")

# Sétima Classe Comanda
class Comanda:
    numero_pedido_gerador = 1
    def __init__(self, mesa, cliente=None, desconto_percentual=0):
        self.mesa = mesa
        self.itens_pedido = []
        self.numero_pedido = Comanda.numero_pedido_gerador
        self.data_hora = datetime.now()
        self.cliente = cliente
        self.desconto_percentual = desconto_percentual
        Comanda.numero_pedido_gerador += 1

    def adicionar_item_a_comanda(self, item, quantidade):
        self.itens_pedido.append({'item': item, 'quantidade': quantidade})

# Oitava Classe Gerenciador de comandas
class GerenciadorDePedidos:
    def __init__(self, gerenciador_clientes, gerenciador_cardapio):
        self.pedidos = []
        self.gerenciadorClientes = gerenciador_clientes
        self.gerenciadorCardapio = gerenciador_cardapio

    # Aqui geramos os pedidos
    def adicionar_novo_pedido(self, mesa, cliente_encontrado=None, desconto=0):
        novo_pedido = Comanda(mesa, cliente=cliente_encontrado, desconto_percentual=desconto)
        self.pedidos.append(novo_pedido)
        print(f"Pedido número {novo_pedido.numero_pedido} aberto para mesa {novo_pedido.mesa}.")
        return novo_pedido
    
    # Aqui cupom do pedido com os valores a serem pagos
    def gerar_cupom_fiscal(self, pedido):
        print("\n---#--- Coffee Shops Tia Rosa ---#---")
        print("    ---#--- Cupom Fiscal ---#--- ")
        if pedido.cliente:
            print(f"Cliente: {pedido.cliente.nome}")
        print(f"Pedido: {pedido.numero_pedido} | Mesa: {pedido.mesa}")
        print(f"Abertura: {pedido.data_hora.strftime('%d/%m/%Y %H:%M:%S')}")
        print("-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-\n")

        valor_bruto = 0
        for item_pedido in pedido.itens_pedido:
            item = item_pedido['item']
            quantidade = item_pedido['quantidade']
            valor_item = item.valor * quantidade
            valor_bruto += valor_item
            print(f"{item.nome} ({quantidade}x) - R${valor_item:.2f}")

        print("-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-\n")
        print(f"Subtotal: R${valor_bruto:.2f}")
        
        if pedido.desconto_percentual > 0:
            valor_desconto = valor_bruto * (pedido.desconto_percentual/100)
            valor_final = valor_bruto - valor_desconto
            print(f"Desconto ({pedido.desconto_percentual}%): - R${valor_desconto:.2f}")
            print(f"Total a Pagar: R${valor_final:.2f}")
        else:
            # Formato de exibição corrigido
            print(f"Total: R${valor_bruto:.2f}") 
        print("-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-\n")


### --- Menu Interativo Principal --- ###

if __name__ == "__main__":
    # Instancia as classes gerenciadoras uma única vez
    gerenciador_clientes = GerenciamentoDeCliente()
    gerenciador_cardapio = GerenciamentoDeCardapio()
    gerenciador_pedidos = GerenciadorDePedidos(gerenciador_clientes, gerenciador_cardapio)
    gerenciador_estoque = GerenciamentoDeEstoque()

    # Populando o sistema com dados iniciais para o teste
    gerenciador_clientes.adicionar_cliente("Ana Silva", "11987654321", "ana@email.com", "111.222.333-44")
    gerenciador_clientes.adicionar_cliente("Bruno Lima", "21998765432", "bruno@email.com", "555.666.777-88")
    gerenciador_cardapio.adicionar_item("Café Expresso", "Um café encorpado e saboroso.", 5.50)
    gerenciador_cardapio.adicionar_item("Cappuccino", "Café com leite vaporizado e uma pitada de canela.", 9.00)
    gerenciador_cardapio.adicionar_item("Pão de Queijo", "Tradicional pão de queijo quentinho e crocante.", 4.50)
    gerenciador_cardapio.adicionar_item("Bolo de Cenoura", "Bolo de delicioso de Cenoura com cobertura de chocalate amargo.", 8.50)
    gerenciador_estoque.adicionar_item("Café em grãos", "kg", 5, 20)
    
    while True:
        
        print("--- Menu Principal ---")
        print("1. Gerenciar Clientes")
        print("2. Gerenciar Cardápio")
        print("3. Gerenciar Pedidos")
        print("4. Gerenciar Estoque")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ")

        # --- Opção 1: Gerenciar Clientes ---
        if opcao == '1':
            while True:
                
                print("--- Gerenciamento de Clientes ---")
                print("1. Adicionar Cliente")
                print("2. Listar Clientes")
                print("3. Editar Cliente")
                print("4. Excluir Cliente")
                print("5. Voltar ao menu principal")
                sub_opcao = input("Escolha uma opção: ")

                if sub_opcao == '1':
                    nome = input("Nome: ")
                    telefone = input("Telefone: ")
                    email = input("Email: ")
                    cpf = input("CPF: ")
                    gerenciador_clientes.adicionar_cliente(nome, telefone, email, cpf)
                elif sub_opcao == '2':
                    gerenciador_clientes.listar_clientes()
                elif sub_opcao == '3':
                    cpf = input("Digite o CPF do cliente a ser editado: ")
                    novo_tel = input("Novo Telefone (deixe em branco para não alterar): ")
                    novo_email = input("Novo Email (deixe em branco para não alterar): ")
                    gerenciador_clientes.editar_cadastro(cpf=cpf, novo_telefone=novo_tel or None, novo_email=novo_email or None)
                elif sub_opcao == '4':
                    cpf = input("Digite o CPF do cliente a ser excluído: ")
                    gerenciador_clientes.excluir_cadastro(cpf=cpf)
                elif sub_opcao == '5':
                    break
                else:
                    print("Opção inválida.")
                input("Pressione Enter para continuar...")

        # --- Opção 2: Gerenciar Cardápio ---
        elif opcao == '2':
            while True:
                
                print("--- Gerenciamento de Cardápio ---")
                print("1. Adicionar Item")
                print("2. Listar Cardápio")
                print("3. Editar Item")
                print("4. Excluir Item")
                print("5. Voltar ao menu principal")
                sub_opcao = input("Escolha uma opção: ")

                if sub_opcao == '1':
                    nome = input("Nome do item: ")
                    descricao = input("Descrição: ")
                    valor = float(input("Valor: "))
                    gerenciador_cardapio.adicionar_item(nome, descricao, valor)
                elif sub_opcao == '2':
                    gerenciador_cardapio.listar_cardapio()
                elif sub_opcao == '3':
                    codigo = int(input("Código do item a ser editado: "))
                    novo_nome = input("Novo nome (deixe em branco para não alterar): ")
                    nova_desc = input("Nova descrição (deixe em branco para não alterar): ")
                    novo_valor_str = input("Novo valor (deixe em branco para não alterar): ")
                    novo_valor = float(novo_valor_str) if novo_valor_str else None
                    gerenciador_cardapio.editar_item(codigo, novo_nome=novo_nome or None, nova_descricao=nova_desc or None, novo_valor=novo_valor)
                elif sub_opcao == '4':
                    codigo = int(input("Código do item a ser excluído: "))
                    gerenciador_cardapio.remover_item(codigo)
                elif sub_opcao == '5':
                    break
                else:
                    print("Opção inválida.")
                input("Pressione Enter para continuar...")

        # --- Opção 3: Gerenciar Pedidos ---
        elif opcao == '3':
            while True:
                
                print("--- Gerenciamento de Pedidos ---")
                print("1. Abrir Novo Pedido")
                print("2. Gerar Cupom Fiscal")
                print("3. Listar Pedidos Abertos")
                print("4. Voltar ao menu principal")
                sub_opcao = input("Escolha uma opção: ")

                if sub_opcao == '1':
                    mesa = int(input("Número da Mesa: "))
                    cpf = input("CPF do cliente (deixe em branco se não tiver): ")
                    cliente_encontrado = None
                    desconto = 0
                    if cpf:
                        cliente_encontrado = gerenciador_clientes.buscar_cliente(cpf=cpf)
                        if cliente_encontrado:
                            print(f"Cliente '{cliente_encontrado.nome}' encontrado! Desconto de 10% aplicado.")
                            desconto = 10
                        else:
                            print("Cliente não encontrado. Sem desconto.")
                    
                    novo_pedido = gerenciador_pedidos.adicionar_novo_pedido(mesa, cliente_encontrado, desconto)
                    
                    while True:
                        gerenciador_cardapio.listar_cardapio()
                        item_codigo_str = input("Digite o código do item para adicionar (ou 's' para sair): ")
                        if item_codigo_str.lower() == 's':
                            break
                        
                        try:
                            item_codigo = int(item_codigo_str)
                            item_cardapio = gerenciador_cardapio.buscar_codigo(item_codigo)
                            if item_cardapio:
                                quantidade = int(input(f"Quantos '{item_cardapio.nome}'? "))
                                novo_pedido.adicionar_item_a_comanda(item_cardapio, quantidade)
                                print("Item adicionado ao pedido.")
                            else:
                                print("Código de item inválido.")
                        except ValueError:
                            print("Entrada inválida. Por favor, digite um número.")
                    input("Pedido finalizado. Pressione Enter para continuar...")
                
                elif sub_opcao == '2':
                    pedido_numero_str = input("Digite o número do pedido para gerar o cupom fiscal: ")
                    try:
                        pedido_numero = int(pedido_numero_str)
                        pedido_a_finalizar = next((p for p in gerenciador_pedidos.pedidos if p.numero_pedido == pedido_numero), None)
                        if pedido_a_finalizar:
                            gerenciador_pedidos.gerar_cupom_fiscal(pedido_a_finalizar)
                        else:
                            print("Pedido não encontrado.")
                    except ValueError:
                        print("Entrada inválida. Por favor, digite um número.")
                
                elif sub_opcao == '3':
                    if not gerenciador_pedidos.pedidos:
                        print("Nenhum pedido aberto.")
                    else:
                        for pedido in gerenciador_pedidos.pedidos:
                            print(f"Pedido: {pedido.numero_pedido} | Mesa: {pedido.mesa} | Cliente: {pedido.cliente.nome if pedido.cliente else 'N/A'}")
                elif sub_opcao == '4':
                    break
                else:
                    print("Opção inválida.")
                input("Pressione Enter para continuar...")
        
        # --- Opção 4: Gerenciar Estoque ---
        elif opcao == '4':
            while True:
                
                print("--- Gerenciamento de Estoque ---")
                print("1. Adicionar Item ao Estoque")
                print("2. Listar Itens do Estoque")
                print("3. Registrar Consumo")
                print("4. Abastecer Estoque")
                print("5. Verificar Estoque Baixo")
                print("6. Voltar ao menu principal")
                sub_opcao = input("Escolha uma opção: ")

                if sub_opcao == '1':
                    produto = input("Nome do produto: ")
                    unidade = input("Unidade de medida (kg, un, litro): ")
                    minima = int(input("Quantidade mínima: "))
                    quantidade = int(input("Quantidade inicial: "))
                    gerenciador_estoque.adicionar_item(produto, unidade, minima, quantidade)
                elif sub_opcao == '2':
                    gerenciador_estoque.listar_itens()
                elif sub_opcao == '3':
                    codigo = int(input("Código do item consumido: "))
                    quantidade = int(input("Quantidade consumida: "))
                    gerenciador_estoque.registrar_consumo(codigo, quantidade)
                elif sub_opcao == '4':
                    codigo = int(input("Código do item a ser abastecido: "))
                    quantidade = int(input("Quantidade a adicionar: "))
                    gerenciador_estoque.abastecer_estoque(codigo, quantidade)
                elif sub_opcao == '5':
                    gerenciador_estoque.verificar_estoque_baixo()
                elif sub_opcao == '6':
                    break
                else:
                    print("Opção inválida.")
                input("Pressione Enter para continuar...")

        # --- Opção 5: Sair ---
        elif opcao == '5':
            print("Saindo do sistema. Até mais!")
            break
        
        else:
            print("Opção inválida.")
            input("Pressione Enter para continuar...")