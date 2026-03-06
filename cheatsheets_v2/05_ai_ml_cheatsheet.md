# AI & Machine Learning — Interview Prep Cheatsheet

---

## 1. Types of Machine Learning

| Type | Definition | Labeled Data? | Examples |
|------|-----------|--------------|---------|
| **Supervised** | Learn from labeled input-output pairs | Yes | Classification, Regression |
| **Unsupervised** | Find hidden patterns in unlabeled data | No | Clustering, Dimensionality Reduction |
| **Semi-Supervised** | Mix of labeled and unlabeled | Partial | Self-training, label propagation |
| **Reinforcement** | Agent learns via rewards/penalties | Reward signal | Game AI, Robotics, RLHF |
| **Self-Supervised** | Labels derived from data itself | Auto-generated | GPT, BERT pre-training |

---

## 2. Supervised Learning

### Regression (Continuous Output)

#### Linear Regression
```
y = β₀ + β₁x₁ + β₂x₂ + ... + βₙxₙ + ε

Loss: MSE = (1/n) Σ(yᵢ - ŷᵢ)²
```
- **OLS**: Minimize sum of squared residuals
- **Assumptions**: Linearity, independence, homoscedasticity, normality of errors
- **Metrics**: MAE, MSE, RMSE, R², Adjusted R²

#### Ridge Regression (L2)
```
Loss = MSE + λ Σβᵢ²
```
- Shrinks coefficients, doesn't zero them out
- Good when all features contribute somewhat

#### Lasso Regression (L1)
```
Loss = MSE + λ Σ|βᵢ|
```
- Shrinks coefficients to zero (feature selection)
- Good for sparse models

#### ElasticNet
```
Loss = MSE + λ₁ Σ|βᵢ| + λ₂ Σβᵢ²
```
- Combines L1 + L2

#### Polynomial Regression
- Adds polynomial features: x², x³, x₁x₂
- Handles non-linear relationships

**Real use cases:** House price prediction, sales forecasting, stock price prediction, energy consumption.

---

### Classification (Discrete Output)

#### Logistic Regression
```
P(y=1) = σ(β₀ + β₁x₁ + ... + βₙxₙ)
σ(z) = 1 / (1 + e^(-z))   ← Sigmoid function

Loss: Binary Cross-Entropy = -[y·log(ŷ) + (1-y)·log(1-ŷ)]
```
- Despite the name, it's a **classifier**
- Threshold: P > 0.5 → class 1
- Multinomial logistic regression for multi-class

#### Decision Trees
- Split data by feature thresholds to minimize impurity
- **Gini Impurity**: G = 1 - Σpᵢ² (0 = pure, 0.5 = mixed)
- **Entropy**: H = -Σpᵢ·log₂(pᵢ)
- **Information Gain** = parent entropy - weighted avg child entropy
- Overfits easily → use ensembles

#### Random Forest
- Ensemble of decision trees trained on **bootstrapped** data samples
- Each tree uses random subset of features (**feature bagging**)
- Final prediction: majority vote (classification) or mean (regression)
- Reduces variance through **bagging**
- Feature importance via average impurity decrease

#### Gradient Boosting
- Builds trees **sequentially**, each correcting errors of previous
- **XGBoost**, **LightGBM**, **CatBoost** are implementations
- Reduces bias (contrast with Random Forest which reduces variance)
```
F_m(x) = F_{m-1}(x) + η · h_m(x)
η = learning rate, h_m = new tree
```

**XGBoost advantages:** Regularization (L1+L2), handles missing values, parallel processing, pruning.

**LightGBM:** Leaf-wise growth (faster), histogram-based, better for large datasets.

#### Support Vector Machines (SVM)
- Find hyperplane with **maximum margin** between classes
- **Support vectors**: points closest to hyperplane
- **Kernel trick**: maps data to higher dimensions
  - Linear: `K(x,y) = xᵀy`
  - RBF (Gaussian): `K(x,y) = exp(-γ||x-y||²)` ← most common
  - Polynomial: `K(x,y) = (xᵀy + c)^d`
- **C parameter**: tradeoff between margin width and misclassifications
- Works well for high-dimensional, small dataset problems

#### K-Nearest Neighbors (KNN)
- Classify by majority vote of K nearest neighbors
- Distance: Euclidean, Manhattan, Minkowski
- **Lazy learner** — no training, all computation at prediction time
- K selection: square root of training examples; odd K avoids ties
- Sensitive to scale → always normalize features

#### Naive Bayes
- Based on Bayes' theorem: P(y|X) ∝ P(X|y) · P(y)
- Assumes **feature independence** (naive assumption)
- Fast, works well for text classification
- **Gaussian** NB: continuous features
- **Multinomial** NB: word counts (spam detection)
- **Bernoulli** NB: binary features

---

## 3. Classification Metrics

```
Confusion Matrix:
                 Predicted +    Predicted -
Actual +    |      TP      |      FN      |
Actual -    |      FP      |      TN      |

Accuracy    = (TP + TN) / (TP + TN + FP + FN)
Precision   = TP / (TP + FP)       ← "of positives predicted, how many correct?"
Recall      = TP / (TP + FN)       ← "of actual positives, how many found?"
F1-Score    = 2 · (Precision · Recall) / (Precision + Recall)
Specificity = TN / (TN + FP)

ROC-AUC: Area under ROC curve (TPR vs FPR at different thresholds)
         AUC = 1.0: perfect, AUC = 0.5: random, AUC < 0.5: worse than random

PR-AUC: Better for imbalanced datasets
```

**When to use what:**
- **Precision**: Spam detection (don't want false alarms)
- **Recall**: Cancer detection (don't miss actual cases)
- **F1**: Balance of both; imbalanced datasets
- **AUC-ROC**: General classifier ranking
- **Accuracy**: Only for balanced datasets

---

## 4. Regression Metrics

```
MAE  = (1/n) Σ|yᵢ - ŷᵢ|                    ← Robust to outliers
MSE  = (1/n) Σ(yᵢ - ŷᵢ)²                   ← Penalizes large errors more
RMSE = √MSE                                  ← Same units as target
R²   = 1 - (SS_res / SS_tot)                ← 1 = perfect, 0 = mean baseline
Adj R² = 1 - (1-R²)(n-1)/(n-p-1)           ← Penalizes extra features
MAPE = (100/n) Σ|(yᵢ - ŷᵢ)/yᵢ|            ← Percentage error
```

---

## 5. Unsupervised Learning

### Clustering

#### K-Means
```
Algorithm:
1. Initialize K centroids randomly
2. Assign each point to nearest centroid
3. Recalculate centroids as mean of assigned points
4. Repeat 2-3 until convergence

Objective: Minimize within-cluster sum of squares (WCSS)
WCSS = Σ Σ ||xᵢ - μₖ||²
```
- Choose K: **Elbow method** (plot WCSS vs K), **Silhouette score**
- Sensitive to: outliers, initial centroids (use k-means++ initialization), non-spherical clusters
- **Real use cases:** Customer segmentation, document clustering, image compression

#### DBSCAN (Density-Based)
- Groups **dense regions** of points; marks outliers as noise
- **ε (eps)**: radius to search for neighbors
- **minPts**: minimum points to form a dense region
- **Core point**: has ≥ minPts within ε
- **Border point**: within ε of core point, but has < minPts itself
- **Noise**: neither core nor border
- Finds **arbitrary shapes**, handles outliers naturally
- No need to specify K
- Struggles with varying densities

#### Hierarchical Clustering
- **Agglomerative** (bottom-up): Each point starts as cluster; merge closest
- **Divisive** (top-down): All in one cluster; recursively split
- Linkage methods: single, complete, average, Ward (minimizes variance)
- Result: **Dendrogram** — cut at desired level for K clusters
- O(n²) — slow for large datasets

#### Gaussian Mixture Models (GMM)
- Probabilistic model: assumes data from K Gaussian distributions
- Uses **EM algorithm**: E-step (assign probabilities) → M-step (update params)
- "Soft" clustering — points have probability of belonging to each cluster
- More flexible than K-Means (elliptical clusters)

### Dimensionality Reduction

#### PCA (Principal Component Analysis)
- Projects data onto directions of **maximum variance**
- Steps: Standardize → Covariance matrix → Eigenvectors/values → Select top components
- **PC1** explains most variance, PC2 orthogonal to PC1, etc.
- **Scree plot**: plot explained variance per component
- **Use cases:** Visualization (2D/3D), noise reduction, speed up training, multicollinearity removal

#### t-SNE
- Non-linear dimensionality reduction for **visualization**
- Converts distances to probabilities; minimizes KL divergence
- Preserves **local structure** (neighbors in high-dim stay neighbors)
- Not suitable for new data or feature extraction (only visualization)
- **Perplexity** hyperparameter: balances local vs global structure

#### UMAP
- Faster than t-SNE, better preserves global structure
- Used for high-dimensional data visualization and feature extraction
- Works well for downstream clustering

---

## 6. Model Evaluation & Validation

```python
# Train/Validation/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# K-Fold Cross Validation
from sklearn.model_selection import KFold, cross_val_score
scores = cross_val_score(model, X, y, cv=5, scoring='accuracy')
print(f"CV Accuracy: {scores.mean():.3f} ± {scores.std():.3f}")

# Stratified K-Fold (preserves class distribution)
from sklearn.model_selection import StratifiedKFold
```

### Bias-Variance Tradeoff

```
Total Error = Bias² + Variance + Irreducible Noise

High Bias   → Underfitting → Model too simple
High Variance → Overfitting → Model too complex
Goal: find sweet spot
```

### Overfitting Solutions
- More training data
- Regularization (L1, L2, Dropout)
- Cross-validation
- Simpler model / fewer features
- Early stopping (neural networks)
- Ensemble methods

---

## 7. Feature Engineering

```python
# Scaling (IMPORTANT for distance-based models: KNN, SVM, Neural Networks)
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler

# StandardScaler: (x - mean) / std → mean=0, std=1
# MinMaxScaler: (x - min) / (max - min) → [0, 1]
# RobustScaler: (x - median) / IQR → robust to outliers

# Encoding Categorical Variables
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
# Label Encoding: Good for ordinal (small < medium < large)
# One-Hot Encoding: Good for nominal (no order); creates dummy variables
# Target Encoding: Replace category with mean target value

# Feature Selection
from sklearn.feature_selection import SelectKBest, f_classif, mutual_info_classif, RFE

# Handling Missing Values
from sklearn.impute import SimpleImputer, KNNImputer
# SimpleImputer: mean/median/mode/constant
# KNNImputer: fill with weighted average of K nearest neighbors

# Feature Interactions
X['a_times_b'] = X['a'] * X['b']
X['a_squared'] = X['a'] ** 2
```

---

## 8. Neural Networks & Deep Learning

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

## 9. Hyperparameter Tuning

```python
# Grid Search
from sklearn.model_selection import GridSearchCV
param_grid = {'n_estimators': [100, 200], 'max_depth': [5, 10, None]}
grid_search = GridSearchCV(RandomForestClassifier(), param_grid, cv=5)
grid_search.fit(X_train, y_train)
print(grid_search.best_params_)

# Randomized Search (faster for large spaces)
from sklearn.model_selection import RandomizedSearchCV

# Bayesian Optimization (most efficient)
# Libraries: Optuna, Hyperopt, Ray Tune
import optuna
def objective(trial):
    lr = trial.suggest_float('lr', 1e-5, 1e-1, log=True)
    n_estimators = trial.suggest_int('n_estimators', 50, 500)
    model = RandomForestClassifier(n_estimators=n_estimators)
    return cross_val_score(model, X, y, cv=5).mean()

study = optuna.create_study(direction='maximize')
study.optimize(objective, n_trials=100)
```

---

## 10. ML Pipeline & Real-World Concepts

### ML Project Lifecycle
1. **Problem definition** — regression/classification? success metric?
2. **Data collection** — APIs, databases, web scraping
3. **EDA** — distributions, correlations, missing values, outliers
4. **Feature engineering** — scaling, encoding, selection, creation
5. **Model selection & training** — baseline → more complex
6. **Evaluation** — cross-validation, test set
7. **Hyperparameter tuning** — GridSearch, Optuna
8. **Deployment** — REST API, batch inference, streaming
9. **Monitoring** — data drift, model drift, performance degradation

### Data Imbalance Strategies
```
SMOTE (Synthetic Minority Oversampling): Generates synthetic minority samples
Undersampling: Reduce majority class
Class weights: model.fit(class_weight='balanced')
Threshold tuning: Lower probability threshold for minority class
Different metrics: Use F1, AUC instead of accuracy
```

### Feature Importance
```python
# Random Forest
importances = rf.feature_importances_

# Permutation Importance (model-agnostic)
from sklearn.inspection import permutation_importance

# SHAP (SHapley Additive exPlanations) — best explanation
import shap
explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X_test)
shap.summary_plot(shap_values, X_test)
```

---

## 11. Common Interview Questions

**Q: What's the difference between bagging and boosting?**
A: Bagging trains multiple models **in parallel** on bootstrapped data; reduces variance (Random Forest). Boosting trains **sequentially**, each correcting prior errors; reduces bias (XGBoost, AdaBoost).

**Q: Explain the bias-variance tradeoff.**
A: Bias = error from wrong assumptions (underfitting); Variance = sensitivity to training data (overfitting). Complex models → low bias, high variance. Simple models → high bias, low variance. Goal: minimize total error.

**Q: When would you use Random Forest vs XGBoost?**
A: Random Forest is faster to train, less hyperparameter tuning, handles high dimensions. XGBoost often has better accuracy, handles missing values, has built-in regularization. XGBoost usually wins on tabular data competitions.

**Q: Why is feature scaling important?**
A: Algorithms using distances (KNN, SVM) or gradient descent (neural nets, logistic regression) are sensitive to scale. Decision trees and Random Forests are NOT affected by scaling.

**Q: What is cross-validation and why use it?**
A: K-fold CV trains/tests on K different splits. Gives better estimate of generalization than a single train/test split. Stratified CV preserves class proportions.

**Q: Explain precision vs recall.**
A: Precision = among predicted positives, how many are correct. Recall = among actual positives, how many were found. Tradeoff: increasing threshold → higher precision, lower recall. Use F1 for balance; use recall when false negatives are costly (medical).

**Q: What is the curse of dimensionality?**
A: As dimensions increase, data becomes sparse. Distance metrics lose meaning. More data needed exponentially. Solution: dimensionality reduction (PCA), feature selection, regularization.
