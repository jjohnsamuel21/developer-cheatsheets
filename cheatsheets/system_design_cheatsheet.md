# System Design Interview Cheatsheet

> From load balancers to distributed consensus — trade-offs, patterns, and interview Q&A

---

## 1. System Design Framework

```
RADIO Framework:
  R — Requirements (functional + non-functional)
  A — API design (endpoints, contracts)
  D — Data model (schema, storage choice)
  I — Implementation (components, interactions)
  O — Overview (diagram, scale considerations)

Step 1: CLARIFY (5 min)
  - Who are users? How many? DAU/MAU?
  - Read heavy vs write heavy?
  - Global vs single region?
  - Consistency requirements? (strong vs eventual)
  - Latency requirements? (p99?)

Step 2: ESTIMATE capacity (2-3 min)
  - QPS = DAU × (actions/day) / 86400
  - Storage = records/day × record_size × days_retained
  - Bandwidth = QPS × response_size
```

```
Back-of-envelope math cheat sheet:
  1 million req/day  → ~12 req/sec
  1 billion req/day  → ~12,000 req/sec (12K RPS)
  100M users, 10 actions/day → ~12K RPS

  Character = 1 byte
  1KB = 1,000 bytes
  1MB = 1,000 KB = 10^6 bytes
  1GB = 10^9 bytes  (= ~1B bytes)
  1TB = 10^12 bytes

  1 tweet: ~300 bytes
  1 photo: ~1 MB
  1 video (1hr, 720p): ~2 GB

Latency numbers every engineer should know:
  L1 cache: 1 ns
  L2 cache: 4 ns
  Main memory: 100 ns
  SSD read: 16 µs
  HDD seek: 2 ms
  LAN RTT: 0.5 ms
  Same datacenter: ~1 ms
  Cross-region: ~100 ms
  Cross-continent: ~150 ms
```

---

## 2. Horizontal vs Vertical Scaling

```
Vertical Scaling (Scale Up):
  Add more power to existing machine (more CPU, RAM, faster disk)
  ✅ Simple — no code changes needed
  ✅ No distributed system complexity
  ❌ Hardware limits (can't go above biggest machine)
  ❌ Single point of failure (SPOF)
  ❌ Cost increases non-linearly (big machines are expensive)
  Use for: databases (easier), stateful services initially

Horizontal Scaling (Scale Out):
  Add more machines, distribute load
  ✅ Theoretically unlimited scale
  ✅ Fault tolerant (one machine fails, others continue)
  ✅ Cost-effective (commodity hardware)
  ❌ Requires stateless services (no server-side sessions)
  ❌ Distributed system complexity (consistency, coordination)
  ❌ Must handle partial failures
  Use for: web servers, application servers, microservices

Start vertical → hit limits → go horizontal
```

---

## 3. Load Balancers

```
Load Balancer sits between clients and servers:
  Client → [Load Balancer] → Server 1
                           → Server 2
                           → Server 3

L4 (Transport Layer): routes by IP + port only, fast, no content inspection
L7 (Application Layer): routes by HTTP headers, URL, cookies — more flexible

Algorithms:
  Round Robin      : 1→2→3→1→2→3  (equal distribution)
  Least Connections: route to server with fewest active connections
  IP Hash          : hash(client_ip) % n_servers — same client → same server (sticky)
  Weighted RR      : servers with more capacity get more requests
  Least Response   : route to fastest responding server
  Consistent Hash  : used for distributing cache keys across cache servers

Sticky Sessions: route same user to same server
  ⚠️ Problem: breaks horizontal scaling (stateful)
  Solution: use Redis for shared session storage instead

Active-Active: multiple LBs share load
Active-Passive: one LB active, other is standby (failover)

Health Checks:
  LB pings servers every N seconds
  Fails N consecutive checks → remove from pool (circuit breaker)
  Recovers → add back to pool

AWS: ALB (L7, HTTP/HTTPS), NLB (L4, TCP/UDP), CLB (legacy)
Self-managed: Nginx, HAProxy, Caddy
```

---

## 4. API Gateway

```
API Gateway handles:
  ✅ Routing: /api/users → Users Service
  ✅ Authentication: validate JWT before forwarding
  ✅ Rate Limiting: 1000 req/min per API key
  ✅ SSL Termination: decrypt HTTPS → HTTP to backend
  ✅ Request/Response Transformation
  ✅ Caching: cache GET responses
  ✅ Circuit Breaking: stop calls to unhealthy services
  ✅ Logging, Metrics, Tracing
  ✅ API Versioning: /v1/ → v1 services, /v2/ → v2 services

BFF (Backend for Frontend) Pattern:
  Mobile App → Mobile API Gateway → Microservices
  Web App    → Web API Gateway    → Microservices
  Each BFF tailored to its client's specific needs

API Versioning:
  URL: /api/v1/users, /api/v2/users           (most common, cache-friendly)
  Header: API-Version: 2024-01-01             (clean URLs)
  Content-Type: application/vnd.api+json;v=2  (least common)

AWS: API Gateway + Lambda (serverless), Kong, nginx, Traefik
```

---

## 5. Caching

```
"Cache is fast memory between slow storage and the application"

Cache Strategies:
  Cache-Aside (Lazy Loading):
    Read: check cache → miss → read DB → write to cache → return
    Write: write to DB, invalidate/update cache
    ✅ Only caches what's needed, resilient to cache failure
    ❌ Cache miss on first request, data can be stale

  Write-Through:
    Write: write to cache AND DB synchronously
    ✅ Data always consistent
    ❌ Write latency higher, cache bloat (write things never read)

  Write-Behind (Write-Back):
    Write: write to cache immediately, async write to DB later
    ✅ Fast writes
    ❌ Risk of data loss if cache fails before DB write

  Read-Through:
    App only talks to cache; cache handles DB reads
    ✅ Simple app code
    ❌ Cold start on first request

  Refresh-Ahead:
    Proactively refresh cache before TTL expires (predict what's needed)
    ✅ No cold miss
    ❌ May cache unnecessary data

Eviction Policies:
  LRU: Least Recently Used — evict longest-unused item (most common)
  LFU: Least Frequently Used — evict least-used item
  FIFO: First In First Out
  TTL: Time-to-live — auto-expire after duration
```

```python
# Redis data structures and use cases
import redis

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

# Strings — session tokens, counters, simple cache
r.set('user:session:123', json.dumps(user_data), ex=3600)  # ex = TTL in seconds
r.get('user:session:123')
r.incr('page:views:home')     # Atomic increment (counter)
r.incr('rate:user:123')       # Rate limiting counter

# Hashes — user profiles, product data
r.hset('user:42', mapping={'name': 'Alice', 'email': 'a@b.com', 'age': '30'})
r.hget('user:42', 'name')     # Get single field
r.hgetall('user:42')          # Get all fields

# Lists — activity feeds, queues
r.lpush('queue:emails', json.dumps({'to': 'a@b.com', 'subject': 'Welcome'}))
r.rpop('queue:emails')        # Pop from right (FIFO queue)
r.lrange('user:42:feed', 0, 9) # Latest 10 items

# Sets — unique visitors, tags, relationships
r.sadd('product:42:tags', 'python', 'programming', 'tutorial')
r.smembers('product:42:tags')
r.sinter('user:1:follows', 'user:2:follows')  # Mutual friends!

# Sorted Sets — leaderboards, priority queues, rate limiting (sliding window)
r.zadd('leaderboard', {'alice': 1500, 'bob': 1200, 'carol': 1800})
r.zrange('leaderboard', 0, 9, withscores=True, rev=True)  # Top 10

# Pub/Sub — real-time messaging
# Publisher
r.publish('notifications', json.dumps({'userId': 42, 'message': 'New follower'}))

# Cache stampede prevention — only one request fetches, others wait
def get_with_lock(key, fetch_fn, ttl=300):
    value = r.get(key)
    if value: return json.loads(value)

    lock_key = f"lock:{key}"
    if r.set(lock_key, 1, nx=True, ex=10):  # nx = only if not exists (distributed lock)
        try:
            value = fetch_fn()
            r.set(key, json.dumps(value), ex=ttl)
            return value
        finally:
            r.delete(lock_key)
    else:
        import time; time.sleep(0.1)
        return get_with_lock(key, fetch_fn, ttl)  # Retry

# Redis Cluster vs Redis Sentinel:
# Sentinel: HA for single master (auto-failover, no horizontal scaling)
# Cluster: horizontal scaling (shards data across multiple masters)

# CDN caching
# Static assets (images, CSS, JS) → CloudFront/Cloudflare → edge locations
# Cache-Control: max-age=31536000 (1 year for content-hashed assets)
# Cache-Control: no-cache (validate with origin every time)
# Cache-Control: private (browser cache only, not CDN)
```

---

## 6. Databases

```
SQL (RDBMS): PostgreSQL, MySQL, SQLite
  ✅ ACID transactions, complex queries with JOINs
  ✅ Strong consistency, referential integrity
  ✅ Well-understood, lots of tooling
  ❌ Vertical scaling primarily
  ❌ Schema changes can be painful
  Use when: financial data, user accounts, complex relationships

NoSQL types:
  Document (MongoDB, CouchDB):
    Flexible schema, nested documents, no JOIN overhead
    Use: product catalogs, user profiles, CMS

  Key-Value (Redis, DynamoDB):
    Fastest possible reads, simple data model
    Use: caching, sessions, leaderboards

  Column (Cassandra, HBase, BigTable):
    Wide column, excellent write throughput, time-series
    Use: IoT data, analytics, write-heavy workloads, time series

  Graph (Neo4j, Amazon Neptune):
    Nodes and edges, relationship queries
    Use: social networks, recommendation engines, fraud detection

NewSQL (CockroachDB, Google Spanner):
  SQL interface + horizontal scaling + strong consistency (ACID)
  Best of both worlds but complex to operate
```

```
CAP Theorem: In a distributed system, you can only guarantee 2 of 3:
  C — Consistency: every read returns the latest write
  A — Availability: every request gets a response (not necessarily latest)
  P — Partition tolerance: system works despite network partitions

Since network partitions are unavoidable in distributed systems:
  CP: choose consistency over availability (HBase, Zookeeper, MongoDB in default config)
  AP: choose availability over consistency (Cassandra, DynamoDB, CouchDB)

PACELC (extension of CAP for non-partitioned case):
  If Partition: choose between Availability and Consistency
  Else (no partition): choose between Latency and Consistency

ACID (SQL transactions):
  Atomicity:   all or nothing
  Consistency: data rules always valid
  Isolation:   concurrent transactions don't interfere
  Durability:  committed data survives failures

BASE (NoSQL):
  Basically Available: system responds even if stale
  Soft state: state may change without input (eventual consistency)
  Eventually Consistent: will become consistent over time
```

---

## 7. Microservices

```
Decomposition strategies:
  By Business Capability: Users, Orders, Inventory, Payments
  By Subdomain (DDD): each subdomain has its own bounded context

Service Communication:
  Synchronous (request-response):
    REST over HTTP/HTTPS: simple, stateless, wide support
    gRPC: efficient (binary Protocol Buffers), bidirectional streaming, strong typing
    GraphQL: flexible queries, reduces over-fetching

  Asynchronous (fire-and-forget):
    Message queues (Kafka, RabbitMQ, SQS): decoupling, buffering, reliability

Service Discovery:
  Client-side: client queries registry (Consul, Eureka), picks server
  Server-side: LB queries registry → routes request (AWS ELB)

Service Mesh (Istio, Linkerd, AWS App Mesh):
  Sidecar proxy (Envoy) injected alongside each service
  Handles: mTLS, load balancing, retries, circuit breaking, observability
  App code stays simple; mesh handles infrastructure concerns

Patterns:
  Circuit Breaker: stop calling failing services (fail fast, retry later)
    States: Closed (normal) → Open (failing, short-circuit) → Half-Open (test recovery)

  Saga Pattern: distributed transactions without 2PC
    Choreography: services emit events, others react (loose coupling)
    Orchestration: central saga orchestrator tells services what to do

  Strangler Fig: gradually migrate monolith → microservices
    Route specific URLs to new services, keep old for rest

Monolith vs Microservices:
  Monolith: start here, simpler ops, lower latency (function calls)
  Microservices: when team size grows (Conway's Law), or need independent scaling
```

---

## 8. Message Queues & Event Streaming

```
Synchronous problems:
  - Service B down → Service A fails
  - Service A must wait for B to respond (tight coupling)

Message Queue benefits:
  - Decoupling: A doesn't need B to be up
  - Buffering: absorb traffic spikes (B processes at own pace)
  - Retry: failed messages can be retried
  - Fan-out: one message → multiple consumers

Delivery guarantees:
  At-most-once:    may lose messages (fire and forget)
  At-least-once:   may duplicate messages (most common, consumer must be idempotent)
  Exactly-once:    no loss, no duplicates (hardest, Kafka 2.0+ supports it)
```

```python
# ── Apache Kafka ──────────────────────────────────────────────
# Topics: logical channels (e.g., "user-events", "order-created")
# Partitions: topics split into partitions for parallelism
# Consumer Groups: each group gets every message; each partition → one consumer in group
# Offset: position in partition — consumers control their own offset
# Retention: messages kept N days (even after consumed) — replay capability!

from kafka import KafkaProducer, KafkaConsumer
import json

# Producer
producer = KafkaProducer(
    bootstrap_servers=['kafka:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
    acks='all',          # Wait for all replicas to acknowledge
    retries=3,
)

producer.send('order-created', {
    'order_id': '123',
    'user_id': '456',
    'amount': 99.99,
    'timestamp': '2024-01-15T10:00:00Z',
})
producer.flush()  # Ensure delivery

# Consumer
consumer = KafkaConsumer(
    'order-created',
    bootstrap_servers=['kafka:9092'],
    group_id='payment-service',    # Consumer group ID
    auto_offset_reset='earliest',  # Start from beginning if no committed offset
    enable_auto_commit=False,      # Manual commit for exactly-once semantics
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
)

for message in consumer:
    try:
        process_order(message.value)
        consumer.commit()  # Only commit after successful processing
    except Exception as e:
        # Don't commit — message will be retried
        log.error(f"Failed to process order: {e}")

# Kafka vs RabbitMQ:
# Kafka: log-based, high throughput, replay, event streaming, ordered per partition
# RabbitMQ: traditional queue, complex routing (exchanges), better for task queues, lower latency

# Dead Letter Queue (DLQ) — messages that fail repeatedly
# SQS: specify DLQ on queue, messages auto-moved after maxReceiveCount
# Kafka: send to separate "dead-letter" topic in catch block
```

---

## 9. API Design

```python
# REST Principles:
# Stateless: each request contains all info needed
# Resource-based: nouns not verbs (/users not /getUsers)
# Idempotent: PUT/DELETE return same result if repeated
# Uniform interface: consistent conventions

# HTTP methods:
# GET    → read, safe, idempotent
# POST   → create, NOT idempotent (sending twice creates two)
# PUT    → full replace, idempotent
# PATCH  → partial update, idempotent
# DELETE → delete, idempotent

# Good URLs:
GET  /users                # list users
GET  /users/42             # get user 42
POST /users                # create user
PUT  /users/42             # full update user 42
PATCH /users/42            # partial update user 42
DELETE /users/42           # delete user 42
GET  /users/42/orders      # user's orders (sub-resource)
GET  /users/42/orders/7    # specific order of user 42

# Pagination
# Offset (simple but slow for large offsets):
GET /users?offset=200&limit=20
# Cursor-based (better for large datasets, consistent):
GET /users?cursor=eyJpZCI6MjAwfQ&limit=20
# Returns: { data: [...], next_cursor: "eyJpZCI6MjIwfQ", has_more: true }
```

```
Rate Limiting Algorithms:
  Token Bucket:
    Bucket holds N tokens, refills at rate R
    Each request consumes 1 token
    Burst allowed up to bucket capacity
    ✅ Allows short bursts, simple to implement

  Leaky Bucket:
    Requests enter bucket, process at constant rate
    Overflow = rejected
    ✅ Smooth output rate
    ❌ Strict, no bursts

  Fixed Window Counter:
    Count requests per time window (e.g., per minute)
    ❌ Boundary problem: 1000 req in last 1 sec of min + 1000 req in first 1 sec of next = 2000 in 2 sec

  Sliding Window Log:
    Track timestamp of each request
    Count in rolling window
    ✅ Accurate
    ❌ Memory-intensive for high traffic

  Sliding Window Counter:
    Hybrid: fixed windows + weight by position
    ✅ Memory-efficient, more accurate than fixed window

# Implementation with Redis:
import redis
from datetime import datetime

r = redis.Redis()

def is_rate_limited(user_id: str, limit: int = 100, window: int = 60) -> bool:
    """Sliding window rate limiter using Redis sorted set."""
    now = datetime.now().timestamp()
    key = f"rate:{user_id}"

    pipe = r.pipeline()
    # Remove old requests
    pipe.zremrangebyscore(key, 0, now - window)
    # Add current request
    pipe.zadd(key, {str(now): now})
    # Count requests in window
    pipe.zcard(key)
    # Set expiry
    pipe.expire(key, window)
    results = pipe.execute()

    count = results[2]
    return count > limit
```

---

## 10. WebSockets & Real-time

```
HTTP (Request-Response):
  Client initiates every request
  Server can't push unsolicited messages
  → Long polling hack: client polls every N seconds

Server-Sent Events (SSE):
  One-way: server pushes to client (over HTTP)
  ✅ Simple, auto-reconnect, works through proxies
  ❌ One-directional only
  Use: live feed, notifications, progress updates

WebSocket (Full-Duplex):
  Persistent, bidirectional TCP connection
  Client and server can send messages any time
  Handshake: HTTP Upgrade → WebSocket protocol
  ✅ Low latency, bidirectional
  ❌ Stateful (complicates horizontal scaling)
  Use: chat, live trading, collaborative editing, gaming

Scaling WebSockets:
  Problem: WS connections are stateful — requests must go to same server
  Solution 1: Sticky sessions (IP hash on LB) — still fails if server dies
  Solution 2: Redis Pub/Sub — all servers subscribe, any can publish
    Client connects to server A
    Message arrives at server B
    Server B publishes to Redis channel
    Server A receives from Redis, sends to client

                     Redis
                    Pub/Sub
    Server A ──────┤       ├─────── Server A sends to client
    Server B → publish     subscribe

WebRTC (Peer-to-Peer):
  Direct browser-to-browser (or device-to-device) communication
  Use: video calls, file sharing, screen sharing
  STUN server: helps client discover public IP (NAT traversal)
  TURN server: relay when direct P2P not possible (symmetric NAT)
  ICE: tries direct → STUN → TURN (in order)
  Signaling: exchange SDP (Session Description Protocol) via your server
    1. Caller creates offer (SDP) → sends to callee via signaling server
    2. Callee creates answer (SDP) → sends to caller via signaling server
    3. Both exchange ICE candidates → establish P2P connection
    4. Media/data flows directly (no server!)
```

---

## 11. Consistency & Distributed Systems

```
Consistency models (strongest to weakest):
  Linearizable (Strong):
    Every read returns the most recent write
    All nodes see same order of operations
    ❌ High latency, blocks on partition
    Use: financial transactions, leader election

  Sequential:
    Operations appear in same order to all nodes
    Not necessarily real-time order
    Slightly weaker than linearizable

  Causal:
    Causally-related operations seen in order
    Concurrent operations can be in different order

  Eventual:
    Given no new updates, all nodes will eventually converge
    ✅ High availability, low latency
    ❌ Reads may be stale
    Use: DNS, social media likes, shopping cart

Distributed Transactions:
  2PC (Two-Phase Commit):
    Phase 1: coordinator asks "can you commit?" → all say yes/no
    Phase 2: coordinator says commit/abort
    ❌ Coordinator is SPOF, blocks on failure, slow

  Saga Pattern:
    Sequence of local transactions with compensating transactions
    Choreography: each service emits events, triggers next service
    Orchestration: central saga orchestrator drives the workflow
    Compensation: if step N fails, run compensating txns for steps 1..N-1
    ✅ No distributed lock, highly available
    ❌ Complex, hard to reason about

Idempotency Keys:
  Client sends unique key with request
  Server stores processed key → deduplicates retries
  Safe to retry: creates user once even if called 3 times
  Implementation: UNIQUE constraint on idempotency_key column
```

```
Consistent Hashing (for distributing data across nodes):
  Regular hash: hash(key) % N → if N changes, almost all keys remap (cache invalidation problem)
  Consistent hash: hash(key) → position on ring → go clockwise to nearest node
  Adding/removing node: only ~1/N fraction of keys remap

Virtual Nodes (vnodes):
  Each physical node owns multiple virtual positions on ring
  Better load distribution when nodes have different capacities
  Used by Cassandra, DynamoDB
```

---

## 12. Database Scaling

```
Read Replicas:
  Primary handles writes
  Replicas handle reads (async replication from primary)
  ✅ Scale read throughput linearly
  ⚠️ Replication lag: replicas may be seconds behind primary
  Use when: read-heavy workload (social media, e-commerce catalog)

Sharding (Horizontal Partitioning):
  Split data across multiple databases
  Each shard has subset of rows

  Range sharding: users A-M → shard 1, N-Z → shard 2
    ✅ Good for range queries
    ❌ Hotspots (if users go through A-Z in waves)

  Hash sharding: shard = hash(userId) % num_shards
    ✅ Even distribution
    ❌ Bad for range queries

  Directory-based: lookup table stores shard for each key
    ✅ Flexible
    ❌ Lookup table = bottleneck/SPOF

  Problems: cross-shard queries (JOIN across shards), resharding complexity

CQRS (Command Query Responsibility Segregation):
  Separate write model from read model
  Writes → command store (normalized DB, ACID)
  Reads → query store (denormalized, optimized for queries, may be eventual)
  ✅ Read and write stores can be independently scaled and optimized
  Example: write to PostgreSQL → events → project to Elasticsearch for reads
```

---

## 13. Search — Elasticsearch

```python
# Elasticsearch: distributed search engine
# Core: inverted index — maps term → list of document IDs containing it
# "mongodb database" → {mongodb: [doc1, doc3], database: [doc1, doc2, doc5]}

# Shards: index divided into primary + replica shards
# More shards → more parallelism, better write throughput
# More replicas → better read throughput, fault tolerance

from elasticsearch import Elasticsearch

es = Elasticsearch("http://localhost:9200")

# Create index with mapping
es.indices.create(index="products", body={
    "settings": {"number_of_shards": 5, "number_of_replicas": 1},
    "mappings": {
        "properties": {
            "name": {"type": "text", "analyzer": "standard"},
            "category": {"type": "keyword"},  # keyword = exact match, text = analyzed
            "price": {"type": "float"},
            "created_at": {"type": "date"},
            "tags": {"type": "keyword"},
        }
    }
})

# Index document
es.index(index="products", id="1", body={
    "name": "Python Programming Book",
    "category": "books",
    "price": 39.99,
    "tags": ["python", "programming"],
})

# Search queries
# Match (full-text, uses analyzer)
result = es.search(index="products", body={
    "query": {"match": {"name": "python programming"}},
    "_source": ["name", "price"],
    "from": 0, "size": 10,
    "sort": [{"price": "asc"}, "_score"],
})

# Bool query — combine clauses
result = es.search(index="products", body={
    "query": {
        "bool": {
            "must": [{"match": {"name": "python"}}],     # AND, affects score
            "filter": [{"term": {"category": "books"}}], # AND, no score impact (faster)
            "should": [{"term": {"tags": "beginner"}}],  # OR, boosts score
            "must_not": [{"range": {"price": {"gt": 100}}}],
        }
    }
})

# Aggregations (like GROUP BY)
result = es.search(index="products", body={
    "aggs": {
        "by_category": {
            "terms": {"field": "category", "size": 10},
            "aggs": {
                "avg_price": {"avg": {"field": "price"}},
                "max_price": {"max": {"field": "price"}},
            }
        },
        "price_ranges": {
            "range": {
                "field": "price",
                "ranges": [{"to": 25}, {"from": 25, "to": 75}, {"from": 75}]
            }
        }
    }
})

# Scoring: TF-IDF (older) or BM25 (default since ES5)
# TF (Term Frequency): how often term appears in document
# IDF (Inverse Document Frequency): how rare term is across all documents
# BM25: improved TF-IDF with saturation (very high TF less important) and field length normalization
```

---

## 14. Observability

```
Three Pillars of Observability:
  Logs:    what happened (text records of events)
  Metrics: how much/how often (numerical measurements over time)
  Traces:  how it happened (path of request through distributed system)

Structured Logging:
  BAD: logger.info(f"User {user_id} logged in at {timestamp}")
  GOOD: logger.info("user.login", extra={"user_id": user_id, "timestamp": timestamp, "ip": ip})
  → JSON logs → searchable in CloudWatch/Datadog/ELK

Distributed Tracing:
  Request enters system → gets trace_id (e.g., UUID)
  Each service creates "span" with trace_id
  Spans have parent-child relationships
  Reconstruct full request path: API → Auth → UserService → DB
  Tools: AWS X-Ray, Jaeger, Zipkin, Datadog APM, OpenTelemetry

SLI / SLO / SLA:
  SLI (Service Level Indicator): actual measurement
    e.g., 99.5% of requests succeeded in last 30 days

  SLO (Service Level Objective): internal target
    e.g., 99.9% success rate, p99 latency < 200ms

  SLA (Service Level Agreement): contractual commitment to customer
    e.g., 99.5% uptime or we give credits

  Error Budget: SLO allows some failures
    99.9% SLO → 0.1% error budget = 8.7 hours downtime/year
    If error budget depleted → freeze feature work, focus on reliability

Key Metrics to Monitor:
  RED Method (for services):
    Rate: requests per second
    Errors: error rate (%)
    Duration: latency (p50, p95, p99)

  USE Method (for infrastructure):
    Utilization: % time resource is busy
    Saturation: queue depth, backlog
    Errors: error count

Alert on:
  - p99 latency > threshold
  - Error rate > threshold
  - Saturation > 70% (before it's a problem)
  - Sudden traffic spikes or drops
```

---

## 15. System Design Examples

### URL Shortener (like bit.ly)
```
Requirements:
  - Shorten long URL → short code
  - Redirect short URL to long URL
  - 100M short URLs/day (writes), 10B redirects/day (reads)
  - Links never expire (or with TTL)

API:
  POST /shorten {url: "https://..."} → {short_url: "bit.ly/abc123"}
  GET  /{code}  → 301/302 redirect to original URL

Key Decision: Generate short code
  Option 1: hash(url) → take 7 chars → handle collision
  Option 2: auto-increment ID → base62 encode → "abc123"

Data Model:
  Table: urls (id BIGINT PK, code VARCHAR(7) UNIQUE, original_url TEXT, created_at, expires_at)

Scale:
  10B redirects/day = ~115K RPS reads → heavy reads
  Cache everything: Redis {code → original_url} with high TTL
  Read: Redis hit (95%) → DB fallback → redirect
  CDN: edge servers redirect (lowest latency)
  301: permanent redirect, browser caches → less load but lose analytics
  302: temporary redirect, browser asks every time → analytics but more load
```

### Twitter/X Feed
```
Requirements: Post tweets, Follow users, Home timeline (merged tweets from followees)

Hard part: Fan-out on write vs read

Fan-out on Write (Push model):
  User A posts tweet → immediately write to all A's followers' timeline caches
  ✅ O(1) read (just read from cache)
  ❌ O(followers) on write — celebrities with 50M followers = 50M cache writes!

Fan-out on Read (Pull model):
  User reads timeline → query all followees' tweets → merge → sort
  ✅ O(1) write
  ❌ O(followees) on read — slow for active users following many

Hybrid (Twitter's actual approach):
  Regular users → Fan-out on write (push to followers)
  Celebrities → Fan-out on read (pull when user opens feed)
  + Cache per user + merge celebrity tweets at read time
```

### Design a Rate Limiter
```
Requirements: 1000 req/min per user, distributed system

Algorithm: Sliding Window with Redis

Each request:
1. Key = "rate:{userId}"
2. ZREMRANGEBYSCORE key 0 (now - 60)  ← remove old
3. ZADD key now now                    ← add current
4. ZCARD key                           ← count
5. EXPIRE key 60
6. If count > 1000 → return 429

Headers to return:
  X-RateLimit-Limit: 1000
  X-RateLimit-Remaining: 847
  X-RateLimit-Reset: 1705320000   ← epoch when window resets
  Retry-After: 34                 ← seconds until retry (when limited)

Distributed considerations:
  - Redis must be used (not in-memory) for multi-instance
  - Redis Cluster for Redis scalability
  - Key by userId, IP, API key, or combination
```

---

## 16. Interview Q&A

**Q: SQL vs NoSQL — how do you choose?**
> **SQL**: structured data, complex relationships, ACID transactions required (finance, orders, user accounts), schema is known and stable. **NoSQL**: unstructured or variable-schema data, horizontal scaling required, high write throughput (Cassandra), caching (Redis), flexible documents (MongoDB), or graph relationships (Neo4j). Often use both: SQL for core data, Redis for caching, Elasticsearch for search.

**Q: How would you design Twitter?**
> Core challenge is the timeline (fan-out). Use hybrid approach: push tweets to follower caches (Redis sorted sets) for regular users; pull + merge for celebrities at read time. Write path: tweet → Kafka → fan-out worker → Redis timelines. Read path: merge Redis timeline + recent celebrity tweets + sort. CDN for media. Separate tweet storage (DB + blob storage for media) from timeline caches.

**Q: Explain consistent hashing.**
> Maps both servers and data keys to positions on a virtual ring (via hash function). A key is assigned to the first server clockwise from its position. When a server is added/removed, only ~1/N keys need to remap (vs almost all keys in simple `hash % N`). Virtual nodes (each server has multiple positions) improve load distribution.

**Q: How does Kafka guarantee ordering?**
> Kafka guarantees ordering **within a partition**. If you need all messages for a user to be in order, use userId as partition key — all that user's messages go to the same partition, processed sequentially by one consumer in a group. Across partitions there is no ordering guarantee.

**Q: How to handle 10 million concurrent WebSocket connections?**
> Each WS connection is stateful. Scale-out: (1) Use multiple servers with sticky LB (IP hash), (2) Decouple message routing from connection storage — use Redis Pub/Sub, each server publishes to Redis, all servers subscribe, (3) Use a specialized WS server (Socket.io, Pushpin), (4) Consider managed services (AWS API Gateway WebSocket, Pusher), (5) 10M connections need ~10K servers at 1K connections each, or use modern servers handling 100K+ connections each with async I/O.

**Q: What is the difference between a message queue and an event stream?**
> **Message queue** (RabbitMQ, SQS): message is deleted after consumer processes it. Usually one consumer per message. Good for task distribution (workers). **Event stream** (Kafka): messages are persisted for configurable time. Multiple consumer groups can read independently. Consumers control their offset. Supports replay. Good for event sourcing, audit logs, real-time pipelines.

**Q: How do microservices communicate, and what are the trade-offs?**
> **Synchronous** (REST/gRPC): simple, immediate response, but tight coupling — if B is down, A fails. Cascading failures. Need circuit breakers. **Asynchronous** (Kafka/RabbitMQ): loose coupling, resilient, B can be down, but harder to debug, eventual consistency, no immediate result. Rule: prefer async for cross-service communication, sync only when caller needs immediate response (user-facing requests).


---

<!-- Merged unique sections from v2 -->

## Capacity Estimation (Back-of-Envelope)

```
Numbers to memorize:
- 1 million requests/day = ~12 requests/second
- 1 billion requests/day = ~12,000 requests/second
- 1 byte = 1 byte
- 1 KB = 10³ bytes
- 1 MB = 10⁶ bytes
- 1 GB = 10⁹ bytes
- 1 TB = 10¹² bytes

Twitter example:
- 300M daily users, 100M tweets/day
- Tweet = 280 chars = ~500 bytes
- Storage/day = 100M × 500B = 50 GB/day
- 5-year storage = 50GB × 365 × 5 = ~91 TB
- Reads: 10:1 read/write = 1B reads/day = ~11,600 reads/sec
- Writes: 100M/day = ~1,157 writes/sec

Latency numbers (approximate):
- L1 cache: 1 ns
- RAM: 100 ns
- SSD: 100 μs
- Network (same DC): 500 μs
- Network (cross-region): 50-100 ms
- HDD seek: 10 ms
```

---

## Content Delivery Networks (CDN)

CDNs serve content from geographically distributed servers closer to users.

```
Without CDN: User (India) → Origin Server (US) → 200ms latency
With CDN:    User (India) → CDN PoP (India) → 5ms latency

CDN Edge Cache → Cache HIT: return from edge
                → Cache MISS: fetch from origin, cache at edge, return

Cache-Control: max-age=86400  ← Browser caches 1 day
CDN-Cache-Control: max-age=604800  ← CDN caches 1 week
```

**CDN Use Cases:**
- Static assets (JS, CSS, images, fonts)
- Video streaming (HLS segments)
- API responses (GET requests)
- DDoS protection (absorb attack at edge)
- SSL termination at edge

**CDN Providers:** Cloudflare, AWS CloudFront, Fastly, Akamai

---

## Data Centers & High Availability

### Replication Across Data Centers
```
Active-Passive: One DC active, one standby (failover: RTO minutes-hours)
Active-Active:  Both DCs serving traffic simultaneously (failover: seconds)

Replication strategies:
- Synchronous: Write acknowledged only after both DCs confirm → no data loss, slower
- Asynchronous: Acknowledge after primary, replicate async → faster, potential data loss
```

### Availability Numbers
```
99%     → 87.6 hours downtime/year
99.9%   → 8.7 hours downtime/year
99.99%  → 52.6 minutes downtime/year
99.999% → 5.26 minutes downtime/year (five nines)

Total availability = product of component availabilities
  If web server = 99.9% AND DB = 99.9%, total = 99.9% × 99.9% = 99.8%
  Add redundancy to improve: parallel components use 1 - (1-x)^n formula
```

---
