print("\n==============================")
print("AULA 1 — TESTES")
print("==============================")

# Teste 1 — Código original
print("I Competição de Programação da Start")
ano = "II"
print(ano, "Competição de Programação da Start")
print(f"{ano} Competição de Programação da Start")

# Teste 2 — Simulação de prática
for i in range(1, 5):
    print(f"{i}ª Competição de Programação da Start")

print("\n==============================")
print("AULA 2 — TESTES")
print("==============================")

# Pontuação base
livro_ficcao = 10
livro_nficcao = 8
livro_infantil = 6

pontos_rodrigo = livro_ficcao + livro_nficcao + livro_infantil
print(f"Rodrigo acumulou: {pontos_rodrigo} pontos")

# Teste: Ana (desafio)
ana_pontos = (2 * livro_ficcao) + (5 * livro_infantil)
print(f"Ana acumulou: {ana_pontos} pontos")

# Total geral
total_geral = pontos_rodrigo + ana_pontos
print(f"Rodrigo + Ana juntos: {total_geral} pontos")

# Teste extra: lendo lista de livros
leituras = ["ficção", "infantil", "ficção", "não-ficção"]
pontos = 0
for livro in leituras:
    if livro == "ficção":
        pontos += livro_ficcao
    elif livro == "infantil":
        pontos += livro_infantil
    elif livro == "não-ficção":
        pontos += livro_nficcao

print("Simulação lista de leituras:", pontos, "pontos")

print("\n==============================")
print("AULA 3 — TESTES (Figurinhas)")
print("==============================")

# Teste simples
total_figurinhas = 40
numero_amigos = 3

fig_amigos = total_figurinhas // (numero_amigos + 2)
fig_joao = 2 * fig_amigos
print(f"Teste 1 → João recebeu {fig_joao} figurinhas.")

# Outro teste
total_figurinhas = 70
numero_amigos = 5
fig_amigos = total_figurinhas // (numero_amigos + 2)
fig_joao = 2 * fig_amigos
print(f"Teste 2 → João recebeu {fig_joao} figurinhas.")

# DESAFIO — Com figurinhas extras
total = 50
amigos = 4
extras = 18

total_final = total + extras
fig_amigos = total_final // (amigos + 2)
fig_joao = 2 * fig_amigos

print(f"Desafio → João recebeu {fig_joao} figurinhas (com extras).")

print("\n==============================")
print("AULA 4 — TESTES (Bondinho)")
print("==============================")

# Teste básico
alunos = 30
monitores = 10
capacidade = 50

if alunos + monitores <= capacidade:
    print("Teste 1 → Pode ir")
else:
    print("Teste 1 → Não pode ir")

# Teste maior
alunos = 45
monitores = 8
if alunos + monitores <= capacidade:
    print("Teste 2 → Pode ir")
else:
    print("Teste 2 → Não pode ir")

# DESAFIO — bondinho de 30 + professores
capacidade = 30
alunos = 18
monitores = 6
professores = 8

total_pessoas = alunos + monitores + professores

if total_pessoas <= capacidade:
    print("Desafio → Pode ir na mesma viagem")
else:
    print("Desafio → Não pode ir")

print("\n==============================")
print("AULA 5 — TESTES (Flíper)")
print("==============================")

def fliper(P, R):
    if P == 1 and R == 1:
        return "C"
    elif P == 1 and R == 0:
        return "B"
    elif P == 0:
        return "A"

# Testes simulados
print("P=1, R=0 →", fliper(1, 0))
print("P=0, R=1 →", fliper(0, 1))
print("P=1, R=1 →", fliper(1, 1))
print("P=0, R=0 →", fliper(0, 0))

# Teste extra — todos os cenários
print("\nTeste completo:")
for P in [0, 1]:
    for R in [0, 1]:
        print(f"P={P}, R={R} → Caminho {fliper(P, R)}")
