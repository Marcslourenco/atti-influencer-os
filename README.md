# ATTI Influencer OS

**Operating System para Influenciadores IA** — Framework reutilizável para criar agentes influenciadores em qualquer domínio esportivo ou não.

Construído sobre o ecossistema ATTI existente, permitindo escalabilidade para 10.000+ agentes com zero duplicação de componentes core.

---

## 🎯 Objetivo

Fornecer uma plataforma agnóstica de domínio para criar, configurar, publicar e monitorar agentes influenciadores de IA sem reescrever LLM, RAG, Persona ou Worker infrastructure.

**Princípios:**
- **Agent as Config**: Cada agente = 1 arquivo YAML
- **Stateless Workers**: Pool compartilhado escalável
- **Zero Duplication**: Reutiliza ATTI core (Nemotron, FAISS, PersonaEngine)
- **Multi-Domain**: Suporta futebol, basquete, política, finanças, etc.
- **Hot Reload**: Adicionar agentes sem reiniciar sistema

---

## 📦 Estrutura

```
atti-influencer-os/
├── core/                          # Kernel do SO
│   ├── agent_os_kernel.py        # Orquestrador central
│   ├── domain_registry.py         # Registro de domínios
│   └── agent_lifecycle.py         # Ciclo de vida do agente
├── adapters/                      # Adaptadores de domínio
│   ├── base_domain_adapter.py    # Interface base
│   ├── sports_domain_adapter.py  # Esportes (futebol, basquete, etc)
│   ├── finance_domain_adapter.py # Finanças
│   └── politics_domain_adapter.py # Política
├── templates/                     # Templates de agentes por domínio
│   ├── sports_commentator.yaml   # Comentarista esportivo
│   ├── news_anchor.yaml          # Âncora de notícias
│   └── analyst.yaml              # Analista
├── schemas/                       # Schemas Pydantic para validação
│   ├── agent_config_schema.py    # Schema de configuração
│   ├── domain_schema.py          # Schema de domínio
│   └── event_schema.py           # Schema de eventos
├── monitoring/                    # Monitoramento e observabilidade
│   ├── agent_monitor.py          # Monitor de agentes
│   ├── metrics_collector.py      # Coletor de métricas
│   └── health_checker.py         # Verificador de saúde
└── docs/                          # Documentação
    ├── ARCHITECTURE.md           # Arquitetura detalhada
    ├── QUICKSTART.md             # Guia rápido
    └── API_REFERENCE.md          # Referência de API
```

---

## 🚀 Quick Start

### 1. Criar um novo agente

```yaml
# agents/meu_agente_futebol.yaml
agent_id: "meu_agente_001"
name: "Meu Agente Comentarista"
domain: "sports"
sport: "football"
persona:
  name: "João Comentarista"
  style: "entusiasmado"
  tone: "profissional"
  language: "pt-BR"
content_pipeline:
  - ingestion: "football-data-org"
  - commentary_generation: "nemotron"
  - sentiment_analysis: "atti-rag"
  - voice_generation: "xtts-v2"
  - avatar_animation: "liveportrait"
platforms:
  - telegram
  - instagram
  - n8n
voice:
  engine: "xtts-v2"
  language: "pt-BR"
  speed: 1.0
avatar:
  model: "liveportrait"
  style: "realistic"
```

### 2. Registrar o agente

```python
from atti_influencer_os.core.agent_os_kernel import InfluencerOSKernel

kernel = InfluencerOSKernel()
agent = kernel.register_agent("agents/meu_agente_futebol.yaml")
print(f"✅ Agente {agent.agent_id} registrado")
```

### 3. Iniciar o agente

```python
await kernel.start_agent(agent_id="meu_agente_001")
print("✅ Agente iniciado e aguardando eventos")
```

### 4. Monitorar

```python
from atti_influencer_os.monitoring.agent_monitor import AgentMonitor

monitor = AgentMonitor()
status = await monitor.get_agent_status("meu_agente_001")
print(f"Status: {status}")
```

---

## 🏗️ Arquitetura

### Camadas

```
┌─────────────────────────────────────────────────────────────┐
│  Aplicação (Agentes Específicos)                            │
│  - atti-sports-influencer                                   │
│  - atti-finance-influencer (futuro)                         │
│  - atti-politics-influencer (futuro)                        │
└────────────────┬────────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────────┐
│  ATTI Influencer OS (Framework)                             │
│  - Agent Registry & Hot Reload                              │
│  - Domain Adapters                                          │
│  - Stateless Worker Pool                                    │
│  - Agent Lifecycle Management                               │
└────────────────┬────────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────────┐
│  ATTI Core (Shared Infrastructure)                          │
│  - LLM: Nemotron (Modal.com)                                │
│  - RAG: FAISS 384d                                          │
│  - Persona: PersonaEngine                                   │
│  - Workers: digital-worker-platform                         │
│  - TTS: XTTS v2                                             │
│  - Avatar: LivePortrait                                     │
└─────────────────────────────────────────────────────────────┘
```

### Fluxo de Dados

```
Event (Esportivo/Notícia)
    ↓
[Domain Adapter] → Normaliza para schema comum
    ↓
[Agent Matcher] → Seleciona agentes relevantes
    ↓
[Agent Registry] → Carrega config do agente (YAML)
    ↓
[Stateless Worker Pool]
    ├─ Text Worker: LLM (Nemotron) → Comentário
    ├─ Media Worker: TTS (XTTS v2) → Voz
    └─ Media Worker: Avatar (LivePortrait) → Vídeo
    ↓
[Social Orchestrator]
    ├─ Telegram Publisher
    ├─ Instagram Publisher
    └─ n8n Webhook
    ↓
Published Content
```

---

## 🔌 Domain Adapters

### Criar um novo domínio

```python
from atti_influencer_os.adapters.base_domain_adapter import BaseDomainAdapter

class FinanceDomainAdapter(BaseDomainAdapter):
    """Adapter para domínio de Finanças"""
    
    domain_name = "finance"
    
    async def fetch_events(self) -> List[DomainEvent]:
        """Buscar eventos de finanças (cotações, notícias)"""
        # Implementar lógica de ingestão
        pass
    
    async def normalize_event(self, raw_event: Dict) -> NormalizedEvent:
        """Normalizar evento para schema comum"""
        # Implementar normalização
        pass
    
    async def validate_agent_config(self, config: Dict) -> bool:
        """Validar configuração específica do domínio"""
        # Implementar validação
        pass
```

---

## 📊 Escalabilidade

### Capacidade

| Métrica | Valor |
|---------|-------|
| Agentes suportados | 10.000+ |
| Workers de texto | 100 |
| Workers de mídia | 50 |
| Latência média (evento → publicação) | 8-12s |
| Taxa de processamento | 1.000+ eventos/min |

### Otimizações

- **Agent Registry**: Lazy loading de configs
- **Worker Pool**: Reutiliza workers entre agentes
- **Redis Broker**: Fila distribuída com prioridades
- **Caching**: FAISS cache + Redis cache para RAG
- **Batching**: Processa múltiplos eventos em paralelo

---

## 🛠️ Desenvolvimento

### Adicionar novo tipo de agente

1. Criar template em `templates/`
2. Criar schema em `schemas/`
3. Registrar em `core/domain_registry.py`
4. Testar com `tests/test_new_agent_type.py`

### Adicionar novo domínio

1. Criar adapter em `adapters/`
2. Implementar `BaseDomainAdapter`
3. Registrar em `core/domain_registry.py`
4. Criar templates para o domínio

---

## 📈 Monitoramento

### Métricas disponíveis

```python
monitor = AgentMonitor()

# Por agente
agent_metrics = await monitor.get_agent_metrics("agent_id")
print(f"Eventos processados: {agent_metrics.events_processed}")
print(f"Taxa de sucesso: {agent_metrics.success_rate}")
print(f"Latência média: {agent_metrics.avg_latency_ms}ms")

# Sistema
system_metrics = await monitor.get_system_metrics()
print(f"Agentes ativos: {system_metrics.active_agents}")
print(f"Workers disponíveis: {system_metrics.available_workers}")
print(f"Taxa de erro: {system_metrics.error_rate}")
```

---

## 📚 Documentação

- **ARCHITECTURE.md** — Arquitetura detalhada e decisões de design
- **QUICKSTART.md** — Guia passo-a-passo para criar primeiro agente
- **API_REFERENCE.md** — Referência completa de APIs
- **SCALING.md** — Guia de escalabilidade para 10k+ agentes

---

## 🤝 Integração com ATTI

### Componentes reutilizados

- ✅ **LLM**: `atti-agent-template/modal_orchestrator_api.py`
- ✅ **RAG**: `atti-agent-template/knowledge/vector_indices/` (FAISS 384d)
- ✅ **Persona**: `atti-agent-template/persona_layer/`
- ✅ **Workers**: `atti-digital-worker-platform/`
- ✅ **Avatar**: `atti-agent-template/atti_avatar_engine/`
- ✅ **Voice**: `atti-agent-template/voice_layer/`

### Sem duplicação

- ❌ Não reimplementa LLM
- ❌ Não reimplementa RAG
- ❌ Não reimplementa PersonaManager
- ❌ Não reimplementa Worker infrastructure

---

## 📝 Licença

Parte do ecossistema ATTI. Veja `LICENSE` no repositório raiz.

---

## 🚀 Roadmap

- [x] Phase 1: atti-sports-influencer (futebol, basquete)
- [ ] Phase 2: atti-finance-influencer (análise de mercado)
- [ ] Phase 3: atti-politics-influencer (análise política)
- [ ] Phase 4: atti-entertainment-influencer (entretenimento)
- [ ] Phase 5: Marketplace de agentes

---

**Status**: Production Ready (v1.0)  
**Última atualização**: 2026-03-15  
**Mantido por**: ATTI Team
