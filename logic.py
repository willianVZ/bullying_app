from typing import Dict, List

# armazenamento em memória (MVP, sem banco de dados)
store = {
    "usuarios": [],   # cada item será { "ra": str, "senha": str }
    "denuncias": []   # cada item será { "ra": str, "texto": str }
}

def registrar_user(ra: str, senha: str) -> Dict:
    if not ra or not senha:
        return {"ok": False, "msg": "RA e senha são obrigatórios."}
    
    # verifica se já existe
    if any(u["ra"] == ra for u in store["usuarios"]):
        return {"ok": False, "msg": "RA já cadastrado."}
    
    store["usuarios"].append({"ra": ra, "senha": senha})
    return {"ok": True, "usuario": {"RA": ra}}

def login_user(ra: str, senha: str) -> Dict:
    for u in store["usuarios"]:
        if u["ra"] == ra and u["senha"] == senha:
            return {"ok": True, "msg": "Login bem-sucedido."}
    return {"ok": False, "msg": "RA ou senha inválidos."}

def adicionar_denuncia(ra: str, texto: str) -> Dict:
    if not any(u["ra"] == ra for u in store["usuarios"]):
        return {"ok": False, "msg": "Usuário não encontrado."}
    
    store["denuncias"].append({"ra": ra, "texto": texto})
    return {"ok": True, "msg": "Denúncia registrada."}

def listar_denuncias() -> List[Dict]:
    return store["denuncias"]
