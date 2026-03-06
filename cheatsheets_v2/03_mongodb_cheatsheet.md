# MongoDB — Interview Prep Cheatsheet

---

## 1. Core Concepts

| Term | Description |
|------|-------------|
| **Database** | Container for collections |
| **Collection** | Group of documents (like a SQL table) |
| **Document** | JSON-like BSON record (like a SQL row) |
| **Field** | Key-value pair in a document |
| **_id** | Primary key, auto-generated ObjectId if not provided |
| **ObjectId** | 12-byte BSON type: 4b timestamp + 5b random + 3b counter |

**BSON Types:** String, Number (int32, int64, double, decimal128), Boolean, Date, ObjectId, Array, Object, Null, Binary, Regex

---

## 2. CRUD Operations

### Insert
```javascript
// Insert one
db.users.insertOne({ name: "Alice", age: 30, email: "alice@example.com" })

// Insert many
db.users.insertMany([
    { name: "Bob", age: 25 },
    { name: "Carol", age: 35, tags: ["admin"] }
])
```

### Read / Find
```javascript
// Find all
db.users.find({})
db.users.find().toArray()

// Find with filter
db.users.find({ age: 30 })
db.users.findOne({ email: "alice@example.com" })

// Projection (1 = include, 0 = exclude; _id excluded with 0)
db.users.find({}, { name: 1, email: 1, _id: 0 })

// Cursor methods
db.users.find({}).sort({ age: -1 }).skip(10).limit(5)

// Count
db.users.countDocuments({ age: { $gt: 25 } })
db.users.estimatedDocumentCount()  // faster, uses metadata
```

### Update
```javascript
// Update one (first match)
db.users.updateOne(
    { name: "Alice" },
    { $set: { age: 31, updatedAt: new Date() } }
)

// Update many
db.users.updateMany(
    { age: { $lt: 18 } },
    { $set: { isMinor: true } }
)

// Upsert (insert if not found)
db.users.updateOne(
    { email: "new@example.com" },
    { $set: { name: "New User" } },
    { upsert: true }
)

// Replace (replaces entire document)
db.users.replaceOne({ name: "Alice" }, { name: "Alice", age: 32 })

// findOneAndUpdate (returns document)
db.users.findOneAndUpdate(
    { name: "Alice" },
    { $inc: { age: 1 } },
    { returnDocument: "after" }
)
```

### Delete
```javascript
db.users.deleteOne({ name: "Alice" })
db.users.deleteMany({ isActive: false })
db.users.findOneAndDelete({ name: "Bob" })  // returns deleted doc
```

---

## 3. Query Operators

### Comparison
```javascript
{ age: { $eq: 25 } }        // equal (same as { age: 25 })
{ age: { $ne: 25 } }        // not equal
{ age: { $gt: 25 } }        // greater than
{ age: { $gte: 25 } }       // greater than or equal
{ age: { $lt: 25 } }        // less than
{ age: { $lte: 25 } }       // less than or equal
{ age: { $in: [20, 25, 30] } }   // in array
{ age: { $nin: [20, 25] } }      // not in array
```

### Logical
```javascript
{ $and: [{ age: { $gt: 18 } }, { isActive: true }] }
{ $or: [{ age: { $lt: 18 } }, { age: { $gt: 65 } }] }
{ $not: { age: { $gt: 18 } } }
{ $nor: [{ age: { $lt: 18 } }, { isActive: false }] }

// Implicit AND (shorthand)
{ age: { $gt: 18, $lt: 65 } }
```

### Element
```javascript
{ field: { $exists: true } }       // field exists
{ field: { $exists: false } }
{ age: { $type: "int" } }          // BSON type check
{ age: { $type: ["int", "double"] } }
```

### Array Operators
```javascript
{ tags: { $all: ["admin", "user"] } }    // array contains ALL
{ tags: { $in: ["admin", "user"] } }     // array contains ANY
{ tags: { $size: 3 } }                  // array length

// elemMatch for multi-condition on array elements
{ scores: { $elemMatch: { $gt: 80, $lt: 90 } } }

// Array position query
{ "grades.0": { $gt: 50 } }    // first element > 50
```

### Evaluation
```javascript
// Regex
{ name: { $regex: /^alice/i } }
{ name: { $regex: "^alice", $options: "i" } }

// Text search (requires text index)
{ $text: { $search: "coffee shop", $caseSensitive: false } }

// Expression (use aggregation in find)
{ $expr: { $gt: ["$salary", "$minSalary"] } }

// Where (JS evaluation - slow, avoid in production)
{ $where: "this.age > 25" }
```

---

## 4. Update Operators

```javascript
// Field update
{ $set: { field: value } }           // set field
{ $unset: { field: "" } }            // remove field
{ $inc: { age: 1, score: -5 } }      // increment/decrement
{ $mul: { price: 1.1 } }             // multiply
{ $rename: { oldName: "newName" } }  // rename field
{ $min: { score: 50 } }              // set if current > value
{ $max: { score: 100 } }             // set if current < value
{ $currentDate: { updatedAt: true } } // set to current date
{ $setOnInsert: { createdAt: new Date() } }  // only on upsert insert

// Array update
{ $push: { scores: 85 } }
{ $push: { scores: { $each: [85, 90], $sort: -1, $slice: 5 } } }
{ $pull: { scores: { $lt: 50 } } }   // remove matching elements
{ $pullAll: { scores: [80, 85] } }   // remove exact values
{ $pop: { scores: 1 } }              // remove last (1) or first (-1)
{ $addToSet: { tags: "new" } }       // add if not exists (no duplicates)

// Positional update
{ $set: { "scores.$": 100 } }        // update matched array element
{ $set: { "scores.$[].value": 0 } }  // update all array elements
// Filtered positional update
db.col.updateMany({}, { $set: { "grades.$[elem].grade": "A" } },
    { arrayFilters: [{ "elem.score": { $gt: 90 } }] }
)
```

---

## 5. Aggregation Pipeline

Aggregation processes documents through a sequence of **stages**. Each stage transforms the documents.

```javascript
db.orders.aggregate([
    { $match: { status: "active" } },           // Stage 1: Filter
    { $group: { _id: "$customerId",             // Stage 2: Group
        totalAmount: { $sum: "$amount" },
        orderCount: { $count: {} }
    }},
    { $sort: { totalAmount: -1 } },             // Stage 3: Sort
    { $limit: 10 }                              // Stage 4: Limit
])
```

### $match
```javascript
{ $match: { age: { $gt: 25 }, isActive: true } }
// Always use $match EARLY to reduce pipeline documents
```

### $group
```javascript
{ $group: {
    _id: "$category",                     // group key (null = all docs)
    count: { $count: {} },
    total: { $sum: "$price" },
    avg: { $avg: "$price" },
    min: { $min: "$price" },
    max: { $max: "$price" },
    tags: { $push: "$tag" },              // array of values
    uniqueTags: { $addToSet: "$tag" },    // unique values
    first: { $first: "$name" },
    last: { $last: "$name" }
}}

// Group by multiple fields
{ $group: { _id: { year: "$year", month: "$month" }, total: { $sum: 1 } } }

// Group all (no grouping key)
{ $group: { _id: null, grandTotal: { $sum: "$amount" } } }
```

### $project
```javascript
{ $project: {
    name: 1,                              // include
    email: 1,
    password: 0,                          // exclude
    fullName: { $concat: ["$firstName", " ", "$lastName"] },  // computed
    yearBorn: { $year: "$birthDate" },
    ageGroup: {
        $cond: { if: { $gte: ["$age", 18] }, then: "adult", else: "minor" }
    },
    upperName: { $toUpper: "$name" },
    nameLength: { $strLenCP: "$name" },
    rounded: { $round: ["$score", 2] }
}}
```

### $sort
```javascript
{ $sort: { price: -1, name: 1 } }  // -1 descending, 1 ascending
// Note: $sort after $group uses accumulated field names
```

### $limit & $skip
```javascript
{ $limit: 10 }
{ $skip: 20 }   // Pagination: skip (page-1)*limit, then limit
```

### $unwind
```javascript
// Deconstructs an array field into separate documents
{ $unwind: "$tags" }
{ $unwind: { path: "$tags", preserveNullAndEmpty: true, includeArrayIndex: "tagIndex" } }
```

### $lookup (Join)
```javascript
// Simple lookup
{ $lookup: {
    from: "products",              // collection to join
    localField: "productId",       // field in current collection
    foreignField: "_id",           // field in joined collection
    as: "productDetails"           // output array field name
}}

// Expressive lookup (pipeline)
{ $lookup: {
    from: "orders",
    let: { userId: "$_id" },
    pipeline: [
        { $match: { $expr: { $eq: ["$$userId", "$userId"] } } },
        { $limit: 5 },
        { $project: { amount: 1 } }
    ],
    as: "recentOrders"
}}
```

### $addFields / $set
```javascript
// Add computed fields without replacing existing
{ $addFields: {
    totalWithTax: { $multiply: ["$total", 1.1] },
    createdYear: { $year: "$createdAt" }
}}
```

### $replaceRoot / $replaceWith
```javascript
{ $replaceRoot: { newRoot: "$address" } }  // Make a subdoc the root
{ $replaceWith: { $mergeObjects: ["$$ROOT", "$details"] } }
```

### $facet (Multiple Pipelines)
```javascript
{ $facet: {
    priceBuckets: [
        { $bucket: { groupBy: "$price", boundaries: [0,50,100,200], default: "200+" } }
    ],
    categoryCount: [
        { $group: { _id: "$category", count: { $count: {} } } }
    ],
    totalCount: [
        { $count: "total" }
    ]
}}
```

### $bucket
```javascript
{ $bucket: {
    groupBy: "$price",
    boundaries: [0, 25, 50, 100, 200],
    default: "Other",
    output: {
        count: { $count: {} },
        avgPrice: { $avg: "$price" }
    }
}}
```

### $out / $merge (Write results)
```javascript
{ $out: "newCollection" }        // Write to new collection (replaces)
{ $merge: { into: "existing", on: "_id", whenMatched: "merge" } }
```

---

## 6. Aggregation Expressions

```javascript
// Arithmetic
{ $add: ["$a", "$b"] }
{ $subtract: ["$a", "$b"] }
{ $multiply: ["$a", "$b"] }
{ $divide: ["$a", "$b"] }
{ $mod: ["$a", 2] }
{ $abs: "$value" }
{ $ceil: "$value" }
{ $floor: "$value" }
{ $round: ["$value", 2] }
{ $sqrt: "$value" }
{ $pow: ["$base", "$exp"] }

// String
{ $concat: ["Hello ", "$name"] }
{ $toLower: "$name" }
{ $toUpper: "$name" }
{ $trim: { input: "$name" } }
{ $split: ["$fullName", " "] }
{ $substr: ["$name", 0, 3] }
{ $indexOfCP: ["$name", "search"] }
{ $strLenCP: "$name" }

// Date
{ $year: "$date" }
{ $month: "$date" }
{ $dayOfMonth: "$date" }
{ $hour: "$date" }
{ $dateToString: { format: "%Y-%m-%d", date: "$createdAt" } }
{ $dateDiff: { startDate: "$start", endDate: "$end", unit: "day" } }

// Conditional
{ $cond: { if: cond, then: "yes", else: "no" } }
{ $cond: [cond, "yes", "no"] }             // shorthand
{ $ifNull: ["$field", "default"] }
{ $switch: { branches: [
    { case: { $eq: ["$status", 1] }, then: "active" },
    { case: { $eq: ["$status", 2] }, then: "inactive" }
], default: "unknown" }}

// Array
{ $size: "$arrayField" }
{ $slice: ["$array", 2] }          // first 2
{ $slice: ["$array", -2] }         // last 2
{ $arrayElemAt: ["$array", 0] }    // element at index
{ $filter: { input: "$array", as: "item", cond: { $gt: ["$$item", 50] } } }
{ $map: { input: "$grades", as: "g", in: { $multiply: ["$$g", 1.1] } } }
{ $reduce: { input: "$array", initialValue: 0,
    in: { $add: ["$$value", "$$this"] }
}}
{ $concatArrays: ["$arr1", "$arr2"] }
{ $setUnion: ["$arr1", "$arr2"] }
{ $setIntersection: ["$arr1", "$arr2"] }
{ $setDifference: ["$arr1", "$arr2"] }
{ $in: ["value", "$array"] }
{ $indexOfArray: ["$array", "value"] }
{ $zip: { inputs: ["$arr1", "$arr2"] } }
```

---

## 7. Indexing

Indexes are critical for query performance. Without them, MongoDB does a **collection scan** (reads every document).

### Types of Indexes
```javascript
// Single field
db.users.createIndex({ email: 1 })        // ascending
db.users.createIndex({ age: -1 })         // descending

// Compound index
db.users.createIndex({ lastName: 1, firstName: 1 })
// ESR rule: Equality first, Sort second, Range last

// Unique index
db.users.createIndex({ email: 1 }, { unique: true })

// Sparse index (only indexes docs where field exists)
db.users.createIndex({ phone: 1 }, { sparse: true })

// TTL index (auto-expire documents)
db.sessions.createIndex({ createdAt: 1 }, { expireAfterSeconds: 3600 })

// Partial index (only indexes docs matching condition)
db.users.createIndex(
    { email: 1 },
    { partialFilterExpression: { isActive: true } }
)

// Text index (full-text search)
db.articles.createIndex({ title: "text", body: "text" })
db.articles.createIndex({ "$**": "text" })  // all string fields

// 2dsphere (geospatial)
db.places.createIndex({ location: "2dsphere" })

// Hashed index (for hash-based sharding)
db.users.createIndex({ _id: "hashed" })

// Wildcard index
db.products.createIndex({ "attributes.$**": 1 })
```

### Index Management
```javascript
db.users.getIndexes()                      // list indexes
db.users.dropIndex("email_1")             // drop by name
db.users.dropIndex({ email: 1 })          // drop by spec
db.users.dropIndexes()                    // drop all except _id

// Background indexing (non-blocking in older versions)
db.users.createIndex({ age: 1 }, { background: true })
// In MongoDB 4.2+, all index builds are non-blocking by default
```

### Index Strategy & ESR Rule
```
Compound index field order: Equality → Sort → Range

Query: find users where country="US", sort by age, age 25-35
Optimal index: { country: 1, age: 1 }

Index covers a query when: all fields in query + projection are in index (covered query - no doc fetch)
```

### Explain & Query Analysis
```javascript
db.users.find({ age: { $gt: 25 } }).explain("executionStats")

// Key stats to check:
// - executionStats.totalDocsExamined vs totalDocsReturned (should be close)
// - winningPlan.stage: "COLLSCAN" (bad) vs "IXSCAN" (good)
// - executionTimeMillis
// - indexBounds: shows index range used
```

---

## 8. Schema Design Patterns

### Embedding vs Referencing

| | Embedding | Referencing |
|--|-----------|-------------|
| Use when | Data accessed together, 1:1, 1:few | 1:many, many:many, shared data |
| Pros | Single query, atomic updates | No data duplication, smaller docs |
| Cons | Document size limit (16MB), duplication | Multiple queries, no atomicity across docs |

```javascript
// Embedding (denormalized)
{
    _id: ObjectId("..."),
    title: "Post Title",
    author: {          // embedded
        name: "Alice",
        avatar: "url"
    },
    comments: [        // array embedded
        { user: "Bob", text: "Great post!", date: ISODate("...") }
    ]
}

// Referencing (normalized)
{
    _id: ObjectId("..."),
    title: "Post Title",
    authorId: ObjectId("..."),        // reference
    commentIds: [ObjectId("...")]     // references
}
```

### Common Schema Design Patterns
- **Bucket Pattern**: Group time-series data into buckets (IoT, metrics)
- **Outlier Pattern**: Separate "overflow" for documents that exceed normal size
- **Computed Pattern**: Pre-compute expensive aggregations and store results
- **Subset Pattern**: Store most-used subset of data inline, full data elsewhere
- **Extended Reference Pattern**: Store frequently accessed fields from referenced doc

---

## 9. Transactions (Multi-document ACID)

Available in MongoDB 4.0+ for replica sets, 4.2+ for sharded clusters.

```javascript
const session = client.startSession();
session.startTransaction({
    readConcern: { level: "snapshot" },
    writeConcern: { w: "majority" }
});

try {
    await accounts.updateOne(
        { _id: fromId },
        { $inc: { balance: -amount } },
        { session }
    );
    await accounts.updateOne(
        { _id: toId },
        { $inc: { balance: amount } },
        { session }
    );
    await session.commitTransaction();
} catch (error) {
    await session.abortTransaction();
    throw error;
} finally {
    session.endSession();
}
```

---

## 10. Geospatial Queries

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

## 11. Common Interview Questions

**Q: What is the difference between `find` and `aggregate`?**
A: `find` is for simple queries with filtering/projection. `aggregate` is for complex transformations: grouping, joining, computing fields, shaping data across multiple stages.

**Q: Explain the aggregation pipeline.**
A: Documents flow through a sequence of stages (match, group, sort, project, lookup, etc.), each transforming the result set. Efficient because MongoDB can optimize stage ordering.

**Q: How does indexing improve performance?**
A: Instead of scanning every document (COLLSCAN), MongoDB uses a B-tree index to find matching documents directly (IXSCAN). Dramatically reduces documents examined.

**Q: When would you use embedding vs referencing?**
A: Embed when data is always accessed together and has a bounded size. Reference when data is shared across documents, has unbounded arrays, or changes independently.

**Q: What is the ESR rule for compound indexes?**
A: Equality fields first, Sort fields second, Range fields last. Maximizes index usage efficiency.

**Q: What is a covered query?**
A: A query where all fields (filter + projection) are in the index, so MongoDB never touches actual documents — pure index scan.

**Q: How do MongoDB transactions work?**
A: Multi-document ACID transactions use a write-ahead log and snapshot isolation. Require replica set or sharded cluster. Use sessions to group operations.

**Q: What is the aggregation $lookup stage?**
A: Like a SQL LEFT JOIN — joins documents from another collection. Supports simple equality join or expressive pipeline join.
