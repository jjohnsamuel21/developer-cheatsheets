# 🧠 Backend Interview Prep Guide
### System Design + AI/ML — From Scratch to Interview-Ready

---

## 📌 How to Use This Guide

This guide is split into two major tracks:
1. **System Design** — architecture, scalability, infrastructure thinking
2. **AI/ML** — fundamentals, deep learning, LLMs, and agentic AI

Each section includes:
- ✅ What to learn (topics checklist)
- 🌐 Best websites & docs
- 🎥 Best YouTube tutorials
- 🛠️ Hands-on projects to reinforce learning

Work through them in order. Don't skip the basics — interviewers probe depth.

---

---

# PART 1: SYSTEM DESIGN

---

## 📚 Phase 1 — Foundations (Week 1)

### Topics to Cover
- [ ] Client-Server Architecture
- [ ] HTTP, HTTPS, REST, and gRPC basics
- [ ] DNS, Load Balancers, CDN
- [ ] Databases: SQL vs NoSQL
- [ ] Caching (Redis, Memcached)
- [ ] Message Queues (Kafka, RabbitMQ)
- [ ] CAP Theorem
- [ ] Horizontal vs Vertical Scaling

### 🌐 Website Resources

| Resource | URL | What It Covers |
|----------|-----|----------------|
| ByteByteGo Blog | https://bytebytego.com | Visual system design explanations |
| System Design Primer (GitHub) | https://github.com/donnemartin/system-design-primer | The most comprehensive free resource |
| High Scalability | http://highscalability.com | Real-world architecture case studies |
| Martin Fowler's Blog | https://martinfowler.com | Patterns, microservices, distributed systems |
| AWS Architecture Center | https://aws.amazon.com/architecture | Real cloud architecture patterns |
| freeCodeCamp System Design | https://www.freecodecamp.org/news/systems-design-for-interviews | Beginner-friendly overview |

### 🎥 YouTube Resources

| Channel / Video | URL | Why Watch It |
|-----------------|-----|--------------|
| ByteByteGo (Alex Xu) | https://www.youtube.com/@ByteByteGo | Best visual system design channel, bar none |
| Gaurav Sen – System Design | https://www.youtube.com/@gkcs | Deep dives on individual components |
| TechDummies (Narendra L) | https://www.youtube.com/@TechDummiesNarendraL | Great for beginners |
| System Design Interview – Step By Step Guide | https://www.youtube.com/watch?v=bUHFg8CZFws | Classic walkthrough format |
| Hussein Nasser (Networking) | https://www.youtube.com/@hnasr | HTTP, TCP, WebSockets in depth |

### 🛠️ Hands-On Practice
- Draw a diagram of a 3-tier web app (Frontend → API → DB) using https://excalidraw.com
- Set up Redis locally and cache responses in a FastAPI app
- Spin up a Postgres DB and practice indexing + query optimization

---

## 📚 Phase 2 — Core System Design Patterns (Week 2)

### Topics to Cover
- [ ] Database Sharding and Replication
- [ ] Consistent Hashing
- [ ] Rate Limiting (Token Bucket, Leaky Bucket)
- [ ] API Gateway Pattern
- [ ] Event-Driven Architecture
- [ ] Microservices vs Monolith
- [ ] Service Discovery
- [ ] Distributed Transactions (Saga Pattern)

### 🌐 Website Resources

| Resource | URL |
|----------|-----|
| Designing Data-Intensive Applications (DDIA) summary | https://github.com/keyvanakbary/learning-notes/blob/master/books/designing-data-intensive-applications.md |
| Martin Fowler – Microservices | https://martinfowler.com/articles/microservices.html |
| Cloudflare Learning Center | https://www.cloudflare.com/learning | CDN, DNS, DDoS explained clearly |
| Redis Documentation | https://redis.io/docs | Caching patterns, pub/sub |
| Kafka Introduction | https://kafka.apache.org/intro | Official Kafka docs |

### 🎥 YouTube Resources

| Video | URL |
|-------|-----|
| Consistent Hashing Explained – Gaurav Sen | https://www.youtube.com/watch?v=zaRkONvyGr8 |
| Rate Limiting – ByteByteGo | https://www.youtube.com/watch?v=FU4WlwfS3G0 |
| Kafka in 100 Seconds – Fireship | https://www.youtube.com/watch?v=uvb00oaa3k8 |
| Microservices Explained – TechWorld with Nana | https://www.youtube.com/watch?v=rv4LlmLmVWk |
| DDIA Walkthrough – Jordan has no life | https://www.youtube.com/@jordanhasnolife5163 |

### 🛠️ Hands-On Practice
- Implement a basic rate limiter in Python using Redis
- Build a small microservice setup with 2 FastAPI services communicating via REST
- Set up a Kafka producer and consumer locally using Docker

---

## 📚 Phase 3 — Classic System Design Interview Problems

These are the most commonly asked problems. Practice designing each end-to-end.

### Must-Know Problems

| Problem | Key Concepts |
|---------|-------------|
| URL Shortener (TinyURL) | Hashing, DB, Redirection, Analytics |
| Rate Limiter | Redis, Token Bucket, Distributed Counter |
| Notification System | Message Queues, Push/Pull, Fan-out |
| WhatsApp / Chat System | WebSockets, Message Storage, Online Presence |
| Instagram / Image Upload | Object Storage (S3), CDN, Feed Generation |
| YouTube / Video Streaming | Chunked Upload, Transcoding, CDN |
| Distributed Cache | LRU, Consistent Hashing, Eviction Policies |
| Search Autocomplete | Trie, Prefix Search, Caching |
| Web Crawler | BFS, URL Dedup, Politeness, Scalability |
| Twitter / News Feed | Fan-out on Write vs Read, Pagination |

### 🌐 Practice Resources

| Resource | URL |
|----------|-----|
| Grokking System Design (Educative) | https://www.educative.io/courses/grokking-the-system-design-interview |
| InterviewReady by Gaurav Sen | https://interviewready.io |
| Exponent System Design Practice | https://www.tryexponent.com/courses/system-design |
| Pramp (Free Mock Interviews) | https://www.pramp.com |

### 🎥 Full Design Walkthroughs

| Video | URL |
|-------|-----|
| Design Twitter – Gaurav Sen | https://www.youtube.com/watch?v=wYk0xPP_P_8 |
| Design YouTube – ByteByteGo | https://www.youtube.com/watch?v=jPKTo1iGQiE |
| Design WhatsApp – TechDummies | https://www.youtube.com/watch?v=vvhC64hQZMk |
| Design URL Shortener – NeetCode | https://www.youtube.com/watch?v=ENFPgKCCWXw |

### 🛠️ Hands-On Practice
- For each problem above, draw a full architecture diagram before watching the solution
- Time yourself: aim to complete a design in 30–45 minutes
- Use https://excalidraw.com or https://www.drawio.com for diagrams

---

## 📚 Phase 4 — Advanced Topics

### Topics to Cover
- [ ] WebSockets and Long Polling
- [ ] Distributed Locks (Redlock)
- [ ] CQRS (Command Query Responsibility Segregation)
- [ ] Event Sourcing
- [ ] Observability: Logging, Tracing, Metrics
- [ ] Circuit Breaker Pattern
- [ ] Idempotency in APIs
- [ ] Two-Phase Commit vs Saga

### 🌐 Website Resources

| Resource | URL |
|----------|-----|
| AWS Well-Architected Framework | https://aws.amazon.com/architecture/well-architected |
| Uber Engineering Blog | https://www.uber.com/blog/engineering |
| Netflix Tech Blog | https://netflixtechblog.com |
| Discord Engineering Blog | https://discord.com/blog/engineering |
| OpenTelemetry Docs | https://opentelemetry.io/docs |

---

---

# PART 2: AI / ML

---

## 📚 Phase 1 — ML Fundamentals (Start Here)

### Topics to Cover
- [ ] What is Machine Learning? Supervised, Unsupervised, Reinforcement
- [ ] Linear Regression, Logistic Regression
- [ ] Decision Trees, Random Forests, Gradient Boosting
- [ ] Overfitting, Underfitting, Bias-Variance Tradeoff
- [ ] Train/Validation/Test Split, Cross-Validation
- [ ] Evaluation Metrics: Accuracy, Precision, Recall, F1, AUC-ROC
- [ ] Feature Engineering and Normalization
- [ ] Clustering: K-Means, DBSCAN

### 🌐 Website Resources

| Resource | URL | Notes |
|----------|-----|-------|
| Google's Machine Learning Crash Course | https://developers.google.com/machine-learning/crash-course | Free, beginner-friendly |
| fast.ai | https://www.fast.ai | Practical ML, top-down approach |
| Scikit-learn User Guide | https://scikit-learn.org/stable/user_guide.html | Official docs, great examples |
| Kaggle Learn | https://www.kaggle.com/learn | Hands-on mini-courses |
| StatQuest with Josh Starmer (Blog) | https://statquest.org | Intuitive explanations of algorithms |

### 🎥 YouTube Resources

| Channel / Video | URL |
|-----------------|-----|
| StatQuest with Josh Starmer | https://www.youtube.com/@statquest |
| Sentdex – Python ML | https://www.youtube.com/@sentdex |
| Andrej Karpathy – Neural Networks Zero to Hero | https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ |
| Google ML Crash Course | https://www.youtube.com/playlist?list=PLOU2XLYxmsIIuiBfYad6rFYQU_jL2ryal |
| 3Blue1Brown – Neural Networks | https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi |

### 🛠️ Hands-On Practice
- Complete the Titanic and House Prices challenges on Kaggle
- Build a logistic regression classifier from scratch using NumPy
- Use scikit-learn to train, evaluate, and cross-validate a model

---

## 📚 Phase 2 — Deep Learning

### Topics to Cover
- [ ] Neural Networks: Neurons, Activation Functions, Backpropagation
- [ ] CNNs (Convolutional Neural Networks) — image classification
- [ ] RNNs, LSTMs — sequence modeling
- [ ] Attention Mechanism
- [ ] Transfer Learning and Fine-Tuning
- [ ] Regularization: Dropout, Batch Norm, L1/L2
- [ ] Optimizers: SGD, Adam, RMSProp
- [ ] Loss Functions

### 🌐 Website Resources

| Resource | URL |
|----------|-----|
| Deep Learning Book (Goodfellow) | https://www.deeplearningbook.org |
| PyTorch Tutorials | https://pytorch.org/tutorials |
| TensorFlow / Keras Tutorials | https://www.tensorflow.org/tutorials |
| Papers With Code | https://paperswithcode.com | Read and reproduce landmark papers |
| Distill.pub | https://distill.pub | Beautiful visual ML explanations |

### 🎥 YouTube Resources

| Video / Channel | URL |
|-----------------|-----|
| Andrej Karpathy – Makemore (GPT from scratch) | https://www.youtube.com/watch?v=PaCmpygFfXo |
| DeepLearning.AI Specialization (Coursera) | https://www.coursera.org/specializations/deep-learning |
| MIT 6.S191 Deep Learning | https://www.youtube.com/playlist?list=PLtBw6njQRU-rwp5__7C0oIVt26ZgjG9NI |
| Yannic Kilcher – Paper Explanations | https://www.youtube.com/@YannicKilcher |
| Lex Fridman Deep Learning Lectures | https://www.youtube.com/playlist?list=PLrAXtmErZgOeiKm4sgNOknkMnqn-1Sf4r |

### 🛠️ Hands-On Practice
- Implement a basic neural network in PyTorch (MNIST digit classification)
- Fine-tune a pre-trained CNN on a custom image dataset using HuggingFace
- Build a character-level language model following Karpathy's tutorial

---

## 📚 Phase 3 — NLP and Transformers

### Topics to Cover
- [ ] Text Preprocessing: Tokenization, Embeddings, TF-IDF
- [ ] Word2Vec, GloVe
- [ ] Seq2Seq Models
- [ ] Attention is All You Need — Transformer Architecture
- [ ] BERT, GPT, T5 — pre-trained models
- [ ] Fine-tuning LLMs for downstream tasks
- [ ] Prompt Engineering basics
- [ ] RAG (Retrieval-Augmented Generation)

### 🌐 Website Resources

| Resource | URL |
|----------|-----|
| HuggingFace Docs | https://huggingface.co/docs |
| The Illustrated Transformer (Jay Alammar) | https://jalammar.github.io/illustrated-transformer |
| The Illustrated BERT | https://jalammar.github.io/illustrated-bert |
| LangChain Docs | https://docs.langchain.com |
| LlamaIndex Docs | https://docs.llamaindex.ai |
| OpenAI Cookbook | https://cookbook.openai.com |

### 🎥 YouTube Resources

| Video | URL |
|-------|-----|
| Attention Mechanism Explained – Andrej Karpathy | https://www.youtube.com/watch?v=kCc8FmEb1nY |
| Transformers from Scratch – CodeEmporium | https://www.youtube.com/watch?v=dichIcUZfOw |
| RAG Explained – Sam Witteveen | https://www.youtube.com/watch?v=T-D1OfcDW1M |
| HuggingFace NLP Course | https://www.youtube.com/playlist?list=PLo2EIpI_JMQvWfQndUesu0nPBAtZ9gP1o |
| Prompt Engineering Guide | https://www.youtube.com/watch?v=dOxUroR57xs |

### 🛠️ Hands-On Practice
- Build a text classification model using HuggingFace's `transformers`
- Implement a RAG pipeline: PDF → Chunking → Vector DB (FAISS/Chroma) → LLM
- Fine-tune a small LLM (distilGPT-2 or LLaMA-3.2) on a custom dataset

---

## 📚 Phase 4 — LLMs, Agents, and Agentic AI

### Topics to Cover
- [ ] How LLMs work: Pre-training, RLHF, instruction tuning
- [ ] Prompt Engineering: Zero-shot, Few-shot, Chain-of-Thought
- [ ] Tool Use / Function Calling
- [ ] LLM Orchestration Frameworks
- [ ] AI Agents and Multi-Agent Systems
- [ ] Memory in Agents (Short-term, Long-term, Episodic)
- [ ] Agentic Patterns: ReAct, Plan-and-Execute, Reflexion
- [ ] MCP (Model Context Protocol)
- [ ] LLMOps: Evaluation, Observability, Fine-tuning pipelines

### 🌐 Website Resources

| Resource | URL | What It Covers |
|----------|-----|----------------|
| Anthropic Docs | https://docs.anthropic.com | Claude API, tool use, agents |
| OpenAI Docs | https://platform.openai.com/docs | Function calling, assistants API |
| LangChain Docs | https://docs.langchain.com | Agent orchestration, RAG |
| LangGraph Docs | https://langchain-ai.github.io/langgraph | Stateful multi-agent workflows |
| LlamaIndex Docs | https://docs.llamaindex.ai | Knowledge agents, RAG pipelines |
| CrewAI Docs | https://docs.crewai.com | Multi-agent collaboration |
| Prompt Engineering Guide | https://www.promptingguide.ai | Every prompting technique |
| LMSYS Chatbot Arena | https://chat.lmsys.org | Model benchmarking |

### 🎥 YouTube Resources

| Video / Channel | URL |
|-----------------|-----|
| Andrej Karpathy – "State of GPT" | https://www.youtube.com/watch?v=bZQun8Y4L2A |
| AI Agents Explained – Sentdex | https://www.youtube.com/watch?v=pBBe1pk8hf4 |
| LangGraph Full Course – LangChain | https://www.youtube.com/watch?v=R8KB-Zcynxc |
| Building AI Agents from Scratch – Sam Witteveen | https://www.youtube.com/watch?v=AxnL5GtWVNA |
| Function Calling with Claude – Anthropic | https://www.youtube.com/watch?v=HoyHMzYlBRE |
| LLMOps Course – DeepLearning.AI | https://learn.deeplearning.ai |
| Prompt Engineering with Langchain – James Briggs | https://www.youtube.com/@jamesbriggs |

### 🛠️ Hands-On Projects

| Project | Skills Practiced |
|---------|-----------------|
| Build a ReAct agent using LangChain with web search + calculator tools | Tool use, agent loops |
| Build a multi-document RAG system with FAISS + Claude or GPT | RAG, embeddings, retrieval |
| Create a multi-agent pipeline using CrewAI (e.g. research + write blog) | Multi-agent patterns |
| Implement function calling from scratch using the Anthropic or OpenAI API | Tool/function schema design |
| Build an agent with memory using LangGraph | Stateful agents, checkpointing |
| Fine-tune a small LLM with PEFT/LoRA on a custom dataset | LLM fine-tuning |

---

## 📚 Phase 5 — MLOps & AI Infrastructure (Bonus for Senior Roles)

### Topics to Cover
- [ ] Model Serving: FastAPI, TorchServe, Triton
- [ ] Vector Databases: Pinecone, Weaviate, Chroma, FAISS
- [ ] Experiment Tracking: MLflow, Weights & Biases
- [ ] CI/CD for ML Pipelines
- [ ] Model Evaluation and Evals Frameworks
- [ ] Monitoring Model Drift in Production

### 🌐 Resources

| Resource | URL |
|----------|-----|
| Weights & Biases Docs | https://docs.wandb.ai |
| MLflow Docs | https://mlflow.org/docs/latest |
| Pinecone Learning Center | https://www.pinecone.io/learn |
| Full Stack Deep Learning | https://fullstackdeeplearning.com |
| Made With ML | https://madewithml.com |

---

---

# 🗓️ Suggested Study Plan (2–4 Weeks)

| Week | Focus |
|------|-------|
| Week 1 (Days 1–3) | System Design Foundations + HTTP/DB/Caching basics |
| Week 1 (Days 4–7) | ML Fundamentals + Deep Learning intro |
| Week 2 (Days 1–3) | System Design Patterns + Classic Interview Problems |
| Week 2 (Days 4–5) | NLP, Transformers, RAG |
| Week 2 (Days 6–7) | LLMs + Agentic AI + Build 1 hands-on project |
| Ongoing | Mock interviews + diagram practice + reading engineering blogs |

---

# 💡 Interview Tips

**For System Design:**
- Always clarify requirements before drawing anything
- Start high-level, then drill down
- Quantify: "This system needs to handle 10M users/day, so..."
- Talk about trade-offs — there is never one right answer
- End with monitoring, failure scenarios, and scaling

**For AI/ML:**
- Be ready to explain any concept at three levels: intuitive, technical, and mathematical
- Always tie theory to real-world use cases you've seen or built
- Know the difference between fine-tuning vs RAG and when to use each
- Be opinionated about LLM frameworks — pick one and know it deeply

---

# 📖 Essential Books

| Book | Why Read It |
|------|-------------|
| Designing Data-Intensive Applications – Martin Kleppmann | Bible of distributed systems |
| Deep Learning – Goodfellow, Bengio, Courville | Foundational ML theory |
| Hands-On ML with Scikit-Learn, Keras & TensorFlow – Aurélien Géron | Best practical ML book |
| Building LLM Powered Applications – Valentina Alto | Modern LLM engineering |
| The Pragmatic Programmer | Software engineering mindset |

---

*Built for backend interview prep — System Design + AI/ML tracks. Good luck! 🚀*
