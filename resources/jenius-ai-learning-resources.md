# jenius.ai — Learning Resources Map
### *Companion document to [`jenius-ai-requirements.md`](./jenius-ai-requirements.md)*

> **Version:** 1.0 | **Date:** February 2026
> **Purpose:** Every technology you need to learn before and during the build of jenius.ai — organized by priority, with official docs and the best free resources for each.

---

## How to Use This Document

- Work through tiers **in order** — each tier unblocks the next.
- **Tier 1 must be complete before Phase 0 starts.**
- Tiers 2–4 can overlap with Phase 0–3 development.
- **Tier 5 (Frontend)** can be learned in parallel with any backend tier.
- After studying both **Kong** and **Traefik** (Tier 2), return to [`jenius-ai-decisions-and-gaps.md`](./jenius-ai-decisions-and-gaps.md) and close decision **D-01**.

---

## Recommended Learning Order (Timeline)

```
Week 1–2:   YAML → Docker + Docker Compose → FastAPI + Python asyncio + Pydantic v2
Week 3–4:   MongoDB → Redis (basics + pub/sub + streams) → JWT auth concepts
Week 5–6:   Kong OSS (study) → Traefik (study) → Decide D-01 → HashiCorp Vault
Week 7–8:   LangChain → LangGraph (LangChain Academy free course)
Week 9–10:  AWS Strands Framework (official 4-course series) → MCP Protocol
Week 11–12: Celery + Redis task queues → WebSockets (server + client)
Week 13–15: Kubernetes core → k3s → MinIO
Week 16–17: Prometheus + Grafana → ELK Stack → GitHub Actions

Frontend (run in parallel with Weeks 3–12):
  React 18 + Vite → Tailwind CSS → shadcn/ui → Zustand → TanStack Query → React Router v6
```

---

## Tier 1 — Learn First (Unblocks Phase 0)

> You cannot write a single line of project code without these. Start here.

---

### 1. YAML

> Used in: Docker Compose, Kubernetes manifests, Kong config, GitHub Actions, Vault policies — essentially every config file in the project.

| Resource | Type | Link |
|---|---|---|
| Official YAML Spec | Reference | [yaml.org](https://yaml.org) |
| Learn YAML in Y Minutes | Cheat sheet | [learnxinyminutes.com/yaml](https://learnxinyminutes.com/docs/yaml/) |
| YouTube search | Video | Search `"YAML tutorial for beginners"` — any top result; this is a 30-minute topic |

**Topics to cover:** indentation rules, scalars, lists, maps, anchors (`&`) and aliases (`*`), multi-line strings, comments.

---

### 2. Docker + Docker Compose

> Every service is containerized. Docker Compose is how the entire local dev stack runs. Without this, you cannot start Phase 0.

| Resource | Type | Link |
|---|---|---|
| Official Docker Docs | Docs | [docs.docker.com](https://docs.docker.com) |
| Official Docker Compose Docs | Docs | [docs.docker.com/compose](https://docs.docker.com/compose/) |
| Docker Compose Quickstart | Tutorial | [docs.docker.com/compose/gettingstarted](https://docs.docker.com/compose/gettingstarted/) |
| Docker for Beginners (interactive) | Tutorial | [docker-curriculum.com](https://docker-curriculum.com/) |
| Learn Docker in 2025 — TechWorld with Nana | Free YouTube course | [classcentral.com — TechWorld with Nana Docker 2025](https://www.classcentral.com/course/youtube-learn-docker-in-2025-complete-roadmap-beginner-to-pro-481194) |
| Complete Docker Tutorial — Great Learning | Free YouTube course | [classcentral.com — Complete Docker Tutorial](https://www.classcentral.com/course/youtube-master-docker-from-scratch-all-you-need-in-1-video-become-a-devops-pro-in-2024-361073) |
| Docker + K8s Masterclass 2025 | Udemy (paid) | [udemy.com/course/hands-on-docker-tutorial-for-beginners](https://www.udemy.com/course/hands-on-docker-tutorial-for-beginners/) |

**Topics to cover:** `Dockerfile`, multi-stage builds, `docker-compose.yml`, named volumes, bridge networks, `depends_on` with health checks, environment variables, `.env` files, Docker Compose profiles.

---

### 3. FastAPI (Python Web Framework)

> All 13 backend services are built with FastAPI. This is your primary server-side coding framework.

| Resource | Type | Link |
|---|---|---|
| Official FastAPI Docs | Docs | [fastapi.tiangolo.com](https://fastapi.tiangolo.com) |
| FastAPI Official Tutorial | Tutorial | [fastapi.tiangolo.com/tutorial](https://fastapi.tiangolo.com/tutorial/) |
| FastAPI Advanced User Guide | Tutorial | [fastapi.tiangolo.com/advanced](https://fastapi.tiangolo.com/advanced/) |
| FastAPI + Microservices — FreeCodeCamp | Article | [freecodecamp.org — FastAPI microservices](https://www.freecodecamp.org/news/how-to-create-microservices-with-fastapi/) |
| FastAPI Complete Course | Udemy (paid) | [udemy.com/course/fastapi-the-complete-course](https://www.udemy.com/course/fastapi-the-complete-course/) |
| YouTube search | Video | Search `"FastAPI tutorial Python 2025"` — Amigoscode and TechWorld with Nana both have solid walkthroughs |

**Topics to cover:** routers, Pydantic v2 request/response models, dependency injection, middleware, WebSockets, background tasks, `async`/`await`, `HTTPException`, OpenAPI auto-docs.

---

### 4. Python Asyncio + Pydantic v2

> FastAPI is fully async. If you write blocking code inside async functions, you'll silently degrade performance across all services.

| Resource | Type | Link |
|---|---|---|
| Official asyncio Docs | Docs | [docs.python.org/3/library/asyncio](https://docs.python.org/3/library/asyncio.html) |
| Pydantic v2 Official Docs | Docs | [docs.pydantic.dev/latest](https://docs.pydantic.dev/latest/) |
| Python Type Hints (prerequisite) | Docs | [docs.python.org/3/library/typing](https://docs.python.org/3/library/typing.html) |
| YouTube search | Video | Search `"Python asyncio explained"` and `"Pydantic v2 tutorial"` — Real Python channel is excellent for both |

**Topics to cover:** `async def`, `await`, `asyncio.gather()`, event loop, `async with`, `async for`; Pydantic `BaseModel`, validators, `model_config`, field types.

---

## Tier 2 — Phase 0 Stack (Data + Gateway + Secrets)

> These unblock the core infrastructure of Phase 0.

---

### 5. MongoDB

> Primary database for agents, executions, logs, users, audit history, and marketplace listings.

| Resource | Type | Link |
|---|---|---|
| Official MongoDB Docs | Docs | [mongodb.com/docs](https://www.mongodb.com/docs/) |
| MongoDB University — Free Courses | Official free course | [learn.mongodb.com](https://learn.mongodb.com) |
| Motor — Async MongoDB Driver (Python) | Docs | [motor.readthedocs.io](https://motor.readthedocs.io) |
| W3Schools MongoDB | Interactive tutorial | [w3schools.com/mongodb](https://www.w3schools.com/mongodb/) |
| MongoDB Complete Guide — Amigoscode | Free YouTube course | [classcentral.com — MongoDB Full Course Amigoscode](https://www.classcentral.com/course/youtube-mongodb-tutorial-for-beginners-full-course-92904) |
| MongoDB: The Complete Developer's Guide | Udemy (paid) | [udemy.com/course/mongodb-the-complete-developers-guide](https://www.udemy.com/course/mongodb-the-complete-developers-guide/) |
| YouTube search | Video | Search `"MongoDB tutorial beginners 2024"` — The Net Ninja playlist is highly rated |

**Topics to cover:** collections, CRUD with `motor`, aggregation pipeline, compound indexes, TTL indexes, `$graphLookup` (for recursive group queries), replica sets (required for MongoDB transactions used by LangGraph checkpointing).

---

### 6. Redis — Key-Value + Pub/Sub + Streams

> Used for 6 different purposes simultaneously: session cache, rate limiting, metadata cache, LLM result cache, Celery task broker, Redis Streams pub/sub. You must understand all three modes.

| Resource | Type | Link |
|---|---|---|
| Official Redis Docs | Docs | [redis.io/docs](https://redis.io/docs/) |
| Redis Pub/Sub Docs | Docs | [redis.io/docs/latest/develop/pubsub](https://redis.io/docs/latest/develop/pubsub/) |
| Redis Streams Docs | Docs | [redis.io/docs/latest/develop/data-types/streams](https://redis.io/docs/latest/develop/data-types/streams/) |
| Redis University — Free Courses | Official free course | [university.redis.com](https://university.redis.com) |
| Redis Pub/Sub Guide — FreeCodeCamp | Article | [freecodecamp.org — Redis Pub/Sub](https://www.freecodecamp.org/news/how-to-use-pub-sub-in-redis/) |
| Redis Pub/Sub vs Streams Explained | Article | [dragonflydb.io — Redis beginner guide](https://www.dragonflydb.io/guides/beginners-redis-tutorial) |
| YouTube search | Video | Search `"Redis tutorial beginners 2024"` and `"Redis Streams Python"` — TechWorld with Nana has a Redis crash course |

**Topics to cover:** string/hash/list/set/sorted set; key TTL; `PUBLISH`/`SUBSCRIBE`; `XADD`, `XREAD`, `XREADGROUP`, `XACK` for Streams; consumer groups; `redis-py` Python client.

---

### 7. Kong OSS — API Gateway (Decision D-01 candidate A)

> Kong is one of the two gateway options you must evaluate. Study this alongside Traefik, then make decision D-01 in the gaps document.

| Resource | Type | Link |
|---|---|---|
| Kong Official Docs | Docs | [docs.konghq.com](https://docs.konghq.com) |
| Kong Developer Portal | Docs | [developer.konghq.com](https://developer.konghq.com) |
| Kong Get Started Guide | Tutorial | [developer.konghq.com/gateway/get-started](https://developer.konghq.com/gateway/get-started/) |
| Kong for Beginners — Official Video | Video | [konghq.com/resources/videos/kong-gateway-for-beginners](https://konghq.com/resources/videos/kong-gateway-for-beginners) |
| Kong Gateway Tutorial (< 15 min to running) | Blog | [konghq.com/blog/engineering/kong-gateway-tutorial](https://konghq.com/blog/engineering/kong-gateway-tutorial) |
| Introduction to Kong — Baeldung | Article | [baeldung.com/kong](https://www.baeldung.com/kong) |
| Kong: API Gateway Zero to Hero | Udemy (paid) | [udemy.com/course/kong-api-gateway-from-zero-to-hero](https://www.udemy.com/course/kong-api-gateway-from-zero-to-hero/) |
| YouTube search | Video | Search `"Kong API Gateway tutorial 2024"` |

**Topics to evaluate for D-01:** DBless mode vs DB-backed mode; declarative YAML config with `deck`; JWT validation plugin; rate-limit plugin; how Kong Ingress Controller works in K8s.

---

### 8. Traefik — Reverse Proxy / Gateway (Decision D-01 candidate B)

> The alternative to Kong. Study alongside Kong before making the gateway decision.

| Resource | Type | Link |
|---|---|---|
| Traefik Official Docs | Docs | [doc.traefik.io/traefik](https://doc.traefik.io/traefik/) |
| Traefik Quick Start | Tutorial | [doc.traefik.io/traefik/getting-started/quick-start](https://doc.traefik.io/traefik/getting-started/quick-start/) |
| Ultimate Traefik v3 Docker Compose Guide 2025 | Tutorial | [simplehomelab.com/udms-18-traefik-docker-compose-guide](https://www.simplehomelab.com/udms-18-traefik-docker-compose-guide/) |
| Traefik v3 Docker Compose Guide 2024 | Tutorial | [simplehomelab.com/traefik-v3-docker-compose-guide-2024](https://www.simplehomelab.com/traefik-v3-docker-compose-guide-2024/) |
| How to Use Traefik — Eficode | Article | [eficode.com/blog/how-to-use-traefik](https://www.eficode.com/blog/how-to-use-traefik) |
| YouTube search | Video | Search `"Traefik v3 Docker tutorial 2024"` — SimpleHomelab has a 60-min master video on YouTube |

**Topics to evaluate for D-01:** label-based routing in Docker Compose; static vs dynamic config; middleware (auth, rate limiting); Let's Encrypt TLS; Traefik Ingress Controller for K8s.

> **After studying both Kong and Traefik:** Go to [`jenius-ai-decisions-and-gaps.md`](./jenius-ai-decisions-and-gaps.md) → Decision D-01 and mark it `[x] DECIDED`.

---

### 9. HashiCorp Vault

> All third-party API keys, LLM credentials, and service secrets are stored and injected via Vault. This is Phase 0 infrastructure — services won't start without it.

| Resource | Type | Link |
|---|---|---|
| Official Vault Docs + Tutorials | Docs | [developer.hashicorp.com/vault/tutorials](https://developer.hashicorp.com/vault/tutorials) |
| Vault Foundations (official learning path) | Official tutorial path | [developer.hashicorp.com/vault/tutorials/get-started](https://developer.hashicorp.com/vault/tutorials/get-started) |
| Set Up a Vault Dev Server | Tutorial | [developer.hashicorp.com/vault/tutorials/get-started/setup](https://developer.hashicorp.com/vault/tutorials/get-started/setup) |
| Vault + Kubernetes Integration | Tutorial | Search "Kubernetes" in [developer.hashicorp.com/vault/tutorials](https://developer.hashicorp.com/vault/tutorials) |
| Vault for Beginners — TeKanAid | Article | [tekanaid.com/posts/hashicorp-vault-tutorial-for-beginners](https://tekanaid.com/posts/hashicorp-vault-tutorial-for-beginners) |
| Vault for Absolute Beginners (with Labs) | Udemy (paid) | [udemy.com/course/hashicorp-vault-for-the-absolute-beginner](https://www.udemy.com/course/hashicorp-vault-for-the-absolute-beginner/) |
| Vault Fundamentals | Udemy (free) | [udemy.com/course/hashicorp-vault-fundamentals](https://www.udemy.com/course/hashicorp-vault-fundamentals/) |
| YouTube search | Video | Search `"HashiCorp Vault tutorial beginners 2024"` — TechWorld with Nana covers this in her DevOps bootcamp |

**Topics to cover:** dev mode vs prod mode; KV v2 secrets engine; AppRole authentication; unsealing (prod); Vault Agent for Docker Compose; Vault Agent Injector for K8s; secret policies scoped per service.

---

## Tier 3 — AI + Agent Stack (Phase 1–2)

> The core intelligence layer of jenius.ai.

---

### 10. LangChain

> Prompt templating, LLM abstraction, tool wrappers. Used in Prompt Service and Insight Service.

| Resource | Type | Link |
|---|---|---|
| LangChain Python Docs | Docs | [python.langchain.com/docs/tutorials](https://python.langchain.com/docs/tutorials/) |
| LangChain Academy — Free Courses | Official free course platform | [academy.langchain.com](https://academy.langchain.com) |
| LangChain + LangGraph Beginner Guide — FreeCodeCamp | Article | [freecodecamp.org — LangChain and LangGraph guide](https://www.freecodecamp.org/news/how-to-use-langchain-and-langgraph-a-beginners-guide-to-ai-workflows/) |
| LangChain Complete Guide 2026 — JetBrains | Article | [blog.jetbrains.com/pycharm/2026/02/langchain-tutorial-2026](https://blog.jetbrains.com/pycharm/2026/02/langchain-tutorial-2026/) |
| LangChain + LangGraph Tutorial Repo | GitHub | [github.com/doomL/langchain-langgraph-tutorial](https://github.com/doomL/langchain-langgraph-tutorial) |
| YouTube search | Video | Search `"LangChain Python tutorial 2024"` — Sam Witteveen and James Briggs are the top community creators for this |

**Topics to cover:** `ChatPromptTemplate`, `StructuredOutputParser`, `LLMChain`, tool wrappers, LLM streaming, chat message history, multiple LLM provider support (OpenAI, Anthropic, Ollama).

---

### 11. LangGraph

> Stateful multi-agent orchestration — used in Task Clustering Agent and the Multi-Agent Orchestration Service.

| Resource | Type | Link |
|---|---|---|
| LangGraph Official Docs | Docs | [langchain-ai.github.io/langgraph](https://langchain-ai.github.io/langgraph/) |
| **LangChain Academy — Intro to LangGraph** *(start here)* | **Free official course** | [academy.langchain.com/courses/intro-to-langgraph](https://academy.langchain.com/courses/intro-to-langgraph) |
| LangGraph Tutorial for Beginners — FutureSmart AI | Article | [blog.futuresmart.ai/langgraph-tutorial-for-beginners](https://blog.futuresmart.ai/langgraph-tutorial-for-beginners) |
| LangGraph Tutorial for Beginners — Analytics Vidhya | Article | [analyticsvidhya.com/blog/2025/05/langgraph-tutorial-for-beginners](https://www.analyticsvidhya.com/blog/2025/05/langgraph-tutorial-for-beginners/) |
| Building AI Workflows with LangGraph — Codecademy | Article | [codecademy.com/article/building-ai-workflow-with-langgraph](https://www.codecademy.com/article/building-ai-workflow-with-langgraph) |
| YouTube search | Video | Search `"LangGraph tutorial 2025"` — LangChain's own YouTube channel posts regular walkthroughs |

> **Start with the LangChain Academy free course** — it is the official structured path and is specifically designed to teach LangGraph from first principles. Do this before any other LangGraph resource.

**Topics to cover:** `StateGraph`, nodes, edges, conditional edges, `END` node, human-in-the-loop checkpoints, built-in persistence backends (Mongo/Redis checkpointer), parallel fan-out.

---

### 12. AWS Strands Agents Framework

> Primary framework for generating user agent code. All generated `.py` files use the Strands Agent pattern.

| Resource | Type | Link |
|---|---|---|
| Strands Official Docs | Docs | [strandsagents.com/docs](https://strandsagents.com) |
| Strands SDK Python — GitHub | Source + examples | [github.com/strands-agents/sdk-python](https://github.com/strands-agents/sdk-python) |
| **AWS Official 4-Course Series** *(start here)* | **Free GitHub course** | [github.com/aws-samples/sample-getting-started-with-strands-agents-course](https://github.com/aws-samples/sample-getting-started-with-strands-agents-course) |
| Free Learning Path — DEV Community | Article | [dev.to/aws — AI Agents Prototype to Production](https://dev.to/aws/ai-agents-from-prototype-to-production-a-free-learning-path-with-strands-agents-481l) |
| AWS Blog — Introducing Strands | Blog | [aws.amazon.com/blogs/opensource — Introducing Strands](https://aws.amazon.com/blogs/opensource/introducing-strands-agents-an-open-source-ai-agents-sdk/) |
| AWS Blog — Deep Dive into Strands Architecture | Blog | [aws.amazon.com/blogs — Strands Deep Dive](https://aws.amazon.com/blogs/machine-learning/strands-agents-sdk-a-technical-deep-dive-into-agent-architectures-and-observability/) |
| AWS Prescriptive Guidance on Strands | Official guide | [docs.aws.amazon.com — Strands Agents](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-frameworks/strands-agents.html) |
| Building Intelligent Agents with Strands | Tutorial | [aibuilders.academy/building-intelligent-agents-with-strands](https://aibuilders.academy/building-intelligent-agents-with-strands/) |

> **Start with the official AWS 4-course series on GitHub.** It covers: building your first agent, integrating MCP servers, agent-to-agent communication, and deploying to production. The code patterns map directly to what jenius.ai generates.

**Topics to cover:** `Agent` class, `@tool` decorator, `MCPClient`, tool binding, model configuration (Anthropic/Bedrock/Ollama), the tool-use loop, streaming responses.

---

### 13. MCP — Model Context Protocol

> The standard protocol connecting agents to external tools (SAP, Slack, GitHub, custom APIs). Used throughout the MCP Service.

| Resource | Type | Link |
|---|---|---|
| **MCP Official Docs** | Docs | [modelcontextprotocol.io](https://modelcontextprotocol.io) |
| **Hugging Face MCP Course** *(start here — free, official)* | **Free course** | [huggingface.co/learn/mcp-course](https://huggingface.co/learn/mcp-course/en/unit0/introduction) |
| MCP Crash Course | Udemy | [udemy.com/course/model-context-protocol](https://www.udemy.com/course/model-context-protocol/) |
| MCP for Agentic AI Systems | Udacity | [udacity.com/course/model-context-protocol-mcp--cd14712](https://www.udacity.com/course/model-context-protocol-mcp--cd14712) |
| Build a Python MCP Server — Red Hat | Tutorial | [developers.redhat.com — MCP Python server](https://developers.redhat.com/articles/2025/08/12/how-build-simple-agentic-ai-server-mcp) |
| Definitive MCP Guide 2025 — Data Science Dojo | Article | [datasciencedojo.com/blog/guide-to-model-context-protocol](https://datasciencedojo.com/blog/guide-to-model-context-protocol/) |
| MCP Hands-On with Agentic AI | LinkedIn Learning | [linkedin.com/learning/model-context-protocol-mcp-hands-on-with-agentic-ai](https://www.linkedin.com/learning/model-context-protocol-mcp-hands-on-with-agentic-ai) |
| YouTube search | Video | Search `"Model Context Protocol MCP tutorial 2025"` |

> **Start with the Hugging Face MCP Course** — free, built in partnership with Anthropic, teaches both consuming existing MCP servers and building new ones in Python.

**Topics to cover:** MCP server vs MCP client; tool schemas; transport types (stdio, SSE); writing a Python MCP server; connecting Strands/LangChain agents to MCP tools.

---

### 14. Celery + Redis (Task Queue)

> Runs all long-running agent execution jobs asynchronously in the background. Core of the Execution Service.

| Resource | Type | Link |
|---|---|---|
| Official Celery Docs | Docs | [docs.celeryq.dev](https://docs.celeryq.dev/en/main/getting-started/introduction.html) |
| Celery + Redis + FastAPI — JetBrains Guide | Tutorial | [jetbrains.com/pycharm/guide — Redis + Celery](https://www.jetbrains.com/pycharm/guide/tutorials/fastapi-aws-kubernetes/redis_celery/) |
| Celery + Redis + FastAPI 2025 — Medium | Article | [medium.com — Celery Redis FastAPI 2025](https://medium.com/@dewasheesh.rana/celery-redis-fastapi-the-ultimate-2025-production-guide-broker-vs-backend-explained-5b84ef508fa7) |
| Definitive Celery + Flask Guide — TestDriven.io | Course | [testdriven.io/courses/flask-celery/getting-started](https://testdriven.io/courses/flask-celery/getting-started/) |
| Celery Library Ultimate Guide — Deepnote | Article | [deepnote.com/blog/ultimate-guide-to-celery-library-in-python](https://deepnote.com/blog/ultimate-guide-to-celery-library-in-python) |
| YouTube search | Video | Search `"Celery Redis FastAPI tutorial 2024"` |

**Topics to cover:** `@celery_app.task`, broker vs result backend, `gevent` vs `prefork` workers (gevent for I/O-bound agent tasks), Celery Beat for periodic tasks, Flower monitoring dashboard, task retry and error handling, graceful SIGTERM handling.

---

## Tier 4 — Kubernetes + Infrastructure (Phase 3)

> Required for staging and production deployment.

---

### 15. Kubernetes Core Concepts

> Learn K8s fundamentals before touching k3s. The concepts are identical — k3s is just a lighter packaging.

| Resource | Type | Link |
|---|---|---|
| Official K8s Docs + Interactive Tutorial | Docs | [kubernetes.io/docs/tutorials](https://kubernetes.io/docs/tutorials/) |
| Kodekloud — K8s for Absolute Beginners | Free course | [kodekloud.com/courses/kubernetes-for-the-absolute-beginners-hands-on](https://kodekloud.com/courses/kubernetes-for-the-absolute-beginners-hands-on/) |
| YouTube search | Video | Search `"TechWorld with Nana Kubernetes tutorial"` — consistently ranked the best free K8s full course on YouTube |
| Docker + K8s Masterclass 2025 | Udemy (paid) | [udemy.com/course/hands-on-docker-tutorial-for-beginners](https://www.udemy.com/course/hands-on-docker-tutorial-for-beginners/) |

**Topics to cover:** Pods, ReplicaSets, Deployments, Services (ClusterIP/LoadBalancer/NodePort), ConfigMaps, Secrets, Ingress, PersistentVolumes + PVCs, HPA (Horizontal Pod Autoscaler), namespaces, `kubectl` commands, resource requests + limits, liveness + readiness probes.

---

### 16. k3s — Lightweight Kubernetes

> The specific K8s distribution for jenius.ai staging/production. Runs on a single low-cost VPS.

| Resource | Type | Link |
|---|---|---|
| k3s Official Docs | Docs | [docs.k3s.io](https://docs.k3s.io/) |
| k3s Quick Start | Tutorial | [docs.k3s.io/quick-start](https://docs.k3s.io/quick-start) |
| k3s Getting Started — Baeldung | Article | [baeldung.com/ops/k3s-getting-started](https://www.baeldung.com/ops/k3s-getting-started) |
| Comprehensive k3s Tutorial — GitHub | Guide | [github.com/oleg-nefedov/k3s-tutorial](https://github.com/oleg-nefedov/k3s-tutorial) |
| k3s Cluster Deployment — DEV Community | Article | [dev.to — k3s cluster setup](https://dev.to/menraromial/kubernetes-tutorial-setting-up-a-k3s-cluster-with-a-hello-world-deployment-1753) |
| YouTube search | Video | Search `"k3s tutorial 2024"` — NetworkChuck has a popular k3s video |

> **Prerequisite:** Complete Tier 4 item 15 (K8s core) first. k3s is just K8s — without K8s fundamentals, k3s setup will not make sense.

---

### 17. Prometheus + Grafana

> All 13 services expose a `/metrics` endpoint. Prometheus scrapes them; Grafana visualizes them.

| Resource | Type | Link |
|---|---|---|
| Prometheus Official Docs | Docs | [prometheus.io/docs](https://prometheus.io/docs/) |
| Grafana Official Docs | Docs | [grafana.com/docs](https://grafana.com/docs/) |
| Grafana Tutorials (official) | Tutorial | [grafana.com/tutorials](https://grafana.com/tutorials/) |
| Grafana Fundamentals | Official tutorial | [grafana.com/tutorials/grafana-fundamentals](https://grafana.com/tutorials/grafana-fundamentals/) |
| Get Started with Prometheus + Grafana | Official guide | [grafana.com/docs — get started with Prometheus](https://grafana.com/docs/grafana/latest/fundamentals/getting-started/first-dashboards/get-started-grafana-prometheus/) |
| Prometheus + Grafana — Refontelearning | Article | [refontelearning.com/blog — Prometheus and Grafana for beginners](https://www.refontelearning.com/blog/how-to-learn-prometheus-and-grafana-for-beginners) |
| Prometheus + Grafana Learn Monitoring & Alerting | Udemy (paid) | [udemy.com/course/prometheus-and-grafana-learn-monitoring-alerting-today](https://www.udemy.com/course/prometheus-and-grafana-learn-monitoring-alerting-today/) |
| YouTube search | Video | Search `"Prometheus Grafana tutorial Docker 2024"` — TechWorld with Nana and That DevOps Guy both have complete walkthroughs |

**Topics to cover:** PromQL queries, scrape configs, `prometheus-fastapi-instrumentator` (Python library for FastAPI `/metrics` endpoints), Grafana dashboard creation, alerting rules.

---

### 18. MinIO (Object Storage)

> Stores all generated agent `.py` files and execution result artifacts. S3-compatible, self-hosted.

| Resource | Type | Link |
|---|---|---|
| MinIO Official Docs | Docs | [min.io/docs](https://min.io/docs/) |
| MinIO Python SDK | Docs | [min.io/docs/minio/linux/developers/python/API.html](https://min.io/docs/minio/linux/developers/python/API.html) |
| MinIO with Docker — DataCamp | Tutorial | [datacamp.com/tutorial/minio-docker](https://www.datacamp.com/tutorial/minio-docker) |
| Getting Started with MinIO (Jan 2026) | Article | [medium.com — Getting Started with MinIO](https://medium.com/@Shamimw/getting-started-with-minio-your-local-s3-compatible-object-storage-8c7a301b5440) |
| MinIO S3 Setup Guide | Article | [markaicode.com/minio-s3-compatible-storage-setup-guide](https://markaicode.com/minio-s3-compatible-storage-setup-guide/) |
| YouTube search | Video | Search `"MinIO tutorial Python Docker 2024"` |

**Topics to cover:** buckets, objects, presigned URLs, bucket policies (access control), MinIO Python SDK (`minio` package), running MinIO in Docker Compose, MinIO Console (web UI).

> MinIO has the lowest learning curve on this list. Once you understand buckets and objects (the S3 mental model), MinIO is a direct drop-in local replacement.

---

## Tier 5 — Frontend Stack (Learn in Parallel with Tiers 2–3)

> Run this in parallel with backend learning from Week 3 onward.

---

### 19. React 18 + Vite

| Resource | Type | Link |
|---|---|---|
| React Official Docs (excellent) | Docs | [react.dev](https://react.dev) |
| Vite Official Docs | Docs | [vitejs.dev/guide](https://vitejs.dev/guide/) |
| YouTube search | Video | Search `"React 18 tutorial 2024 beginners"` — Codevolution and Dave Gray are the top channels |

**Topics to cover:** hooks (`useState`, `useEffect`, `useContext`, `useRef`, `useCallback`, `useMemo`), component patterns, JSX, prop types, error boundaries, React 18 concurrent features.

---

### 20. Tailwind CSS

| Resource | Type | Link |
|---|---|---|
| Tailwind Official Docs | Docs | [tailwindcss.com/docs](https://tailwindcss.com/docs) |
| YouTube search | Video | Search `"Tailwind CSS tutorial 2024"` — Traversy Media crash course is the most watched |

---

### 21. shadcn/ui

| Resource | Type | Link |
|---|---|---|
| shadcn/ui Docs | Docs | [ui.shadcn.com/docs](https://ui.shadcn.com/docs) |
| YouTube search | Video | Search `"shadcn ui tutorial 2024"` |

> shadcn/ui is not a traditional component library — it's a collection of copy-paste components built on Radix UI and Tailwind. Read the docs carefully before assuming it works like Material UI.

---

### 22. Zustand (State Management)

| Resource | Type | Link |
|---|---|---|
| Zustand Official Docs | Docs | [docs.pmnd.rs/zustand](https://docs.pmnd.rs/zustand/getting-started/introduction) |
| YouTube search | Video | Search `"Zustand React state management tutorial"` |

---

### 23. TanStack Query (React Query)

| Resource | Type | Link |
|---|---|---|
| TanStack Query Official Docs | Docs | [tanstack.com/query/latest](https://tanstack.com/query/latest) |
| YouTube search | Video | Search `"TanStack Query React Query tutorial 2024"` |

**Topics to cover:** `useQuery`, `useMutation`, query invalidation, loading/error states, background refetching, cache TTL — eliminates most manual `useEffect` data fetching.

---

### 24. React Router v6

| Resource | Type | Link |
|---|---|---|
| React Router Official Docs | Docs | [reactrouter.com/home](https://reactrouter.com/home) |
| YouTube search | Video | Search `"React Router v6 tutorial 2024"` |

**Topics to cover:** `<BrowserRouter>`, `<Routes>`, `<Route>`, `<Link>`, `useNavigate`, `useParams`, protected routes with `<Navigate>`, nested routes for sidebar layout.

---

### 25. Monaco Editor (React)

| Resource | Type | Link |
|---|---|---|
| Monaco Editor Official Docs | Docs | [microsoft.github.io/monaco-editor](https://microsoft.github.io/monaco-editor/) |
| `@monaco-editor/react` npm package | Package | [npmjs.com/package/@monaco-editor/react](https://www.npmjs.com/package/@monaco-editor/react) |
| YouTube search | Video | Search `"Monaco editor React tutorial"` |

**Topics to cover:** language mode (Python), theme, `onChange` handler, read-only mode, editor mounting, Python syntax highlighting.

---

### 26. WebSockets (Client + Server)

| Resource | Type | Link |
|---|---|---|
| MDN WebSocket API | Docs | [developer.mozilla.org/en-US/docs/Web/API/WebSockets_API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) |
| FastAPI WebSocket Docs | Docs | [fastapi.tiangolo.com/advanced/websockets](https://fastapi.tiangolo.com/advanced/websockets/) |
| YouTube search | Video | Search `"WebSocket tutorial Python FastAPI React 2024"` |

**Topics to cover:** WebSocket handshake, `ws://` vs `wss://`, connection lifecycle (`onopen`, `onmessage`, `onerror`, `onclose`), auto-reconnect with exponential backoff, FastAPI `WebSocket` class, ping-pong heartbeat.

---

## Tier 6 — Observability + CI/CD (Phase 5)

---

### 27. ELK Stack (Elasticsearch + Logstash + Kibana)

| Resource | Type | Link |
|---|---|---|
| Elastic Official Docs | Docs | [elastic.co/docs](https://www.elastic.co/docs) |
| Elastic Getting Started | Learning path | [elastic.co/learn](https://www.elastic.co/learn) |
| YouTube search | Video | Search `"ELK stack tutorial Docker 2024"` — TechWorld with Nana has an ELK Docker walkthrough |

**Topics to cover:** Elasticsearch index + mapping, Logstash pipeline config (input → filter → output), Kibana Discover + Dashboards, `filebeat` or direct log shipping from Python services via `python-logstash` or structured stdout.

---

### 28. GitHub Actions (CI/CD)

| Resource | Type | Link |
|---|---|---|
| GitHub Actions Official Docs | Docs | [docs.github.com/en/actions](https://docs.github.com/en/actions) |
| YouTube search | Video | Search `"GitHub Actions tutorial 2024 CI CD Docker"` |

**Topics to cover:** workflow YAML syntax, triggers (`on: push`, `on: pull_request`, `on: release`), jobs, steps, environment secrets, Docker build + push to GHCR, `kubectl set image` deploy step.

---

## Decision Tracker

After studying the relevant resource(s), update [`jenius-ai-decisions-and-gaps.md`](./jenius-ai-decisions-and-gaps.md) with your decision.

| Decision | Study Resources | Status |
|---|---|---|
| D-01 — Kong vs Traefik | Items 7 + 8 in this document | `[ ] OPEN` |
| D-02 — Service-to-service auth | General K8s + Vault knowledge | `[ ] OPEN` |
| D-03 — Error envelope standard | FastAPI experience | `[ ] OPEN` |
| D-04 — Agent versioning model | MongoDB knowledge | `[ ] OPEN` |
| D-05 — Group hierarchy model | MongoDB `$graphLookup` | `[ ] OPEN` |
| D-06 — Execution log storage | MongoDB + Redis knowledge | `[ ] OPEN` |
| D-07 — Redis key namespace | Redis knowledge | `[ ] OPEN` |
| D-08 — WebSocket message protocol | WebSocket + FastAPI knowledge | `[ ] OPEN` |
| D-09 — Redis Streams message schema | Redis Streams knowledge | `[ ] OPEN` |
| D-10 — Celery task signature | Celery knowledge | `[ ] OPEN` |
| D-11 — Health check endpoint | FastAPI knowledge | `[ ] OPEN` |
| D-12 — Structured log format | ELK Stack knowledge | `[ ] OPEN` |
| D-13 — Vault bootstrap | Vault knowledge | `[ ] OPEN` |
| D-14 — Correlation ID propagation | FastAPI middleware knowledge | `[ ] OPEN` |
| D-15 — .env management | Docker Compose knowledge | `[ ] OPEN` |
| D-16 — Agent code sandboxing | Python subprocess + K8s knowledge | `[ ] OPEN` |
| D-17 — Shared jenius-common package | FastAPI + Python packaging | `[ ] OPEN` |
| D-18 — tenant_id in all schemas | MongoDB knowledge | `[ ] OPEN` |

---

*This document is a companion to [`jenius-ai-requirements.md`](./jenius-ai-requirements.md) and [`jenius-ai-decisions-and-gaps.md`](./jenius-ai-decisions-and-gaps.md).*
*jenius.ai — Connect. Configure. Command. Jenius does the rest.*
*Learning Resources Version 1.0 | February 2026*
