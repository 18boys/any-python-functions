# 线性代数核心内容与公式汇总

## 1. 矩阵基础

### 基本概念
*   **矩阵 (Matrix)**: 由 $m \times n$ 个数排成的 $m$ 行 $n$ 列的数表，记作 $\mathbf{A}_{m \times n}$。
*   **方阵 (Square Matrix)**: 行数和列数相等的矩阵 ($m = n$)。
*   **单位矩阵 (Identity Matrix)**: 主对角线元素为 1，其余为 0 的方阵，记作 $\mathbf{I}$ 或 $\mathbf{E}$。
    $$
    \mathbf{I} = \begin{bmatrix}
    1 & 0 & \cdots & 0 \\
    0 & 1 & \cdots & 0 \\
    \vdots & \vdots & \ddots & \vdots \\
    0 & 0 & \cdots & 1
    \end{bmatrix}
    $$
*   **转置矩阵 (Transpose)**: 将矩阵 $\mathbf{A}$ 的行列互换得到的矩阵，记作 $\mathbf{A}^T$。
    $$
    (\mathbf{A}^T)_{ij} = \mathbf{A}_{ji}
    $$
*   **逆矩阵 (Inverse Matrix)**: 对于方阵 $\mathbf{A}$，若存在方阵 $\mathbf{B}$ 使得 $\mathbf{AB} = \mathbf{BA} = \mathbf{I}$，则 $\mathbf{B}$ 是 $\mathbf{A}$ 的逆矩阵，记作 $\mathbf{A}^{-1}$。
*   **迹 (Trace)**: 方阵主对角线元素之和，记作 $\mathrm{tr}(\mathbf{A})$。
    $$
    \mathrm{tr}(\mathbf{A}) = \sum_{i=1}^n a_{ii}
    $$

### 基本运算
*   **矩阵加法**: $\mathbf{C} = \mathbf{A} + \mathbf{B}$, $c_{ij} = a_{ij} + b_{ij}$ （要求 $\mathbf{A}$, $\mathbf{B}$ 同型）
*   **标量乘法**: $\mathbf{C} = k\mathbf{A}$, $c_{ij} = k \cdot a_{ij}$
*   **矩阵乘法**: $\mathbf{C}_{m \times p} = \mathbf{A}_{m \times n} \cdot \mathbf{B}_{n \times p}$, $c_{ij} = \sum_{k=1}^n a_{ik}b_{kj}$
    *   **不满足交换律**: $\mathbf{AB} \neq \mathbf{BA}$ (通常情况)
    *   **满足结合律**: $(\mathbf{AB})\mathbf{C} = \mathbf{A}(\mathbf{BC})$
    *   **满足分配律**: $\mathbf{A}(\mathbf{B}+\mathbf{C}) = \mathbf{AB} + \mathbf{AC}$, $(\mathbf{A}+\mathbf{B})\mathbf{C} = \mathbf{AC} + \mathbf{BC}$
*   **方阵的幂**: $\mathbf{A}^k = \underbrace{\mathbf{A} \cdot \mathbf{A} \cdots \mathbf{A}}_{k\text{个}}$

---

## 2. 行列式

### 基本概念
*   **行列式 (Determinant)**: 一个与方阵 $\mathbf{A}$ 对应的标量值，记作 $\det(\mathbf{A})$ 或 $|\mathbf{A}|$。

### 计算公式
*   **二阶行列式**: 
    $$
    |\mathbf{A}| = \begin{vmatrix}
    a & b \\
    c & d
    \end{vmatrix} = ad - bc
    $$
*   **三阶行列式 (对角线法则)**:
    $$
    \begin{vmatrix}
    a_{11} & a_{12} & a_{13} \\
    a_{21} & a_{22} & a_{23} \\
    a_{31} & a_{32} & a_{33}
    \end{vmatrix} = a_{11}a_{22}a_{33} + a_{12}a_{23}a_{31} + a_{13}a_{21}a_{32} - a_{13}a_{22}a_{31} - a_{12}a_{21}a_{33} - a_{11}a_{23}a_{32}
    $$
*   **$n$ 阶行列式 (按行/列展开)**:
    $$
    |\mathbf{A}| = \sum_{j=1}^n a_{ij}A_{ij} \quad (i=1,2,...,n) \quad \text{或} \quad |\mathbf{A}| = \sum_{i=1}^n a_{ij}A_{ij} \quad (j=1,2,...,n)
    $$
    *   $A_{ij} = (-1)^{i+j}M_{ij}$ 称为代数余子式 (Cofactor)
    *   $M_{ij}$ 称为余子式 (Minor)，是原行列式划去第 $i$ 行第 $j$ 列后剩下的元素构成的 $n-1$ 阶行列式。

### 主要性质
*   $|\mathbf{A}^T| = |\mathbf{A}|$
*   互换两行（列），行列式变号。
*   行列式某行（列）的公因子可以提到行列式外面。
*   若有两行（列）相同或成比例，则 $|\mathbf{A}| = 0$。
*   $|\mathbf{AB}| = |\mathbf{A}||\mathbf{B}|$
*   $|\mathbf{A}^{-1}| = \frac{1}{|\mathbf{A}|}$
*   **克莱姆法则 (Cramer's Rule)**: 用于解线性方程组 $\mathbf{Ax} = \mathbf{b}$ ($\mathbf{A}$ 可逆)。
    $$
    x_j = \frac{|\mathbf{A}_j(\mathbf{b})|}{|\mathbf{A}|} \quad (j=1,2,...,n)
    $$
    其中 $\mathbf{A}_j(\mathbf{b})$ 是将 $\mathbf{A}$ 的第 $j$ 列替换为向量 $\mathbf{b}$ 后得到的矩阵。

---

## 3. 向量与向量空间

### 基本概念
*   **向量 (Vector)**: 有序的数值列表，可视为 $n \times 1$ 列矩阵。
*   **线性组合 (Linear Combination)**: $\mathbf{y} = c_1\mathbf{v_1} + c_2\mathbf{v_2} + \cdots + c_p\mathbf{v_p}$
*   **线性相关/无关 (Linear Dependence/Independence)**: 存在/不存在一组不全为零的标量使得 $c_1\mathbf{v_1} + c_2\mathbf{v_2} + \cdots + c_p\mathbf{v_p} = \mathbf{0}$。
*   **张成空间 (Span)**: 向量 $\mathbf{v_1}, \mathbf{v_2}, \ldots, \mathbf{v_p}$ 的所有线性组合构成的集合。
*   **基 (Basis)**: 张成空间 $V$ 的线性无关向量集。基中向量的个数称为维数 (Dimension)，记作 $\dim V$。
*   **秩 (Rank)**: 矩阵 $\mathbf{A}$ 的列向量张成的空间的维数，即列秩 (Column Rank)；行向量张成的空间的维数，即行秩 (Row Rank)。**行秩 = 列秩 = \mathrm{rank}(\mathbf{A})**。
    *   $\mathrm{rank}(\mathbf{A}) \leq \min(m, n)$
    *   $\mathrm{rank}(\mathbf{A}^T) = \mathrm{rank}(\mathbf{A})$
    *   $\mathrm{rank}(\mathbf{AB}) \leq \min(\mathrm{rank}(\mathbf{A}), \mathrm{rank}(\mathbf{B}))$
    *   **秩-零化度定理 (Rank-Nullity Theorem)**: $\mathrm{rank}(\mathbf{A}) + \mathrm{nullity}(\mathbf{A}) = n$ (对于 $\mathbf{A}_{m \times n}$，$\mathrm{nullity}(\mathbf{A})$ 是齐次方程 $\mathbf{Ax}=\mathbf{0}$ 解空间的维数)。

### 内积与正交
*   **点积/内积 (Dot Product/Inner Product)**: $\mathbf{u} \cdot \mathbf{v} = \mathbf{u}^T\mathbf{v} = \sum_{i=1}^n u_i v_i$
*   **向量长度/范数 (Length/Norm)**: $\|\mathbf{v}\| = \sqrt{\mathbf{v} \cdot \mathbf{v}} = \sqrt{\sum_{i=1}^n v_i^2}$
*   **单位向量 (Unit Vector)**: 长度为 1 的向量，$\mathbf{u} = \frac{\mathbf{v}}{\|\mathbf{v}\|}$。
*   **正交 (Orthogonal)**: $\mathbf{u} \cdot \mathbf{v} = 0$
*   **正交基 (Orthogonal Basis)**: 基中向量两两正交。
*   **标准正交基 (Orthonormal Basis)**: 正交基中的每个向量都是单位向量（如 $\mathbb{R}^n$ 中的标准基）。
*   **正交矩阵 (Orthogonal Matrix)**: 方阵 $\mathbf{Q}$ 的列是标准正交的，满足 $\mathbf{Q}^T\mathbf{Q} = \mathbf{I}$ 且 $\mathbf{Q}^{-1} = \mathbf{Q}^T$。

---

## 4. 线性方程组

*   **一般形式**: $\mathbf{Ax} = \mathbf{b}$，其中 $\mathbf{A}$ 是 $m \times n$ 系数矩阵，$\mathbf{b}$ 是常数项向量。
*   **解的情况**:
    *   **无解**: $\mathrm{rank}(\mathbf{A}) < \mathrm{rank}([\mathbf{A} | \mathbf{b}])$ (增广矩阵的秩大于系数矩阵)
    *   **唯一解**: $\mathrm{rank}(\mathbf{A}) = \mathrm{rank}([\mathbf{A} | \mathbf{b}]) = n$
    *   **无穷多解**: $\mathrm{rank}(\mathbf{A}) = \mathrm{rank}([\mathbf{A} | \mathbf{b}]) < n$
*   **齐次方程组 $\mathbf{Ax} = \mathbf{0}$**:
    *   总有解（零解）。
    *   有非零解 $\iff \mathrm{rank}(\mathbf{A}) < n$。
    *   解空间是 $\mathbb{R}^n$ 的子空间，其维数为 $n - \mathrm{rank}(\mathbf{A})$。

---

## 5. 特征值与特征向量

### 基本概念
*   **定义**: 对于方阵 $\mathbf{A}$，若存在标量 $\lambda$ 和非零向量 $\mathbf{v}$ 满足 $\mathbf{Av} = \lambda\mathbf{v}$，则 $\lambda$ 是特征值 (Eigenvalue)，$\mathbf{v}$ 是对应的特征向量 (Eigenvector)。
*   **特征方程 (Characteristic Equation)**: $\det(\mathbf{A} - \lambda \mathbf{I}) = 0$
    *   解特征方程得到的根就是特征值。
    *   $(\mathbf{A} - \lambda \mathbf{I})$ 称为特征矩阵。
*   **特征多项式 (Characteristic Polynomial)**: $p(\lambda) = \det(\mathbf{A} - \lambda \mathbf{I})$
*   **谱 (Spectrum)**: 矩阵所有特征值的集合。

### 对角化
*   **可对角化 (Diagonalizable)**: 如果方阵 $\mathbf{A}$ 有 $n$ 个线性无关的特征向量，则 $\mathbf{A}$ 可被对角化。
    $$
    \mathbf{A} = \mathbf{PDP}^{-1}
    $$
    *   $\mathbf{D}$ 是对角矩阵，其对角线元素是 $\mathbf{A}$ 的特征值。
    *   $\mathbf{P}$ 的列向量是 $\mathbf{A}$ 的对应特征值的特征向量。
*   **应用**: 计算矩阵的幂 $\mathbf{A}^k = \mathbf{PD}^k\mathbf{P}^{-1}$。

---

## 6. 二次型

### 基本概念
*   **二次型 (Quadratic Form)**: 一个关于 $n$ 个变量的二次齐次多项式。
    $$
    Q(\mathbf{x}) = \mathbf{x}^T\mathbf{Ax} = \sum_{i=1}^n \sum_{j=1}^n a_{ij}x_ix_j \quad \text{（其中 $\mathbf{A}$ 是对称矩阵）}
    $$
*   **合同对角化**: 对于实对称矩阵 $\mathbf{A}$，总存在正交矩阵 $\mathbf{Q}$，使得 $\mathbf{Q}^T\mathbf{AQ} = \mathbf{\Lambda}$，其中 $\mathbf{\Lambda}$ 是对角矩阵（其对角线元素为 $\mathbf{A}$ 的特征值）。
    *   作变换 $\mathbf{x} = \mathbf{Qy}$，则二次型化为标准形:
    $$
    Q(\mathbf{x}) = \mathbf{y}^T\mathbf{\Lambda y} = \lambda_1y_1^2 + \lambda_2y_2^2 + \cdots + \lambda_ny_n^2
    $$

### 正定性
设 $\mathbf{A}$ 是 $n$ 阶实对称矩阵，二次型 $Q(\mathbf{x}) = \mathbf{x}^T\mathbf{Ax}$：
*   **正定 (Positive Definite)**: 对所有 $\mathbf{x} \neq \mathbf{0}$, $Q(\mathbf{x}) > 0$ $\iff$ $\mathbf{A}$ 的所有特征值 $> 0$。
*   **半正定 (Positive Semidefinite)**: 对所有 $\mathbf{x}$, $Q(\mathbf{x}) \geq 0$ $\iff$ $\mathbf{A}$ 的所有特征值 $\geq 0$。
*   **负定 (Negative Definite)**: 对所有 $\mathbf{x} \neq \mathbf{0}$, $Q(\mathbf{x}) < 0$ $\iff$ $\mathbf{A}$ 的所有特征值 $< 0$。
*   **不定 (Indefinite)**: $Q(\mathbf{x})$ 既有正值也有负值 $\iff$ $\mathbf{A}$ 的特征值既有正也有负。

---

## 7. 奇异值分解 (SVD)

*   **定义**: 对于任意 $m \times n$ 实矩阵 $\mathbf{A}$，都存在一个分解：
    $$
    \mathbf{A}_{m \times n} = \mathbf{U}_{m \times m} \mathbf{\Sigma}_{m \times n} \mathbf{V}^T_{n \times n}
    $$
*   $\mathbf{U}$: $m \times m$ 正交矩阵，列向量称为左奇异向量。
*   $\mathbf{\Sigma}$: $m \times n$ 对角矩阵，对角线元素 $\sigma_1 \geq \sigma_2 \geq \cdots \geq \sigma_r > 0$ 称为奇异值 ($r = \mathrm{rank}(\mathbf{A})$)。
*   $\mathbf{V}$: $n \times n$ 正交矩阵，列向量称为右奇异向量。
*   **与特征值的关系**: $\mathbf{A}^T\mathbf{A}$ 的特征值是 $\sigma_i^2$，其特征向量组成 $\mathbf{V}$ 的列；$\mathbf{AA}^T$ 的特征值是 $\sigma_i^2$，其特征向量组成 $\mathbf{U}$ 的列。