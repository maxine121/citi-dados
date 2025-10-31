from contextlib import nullcontext

import pandas as pd
df = pd.read_csv('Cópia de Base_Membros_Desempenho - Base_Membros_Desempenho.csv')
for x in df.index:
    if df.loc[x, "Nivel_Senioridade"] == "Jr" or df.loc[x, "Nivel_Senioridade"] == "JR":
        df.loc[x, "Nivel_Senioridade"] = "Júnior"
    if df.loc[x, "Nivel_Senioridade"] == "P":
        df.loc[x, "Nivel_Senioridade"] = "Pleno"
    if df.loc[x, "Nivel_Senioridade"] == "pleno":
        df.loc[x, "Nivel_Senioridade"] = "Pleno"
    if df.loc[x, "Nivel_Senioridade"] == "senior":
        df.loc[x, "Nivel_Senioridade"] = "Sênior"

moda = df["Nivel_Senioridade"].mode()[0]

for x in df.index:
    if df.loc[x, "Nivel_Senioridade"] == "N/D":
        df.loc[x, "Nivel_Senioridade"] = moda


media_tecnica = df["Avaliacao_Tecnica"].mean().round(1)
media_comportamental = df["Avaliacao_Comportamental"].mean().round(1)

df.fillna({"Avaliacao_Tecnica": media_tecnica}, inplace=True)
df.fillna({"Avaliacao_Comportamental": media_comportamental}, inplace=True)

for x in df.index:
    av_tec = df.at[x, "Avaliacao_Tecnica"]
    av_com = df.at[x, "Avaliacao_Comportamental"]
    scr_des = (av_tec * 0.5) + (av_com * 0.5)
    df.at[x, 'Score_Desempenho'] = round(scr_des, 1)

for x in df.index:
    para_mudar1 = df.at[x, "Avaliacao_Tecnica"]
    mudado1 = str(para_mudar1).replace(".", ",")
    df.at[x, "Avaliacao_Tecnica"] = mudado1
for x in df.index:
    para_mudar2 = df.at[x, "Avaliacao_Comportamental"]
    mudado2 = str(para_mudar2).replace(".", ",")
    df.at[x, "Avaliacao_Comportamental"] = mudado2

for x in df.index:
    porcentoStr = df.at[x, "Engajamento_PIGs"]
    quase = str(porcentoStr).replace("%", "")
    decimal = round(float(quase) / 100, 1)
    df.at[x, "Engajamento_PIGs"] = decimal

media_pigs = df["Engajamento_PIGs"].mean().round(1)

df.fillna({"Engajamento_PIGs": media_pigs}, inplace=True)

for x in df.index:
    if df.at[x, 'Score_Desempenho'] >= 7.0 and df.at[x, 'Engajamento_PIGs'] >= 0.8:
        df.at[x, 'Status_Membro'] = "Em Destaque"
    else:
        df.at[x, 'Status_Membro'] = "Padrão"

df.to_csv('resultado.csv', index=False)