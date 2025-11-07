# 🐾 Sistema de Cadastro de Animais

class Animal:
    def __init__(self, nome, especie, idade):
        self.nome = nome
        self.especie = especie
        self.idade = idade

    def __str__(self):
        return f"{self.nome} ({self.especie}, {self.idade} anos)"


class PetShop:
    def __init__(self):
        self.animais = []  # Lista para armazenar os animais cadastrados

    def adicionar_animal(self, animal):
        self.animais.append(animal)
        print(f"✅ {animal.nome} foi adicionado com sucesso!\n")

    def listar_animais(self):
        if not self.animais:
            print("📭 Nenhum animal cadastrado ainda.\n")
        else:
            print("\n🐾 Lista de Animais Cadastrados:")
            for i, animal in enumerate(self.animais, start=1):
                print(f"{i}. {animal}")
            print()

    def remover_animal(self, indice):
        if 0 < indice <= len(self.animais):
            removido = self.animais.pop(indice - 1)
            print(f"❌ {removido.nome} foi removido da lista.\n")
        else:
            print("⚠️ Número inválido.\n")


# Função principal para interagir com o sistema
def main():
    loja = PetShop()

    while True:
        print("🐶🐱 Sistema de Cadastro de Animais 🐰🦜")
        print("1. Adicionar Animal")
        print("2. Listar Animais")
        print("3. Remover Animal")
        print("4. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Digite o nome do animal: ")
            especie = input("Digite a espécie do animal: ")
            idade = input("Digite a idade do animal: ")
            novo_animal = Animal(nome, especie, idade)
            loja.adicionar_animal(novo_animal)

        elif opcao == "2":
            loja.listar_animais()

        elif opcao == "3":
            loja.listar_animais()
            if loja.animais:
                try:
                    num = int(input("Digite o número do animal que deseja remover: "))
                    loja.remover_animal(num)
                except ValueError:
                    print("⚠️ Por favor, insira um número válido.\n")

        elif opcao == "4":
            print("👋 Saindo do sistema... Até mais!")
            break

        else:
            print("⚠️ Opção inválida. Tente novamente.\n")


if __name__ == "__main__":
    main()
