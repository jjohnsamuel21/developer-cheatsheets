# MongoDB Interview Cheatsheet

> From document model basics to aggregation pipelines, indexing strategy, and sharding — interview-ready

---

## 1. Core Concepts

```
MongoDB Hierarchy:
  Database → Collections → Documents → Fields

Document example (BSON — Binary JSON):
{
    "_id": ObjectId("507f1f77bcf86cd799439011"),  ← Auto-generated unique ID
    "name": "Alice",
    "age": 30,
    "tags": ["python", "mongodb"],               ← Arrays are first-class
    "address": {                                 ← Embedded documents
        "city": "NYC",
        "zip": "10001"
    },
    "createdAt": ISODate("2024-01-15T10:00:00Z")
}
```

**BSON Types:**
| Type | Examples |
|------|---------|
| String | `"hello"` |
| Integer | `42` (Int32/Int64) |
| Double | `3.14` |
| Boolean | `true`/`false` |
| Date | `ISODate("2024-01-01")` |
| ObjectId | `ObjectId("...")` |
| Array | `[1, 2, 3]` |
| Embedded Doc | `{ "key": "value" }` |
| Null | `null` |
| Binary | Binary data |
| Regex | `/pattern/` |
| Decimal128 | High-precision decimal (finance) |

```js
// ObjectId is 12 bytes: 4-byte timestamp + 5-byte random + 3-byte incrementing counter
// Contains creation time:
ObjectId("507f1f77bcf86cd799439011").getTimestamp()  // ISODate("2012-10-17T20:46:47Z")
```

---

## 2. CRUD Operations

```js
// ── INSERT ──────────────────────────────────────────────────────

// Insert one document
db.users.insertOne({
    name: "Alice",
    email: "alice@example.com",
    age: 30,
    tags: ["python", "mongodb"],
})
// Returns: { acknowledged: true, insertedId: ObjectId("...") }

// Insert many documents
db.users.insertMany([
    { name: "Bob", age: 25 },
    { name: "Carol", age: 35 },
], { ordered: false })  // ordered:false — continues on error, logs all failures
// ordered:true (default) — stops on first error

// ── FIND ────────────────────────────────────────────────────────

// Find all
db.users.find({})

// Find with filter
db.users.find({ age: 30, active: true })

// Find one (first match)
db.users.findOne({ email: "alice@example.com" })

// Projection — include fields (1) or exclude (0), can't mix except _id
db.users.find({}, { name: 1, email: 1 })         // Include name, email (+_id)
db.users.find({}, { name: 1, email: 1, _id: 0 }) // Include name, email, exclude _id
db.users.find({}, { password: 0 })               // Exclude password, include rest

// Sort, Skip, Limit
db.users.find({})
    .sort({ age: -1, name: 1 })  // -1 descending, 1 ascending
    .skip(20)
    .limit(10)

// ── UPDATE ──────────────────────────────────────────────────────

// updateOne — updates first matching document
db.users.updateOne(
    { _id: ObjectId("...") },           // Filter
    { $set: { name: "Alice Updated" } } // Update
)

// updateMany — updates all matching documents
db.users.updateMany(
    { active: false },
    { $set: { status: "inactive" }, $currentDate: { updatedAt: true } }
)

// Upsert — update if exists, insert if not
db.users.updateOne(
    { email: "new@example.com" },
    { $set: { name: "New User" }, $setOnInsert: { createdAt: new Date() } },
    { upsert: true }
)

// findOneAndUpdate — returns document (old or new)
db.users.findOneAndUpdate(
    { _id: id },
    { $set: { name: "Updated" } },
    { returnDocument: "after", upsert: false }  // returnDocument: "before"|"after"
)

// replaceOne — replaces entire document (keeps _id)
db.users.replaceOne(
    { _id: id },
    { name: "Replaced", email: "new@email.com" }
)

// ── DELETE ──────────────────────────────────────────────────────

db.users.deleteOne({ _id: id })
db.users.deleteMany({ active: false })
db.users.findOneAndDelete({ _id: id })  // Returns deleted document
```

---

## 3. Query Operators

```js
// ── Comparison ──────────────────────────────────────────────────
{ age: { $eq: 30 } }      // age == 30 (same as { age: 30 })
{ age: { $ne: 30 } }      // age != 30
{ age: { $gt: 18 } }      // age > 18
{ age: { $gte: 18 } }     // age >= 18
{ age: { $lt: 65 } }      // age < 65
{ age: { $lte: 65 } }     // age <= 65
{ age: { $in: [25, 30, 35] } }   // age is in array
{ age: { $nin: [0, 1] } }         // age is NOT in array

// ── Logical ─────────────────────────────────────────────────────
{ $and: [{ age: { $gte: 18 } }, { active: true }] }  // implicit AND: { age: {$gte:18}, active: true }
{ $or: [{ role: "admin" }, { level: { $gte: 5 } }] }
{ $nor: [{ role: "banned" }, { age: { $lt: 18 } }] } // neither condition true
{ name: { $not: { $regex: /^test/ } } }              // NOT

// ── Element ─────────────────────────────────────────────────────
{ phone: { $exists: true } }    // Field exists (even if null)
{ phone: { $exists: false } }   // Field does NOT exist
{ age: { $type: "int" } }       // BSON type check
{ age: { $type: ["int", "double"] } }

// ── Evaluation ──────────────────────────────────────────────────
{ name: { $regex: /^alice/i } }     // Case-insensitive regex
{ name: { $regex: "^alice", $options: "i" } }  // String regex
{ $where: "this.age > 30" }         // JavaScript (very slow — avoid)
{ $expr: { $gt: ["$salary", "$minSalary"] } }  // Compare two fields

// ── Array Operators ─────────────────────────────────────────────
{ tags: "mongodb" }                         // Array contains "mongodb"
{ tags: { $all: ["mongodb", "python"] } }   // Array contains ALL of these
{ tags: { $size: 3 } }                      // Array has exactly 3 elements
{ tags: { $elemMatch: { $gt: 5, $lt: 10 } } }  // At least one element matches all conditions
// (needed when conditions must apply to SAME element in array of objects)

db.orders.find({
    items: { $elemMatch: { product: "Widget", qty: { $gte: 10 } } }
})
// Finds orders where the SAME item has product=Widget AND qty>=10
// Without $elemMatch: { "items.product": "Widget", "items.qty": { $gte: 10 } }
// would match even if product and qty are from different array elements!
```

---

## 4. Update Operators

```js
// ── Field Update Operators ──────────────────────────────────────
{ $set: { name: "Alice", "address.city": "NYC" } }   // Set fields (dot notation for nested)
{ $unset: { tempField: "" } }                         // Remove a field
{ $rename: { "oldName": "newName" } }                 // Rename field
{ $inc: { age: 1, score: -5 } }                       // Increment/decrement
{ $mul: { price: 1.1 } }                              // Multiply
{ $min: { lowScore: 50 } }                            // Set only if current > value
{ $max: { highScore: 100 } }                          // Set only if current < value
{ $currentDate: { updatedAt: true } }                 // Set to current date
{ $setOnInsert: { createdAt: new Date() } }           // Only set on upsert insert

// ── Array Update Operators ──────────────────────────────────────
{ $push: { tags: "newTag" } }                         // Append to array
{ $push: { tags: { $each: ["a", "b"], $slice: -10, $sort: 1 } } }  // Push multiple, keep last 10 sorted
{ $pop: { tags: 1 } }                                 // Remove last element (1) or first (-1)
{ $pull: { tags: "oldTag" } }                         // Remove all matching values
{ $pull: { items: { qty: { $lt: 0 } } } }             // Remove matching subdocuments
{ $pullAll: { tags: ["a", "b"] } }                    // Remove all specified values
{ $addToSet: { tags: "unique" } }                     // Add only if not already present (deduplication)
{ $addToSet: { tags: { $each: ["x", "y"] } } }        // Add multiple unique values

// Positional operator — update matched array element
db.orders.updateOne(
    { "items.product": "Widget" },  // Query finds document + element
    { $set: { "items.$.qty": 10 } } // $ refers to matched element index
)

// Positional all — update all elements
db.grades.updateOne(
    { _id: id },
    { $inc: { "scores.$[]": 5 } }   // Increment ALL scores
)

// Filtered positional — update elements matching arrayFilter
db.grades.updateOne(
    { _id: id },
    { $set: { "scores.$[elem]": 100 } },
    { arrayFilters: [{ "elem": { $gte: 90 } }] }  // Only update scores >= 90
)
```

---

## 5. Aggregation Pipeline

The aggregation pipeline processes documents through a sequence of stages.

```js
// Basic pipeline
db.orders.aggregate([
    { $match: { status: "shipped" } },           // Stage 1: filter
    { $group: { _id: "$customerId", total: { $sum: "$amount" } } },  // Stage 2: group
    { $sort: { total: -1 } },                    // Stage 3: sort
    { $limit: 10 },                              // Stage 4: limit
])

// ── $match — filter documents (put early! uses indexes) ─────────
{ $match: { age: { $gte: 18 }, active: true } }

// ── $group — group documents, compute aggregations ──────────────
{
    $group: {
        _id: "$category",              // Group key (null = all docs)
        count: { $sum: 1 },            // Count documents
        totalSales: { $sum: "$price" },
        avgPrice: { $avg: "$price" },
        minPrice: { $min: "$price" },
        maxPrice: { $max: "$price" },
        allPrices: { $push: "$price" }, // Collect into array
        uniqueTags: { $addToSet: "$tag" }, // Unique values only
        first: { $first: "$name" },    // First in group (sorted)
        last: { $last: "$name" },
    }
}

// ── $project — reshape documents ────────────────────────────────
{
    $project: {
        name: 1,
        email: 1,
        _id: 0,
        fullName: { $concat: ["$firstName", " ", "$lastName"] },
        year: { $year: "$createdAt" },
        discountedPrice: { $multiply: ["$price", 0.9] },
        nameUpper: { $toUpper: "$name" },
        tagCount: { $size: "$tags" },
    }
}

// ── $sort ────────────────────────────────────────────────────────
{ $sort: { total: -1, name: 1 } }

// ── $skip + $limit — pagination ─────────────────────────────────
{ $skip: 20 },
{ $limit: 10 },

// ── $unwind — flatten array field into multiple documents ────────
// Input:  { tags: ["a", "b", "c"] }
// Output: { tags: "a" }, { tags: "b" }, { tags: "c" }
{ $unwind: "$tags" }
{ $unwind: { path: "$tags", includeArrayIndex: "tagIndex", preserveNullAndEmpty: true } }

// ── $lookup — JOIN another collection ───────────────────────────
{
    $lookup: {
        from: "products",             // Collection to join
        localField: "productId",      // Field from input docs
        foreignField: "_id",          // Field from 'products'
        as: "product",                // Output array field name
    }
}
// After lookup: { ..., product: [{ _id: ..., name: "Widget" }] }
// Usually follow with $unwind to get a single object

// Pipeline lookup (more powerful — with conditions and aggregation)
{
    $lookup: {
        from: "orders",
        let: { userId: "$_id" },      // Variables from current doc
        pipeline: [
            { $match: { $expr: { $eq: ["$userId", "$$userId"] } } },
            { $match: { status: "shipped" } },  // Additional filter
            { $sort: { createdAt: -1 } },
            { $limit: 5 },
        ],
        as: "recentOrders",
    }
}

// ── $addFields — add computed fields ────────────────────────────
{
    $addFields: {
        totalWithTax: { $multiply: ["$price", 1.08] },
        isExpensive: { $gt: ["$price", 100] },
    }
}

// ── $replaceRoot — make subdocument the new root ─────────────────
{ $replaceRoot: { newRoot: "$address" } }
{ $replaceRoot: { newRoot: { $mergeObjects: ["$$ROOT", "$details"] } } }

// ── $bucket — categorize into ranges ────────────────────────────
{
    $bucket: {
        groupBy: "$age",
        boundaries: [0, 18, 30, 50, 70, 100],
        default: "Other",
        output: { count: { $sum: 1 }, avgSalary: { $avg: "$salary" } }
    }
}

// ── $facet — run multiple sub-pipelines in parallel ──────────────
{
    $facet: {
        byCategory: [
            { $group: { _id: "$category", count: { $sum: 1 } } },
        ],
        priceStats: [
            { $group: { _id: null, avg: { $avg: "$price" }, max: { $max: "$price" } } }
        ],
        total: [
            { $count: "count" }
        ],
    }
}

// ── $count ───────────────────────────────────────────────────────
{ $count: "totalDocuments" }  // { totalDocuments: 42 }

// ── $out / $merge — write results to collection ──────────────────
{ $out: "result_collection" }           // Replace collection
{ $merge: { into: "summary", whenMatched: "merge", whenNotMatched: "insert" } }
```

---

## 6. Aggregation Expressions

```js
// ── Conditional ─────────────────────────────────────────────────
{ $cond: { if: { $gte: ["$score", 60] }, then: "pass", else: "fail" } }
{ $cond: [{ $gte: ["$score", 60] }, "pass", "fail"] }  // Shorthand
{ $ifNull: ["$nickname", "$name"] }      // Use name if nickname is null
{
    $switch: {
        branches: [
            { case: { $gte: ["$score", 90] }, then: "A" },
            { case: { $gte: ["$score", 80] }, then: "B" },
        ],
        default: "C"
    }
}

// ── String ──────────────────────────────────────────────────────
{ $concat: ["$first", " ", "$last"] }
{ $toLower: "$name" }, { $toUpper: "$name" }
{ $substr: ["$name", 0, 3] }             // First 3 chars
{ $strLenCP: "$name" }                   // String length
{ $trim: { input: "$name" } }            // Trim whitespace
{ $split: ["$csv", ","] }               // Split into array
{ $dateToString: { format: "%Y-%m-%d", date: "$createdAt" } }

// ── Array Expressions ────────────────────────────────────────────
{ $size: "$tags" }                       // Array length
{ $arrayElemAt: ["$tags", 0] }           // First element
{ $arrayElemAt: ["$tags", -1] }          // Last element
{ $slice: ["$tags", 2] }                 // First 2 elements
{ $slice: ["$tags", -2] }                // Last 2 elements
{ $concatArrays: ["$arr1", "$arr2"] }    // Merge arrays
{ $reverseArray: "$tags" }

// $map — transform each element
{
    $map: {
        input: "$scores",
        as: "score",
        in: { $multiply: ["$$score", 1.1] }  // 10% bonus
    }
}

// $filter — filter array elements
{
    $filter: {
        input: "$items",
        as: "item",
        cond: { $gte: ["$$item.qty", 10] }
    }
}

// $reduce — reduce array to single value
{
    $reduce: {
        input: "$numbers",
        initialValue: 0,
        in: { $add: ["$$value", "$$this"] }
    }
}

// ── Type Conversion ──────────────────────────────────────────────
{ $toString: "$age" }
{ $toInt: "$strNumber" }
{ $toDouble: "$strFloat" }
{ $toDate: "$dateString" }
{ $toObjectId: "$strId" }
{ $convert: { input: "$value", to: "int", onError: 0, onNull: 0 } }
```

---

## 7. Indexing

```js
// ── Single Field Index ───────────────────────────────────────────
db.users.createIndex({ email: 1 })          // Ascending
db.users.createIndex({ createdAt: -1 })     // Descending (same perf for single field)
db.users.createIndex({ email: 1 }, { unique: true })

// ── Compound Index ───────────────────────────────────────────────
// Order matters! (a, b, c) → supports queries on: a, (a,b), (a,b,c)
// Does NOT efficiently support: b, c, (b,c), (a,c)
db.users.createIndex({ role: 1, age: -1, name: 1 })

// ── Multikey Index (Arrays) ──────────────────────────────────────
db.articles.createIndex({ tags: 1 })  // Auto multikey when field is array
// Can't have two multikey fields in same compound index

// ── Text Index ──────────────────────────────────────────────────
db.articles.createIndex({ title: "text", body: "text" })
db.articles.createIndex({ "$**": "text" })  // Wildcard text index (all fields)

// Use text index:
db.articles.find({ $text: { $search: "mongodb aggregation" } })
db.articles.find(
    { $text: { $search: "mongodb -mysql" } },  // Exclude mysql
    { score: { $meta: "textScore" } }           // Include relevance score
).sort({ score: { $meta: "textScore" } })

// ── Geospatial Index ────────────────────────────────────────────
db.places.createIndex({ location: "2dsphere" })
db.places.find({
    location: {
        $near: {
            $geometry: { type: "Point", coordinates: [-73.9857, 40.7484] },
            $maxDistance: 1000,  // 1km radius
        }
    }
})

// ── Sparse Index ────────────────────────────────────────────────
// Only indexes documents where the field exists (smaller index)
db.users.createIndex({ phone: 1 }, { sparse: true })

// ── Partial Index ────────────────────────────────────────────────
// Only indexes documents matching the filter (smaller, more efficient)
db.orders.createIndex(
    { userId: 1, createdAt: -1 },
    { partialFilterExpression: { status: "active" } }
)

// ── TTL Index ─────────────────────────────────────────────────────
// Auto-delete documents after expiry
db.sessions.createIndex({ createdAt: 1 }, { expireAfterSeconds: 3600 })  // 1 hour
db.sessions.createIndex({ expiresAt: 1 }, { expireAfterSeconds: 0 })     // Use doc's own expiry

// ── Unique + Compound ────────────────────────────────────────────
db.enrollments.createIndex({ userId: 1, courseId: 1 }, { unique: true })

// ── Hidden Index ─────────────────────────────────────────────────
// Index exists but query planner ignores it — useful for testing index removal
db.col.createIndex({ field: 1 }, { hidden: true })
db.col.hideIndex({ field: 1 })
db.col.unhideIndex({ field: 1 })

// ── Index Management ─────────────────────────────────────────────
db.users.getIndexes()
db.users.dropIndex({ email: 1 })
db.users.dropIndex("email_1")  // By name
```

---

## 8. Index Strategy — ESR Rule

```
ESR Rule: Equality → Sort → Range

For a query: find(role: "admin", age: {$gt: 18}).sort(name: 1)

GOOD index: { role: 1, name: 1, age: 1 }
  1. Equality: role (exact match first — highest selectivity)
  2. Sort: name (sort fields in middle — avoids in-memory sort)
  3. Range: age (range fields last)

BAD index: { age: 1, role: 1, name: 1 }
  - range first wastes index traversal
  - sort field last → still needs in-memory sort
```

```js
// Check query plan with explain()
db.users.find({ role: "admin", age: { $gt: 18 } })
    .sort({ name: 1 })
    .explain("executionStats")

// Key things to look for in explain output:
{
    queryPlanner: {
        winningPlan: {
            stage: "IXSCAN",        // ← GOOD: index scan
            // vs "COLLSCAN"        // ← BAD: collection scan (no index)
            // vs "FETCH"           // After IXSCAN to get full document
        }
    },
    executionStats: {
        nReturned: 10,              // Documents returned
        totalKeysExamined: 10,      // Index keys scanned (ideally == nReturned)
        totalDocsExamined: 10,      // Documents scanned (ideally == nReturned)
        executionTimeMillis: 2,
    }
}

// Covered query — result served entirely from index (no doc fetch)
// Requires: all projected fields are in index, no _id unless in index
db.users.find(
    { email: "alice@example.com" },
    { email: 1, name: 1, _id: 0 }
).explain()
// Should show: stage: "PROJECTION_COVERED" with IXSCAN but NO FETCH stage
```

---

## 9. Schema Design Patterns

```js
// ── Embedding (Denormalization) ──────────────────────────────────
// Use when: data accessed together, 1:1 or 1:few relationship, no need to query sub-docs independently
{
    _id: ObjectId("..."),
    name: "Alice",
    address: {          // Embedded — always fetched with user
        street: "123 Main St",
        city: "NYC",
        zip: "10001"
    },
    phones: [           // Array of embedded docs
        { type: "mobile", number: "555-1234" }
    ]
}

// ── Referencing (Normalization) ──────────────────────────────────
// Use when: 1:N with large N, data queried independently, avoiding duplication
{
    _id: ObjectId("user1"),
    name: "Alice",
    postIds: [          // Array of references
        ObjectId("post1"),
        ObjectId("post2"),
    ]
}
// Or store reference on the "many" side:
// { _id: "post1", title: "...", authorId: ObjectId("user1") }

// ── Bucket Pattern ───────────────────────────────────────────────
// Group time-series data into buckets instead of one doc per reading
{
    _id: "sensor_1_2024-01-15",
    sensorId: "sensor_1",
    date: ISODate("2024-01-15"),
    count: 60,           // Number of readings in this bucket
    measurements: [
        { time: ISODate("2024-01-15T00:01:00Z"), value: 22.5 },
        { time: ISODate("2024-01-15T00:02:00Z"), value: 22.6 },
        // ... up to 60 readings per bucket (1 per minute for an hour)
    ],
    summary: { min: 22.1, max: 23.5, avg: 22.8 }
}

// ── Computed Pattern ─────────────────────────────────────────────
// Pre-compute expensive values and update on write
{
    _id: "product_42",
    name: "Widget",
    reviews: [],          // Keep small or reference separately
    reviewCount: 142,     // Pre-computed on write
    avgRating: 4.3,       // Pre-computed on write
}

// ── Outlier Pattern ──────────────────────────────────────────────
// Handle "celebrity problem" — documents with extra-large arrays
{
    _id: "user_celebrity",
    name: "Famous Person",
    followerCount: 10000000,
    hasExtra: true,    // Flag for overflow
    followers: [...]   // First N followers
}
// Extra followers in overflow collection

// ── Polymorphic Pattern ──────────────────────────────────────────
// Different document shapes in same collection
{ _id: 1, type: "cat", name: "Whiskers", indoor: true }
{ _id: 2, type: "dog", name: "Rex", breed: "Labrador", trained: true }
{ _id: 3, type: "fish", name: "Nemo", waterType: "saltwater" }
// Allows single collection with shared index on 'name'
```

---

## 10. Transactions

```js
// Multi-document ACID transactions (MongoDB 4.0+ replica sets, 4.2+ sharded)

const session = await mongoose.startSession();
session.startTransaction({
    readConcern: { level: "snapshot" },
    writeConcern: { w: "majority" },
});

try {
    // All operations in same session
    const sender = await Account.findByIdAndUpdate(
        senderId,
        { $inc: { balance: -amount } },
        { session, new: true }
    );

    if (sender.balance < 0) {
        throw new Error("Insufficient funds");
    }

    await Account.findByIdAndUpdate(
        receiverId,
        { $inc: { balance: amount } },
        { session }
    );

    await Transaction.create([{
        from: senderId,
        to: receiverId,
        amount,
    }], { session });

    await session.commitTransaction();
} catch (err) {
    await session.abortTransaction();
    throw err;
} finally {
    session.endSession();
}

// withTransaction helper (auto retry on transient errors)
await session.withTransaction(async () => {
    await Account.updateOne({ _id: from }, { $inc: { balance: -amt } }, { session });
    await Account.updateOne({ _id: to }, { $inc: { balance: amt } }, { session });
});
```

---

## 11. Replication & Read Preferences

```
Replica Set:
  Primary (1) ← handles all writes
  Secondary (2+) ← async replicate from primary, can serve reads
  Arbiter (optional) ← votes in elections, no data

Oplog: The primary's change log that secondaries replicate from.
       Capped collection — old entries removed when full.
```

```js
// Read preferences — where to route reads
const conn = mongoose.createConnection(uri, {
    readPreference: 'secondaryPreferred',  // Options:
    // 'primary'             — always primary (default, consistent)
    // 'primaryPreferred'    — primary if available, else secondary
    // 'secondary'           — always secondary (may lag behind)
    // 'secondaryPreferred'  — secondary if available, else primary
    // 'nearest'             — lowest network latency
});

// Write concern — durability guarantee
await User.create({ name: "Alice" }, {
    writeConcern: { w: "majority", j: true, wtimeout: 5000 }
    // w: number  — wait for N replicas to acknowledge
    // w: "majority" — wait for majority of replica set
    // j: true    — wait for journal write (disk)
});
```

---

## 12. Sharding

```
Sharding Architecture:
  mongos (router) → Shard 1, Shard 2, Shard 3  (each a replica set)
  Config Servers (replica set) — store metadata, chunk distribution

Data split into "chunks" (default 128MB) distributed across shards.
```

```js
// Enable sharding
sh.enableSharding("myDatabase")

// Shard collection — choose shard key carefully!
sh.shardCollection("myDatabase.orders", { customerId: "hashed" })  // Hashed = even distribution
sh.shardCollection("myDatabase.events", { region: 1, timestamp: 1 }) // Compound ranged

/*
Shard Key Selection Criteria:
  ✅ HIGH CARDINALITY — many distinct values (avoid boolean, status with few values)
  ✅ LOW FREQUENCY — no single value dominates (avoid userId if one user has millions of docs)
  ✅ NON-MONOTONIC — don't always increase (avoid ObjectId/timestamp alone → all writes hit one shard = "hotspot")

Good shard keys:
  - { userId: "hashed" }          — even distribution for user data
  - { tenantId: 1, _id: 1 }      — compound with tenant (multi-tenant apps)
  - { region: 1, timestamp: 1 }  — zone-based + time

Bad shard keys:
  - { _id: 1 }                    — ObjectId is monotonic → writes pile on last shard
  - { status: 1 }                 — low cardinality → few chunks, uneven distribution
  - { timestamp: 1 }              — monotonic → hotspot
*/

// Zones — pin data to specific shards (e.g., geographic)
sh.addShardToZone("shard1", "US")
sh.addShardToZone("shard2", "EU")
sh.updateZoneKeyRange("myDB.users", { region: "US" }, { region: "US~" }, "US")
sh.updateZoneKeyRange("myDB.users", { region: "EU" }, { region: "EU~" }, "EU")
```

---

## 13. pymongo Patterns

```python
# pip install pymongo motor  (motor = async pymongo)

from pymongo import MongoClient, ASCENDING, DESCENDING
from pymongo.errors import DuplicateKeyError, BulkWriteError
from bson import ObjectId

# Sync client
client = MongoClient(
    "mongodb://localhost:27017",
    maxPoolSize=10,
    serverSelectionTimeoutMS=5000,
)
db = client["mydb"]
users = db["users"]

# CRUD
user = users.insert_one({"name": "Alice", "email": "a@b.com"})
print(user.inserted_id)  # ObjectId

users.insert_many([{"name": "Bob"}, {"name": "Carol"}])

cursor = users.find({"age": {"$gte": 18}}, {"name": 1, "email": 1}).sort("name", ASCENDING)
for doc in cursor:
    print(doc["name"])

doc = users.find_one({"email": "a@b.com"})

result = users.update_one(
    {"_id": ObjectId("...")},
    {"$set": {"name": "Alice Updated"}}
)
print(result.modified_count)

users.delete_many({"active": False})

# Aggregation
pipeline = [
    {"$match": {"active": True}},
    {"$group": {"_id": "$role", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}},
]
results = list(users.aggregate(pipeline))

# Bulk write
from pymongo import InsertOne, UpdateOne, DeleteOne
requests = [
    InsertOne({"name": "Dave"}),
    UpdateOne({"name": "Alice"}, {"$set": {"verified": True}}),
    DeleteOne({"name": "Bob"}),
]
result = users.bulk_write(requests, ordered=False)

# Async with motor
import motor.motor_asyncio

async_client = motor.motor_asyncio.AsyncIOMotorClient("mongodb://localhost:27017")
async_db = async_client["mydb"]
async_users = async_db["users"]

# In async function:
doc = await async_users.find_one({"email": "a@b.com"})
async for doc in async_users.find({}):
    print(doc)
```

---

## 14. Change Streams

```js
// React to real-time changes (replica set or sharded cluster required)
const pipeline = [
    { $match: { operationType: { $in: ["insert", "update", "delete"] } } },
    { $match: { "fullDocument.status": "urgent" } },
];

const changeStream = db.orders.watch(pipeline, {
    fullDocument: "updateLookup",  // Include full doc on update (not just delta)
});

changeStream.on("change", (event) => {
    console.log("operationType:", event.operationType);   // insert/update/delete/replace
    console.log("document:", event.fullDocument);
    console.log("changes:", event.updateDescription);     // { updatedFields, removedFields }
    console.log("resumeToken:", event._id);               // Save for resuming
});

// Resume after restart
const changeStream = db.orders.watch(pipeline, {
    resumeAfter: savedResumeToken,  // Continue from where you left off
});

// Use case: real-time sync to Elasticsearch
changeStream.on("change", async (event) => {
    if (event.operationType === "insert") {
        await esClient.index({ index: "orders", body: event.fullDocument });
    } else if (event.operationType === "delete") {
        await esClient.delete({ index: "orders", id: event.documentKey._id });
    }
});
```

---

## 15. Performance & Patterns

```js
// ── .lean() in Mongoose — faster reads ──────────────────────────
// Returns plain JS objects instead of Mongoose Documents
// No virtuals, no setters, no save(), 40% faster
const users = await User.find({}).lean();

// ── Projection — only fetch needed fields ────────────────────────
// Never select * when you only need name and email
await User.find({}).select("name email -_id")

// ── Avoid $where and $regex without index ────────────────────────
// BAD: { name: { $regex: /.*smith.*/i } }  — full collection scan
// GOOD: { name: { $regex: /^smith/i } }     — can use index (prefix match)
// BEST: Use text index for full-text search

// ── countDocuments vs estimatedDocumentCount ─────────────────────
db.users.countDocuments({ active: true })      // Accurate, uses filter
db.users.estimatedDocumentCount()              // Fast, uses metadata, no filter

// ── Avoid large skip values ──────────────────────────────────────
// skip(10000) still scans 10000 docs
// Use cursor/keyset pagination instead:
// { _id: { $gt: lastSeenId } }  — much faster!

// ── Connection Pooling ───────────────────────────────────────────
const client = new MongoClient(uri, {
    maxPoolSize: 10,      // Default: 5, increase for high concurrency
    minPoolSize: 2,       // Keep minimum connections alive
    waitQueueTimeoutMS: 5000,
});

// ── Bulk operations for mass writes ─────────────────────────────
// 10x faster than individual writes
const bulkOp = db.collection.initializeUnorderedBulkOp();
for (const record of records) {
    bulkOp.insert(record);
}
await bulkOp.execute();
```

---

## 16. Interview Q&A

**Q: When to embed vs reference in MongoDB?**
> **Embed** when: data is always accessed together, relationship is 1:1 or 1:few, sub-documents don't need to be queried independently, total document size stays reasonable (<16MB). **Reference** when: 1:N with large N, many-to-many relationships, data is shared across multiple parent documents, need to query sub-documents independently, or embedding would cause excessive data duplication.

**Q: Explain the aggregation pipeline.**
> Pipeline is an array of stages. Each stage transforms the documents and passes results to the next. Stages are processed sequentially in order. Put `$match` and `$limit` early to reduce document count. Put `$sort` after `$match` but before `$group` if you need sorted groups. `$group` is like SQL's GROUP BY. `$lookup` is a JOIN. `$unwind` flattens arrays.

**Q: What is the ESR rule for indexing?**
> ESR = Equality, Sort, Range. When building a compound index, put equality fields first (highest selectivity, pin down values), then sort fields (prevents in-memory sort), then range fields last (can only efficiently use one range per index scan). Example: `{ status: 1, date: 1, price: 1 }` for `find({status:"active", price:{$gt:50}}).sort({date:1})`.

**Q: $lookup vs Mongoose populate — what's the difference?**
> Both achieve joins. `$lookup` is a MongoDB server-side aggregation stage — single round-trip, happens in the DB. Mongoose `populate` is client-side — first query gets documents, then does separate queries for each referenced ID (N+1 problem by default, but uses `$in` under the hood). For large datasets, `$lookup` in aggregation is more efficient.

**Q: When would you shard a MongoDB cluster?**
> When a single replica set can't handle: (1) data volume > what fits on one server's disk, (2) write throughput exceeds what one primary can handle, (3) read traffic exceeds secondary read capacity. Sharding adds significant complexity — exhaust vertical scaling and read replicas first.

**Q: What is a covered query?**
> A query where all fields in the query predicate AND projection are in the index — MongoDB can satisfy the query entirely from the index without fetching documents. Results in IXSCAN without FETCH stage in explain. Very fast. Requires `_id: 0` in projection unless `_id` is in the index.

**Q: Explain write concern and read concern.**
> **Write concern**: How many replicas must acknowledge a write before returning success. `w:1` (default) = primary only, `w:"majority"` = majority must write (durable even if primary fails). **Read concern**: Which version of data reads return. `"local"` = latest on this node (may roll back), `"majority"` = only committed data, `"snapshot"` = point-in-time view (used in transactions).


---

<!-- Merged unique sections from v2 -->

## Geospatial Queries

```javascript
// Store location
db.places.insertOne({
    name: "Coffee Shop",
    location: { type: "Point", coordinates: [-73.9857, 40.7484] }  // [lng, lat]
})

// Create 2dsphere index
db.places.createIndex({ location: "2dsphere" })

// Find near a point
db.places.find({
    location: {
        $near: {
            $geometry: { type: "Point", coordinates: [-73.98, 40.74] },
            $maxDistance: 1000,   // meters
            $minDistance: 0
        }
    }
})

// Find within polygon
db.places.find({
    location: {
        $geoWithin: {
            $geometry: {
                type: "Polygon",
                coordinates: [[[-74, 40], [-73, 40], [-73, 41], [-74, 41], [-74, 40]]]
            }
        }
    }
})
```

---
