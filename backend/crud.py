from conexao import conectar

#cadstro do prof (c-> create)
def cadastrar_professor(matricula, nome, diciplina):
    conexao = conectar()
    cursor = conexao.cursor()

    #vou preecher as tabelas matricula, nome e disciplina 
    #%s so para identificar que vai entrar um valor ai
    sql = """ 
    INSERT INTO professores (matricula, nome, diciplina) 
    VALUES (%s, %s, %s) 
    """

    valores = (matricula, nome, diciplina)

    cursor.execute(sql, valores)
    conexao.commit()

    cursor.close()
    conexao.close()

    return f"professor foi cadastrado"

#print(cadastrar_professor("1002", "Eduardo", "Portugues"))

#para ler todos na tebala (r -> read)
def ler_todos():
    con = conectar()
    cursor = con.cursor()

    cursor.execute("select * from professores;")
    dados = cursor.fetchall() #pego os resgistros aqui

    cursor.close()
    con.connect()

    return dados

#print(ler_todos())

#atualizar as info do professor (u -> update)
def atualizar_professor(matricula, nome_novo = None, diciplina_novo = None):
    con = conectar()
    cursor = con.cursor()

    campos = []
    valores = []

    if nome_novo:
        campos.append("nome =  %s")
        valores.append(nome_novo)
    
    if diciplina_novo:
        campos.append("diciplina = %s")
        valores.append(diciplina_novo)
    
    if not campos:
        return f"nenhun campo para atulaizar"
    
    sql = f"update professores set {', '.join(campos)} where matricula = %s"
    valores.append(matricula)

    cursor.execute(sql, valores)
    con.commit()

    linhas = cursor.rowcount

    cursor.close()
    con.close()

    if linhas > 0:
        return "professor atualizado com sucesso"
    else:
        return "matrícula noo encontrada"

#print(atualizar_professor("1002", diciplina_novo="Quimica"))

#deletar (d -> delete)

def deletar_professor(matricula):
    con = conectar()
    cursor = con.cursor()

    sql = "delete from professores where matricula = %s"

    cursor.execute(sql, (matricula,)) #cursor.execute(sql, matricula): eu identifico que é um parametro

    con.commit()

    linhas_afetadas = cursor.rowcount

    cursor.close()
    con.close()

    if linhas_afetadas > 0:
        return "professor deletado com sucesso"
    else:
        return "professor não encontrado"
    
print(deletar_professor("1001"))