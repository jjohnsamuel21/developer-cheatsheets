# System Design — Interview Prep Cheatsheet

---

## 1. System Design Framework (RADIO)

Use this structure for any system design interview:

1. **R**equirements — Functional & Non-functional
2. **A**rchitecture — High-level components
3. **D**ata Model — Schema, storage choices
4. **I**nterfaces — APIs, contracts
5. **O**ptimization — Scaling, performance, edge cases

**Always start by asking:**
- Who are the users? How many (scale)?
- What are the core features (MVP)?
- What are the SLA requirements? (99.9% uptime = 8.7 hrs/year downtime)
- Read-heavy or write-heavy?
- Consistency vs availability tradeoff?

---

## 2. Capacity Estimation (Back-of-Envelope)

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

## 3. Horizontal vs Vertical Scaling

### Vertical Scaling (Scale Up)
- Add more CPU/RAM/disk to existing server
- Simpler — no application changes needed
- **Hard limit**: single machine has physical limits
- **Single point of failure**
- Good for: Databases (initially), stateful services

```
Server: 2 CPU, 8GB RAM
           ↓ Vertical
Server: 32 CPU, 256GB RAM
```

### Horizontal Scaling (Scale Out)
- Add more machines; distribute load
- Requires **stateless** services or **distributed state**
- No single point of failure (if designed correctly)
- Commodity hardware — cheaper at scale
- Good for: Web servers, microservices, stateless APIs

```
          Server 1
Client → Load Balancer → Server 2
          Server 3
```

**Key insight:** Most modern architectures use horizontal scaling for compute and vertical scaling to a point for databases, then move to sharding/replication.

---

## 4. Load Balancers

A load balancer distributes traffic across multiple servers to maximize throughput, minimize latency, and avoid overloading any single server.

### Load Balancing Algorithms
| Algorithm | Description | Use Case |
|-----------|-------------|---------|
| **Round Robin** | Requests go to servers in rotation | Equal-capacity servers |
| **Weighted Round Robin** | More requests to higher-capacity servers | Different server sizes |
| **Least Connections** | Route to server with fewest active connections | Long-lived connections |
| **IP Hash** | Hash client IP → same server (session stickiness) | Stateful sessions |
| **Least Response Time** | Route to fastest server | Low-latency requirements |
| **Random** | Random server selection | Simple, equal servers |
| **Resource-based** | Route based on server CPU/memory | Dynamic environments |

### Layer 4 vs Layer 7 Load Balancing
```
Layer 4 (Transport): Routes based on IP + TCP/UDP port
- Faster, doesn't inspect content
- Cannot make routing decisions based on URL/cookies
- Example: AWS NLB (Network Load Balancer)

Layer 7 (Application): Routes based on HTTP content
- URL path, headers, cookies, HTTP method
- Can do SSL termination, content-based routing
- A/B testing, canary deployments
- Example: AWS ALB (Application Load Balancer), Nginx
```

### Load Balancer Types
- **Software**: Nginx, HAProxy, Traefik
- **Hardware**: F5, Citrix NetScaler
- **DNS**: Route53 with health checks (GeoDNS)
- **Cloud**: AWS ALB/NLB/CLB, GCP Cloud Load Balancing

### Health Checks
```
Load balancer pings servers every N seconds
If server fails X consecutive checks → removed from pool
When recovered → added back after Y successful checks
```

---

## 5. Caching

Caching stores copies of frequently accessed data in fast storage to reduce latency and backend load.

### Caching Layers
```
Client Cache (browser, mobile app)
    ↓
CDN Cache (static assets, geographic distribution)
    ↓
API Gateway / Reverse Proxy Cache (Nginx, Varnish)
    ↓
Application Cache (in-process: memory, LRU cache)
    ↓
Distributed Cache (Redis, Memcached)
    ↓
Database Cache (query cache, buffer pool)
    ↓
Database (disk)
```

### Cache Strategies

**Cache-Aside (Lazy Loading):**
```
Read:  Check cache → miss? → read DB → populate cache → return
Write: Write to DB → invalidate cache (or update)
Pros: Only caches what's needed; cache failure doesn't break app
Cons: Cache miss penalty; potential stale data
```

**Read-Through:**
```
App → Cache → (on miss) → Cache fetches from DB → returns
Cache manages the DB reads (library handles it)
```

**Write-Through:**
```
App writes → Cache writes to DB synchronously → return
Pros: Cache always consistent
Cons: Write latency; cache fills with data that may not be read
```

**Write-Behind (Write-Back):**
```
App writes → Cache acknowledges → async write to DB
Pros: Low write latency
Cons: Risk of data loss if cache fails before DB write
```

**Write-Around:**
```
App writes directly to DB, bypasses cache
Cache populated only on reads
Good for: data written once, rarely read
```

### Cache Eviction Policies
- **LRU** (Least Recently Used): Evict the least recently accessed — most common
- **LFU** (Least Frequently Used): Evict the least accessed overall
- **FIFO**: Evict the oldest entry
- **TTL**: Expire after time-to-live
- **Random**: Evict random entry (simple, surprisingly effective)

### Redis vs Memcached
| Feature | Redis | Memcached |
|---------|-------|-----------|
| Data structures | Strings, Lists, Sets, Hashes, Sorted Sets, Streams | Strings only |
| Persistence | Yes (RDB, AOF) | No |
| Replication | Yes (master-replica) | No |
| Clustering | Yes | Yes (client-side) |
| Pub/Sub | Yes | No |
| Transactions | Yes (MULTI/EXEC) | No |
| Use | Sessions, queues, leaderboards, rate limiting | Simple key-value cache |

### Cache Problems
```
Cache Stampede / Thundering Herd:
  Multiple requests cache miss simultaneously → all hit DB
  Solutions: Mutex lock on cache miss, probabilistic early expiry, background refresh

Cache Avalanche:
  Many cache keys expire simultaneously → DB overloaded
  Solutions: Random TTL jitter, pre-warming cache, persistent cache

Cache Penetration:
  Requests for non-existent keys → all miss → DB hammered
  Solutions: Bloom filter (check before cache), cache null values with short TTL

Hot Key Problem:
  One key gets massive traffic → single Redis node overwhelmed
  Solutions: Local cache + Redis, key replication, read replicas
```

---

## 6. Database Scaling

### Read Replicas (Master-Replica)
```
                   ┌─ Read Replica 1
Write → Master ──→ ├─ Read Replica 2
                   └─ Read Replica 3

Replication: Synchronous (strong consistency, slower) or
             Asynchronous (eventual consistency, faster, potential lag)
```

### Database Sharding (Horizontal Partitioning)
Split data across multiple databases (shards) based on a shard key.

```
Shard Key Strategies:
- Range: user_id 1-1M → Shard 1, 1M-2M → Shard 2
  Pros: Simple, range queries easy  Cons: Hot spots if one range is popular

- Hash: shard = hash(user_id) % num_shards
  Pros: Even distribution  Cons: Range queries need all shards, resharding is hard

- Consistent Hashing: Hash ring; add/remove nodes with minimal redistribution
  Used by: Cassandra, DynamoDB, Redis Cluster
```

**Sharding challenges:**
- Cross-shard queries / JOINs are complex
- Rebalancing data when adding shards
- Transactions across shards require distributed transactions
- Hotspots (celebrity problem in social networks)

### Vertical Partitioning
Split table columns into separate tables/databases.
Example: Move `user_profile` (rarely updated) and `user_activity` (write-heavy) to separate DBs.

### CAP Theorem
```
Consistency: All nodes see the same data at the same time
Availability: Every request gets a response (not necessarily latest)
Partition Tolerance: System works despite network partitions

In practice: P is unavoidable in distributed systems, so choose:
- CP: Consistent + Partition Tolerant → refuse requests when inconsistent (HBase, Zookeeper, MongoDB in some configs)
- AP: Available + Partition Tolerant → return possibly stale data (Cassandra, CouchDB, DynamoDB)
```

### PACELC Extension
Even without partition, choose between Latency and Consistency.
- **EL** systems: Prefer low latency (DynamoDB, Cassandra)
- **EC** systems: Prefer consistency (Google Spanner, MySQL, PostgreSQL)

---

## 7. API Design & Gateway

### REST API Best Practices
```
Resources are nouns, not verbs:
  GET    /users          ← list
  POST   /users          ← create
  GET    /users/{id}     ← read
  PUT    /users/{id}     ← full update
  PATCH  /users/{id}     ← partial update
  DELETE /users/{id}     ← delete

Nested resources:
  GET /users/{id}/posts
  POST /users/{id}/posts

Versioning:
  URL path: /api/v1/users     (most common)
  Header:   X-API-Version: 1
  Query:    /users?version=1

Status codes:
  200 OK, 201 Created, 204 No Content
  400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict
  429 Too Many Requests, 500 Internal Server Error, 503 Service Unavailable

Pagination:
  Cursor: GET /posts?cursor=eyJpZCI6MTAwfQ&limit=20   ← best for feeds
  Offset: GET /posts?page=2&limit=20                  ← simple, inconsistent under inserts
  Keyset: GET /posts?after_id=100&limit=20            ← fast, consistent

Filtering/Sorting:
  GET /users?status=active&sort=-created_at&fields=id,name
```

### API Gateway
Central entry point for all client requests to backend services.

**Responsibilities:**
- **Auth**: Verify JWT, API keys, OAuth tokens
- **Rate Limiting**: Protect backends from overload
- **Request Routing**: Route to correct microservice
- **SSL Termination**: Decrypt HTTPS at gateway
- **Request/Response Transformation**: Format translation
- **Caching**: Cache responses at gateway level
- **Logging & Monitoring**: Centralized observability
- **Circuit Breaking**: Prevent cascade failures
- **Load Balancing**: Distribute to service instances

**Popular API Gateways:** AWS API Gateway, Kong, Nginx, Traefik, Azure API Management, Apigee

---

## 8. Microservices

### Monolith vs Microservices
| | Monolith | Microservices |
|-|----------|---------------|
| Deployment | Single unit | Independent services |
| Scaling | Scale whole app | Scale individual services |
| Development | Simple initially | Complex (distributed systems) |
| Technology | Single stack | Polyglot (different languages per service) |
| Failure isolation | One bug can bring down app | Isolated failures |
| Data | Shared database | Each service owns its data |
| Best for | Small teams, early stage | Large teams, complex domain |

### Microservice Communication
```
Synchronous (request-response):
  REST over HTTP → simple, well-understood
  gRPC → binary protocol, strongly typed (Protobuf), fast, streaming support
  GraphQL → flexible querying, reduces over-fetching

Asynchronous (event-driven):
  Message Queue: RabbitMQ, Amazon SQS → point-to-point
  Event Streaming: Apache Kafka → pub/sub, replay, ordering guarantees
  
When to use async: Long-running tasks, decoupled services, event sourcing, CQRS
```

### Service Discovery
```
Client-side discovery: Service queries registry (Eureka), chooses instance
Server-side discovery: Load balancer queries registry, routes request

Service Registry: Consul, Eureka, etcd, Kubernetes DNS
```

### Circuit Breaker Pattern
```
States: CLOSED → OPEN → HALF-OPEN

CLOSED: Requests flow normally; failure counter tracked
OPEN: After N failures, block all requests; return fallback immediately
HALF-OPEN: After timeout, allow one test request; if success → CLOSED; if fail → OPEN

Libraries: Resilience4j (Java), Polly (.NET), Hystrix (deprecated)
```

### Saga Pattern (Distributed Transactions)
```
Choreography: Each service publishes events; others react
  Order → payment-requested event → Payment service → payment-completed event → Inventory...
  
Orchestration: Central saga orchestrator calls services in sequence
  SagaOrchestrator → calls Payment → calls Inventory → calls Shipping → done
  On failure: orchestrator sends compensating transactions
```

---

## 9. Message Queues & Event Streaming

### Message Queue (RabbitMQ, SQS)
```
Producer → Queue → Consumer

Features:
- Guaranteed delivery (ACK mechanism)
- Dead letter queue for failed messages
- Message visibility timeout
- FIFO queues for ordering

Use cases: Email notifications, background jobs, webhook processing
```

### Apache Kafka
```
Producer → Topic (Partitions) → Consumer Group

Key concepts:
- Topic: Named stream of records
- Partition: Ordered, immutable log; unit of parallelism
- Consumer Group: Multiple consumers sharing partitions (one partition → one consumer per group)
- Offset: Position in partition; consumers commit offsets
- Retention: Keep messages for N days regardless of consumption

Ordering guarantee: Within a partition, not across partitions
Throughput: Millions of msgs/sec; horizontal scaling by adding partitions
```

### When to use which
| Scenario | Use |
|----------|-----|
| Simple task queue | Redis Queue, SQS, RabbitMQ |
| Event sourcing, audit log | Kafka |
| Fan-out (many consumers) | Kafka, SNS |
| Exactly-once delivery | Kafka transactions |
| Message TTL / expiry | RabbitMQ, SQS |
| High throughput streaming | Kafka |

---

## 10. WebSockets & WebRTC

### WebSockets
Full-duplex, persistent TCP connection between client and server.

```
HTTP Upgrade Handshake → Persistent WS Connection

Client: GET /chat HTTP/1.1
        Upgrade: websocket
        Connection: Upgrade

Server: HTTP/1.1 101 Switching Protocols
```

**Use cases:** Live chat, collaborative editing, real-time dashboards, gaming, live notifications

**Scaling WebSockets:**
```
Problem: WS connections are stateful — same client must hit same server

Solution 1: Sticky sessions (IP hash at load balancer)
Solution 2: Pub/Sub with Redis
  Client A (Server 1) sends message
  Server 1 publishes to Redis channel
  All servers subscribed → push to their connected clients
  
Example: Socket.IO Redis adapter does this automatically
```

### WebRTC (Web Real-Time Communication)
Peer-to-peer media streaming directly between browsers (no server for media).

```
Components:
- ICE (Interactive Connectivity Establishment): NAT traversal
- STUN Server: Helps clients discover their public IP/port
- TURN Server: Relay when direct P2P fails (behind symmetric NAT)
- SDP (Session Description Protocol): Describes media capabilities
- Signaling Server: Exchange SDP and ICE candidates (app-specific: WebSocket, REST)

Flow:
1. Alice creates offer (SDP) → sends via signaling server
2. Bob receives offer → creates answer → sends via signaling server
3. Both exchange ICE candidates → direct P2P connection established
4. Media streams directly P2P (STUN/TURN for NAT traversal)
```

**Use cases:** Video calls (Zoom-like), screen sharing, P2P file transfer, live streaming

---

## 11. Content Delivery Networks (CDN)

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

## 12. Data Centers & High Availability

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

## 13. Real-World System Design Examples

### Design a URL Shortener (bit.ly)
```
Requirements: shorten URL, redirect, analytics, high availability

Key Design:
- ID generation: Base62 encoding of auto-increment ID or random 6-char
- Storage: Redis (hot URLs, cache) + MySQL/DynamoDB (all URLs)
- Redirect: HTTP 301 (permanent, cached by browser) vs 302 (temporary, analytics)
- Scale: ~100M URLs, 10B redirects/day = 115K requests/sec → horizontal scale + CDN
- Avoid collision: check before insert; use global ID generator (Snowflake IDs)
```

### Design Twitter/Feed System
```
Key Problems:
1. Fan-out: @celebrity posts → 50M followers need to see it
2. Feed generation: Show relevant, recent posts from followed accounts

Approaches:
- Fan-out on write (push): Pre-populate followers' feed caches on post
  Fast read, slow/expensive write for celebrities
- Fan-out on read (pull): Compute feed at read time
  Slower read, but doesn't waste writes for inactive users

Hybrid (Twitter's approach):
  Regular users: fan-out on write (push to followers' caches)
  Celebrities: fan-out on read (merge celebrity posts at read time)
```

### Design a Rate Limiter
```
Algorithms:
- Token Bucket: Add tokens at fixed rate; consume on request; burst allowed
- Leaky Bucket: Process at constant rate; excess queued/dropped
- Fixed Window: Count requests per window (e.g., 100/minute)
  Problem: 200 requests possible at window boundaries
- Sliding Window Log: Track timestamps; count within rolling window
- Sliding Window Counter: Approximate with weighted previous window count

Implementation with Redis:
  INCR user:123:2024-01-01-10:30    ← per-minute key
  EXPIRE user:123:2024-01-01-10:30 60
  If result > 100: return 429
```

---

## 14. Common Interview Questions

**Q: How would you design a system for 1 million concurrent users?**
A: Horizontal scaling of stateless services, load balancer, CDN for static content, Redis for session storage, read replicas for DB, caching at multiple layers, async processing with message queues, database sharding at scale.

**Q: SQL vs NoSQL — when to choose which?**
A: SQL for: ACID transactions, complex queries/joins, structured schema, financial data. NoSQL for: unstructured/variable data, horizontal scaling, high write throughput, flexible schema, document/graph/time-series data.

**Q: What is the difference between a message queue and a pub/sub system?**
A: Message queue: one message consumed by one consumer (point-to-point). Pub/sub: one message received by all subscribers of a topic (broadcast). Kafka can do both — consumer groups for queue-like behavior, different groups for pub/sub.

**Q: How do you handle a database that has become a bottleneck?**
A: Add read replicas (if read-heavy), add caching layer (Redis), optimize queries and indexes, vertical scale, shard horizontally, consider CQRS pattern, move to more appropriate DB type.

**Q: What is eventual consistency? When is it acceptable?**
A: Replicas will converge to the same value given enough time. Acceptable when: social media likes/views, shopping cart (merge conflicts), DNS propagation. NOT acceptable for: financial transactions, inventory (overselling), auth tokens.

**Q: How does consistent hashing work?**
A: Nodes and keys are both mapped to a hash ring. Each key is served by the first node clockwise. Adding/removing a node only affects keys in the adjacent segment — minimizes redistribution. Virtual nodes improve distribution.
