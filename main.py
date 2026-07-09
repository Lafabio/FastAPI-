from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Inicializa a API
app = FastAPI(title="API do Ensino Médio")

# --- CONFIGURAÇÃO DO CORS ---
# Isso permite que um site (front-end) em outro domínio consiga ler os dados desta API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # O "*" permite acesso de qualquer site. 
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos os métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permite todos os cabeçalhos
)
# ----------------------------

# Simulando o seu arquivo JSON original
dados_json = [
    {"id": 1, "nome_componente": "Biologia", "area": "Ciências da Natureza", "carga_horaria": 80},
    {"id": 2, "nome_componente": "Projeto de Vida", "area": "sem área", "carga_horaria": 40},
    {"id": 3, "nome_componente": "Empreendedorismo e Inovação", "area": "sem área", "carga_horaria": 40}
]

# Função para aplicar a sua regra de negócio
def aplicar_regras_curriculo(disciplinas):
    dados_tratados = []
    
    for disciplina in disciplinas:
        # Cria uma cópia para não alterar o dado original diretamente
        nova_disciplina = disciplina.copy()
        
        # A regra principal: transformando "sem área"
        if nova_disciplina.get("area") == "sem área":
            nova_disciplina["area"] = "Itinerário Formativo"
            nova_disciplina["tipo_curriculo"] = "Flexível"
        else:
            nova_disciplina["tipo_curriculo"] = "Formação Geral Básica (FGB)"
            
        dados_tratados.append(nova_disciplina)
        
    return dados_tratados

# Rota 1: Retorna todas as disciplinas já com os dados tratados
@app.get("/api/disciplinas")
def get_todas_disciplinas():
    return aplicar_regras_curriculo(dados_json)

# Rota 2: Retorna APENAS os Itinerários Formativos
@app.get("/api/disciplinas/itinerarios")
def get_apenas_itinerarios():
    todos_tratados = aplicar_regras_curriculo(dados_json)
    
    # Filtra a lista para entregar apenas o que o front-end pediu
    itinerarios = [d for d in todos_tratados if d["area"] == "Itinerário Formativo"]
    return itinerarios
