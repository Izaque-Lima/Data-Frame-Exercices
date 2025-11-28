import pandas as pd

# Lista de registros diversificada
dados = {
 "id": list(range(1, 21)),
 "nome": [
 "Lucas", "Lucas", "Lucas", 
 "Ana", 
 "João", "João", "João", "João", "João", 
 "Carla", "Carla", 
 "Pedro", 
 "Mariana", "Mariana", "Mariana", 
 "Rafael", 
 "Beatriz", "Beatriz", 
 "Felipe", 
 "Julia" 
 ],
 "login": [
 "lucas42", "lucas42", "lucas42",
 "ana17",
 "joao33", "joao33", "joao33", "joao33", "joao33",
 "carla88", "carla88",
 "pedro21",
 "mariana54", "mariana54", "mariana54",
 "rafael90",
 "beatriz12", "beatriz12",
 "felipe39",
 "julia65"
 ],
 "tempo_de_jogo": [
 120, 90, 75,
 95,
 210, 130, 160, 180, 140,
 60, 75,
 180,
 75, 95, 110,
 200,
 150, 130,
 130,
 90
 ],
 "horario_entrada": [
 "2025-08-14 09:15:00", "2025-08-15 10:05:00", "2025-08-16 11:20:00", 
 "2025-08-14 14:30:00", 
 "2025-08-15 15:45:00", "2025-08-16 16:10:00", "2025-08-17 17:00:00", "2025-08-18 18:25:00", "2025-08-19 19:40:00", 
 "2025-08-14 08:50:00", "2025-08-20 09:30:00", 
 "2025-08-16 10:15:00", 
 "2025-08-17 11:45:00", "2025-08-18 12:20:00", "2025-08-19 13:55:00", 
 "2025-08-20 14:40:00", 
 "2025-08-21 15:10:00", "2025-08-22 16:30:00", 
 "2025-08-23 17:05:00", 
 "2025-08-24 18:15:00" 
 ]
}


# Criando o DataFrame
try:
 df = pd.DataFrame(dados)
 print("DataFrame Criado\n")
 print("Estrutura das colunas")
 print(df.dtypes)
 print(df)
except Exception as e:
 print(f"Erro na criacao do DF {str(e)}")

df['horario_entrada'] = pd.to_datetime(df['horario_entrada'], errors='coerce')
df['data'] = pd.to_datetime(df['horario_entrada'], errors='coerce').dt.date
df['hora'] = pd.to_datetime(df['horario_entrada'], errors='coerce').dt.time

df['DATA_FORMATADA'] = df['horario_entrada'].dt.strftime('%d/%m/%Y')


print("\nDF Tratado")
print(df)
print("Estrutura do Segundo DF")
print(f"{df.dtypes} \n")


# # Desafios
# CRIE UM DATAFRAME PARA CADA DESAFIO
# 1-) Quantidade de Jogador por Dia
# 2-) Jogador com mais logins realizados
# 3-) TOP 3 Jogadores com mais tempo de jogo
# 4-) Converta todos os logins para letra maiuscula
# 5-) Exporte cada dataframe criado para CSV (total de 4 csvs, um para cada atividade)

# ATIVIDADE 1 - Quantidade de Jogador por Dia
print("Iniciando a atividade 1 \n")

df_jogadores_por_dia = df.groupby('data')['login'].nunique().reset_index() #-- Criação do DataFrame
'''O argumento "nunique" faz com que os valores não sejam repetidos, ou seja, se o Lucas acessou 3 vezes no mesmo dia, só será contabilizado uma vez'''

df_jogadores_por_dia.rename(columns={'login': 'Quantidade_Jogadores'}, inplace=True) #-- Tratamento da coluna criada, renomeando ele

print(f"\n {df_jogadores_por_dia} \n")
#
#
#
#ATIVIDADE 2 - Jogador com mais logins realizados

print("Iniciando a atividade 2 \n")

df_maislogins = df.groupby('nome')['login'].count().reset_index() #-- Criação do DataFrame
'''
Criação do DataFrame, selecionando a coluna nome e comparar com a login, usando a função count para contar os valores repetidos, no caso, 
os logins dos jogadores
'''

df_maislogins.rename(columns={'login': 'Mais_Logins'}, inplace=True) #-- Tratamento do DataFrame, renomeando ele


df_maislogins = df_maislogins.sort_values(by='Mais_Logins', ascending=False) #-- Tratamento do DataFrame, colocando em ordem descrescente(False)

print(f"{df_maislogins} \n") #-- Mostra o DataFrame
#
#
#

#ATIVIDADE 3 - TOP 3 Jogadores com mais tempo de jogo

print("Iniciando a atividade 3 \n")

df_tempo_de_jogo = df.groupby('login')['tempo_de_jogo'].sum().reset_index() # Criação do DataFrame

df_tempo_de_jogo.rename(columns={'tempo_de_jogo': "TOP_3"}, inplace=True) # Tratamento do DataFrame, renomeando ele

df_tempo_de_jogo = df_tempo_de_jogo.sort_values(by='TOP_3', ascending=False) # Tratamento do DataFrame, colocando em ordem descrescente(False)

df_top_3_jogadores = df_tempo_de_jogo.head(3)

print(f"{df_top_3_jogadores} \n")
#
#
#

#ATIVIDADE 4 - Converta todos os logins para letra maiúscula
print("Iniciando a atividade 4 \n")

df['login'] = df['login'].str.upper()

print(df)
#
#
#

#ATIVIDADE 5 - Exporte cada dataframe criado para CSV (total de 4 csv, um para cada atividade)

#EXTRAÇÃO
caminho_atividades = r"Z:\Downloads B\Atividade Porto"

try:
 caminho_completo_atv = caminho_atividades + r"\jogadores_por_dia.csv"
 df_jogadores_por_dia.to_csv(caminho_completo_atv, index=False)
 print("\n Base Extraída com sucesso!")
except Exception as e:
 print(f"\n Erro na extração: {e} \n")

try:
 caminho_completo_atv = caminho_atividades + r"\mais_logins.csv"
 df_maislogins.to_csv(caminho_completo_atv, index=False)
 print("\n Base Extraída com sucesso!")
except Exception as e:
 print(f"\n Erro na extração: {e} \n")


try:
 caminho_completo_atv = caminho_atividades + r"\tempo_de_jogo.csv"
 df_tempo_de_jogo.to_csv(caminho_completo_atv, index=False)
 print("\n Base Extraída com sucesso!")
except Exception as e:
 print(f"\n Erro na extração: {e} \n")


try:
 caminho_completo_atv = caminho_atividades + r"\DataFrame_Maiusculo.csv"
 df.to_csv(caminho_completo_atv, index=False)
 print("\n Base Extraída com sucesso!")
except Exception as e:
 print(f"\n Erro na extração: {e} \n")