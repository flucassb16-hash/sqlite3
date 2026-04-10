import sqlite3

class ClienteDao:
    def __init__(self, db_path = "meu_banco.db"):
        self.db_path = db_path 
    
    def listar_todos(self):
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM cliente")
            registros = cursor.fetchall()

            for registro in registros:
                print(registro)

        except Exception as e:
            print("Erro ao listar clientes:", e)

        finally:
            if conn:
                conn.close()
            
    def salvar(self, cliente):
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            sql = "INSERT INTO cliente (nome, email) VALUES (?, ?)"
            valores = (cliente.nome, cliente.email)

            cursor.execute(sql, valores)
            conn.commit()

            print("Cliente salvo com sucesso!")

        except Exception as e:
            print("Erro ao salvar cliente:", e)

        finally:
            if conn:
                conn.close()
                
    
            
            