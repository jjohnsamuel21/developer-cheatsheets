# AI & Machine Learning Interview Cheatsheet

> From linear regression to deep learning — concepts, code, and interview Q&A

---

## 1. ML Fundamentals

```
Types of Machine Learning:
  Supervised   → labeled data, predict output (classification, regression)
  Unsupervised → unlabeled data, find structure (clustering, dimensionality reduction)
  Reinforcement → agent + environment + reward signal (game playing, robotics)
  Self-supervised → labels derived from data itself (GPT, BERT pretraining)
```

```python
# Bias-Variance Tradeoff
# Total Error = Bias² + Variance + Irreducible Noise

# HIGH BIAS (Underfitting):
#   Model too simple, misses patterns in training data
#   High train error AND high test error
#   Fix: more complex model, more features, less regularization

# HIGH VARIANCE (Overfitting):
#   Model memorizes training data, fails to generalize
#   Low train error, HIGH test error
#   Fix: more data, regularization, simpler model, dropout, ensembles

# The sweet spot: model that learns true signal, not noise
```

```python
from sklearn.model_selection import train_test_split, KFold, StratifiedKFold

X, y = load_data()

# Train/Val/Test split
X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.3, random_state=42)
X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.5, random_state=42)

# K-Fold Cross-Validation
kf = KFold(n_splits=5, shuffle=True, random_state=42)
for train_idx, val_idx in kf.split(X):
    X_tr, X_v = X[train_idx], X[val_idx]
    y_tr, y_v = y[train_idx], y[val_idx]
    # fit and evaluate...

# Stratified K-Fold — preserves class ratio (use for imbalanced datasets)
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# ⚠️ Data Leakage — most common interview gotcha
# BAD: fit scaler on all data, then split
scaler.fit(X)           # Leaks test distribution into training!
X_scaled = scaler.transform(X)
X_train, X_test = train_test_split(X_scaled, ...)

# GOOD: fit scaler on train only
X_train, X_test, y_train, y_test = train_test_split(X, y)
scaler.fit(X_train)      # Fit on train only
X_train = scaler.transform(X_train)
X_test = scaler.transform(X_test)   # Transform test with train stats
```

---

## 2. Linear Regression

```python
import numpy as np
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet
from sklearn.metrics import mean_squared_error, r2_score

# Linear Regression: y = β₀ + β₁x₁ + β₂x₂ + ... + βₙxₙ + ε
# Cost function: MSE = (1/n) Σ(yᵢ - ŷᵢ)²
# Optimal β: β = (XᵀX)⁻¹Xᵀy  ← Normal Equation (works for small n features)
# For large n features: gradient descent is more efficient

# Gradient Descent:
# β := β - α * ∂MSE/∂β  where α = learning rate

model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)     # 1.0 = perfect, 0 = same as mean, <0 = worse than mean
print(f"RMSE: {rmse:.2f}, R²: {r2:.4f}")

# Assumptions of Linear Regression (BLUE — Best Linear Unbiased Estimator):
# 1. Linearity: relationship between X and y is linear
# 2. Independence: observations are independent
# 3. Homoscedasticity: constant variance of errors
# 4. Normality: errors are normally distributed
# 5. No multicollinearity: features not highly correlated

# Check multicollinearity with VIF
from statsmodels.stats.outliers_influence import variance_inflation_factor
vif = pd.DataFrame()
vif["feature"] = X.columns
vif["VIF"] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]
# VIF > 10 indicates problematic multicollinearity

# Regularization
ridge = Ridge(alpha=1.0)    # L2: adds α * Σβᵢ² to loss — shrinks coefficients toward 0
lasso = Lasso(alpha=0.1)    # L1: adds α * Σ|βᵢ| — drives some coefficients to exactly 0 (feature selection)
elastic = ElasticNet(alpha=0.1, l1_ratio=0.5)  # L1 + L2 combination

# L1 (Lasso) for feature selection, L2 (Ridge) when you want to keep all features
```

---

## 3. Logistic Regression

```python
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

# Sigmoid function: σ(z) = 1 / (1 + e⁻ᶻ)  → maps to [0, 1]
# z = β₀ + β₁x₁ + ... (linear combination)
# P(y=1|X) = σ(Xβ)
# Decision boundary: P > 0.5 → class 1, else class 0

# Loss: Binary Cross-Entropy (Log Loss)
# L = -1/n Σ [yᵢ log(ŷᵢ) + (1-yᵢ) log(1-ŷᵢ)]

# Always scale features for logistic regression
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LogisticRegression(
    C=1.0,              # C = 1/λ (inverse of regularization strength, larger C = less reg)
    penalty='l2',       # 'l1', 'l2', 'elasticnet', 'none'
    solver='lbfgs',     # 'lbfgs' (default), 'saga' for l1, 'newton-cg' for multiclass
    max_iter=1000,
    class_weight='balanced',  # Handle imbalance
    multi_class='auto',  # 'ovr' (one-vs-rest) or 'multinomial' (softmax)
)
model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)
y_proba = model.predict_proba(X_test_scaled)[:, 1]  # Probabilities for class 1
```

---

## 4. Decision Trees

```python
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt

# How it works:
# 1. Select best feature + threshold to split data
# 2. Criterion for "best split":
#    - Gini Impurity: 1 - Σ pᵢ²  (0 = pure, 0.5 = max impurity for binary)
#    - Entropy: -Σ pᵢ log₂(pᵢ)  (0 = pure, 1 = max impurity for binary)
#    - Information Gain: Entropy(parent) - weighted_avg(Entropy(children))
# 3. Recurse on each split until stopping criterion

dt = DecisionTreeClassifier(
    criterion='gini',         # 'gini' or 'entropy'
    max_depth=5,              # Limit depth (pre-pruning, prevents overfitting)
    min_samples_split=20,     # Min samples to split a node
    min_samples_leaf=10,      # Min samples at leaf
    max_features='sqrt',      # Random feature subsets (used in random forests)
    class_weight='balanced',
    random_state=42,
)
dt.fit(X_train, y_train)

# Feature importance
importances = pd.Series(dt.feature_importances_, index=feature_names)
importances.sort_values().plot(kind='barh')

# Visualize tree
plt.figure(figsize=(20, 10))
plot_tree(dt, feature_names=feature_names, class_names=['neg', 'pos'],
          filled=True, max_depth=3)
plt.show()

# Decision trees: High variance (small data changes → different tree)
# Solution: Ensemble methods (Random Forest, Boosting)
```

---

## 5. Ensemble Methods

```python
from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier,
    AdaBoostClassifier,
    BaggingClassifier,
    VotingClassifier,
)
import xgboost as xgb
import lightgbm as lgb

# ── Bagging (Bootstrap Aggregating) ────────────────────────────
# Train multiple models on random subsets, average predictions
# Reduces VARIANCE (overfitting), good for high-variance models like deep trees

rf = RandomForestClassifier(
    n_estimators=200,       # Number of trees
    max_depth=None,         # Trees grown fully — bagging handles variance
    max_features='sqrt',    # Random subset of features per split (key to diversity)
    min_samples_leaf=5,
    n_jobs=-1,              # Use all CPU cores
    oob_score=True,         # Out-of-bag validation (free cross-validation)
    class_weight='balanced',
    random_state=42,
)
rf.fit(X_train, y_train)
print(f"OOB Score: {rf.oob_score_:.4f}")
print(f"Feature importances: {rf.feature_importances_}")

# ── Boosting — sequential learners fixing previous errors ───────
# Reduces BIAS (underfitting), trains weak learners in sequence

# AdaBoost — weights misclassified samples higher in next round
ada = AdaBoostClassifier(n_estimators=100, learning_rate=0.1)

# Gradient Boosting — fit new tree to residuals of previous ensemble
gb = GradientBoostingClassifier(
    n_estimators=200,
    learning_rate=0.1,      # Shrinkage — smaller = more trees needed but more robust
    max_depth=3,            # Shallow trees (typical: 3-5) — weak learners
    subsample=0.8,          # Stochastic GB — row sampling
    min_samples_leaf=20,
)

# XGBoost — optimized GB with regularization
xgb_model = xgb.XGBClassifier(
    n_estimators=500,
    learning_rate=0.05,
    max_depth=4,
    subsample=0.8,
    colsample_bytree=0.8,   # Column (feature) sampling
    reg_alpha=0.1,          # L1 regularization
    reg_lambda=1.0,         # L2 regularization
    eval_metric='logloss',
    early_stopping_rounds=50,  # Stop if no improvement
    use_label_encoder=False,
    random_state=42,
)
xgb_model.fit(X_train, y_train, eval_set=[(X_val, y_val)], verbose=False)

# LightGBM — faster, better for large datasets, leaf-wise growth
lgb_model = lgb.LGBMClassifier(
    n_estimators=500,
    learning_rate=0.05,
    num_leaves=31,          # Leaf-wise (not depth-wise like XGBoost)
    feature_fraction=0.8,
    bagging_fraction=0.8,
    bagging_freq=5,
    class_weight='balanced',
)

# Key differences:
# XGBoost: Depth-wise tree growth, level-by-level
# LightGBM: Leaf-wise growth — faster convergence but more prone to overfitting
# CatBoost: Native categorical handling, symmetric trees, less tuning needed
```

---

## 6. Support Vector Machines

```python
from sklearn.svm import SVC, SVR
from sklearn.preprocessing import StandardScaler

# SVM finds hyperplane that maximizes margin between classes
# Support vectors: data points closest to hyperplane
# C parameter: trade-off between margin width and misclassification
#   Small C → wider margin, more misclassification (soft margin, underfitting)
#   Large C → narrow margin, less misclassification (hard margin, overfitting)

# ⚠️ ALWAYS scale features for SVM!
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

svm = SVC(
    C=1.0,
    kernel='rbf',       # 'linear', 'poly', 'rbf', 'sigmoid'
    gamma='scale',      # RBF kernel: 'scale' = 1/(n_features*X.var()), 'auto' = 1/n_features
    degree=3,           # For 'poly' kernel only
    class_weight='balanced',
    probability=True,   # Enable predict_proba (slower training)
)
svm.fit(X_train_s, y_train)

# Kernel Trick — implicitly maps to high-dimensional space
# Linear: K(x,z) = xᵀz
# RBF (Gaussian): K(x,z) = exp(-γ||x-z||²)  — most common, non-linear
# Polynomial: K(x,z) = (γxᵀz + r)^d

# When to use SVM:
# ✅ High-dimensional data (text, images)
# ✅ Clear margin of separation
# ✅ Small-to-medium datasets
# ❌ Large datasets (slow O(n²) to O(n³))
# ❌ When you need probability calibration (SVC probabilities are slow)
```

---

## 7. Naive Bayes

```python
from sklearn.naive_bayes import GaussianNB, MultinomialNB, BernoulliNB

# Bayes Theorem: P(y|X) = P(X|y) * P(y) / P(X)
# "Naive" assumption: features are conditionally independent given class
# P(X|y) = Π P(xᵢ|y)  — product of individual feature likelihoods

# GaussianNB — continuous features, assumes normal distribution
gnb = GaussianNB()
gnb.fit(X_train, y_train)

# MultinomialNB — discrete count features (word counts in text)
# Great for text classification
mnb = MultinomialNB(alpha=1.0)  # alpha = Laplace smoothing (prevents zero prob)

# BernoulliNB — binary features (word presence/absence)
bnb = BernoulliNB()

# Despite "naive" assumption, works surprisingly well for:
# - Email spam detection
# - Text classification
# - Real-time classification (fast, incremental learning)
# - Small datasets with little data
```

---

## 8. K-Nearest Neighbors

```python
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor

# KNN: classify based on K nearest training examples
# No training (lazy learner) — all computation at prediction time
# Distance metrics:
#   Euclidean: sqrt(Σ(xᵢ-zᵢ)²)  — default, sensitive to scale
#   Manhattan: Σ|xᵢ-zᵢ|  — less sensitive to outliers
#   Cosine: 1 - (x·z)/(||x||·||z||) — good for text

knn = KNeighborsClassifier(
    n_neighbors=5,          # K — sqrt(n) is a common starting point
    weights='uniform',      # 'uniform' or 'distance' (closer neighbors matter more)
    metric='euclidean',     # 'euclidean', 'manhattan', 'cosine', 'minkowski'
    algorithm='auto',       # 'ball_tree', 'kd_tree', 'brute'
    n_jobs=-1,
)

# ⚠️ ALWAYS scale for KNN — distance-based!
knn.fit(scaler.fit_transform(X_train), y_train)

# Choosing K:
# Small K → complex boundary (overfitting, high variance)
# Large K → smooth boundary (underfitting, high bias)
# Use cross-validation to find optimal K

# Curse of Dimensionality:
# As dimensions increase, all points become equidistant
# KNN breaks down in high-dimensional spaces
# Fix: dimensionality reduction (PCA, UMAP) first
```

---

## 9. Clustering — K-Means

```python
from sklearn.cluster import KMeans, MiniBatchKMeans
from sklearn.metrics import silhouette_score

# K-Means algorithm:
# 1. Initialize K centroids (randomly or K-Means++)
# 2. Assign each point to nearest centroid
# 3. Update centroids to mean of assigned points
# 4. Repeat until convergence

kmeans = KMeans(
    n_clusters=5,
    init='k-means++',   # Better initialization (not random) — avoids local minima
    n_init=10,          # Run 10 times, pick best (lowest inertia)
    max_iter=300,
    random_state=42,
)
labels = kmeans.fit_predict(X)

# Inertia: sum of squared distances to nearest centroid (lower = better)
print(f"Inertia: {kmeans.inertia_:.2f}")

# Silhouette Score: how similar to own cluster vs others [-1, 1], higher = better
sil_score = silhouette_score(X, labels)
print(f"Silhouette: {sil_score:.4f}")

# Elbow method — find optimal K
inertias = []
K_range = range(2, 15)
for k in K_range:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X)
    inertias.append(km.inertia_)

import matplotlib.pyplot as plt
plt.plot(K_range, inertias, 'bx-')
plt.xlabel('K')
plt.ylabel('Inertia')
plt.title('Elbow Method')

# K-Means limitations:
# ❌ Assumes spherical clusters (fails for non-convex shapes)
# ❌ Sensitive to outliers (uses mean)
# ❌ Must specify K upfront
# ❌ Scale-sensitive (scale features first!)

# MiniBatchKMeans — faster for large datasets
mb_kmeans = MiniBatchKMeans(n_clusters=5, batch_size=1000)
```

---

## 10. Advanced Clustering

```python
from sklearn.cluster import DBSCAN, AgglomerativeClustering
from sklearn.mixture import GaussianMixture

# ── DBSCAN (Density-Based Spatial Clustering) ───────────────────
# eps: neighborhood radius
# min_samples: minimum points in eps-radius to be core point
# Labels: -1 = noise/outlier

dbscan = DBSCAN(
    eps=0.5,            # Radius — tune with k-distance graph
    min_samples=5,      # Min neighbors to be core point
    metric='euclidean',
)
labels = dbscan.fit_predict(X)
n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
n_noise = list(labels).count(-1)
# ✅ Arbitrary cluster shapes, detects outliers, no K needed
# ❌ Struggles with varying density, high dimensions

# ── Hierarchical Clustering ─────────────────────────────────────
# Builds tree (dendrogram) of nested clusters
# Agglomerative: bottom-up (each point is cluster, merge upward)
# Divisive: top-down (all one cluster, split downward)

hier = AgglomerativeClustering(
    n_clusters=5,
    linkage='ward',    # 'ward' (min variance), 'complete', 'average', 'single'
    # ward: best separation, compact clusters
    # complete: max distance between clusters (compact)
    # single: min distance (chain-like, can cause chaining)
)
labels = hier.fit_predict(X)

# ── Gaussian Mixture Models ─────────────────────────────────────
# Soft clustering — probabilistic, assumes data from K Gaussian distributions
# Each point has probability of belonging to each cluster
gm = GaussianMixture(n_components=5, covariance_type='full', random_state=42)
gm.fit(X)
labels = gm.predict(X)
proba = gm.predict_proba(X)   # Soft cluster memberships
# BIC/AIC to select optimal number of components
```

---

## 11. Dimensionality Reduction

```python
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

# ── PCA (Principal Component Analysis) ─────────────────────────
# Finds orthogonal directions of maximum variance
# Components = eigenvectors of covariance matrix
# Eigenvalues = variance explained by each component

pca = PCA(n_components=0.95)   # Keep 95% of variance
X_reduced = pca.fit_transform(X_train_scaled)

print(f"Components kept: {pca.n_components_}")
print(f"Explained variance ratio: {pca.explained_variance_ratio_}")
print(f"Cumulative: {pca.explained_variance_ratio_.cumsum()}")

# Scree plot
plt.plot(pca.explained_variance_ratio_, 'o-')
plt.xlabel('Component')
plt.ylabel('Explained Variance Ratio')

# PCA for visualization (2 components)
pca_2d = PCA(n_components=2)
X_2d = pca_2d.fit_transform(X_scaled)

# ⚠️ PCA is LINEAR — can't capture non-linear relationships
# ⚠️ PCA is sensitive to scale — ALWAYS scale first!
# ✅ Use when: reduce computation, remove noise, visualize, remove multicollinearity

# ── t-SNE — for visualization only ─────────────────────────────
# Non-linear, probabilistic, preserves local structure
# perplexity: balance local vs global (5-50, usually 30)
tsne = TSNE(n_components=2, perplexity=30, n_iter=1000, random_state=42)
X_tsne = tsne.fit_transform(X_scaled)  # Only fit_transform (no transform)
# ⚠️ Can't transform new data, slow O(n²), non-deterministic

# ── LDA (Linear Discriminant Analysis) — supervised DR ─────────
# Maximizes between-class variance, minimizes within-class variance
# Max n_components = n_classes - 1
lda = LinearDiscriminantAnalysis(n_components=2)
X_lda = lda.fit_transform(X_train, y_train)   # Uses class labels!
```

---

## 12. Evaluation Metrics

```python
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, average_precision_score, confusion_matrix,
    classification_report, log_loss, matthews_corrcoef,
    mean_absolute_error, mean_squared_error, r2_score
)

# ── Classification Metrics ──────────────────────────────────────

# Confusion Matrix
#            Predicted Neg  Predicted Pos
# Actual Neg     TN              FP       ← False Positive (Type I error)
# Actual Pos     FN              TP       ← False Negative (Type II error)

cm = confusion_matrix(y_test, y_pred)
TN, FP, FN, TP = cm.ravel()

accuracy  = (TP + TN) / (TP + TN + FP + FN)    # All correct / all
precision = TP / (TP + FP)    # Of predicted positives, how many are right?
recall    = TP / (TP + FN)    # Of actual positives, how many did we catch? (Sensitivity/TPR)
f1        = 2 * precision * recall / (precision + recall)  # Harmonic mean of P and R
specificity = TN / (TN + FP)  # True Negative Rate

# When to use what:
# Precision: when FP is costly (spam filter — don't block real emails)
# Recall: when FN is costly (cancer detection — don't miss cases)
# F1: balance when class imbalance exists

# sklearn
print(classification_report(y_test, y_pred))

# AUC-ROC — area under ROC curve (TPR vs FPR at all thresholds)
# 0.5 = random, 1.0 = perfect
auc = roc_auc_score(y_test, y_proba)

# AUC-PR (Precision-Recall) — better for imbalanced datasets
ap = average_precision_score(y_test, y_proba)

# Log Loss — penalizes confident wrong predictions
ll = log_loss(y_test, y_proba)

# MCC — balanced metric for imbalanced classes [-1, 1]
mcc = matthews_corrcoef(y_test, y_pred)

# Multiclass
macro_f1 = f1_score(y_test, y_pred, average='macro')     # Unweighted mean across classes
micro_f1 = f1_score(y_test, y_pred, average='micro')     # Global TP/FP/FN
weighted_f1 = f1_score(y_test, y_pred, average='weighted')  # Weighted by support

# ── Regression Metrics ───────────────────────────────────────────
mae = mean_absolute_error(y_test, y_pred)            # Mean |error| — robust to outliers
mse = mean_squared_error(y_test, y_pred)             # Mean error² — penalizes large errors
rmse = np.sqrt(mse)                                   # Same unit as y
mape = np.mean(np.abs((y_test - y_pred) / y_test))  # Relative error (percentage)
r2 = r2_score(y_test, y_pred)                        # Proportion of variance explained

# ── Clustering Metrics ───────────────────────────────────────────
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
sil = silhouette_score(X, labels)           # [-1, 1], higher better
dbi = davies_bouldin_score(X, labels)       # Lower better
chi = calinski_harabasz_score(X, labels)    # Higher better (ratio between/within cluster variance)
```

---

## 13. Feature Engineering

```python
from sklearn.preprocessing import (
    StandardScaler, MinMaxScaler, RobustScaler,
    LabelEncoder, OneHotEncoder, OrdinalEncoder,
    PolynomialFeatures,
)
from sklearn.impute import SimpleImputer

# ── Scaling ──────────────────────────────────────────────────────
# StandardScaler: (x - mean) / std → mean=0, std=1  (best for normally distributed)
# MinMaxScaler: (x - min) / (max - min) → [0,1]  (good for neural nets)
# RobustScaler: (x - median) / IQR  (best when outliers present)

std_scaler = StandardScaler()
X_scaled = std_scaler.fit_transform(X_train)  # Fit only on train!

# ── Encoding Categorical Variables ───────────────────────────────
# OneHot: for nominal (unordered) categories — creates binary columns
ohe = OneHotEncoder(sparse_output=False, handle_unknown='ignore', drop='first')
X_encoded = ohe.fit_transform(X_cat)

# Ordinal: for ordered categories
oe = OrdinalEncoder(categories=[['low', 'medium', 'high']])

# Target Encoding: replace category with mean target value
# ⚠️ Causes data leakage if not done properly — use cross-val or K-fold target encoding
from category_encoders import TargetEncoder
te = TargetEncoder()
X_te = te.fit_transform(X_cat, y)

# Label Encoding: for tree-based models (not neural nets or distance-based)
le = LabelEncoder()
y_encoded = le.fit_transform(y)

# ── Missing Values ────────────────────────────────────────────────
imputer = SimpleImputer(strategy='median')   # 'mean', 'median', 'most_frequent', 'constant'
X_imputed = imputer.fit_transform(X)

# ── Feature Creation ──────────────────────────────────────────────
# Polynomial features: x1², x2², x1*x2
poly = PolynomialFeatures(degree=2, include_bias=False, interaction_only=False)
X_poly = poly.fit_transform(X)

# Log transform for skewed features
X['log_income'] = np.log1p(X['income'])  # log1p = log(1+x) handles zeros

# Date features
df['hour'] = df['timestamp'].dt.hour
df['day_of_week'] = df['timestamp'].dt.dayofweek
df['is_weekend'] = df['day_of_week'].isin([5, 6]).astype(int)
df['month'] = df['timestamp'].dt.month
```

---

## 14. Hyperparameter Tuning

```python
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV

# GridSearchCV — exhaustive (all combinations)
param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth': [3, 5, 7, None],
    'min_samples_leaf': [5, 10, 20],
}
gs = GridSearchCV(
    RandomForestClassifier(random_state=42),
    param_grid,
    cv=5,
    scoring='f1',
    n_jobs=-1,
    verbose=1,
)
gs.fit(X_train, y_train)
print(f"Best params: {gs.best_params_}")
print(f"Best score: {gs.best_score_:.4f}")

# RandomizedSearchCV — sample from distributions (faster, often equally good)
from scipy.stats import randint, uniform
param_dist = {
    'n_estimators': randint(100, 500),
    'max_depth': [3, 5, 7, None],
    'min_samples_leaf': randint(5, 50),
    'max_features': uniform(0.3, 0.7),
}
rs = RandomizedSearchCV(
    RandomForestClassifier(random_state=42),
    param_dist,
    n_iter=50,  # Number of random combinations to try
    cv=5,
    scoring='roc_auc',
    random_state=42,
    n_jobs=-1,
)
rs.fit(X_train, y_train)

# Optuna — Bayesian optimization (learns from previous trials)
import optuna

def objective(trial):
    n_estimators = trial.suggest_int('n_estimators', 100, 500)
    max_depth = trial.suggest_int('max_depth', 3, 10)
    learning_rate = trial.suggest_float('learning_rate', 0.01, 0.3, log=True)

    model = xgb.XGBClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        learning_rate=learning_rate,
    )
    return cross_val_score(model, X_train, y_train, cv=5, scoring='roc_auc').mean()

study = optuna.create_study(direction='maximize')
study.optimize(objective, n_trials=100)
print(study.best_params)
```

---

## 15. Handling Imbalanced Datasets

```python
from sklearn.utils.class_weight import compute_class_weight
from imblearn.over_sampling import SMOTE, ADASYN
from imblearn.under_sampling import RandomUnderSampler
from imblearn.pipeline import Pipeline as ImbPipeline

# Class weights — tell model to penalize minority class errors more
weights = compute_class_weight('balanced', classes=np.unique(y_train), y=y_train)
class_weight_dict = dict(enumerate(weights))
# Use in model: RandomForestClassifier(class_weight=class_weight_dict)
# or: class_weight='balanced'

# SMOTE — Synthetic Minority Oversampling Technique
# Creates synthetic minority samples by interpolating between existing ones
smote = SMOTE(sampling_strategy=0.5, k_neighbors=5, random_state=42)
X_resampled, y_resampled = smote.fit_resample(X_train, y_train)
# ⚠️ Apply SMOTE only to TRAINING data, never to test/val!

# ADASYN — Adaptive Synthetic Sampling (focuses on hard-to-classify regions)
adasyn = ADASYN(sampling_strategy=0.5, random_state=42)

# Undersampling — remove majority class samples
rus = RandomUnderSampler(sampling_strategy=0.5, random_state=42)

# Pipeline (proper order — resample after split, before training)
pipeline = ImbPipeline([
    ('sampler', SMOTE(random_state=42)),
    ('scaler', StandardScaler()),
    ('classifier', RandomForestClassifier(random_state=42)),
])

# Threshold tuning — adjust decision boundary (default 0.5)
y_proba = model.predict_proba(X_test)[:, 1]
# Find optimal threshold for F1
from sklearn.metrics import precision_recall_curve
precision, recall, thresholds = precision_recall_curve(y_test, y_proba)
f1_scores = 2 * precision * recall / (precision + recall)
optimal_threshold = thresholds[np.argmax(f1_scores)]
y_pred_adjusted = (y_proba >= optimal_threshold).astype(int)

# Evaluation: use ROC-AUC or F1, NOT accuracy
# Accuracy is misleading: 99% accuracy on 99:1 imbalance = predicting all negative!
```

---

## 16. ML in Production

```python
# Model serialization
import joblib
import pickle

# joblib — better for large numpy arrays (sklearn models)
joblib.dump(model, 'model.joblib')
model = joblib.load('model.joblib')

# pickle
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

# Save the entire pipeline (scaler + model)
pipeline = Pipeline([('scaler', StandardScaler()), ('model', RandomForestClassifier())])
pipeline.fit(X_train, y_train)
joblib.dump(pipeline, 'pipeline.joblib')

# Serving with FastAPI
from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np

app = FastAPI()
pipeline = joblib.load('pipeline.joblib')

class PredictRequest(BaseModel):
    features: list[float]

@app.post("/predict")
def predict(req: PredictRequest):
    X = np.array(req.features).reshape(1, -1)
    prediction = pipeline.predict(X)[0]
    probability = pipeline.predict_proba(X)[0].tolist()
    return {"prediction": int(prediction), "probability": probability}

# MLflow — experiment tracking
import mlflow
import mlflow.sklearn

mlflow.set_experiment("fraud_detection")

with mlflow.start_run():
    mlflow.log_params({"n_estimators": 200, "max_depth": 5})
    mlflow.log_metrics({"auc": 0.95, "f1": 0.88})
    mlflow.sklearn.log_model(model, "model")
```

---

## 17. Interview Q&A

**Q: Explain the bias-variance tradeoff.**
> **Bias** = error from wrong assumptions (underfitting — model too simple). **Variance** = error from sensitivity to training data fluctuations (overfitting — model too complex). Total error = Bias² + Variance + Irreducible Noise. You can't minimize both simultaneously — tuning one increases the other. Cross-validation helps find the sweet spot.

**Q: Why does XGBoost often outperform Random Forest?**
> XGBoost (boosting) iteratively corrects errors of previous trees — each tree focuses on hard examples. Random Forest (bagging) builds independent trees and averages — high variance cancels out. Boosting generally achieves lower bias and variance on structured/tabular data. However RF is faster to train, less prone to overfitting with bad hyperparameters, and more parallelizable.

**Q: L1 vs L2 regularization?**
> **L1 (Lasso)**: adds `λ * Σ|βᵢ|` to loss. Can drive coefficients to exactly zero (feature selection). Good when many features are irrelevant. Sparse solution. **L2 (Ridge)**: adds `λ * Σβᵢ²`. Shrinks all coefficients toward zero but never exactly. Better when all features matter. Works better with correlated features. ElasticNet combines both.

**Q: When to use PCA?**
> When you have: high-dimensional data (many correlated features), want to speed up downstream models, remove noise, visualize data in 2-3D, or fix multicollinearity. Don't use when: features need to remain interpretable, you need non-linear relationships captured, or when you have few features already.

**Q: How to handle class imbalance?**
> Multiple approaches, often combined: (1) `class_weight='balanced'` in sklearn models, (2) SMOTE for oversampling minority class, (3) Undersampling majority class, (4) Adjust decision threshold (don't use default 0.5), (5) Use AUC-ROC or F1 instead of accuracy for evaluation. SMOTE only on training data!

**Q: What is cross-validation and why use it?**
> Split data into K folds, train on K-1, validate on remaining 1, rotate K times, average scores. Gives more reliable performance estimate than single train/val split — especially for small datasets. Stratified K-Fold maintains class proportions in each fold. Use `cross_val_score` in sklearn.

**Q: Precision vs Recall — when to optimize each?**
> **Precision** (of predicted positives, how many are actually positive): optimize when FP is costly. Example: spam detection — you don't want to block real emails. **Recall** (of actual positives, how many did we find): optimize when FN is costly. Example: cancer detection — missing a cancer case is worse than a false alarm.


---

<!-- Merged unique sections from v2 -->

## Neural Networks & Deep Learning

### Perceptron → MLP
```
Input → [Weights + Bias] → Activation → Output

Activation functions:
- Sigmoid: σ(z) = 1/(1+e^-z)  → [0,1], vanishing gradient problem
- Tanh: (e^z - e^-z)/(e^z + e^-z) → [-1,1], also vanishing gradient
- ReLU: max(0, z) → most common for hidden layers, dying ReLU issue
- Leaky ReLU: max(0.01z, z) → fixes dying ReLU
- Softmax: e^zᵢ / Σe^zⱼ → multi-class output probabilities
```

### Backpropagation
1. Forward pass: compute predictions
2. Calculate loss (cross-entropy, MSE)
3. Backward pass: compute gradients via chain rule
4. Update weights: `w = w - η·∇L`

### Optimizers
```
SGD:     w = w - η·∇L
Momentum: v = γv + η·∇L; w = w - v
Adam:    adaptive learning rate per parameter (most popular)
         m = β₁m + (1-β₁)∇L    ← first moment (mean)
         v = β₂v + (1-β₂)(∇L)² ← second moment (variance)
         w = w - η·m̂/√v̂        ← bias-corrected update
```

### CNN (Convolutional Neural Networks)
- **Convolution layer**: Learns spatial features via filters/kernels
- **Pooling**: Reduces spatial dimensions (MaxPool, AvgPool)
- **Receptive field**: region of input a neuron is connected to
- **Use cases:** Image classification, object detection, face recognition

### RNN / LSTM / GRU
- **RNN**: Processes sequences; suffers from vanishing gradient over long sequences
- **LSTM**: Gates (input, forget, output) control what to remember/forget
- **GRU**: Simplified LSTM with fewer parameters; faster
- **Use cases:** NLP, time series, speech recognition

### Regularization Techniques
- **Dropout**: Randomly zero out neurons during training (default p=0.5 for hidden, 0.2 for input)
- **Batch Normalization**: Normalize layer inputs → faster training, acts as regularizer
- **Weight Decay (L2)**: Add λΣw² to loss
- **Early Stopping**: Stop when validation loss stops improving

---
