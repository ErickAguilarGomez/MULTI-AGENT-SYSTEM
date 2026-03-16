# Multi-Agent Routing System

Sistema multi-agente con enrutamiento por intencion (`technology`, `finance`, `hr`), RAG sobre ChromaDB y trazabilidad con Langfuse.

## 1) Requisitos

- Python 3.10+
- Entorno virtual recomendado

## 2) Crear y activar entorno virtual

```powershell
python -m venv venv
.\venv\Scripts\activate
```

## 3) Instalar dependencias

```powershell
pip install -r requirements.txt
```

## 4) Configurar variables de entorno

Crea o completa el archivo `.env` en la raiz del proyecto:

```dotenv
OPENAI_API_KEY=sk-...
LANGFUSE_PUBLIC_KEY=pk-lf-...
LANGFUSE_SECRET_KEY=sk-lf-...
LANGFUSE_BASE_URL=https://us.cloud.langfuse.com
```

Nota: el codigo actual usa `LANGFUSE_BASE_URL`.

## 5) Ingesta de documentos (crear embeddings en Chroma)

```powershell
python -m src.retrieval.retrieval_bd
```

Esto carga los documentos de:

- `src/data/finance_docs/finance_knowledge_base.txt`
- `src/data/tech_docs/tech_knowledge_base.txt`
- `src/data/hr_docs/hr_knowledge_base.txt`

y genera/actualiza colecciones en:

- `src/data/chroma_db`

## 6) Ejecutar el sistema multi-agente

Pasa la pregunta como argumento en linea de comandos:

```powershell
python -m src.multi_agent_system "Mi laptop corporativa se queda congelada al abrir el ERP"
```

Salida esperada:

- Respuesta final del agente especializado
- Categoria enrutada (`technology`, `finance`, `hr`)
- `user_input`

## 7) Casos de prueba

Las consultas de prueba estan en:

- `test_queries.json`

Formato actual por item:

```json
{
	"query": "texto de consulta",
	"category": "technology|finance|hr"
}
```

## 8) Trazabilidad (Langfuse)

El proyecto envia trazas del workflow usando `get_langfuse_config()` en `src/multi_agent_system.py`.

Para inspeccionar ejecuciones:

1. Abre tu proyecto en Langfuse.
2. Ve a `Traces`.
3. Filtra por `service = multi-agent-system` o por `tags` (`langgraph`, `routing`).
4. Revisa por request:
	 - Categoria predicha por orquestador
	 - Agente ejecutado
	 - Span de retrieval (si esta instrumentado en el agente)
	 - Respuesta final
