from app.sistema_pet import SistemaPET
from domain.status import StatusPet

def main():
    s = SistemaPET()
    while True:
        print("\n=== Sistema Controle de PETs (CLI) ===")
        print("1) Cadastrar Dono")
        print("2) Cadastrar Pet")
        print("3) Listar Pets")
        print("4) Atualizar Status")
        print("5) Contar Pets")
        print("6) Editar Dono")
        print("7) Excluir Dono")
        print("0) Sair")
        op = input("Escolha: ").strip()
        try:
            if op == "1":
                nome = input("Nome do Dono: ")
                cpf = input("CPF: ")
                contato = input("Contato: ")
                s.cadastrar_dono(nome, cpf, contato)
                print("Dono cadastrado!")
            elif op == "2":
                nome = input("Nome do Pet: ")
                especie = input("Espécie: ")
                idade = input("Idade: ")
                dono = input("Nome do Dono (já cadastrado): ")
                s.adicionar_pet(nome, especie, idade, dono)
                print("Pet cadastrado!")
            elif op == "3":
                for p in s.listar_pets():
                    dono_str = f" | Dono: {p.dono}" if p.dono else ""
                    print(f"- {p.nome} | {p.especie} | {p.idade} | {p.status}{dono_str}")
            elif op == "4":
                nome = input("Nome do Pet: ")
                print("Status: 1-Aguardando | 2-Em consulta | 3-Atendido")
                st = input("Escolha (1/2/3): ").strip()
                mapa = {"1": StatusPet.AGUARDANDO, "2": StatusPet.EM_CONSULTA, "3": StatusPet.ATENDIDO}
                s.atualizar_status(nome, mapa.get(st, StatusPet.AGUARDANDO))
                print("Status atualizado!")
            elif op == "5":
                print("Total:", s.contar())
            elif op == "6":
                atual = input("Nome atual do Dono: ")
                dono_atual = s._buscar_dono_por_nome(atual)
                if not dono_atual:
                    print("Dono não encontrado."); continue
                novo_nome = input(f"Novo nome ({dono_atual.nome}): ").strip() or dono_atual.nome
                novo_cpf = input(f"Novo CPF ({dono_atual.cpf}): ").strip() or dono_atual.cpf
                novo_cont = input(f"Novo contato ({dono_atual.contato}): ").strip() or dono_atual.contato
                s.editar_dono(atual, novo_nome, novo_cpf, novo_cont)
                print("Dono atualizado!")
            elif op == "7":
                nome = input("Nome do Dono para excluir: ")
                conf = input("Tem certeza? (s/n): ").strip().lower()
                if conf == "s":
                    s.excluir_dono(nome)
                    print("Dono excluído!")
            elif op == "0":
                break
            else:
                print("Opção inválida.")
        except Exception as e:
            print("Erro:", e)

if __name__ == "__main__":
    main()
