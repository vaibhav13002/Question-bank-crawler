# JEE Advanced 2019 Paper 2 · Maths

18 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2019/paper2/2019_2_English.pdf`


---

## Q1 · Matrices · OK · PDF page 23

Let

$P_1 = I = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix},\ P_2 = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix},\ P_3 = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix},$

$P_4 = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix},\ P_5 = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix},\ P_6 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{bmatrix}$

and $X = \sum_{k=1}^{6} P_k\begin{bmatrix} 2 & 1 & 3 \\ 1 & 0 & 2 \\ 3 & 2 & 1 \end{bmatrix}P_k^T$.

Where $P_k^T$ denotes the transpose of the matrix $P_k$. Then which of the following options is/are correct?

- **(A)** If $X\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \alpha\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$, then $\alpha = 30$ ✅
- **(B)** $X$ is a symmetric matrix ✅
- **(C)** The sum of diagonal entries of $X$ is 18 ✅
- **(D)** $X - 30I$ is an invertible matrix

**Answer:** A, B, C

**Solution:**

Clearly $P_1 = P_1^T = P_1^{-1}$, $P_2 = P_2^T = P_2^{-1}$, $\ldots$, $P_6 = P_6^T = P_6^{-1}$

and $A^T = A$, where $A = \begin{bmatrix} 2 & 1 & 3 \\ 1 & 0 & 2 \\ 3 & 2 & 1 \end{bmatrix}$

Using formula $(A + B)^T = A^T + B^T$

$X^T = \left(P_1AP_1^T + \cdots + P_6AP_6^T\right)^T = P_1A^TP_1^T + \cdots + P_6A^TP_6^T = X \Rightarrow X$ is symmetric.

Let $B = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$

$XB = P_1AP_1^TB + P_2AP_2^TB + \cdots + P_6AP_6^TB = P_1AB + P_2AB + \cdots + P_6AB$

$XB = (P_1 + P_2 + \cdots + P_6)\begin{bmatrix} 6 \\ 3 \\ 6 \end{bmatrix} = \begin{bmatrix} 6 \times 2 + 3 \times 2 + 6 \times 2 \\ 6 \times 2 + 3 \times 2 + 6 \times 2 \\ 6 \times 2 + 3 \times 2 + 6 \times 2 \end{bmatrix} = \begin{bmatrix} 30 \\ 30 \\ 30 \end{bmatrix} = 30B \Rightarrow \alpha = 30$

since $X\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = 30\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$

$\Rightarrow (X - 30I)B = 0$ has a non trivial solution $B = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} \Rightarrow |X - 30I| = 0$

$X = P_1AP_1^T + \cdots + P_6AP_6^T$

$\text{trace}(X) = \text{tr}(P_1AP_1^T) + \cdots + \text{tr}(P_6AP_6^T) = (2 + 0 + 1) + \cdots + (2 + 0 + 1) = 3 \times 6 = 18$


---

## Q2 · Matrices · OK · PDF page 24

Let $x \in R$ and let

$P = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 2 & 2 \\ 0 & 0 & 3 \end{bmatrix},\ Q = \begin{bmatrix} 2 & x & x \\ 0 & 4 & 0 \\ x & x & 6 \end{bmatrix}$ and $R = PQP^{-1}$.

Then which of the following is/are correct

- **(A)** There exists a real number $x$ such that $PQ = QP$
- **(B)** $\det R = \det\begin{bmatrix} 2 & x & x \\ 0 & 4 & 0 \\ x & x & 5 \end{bmatrix} + 8$, for all $x \in R$ ✅
- **(C)** For $x = 0$, if $R\begin{bmatrix} 1 \\ a \\ b \end{bmatrix} = 6\begin{bmatrix} 1 \\ a \\ b \end{bmatrix}$, then $a + b = 5$ ✅
- **(D)** For $x = 1$, there exists a unit vector $\alpha\hat{i} + \beta\hat{j} + \gamma\hat{k}$ for which $R\begin{bmatrix} \alpha \\ \beta \\ \gamma \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}$

**Answer:** B, C

**Solution:**

$\det R = \det P \times \det Q \times \det(P^{-1})$

$\Rightarrow \det R = \det Q = 4(12 - x^2) = 48 - 4x^2$

Now $\begin{vmatrix} 2 & x & x \\ 0 & 4 & 0 \\ x & x & 5 \end{vmatrix} = 4(10 - x^2) = 40 - 4x^2$

$\Rightarrow \det R = \det\begin{pmatrix} 2 & x & x \\ 0 & 4 & 0 \\ x & x & 5 \end{pmatrix} + 8\ \ \forall x \in R$

At $x = 1$, $\det Q = 48 - 4 = 44 = \det R$. Because $\det R \ne 0$, $R\begin{bmatrix} \alpha \\ \beta \\ \gamma \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix} \Rightarrow \alpha = \beta = \gamma = 0$. So $\alpha\hat{i} + \beta\hat{j} + \gamma\hat{k}$ is not a unit vector.

$P = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 2 & 2 \\ 0 & 0 & 3 \end{bmatrix},\ Q(x = 0) = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 6 \end{bmatrix}$

$R = PQP^{-1} = \begin{bmatrix} 2 & 4 & 6 \\ 0 & 8 & 12 \\ 0 & 0 & 18 \end{bmatrix}\frac{1}{6}\begin{bmatrix} 6 & -3 & 0 \\ 0 & 3 & -2 \\ 0 & 0 & 2 \end{bmatrix} = \frac{1}{6}\begin{bmatrix} 12 & 6 & 4 \\ 0 & 24 & 8 \\ 0 & 0 & 36 \end{bmatrix}$

$R = \begin{bmatrix} 2 & 1 & 2/3 \\ 0 & 4 & 4/3 \\ 0 & 0 & 6 \end{bmatrix}$

$(R - 6I)\begin{pmatrix} 1 \\ a \\ b \end{pmatrix} = \begin{bmatrix} -4 & 1 & 2/3 \\ 0 & -2 & 4/3 \\ 0 & 0 & 0 \end{bmatrix}\begin{pmatrix} 1 \\ a \\ b \end{pmatrix}$

$-4 + a + \frac{2b}{3} = 0$

$-2a + \frac{4}{3}b = 0$

$-8 + \frac{8}{3}b = 0 \Rightarrow b = 3$

$a = 2$

$PQ = QP \Rightarrow a_{12}$ for both are same

$\Rightarrow x + 4 + x = 2 + 2x + 0 \Rightarrow x \in \phi \Rightarrow$ No value exists


---

## Q3 · Trigonometric Functions · OK · PDF page 24

For non-negative integers $n$, let

$f(n) = \dfrac{\sum_{k=0}^{n} \sin\left(\frac{k+1}{n+2}\pi\right)\sin\left(\frac{k+2}{n+2}\pi\right)}{\sum_{k=0}^{n} \sin^2\left(\frac{k+1}{n+2}\pi\right)}$

Assuming $\cos^{-1}x$ takes values in $[0, \pi]$, which of the following options is/are correct?

- **(A)** $f(4) = \frac{\sqrt{3}}{2}$ ✅
- **(B)** $\lim_{n \to \infty} f(n) = \frac{1}{2}$
- **(C)** If $\alpha = \tan(\cos^{-1}f(6))$, then $\alpha^2 + 2\alpha - 1 = 0$ ✅
- **(D)** $\sin(7\cos^{-1}f(5)) = 0$ ✅

**Answer:** A, C, D

**Solution:**

$f(n) = \dfrac{\sum_{k=0}^{n}\left(\cos\frac{\pi}{n+2} - \cos\left(\frac{2k+3}{n+2}\right)\pi\right)}{\sum_{k=0}^{n} 2\sin^2\left(\frac{k+1}{n+2}\right)\pi}$

$= \dfrac{(n+1)\cos\frac{\pi}{n+2} - \dfrac{\cos\left(\frac{n+3}{n+2}\right)\pi\,\sin\left(\frac{n+1}{n+2}\right)\pi}{\sin\frac{\pi}{n+2}}}{(n+1) - \dfrac{\cos\pi\,\sin\left(\frac{n+1}{n+2}\right)\pi}{\sin\frac{\pi}{n+2}}}$

$= \dfrac{(n+1)\cos\frac{\pi}{n+2} - \cos\left(\frac{n+3}{n+2}\right)\pi}{(n+1) + 1} = \dfrac{(n+1)\cos\frac{\pi}{n+2} + \cos\frac{\pi}{n+2}}{n+2} = \cos\left(\frac{\pi}{n+2}\right)$

(A) $f(4) = \cos\frac{\pi}{6} = \frac{\sqrt{3}}{2}$, correct

(C) $\alpha = \tan(\cos^{-1}f(6)) = \tan\left|\cos^{-1}\left(\cos\frac{\pi}{8}\right)\right| = \tan\frac{\pi}{8}$

$\tan\frac{\pi}{4} = \frac{2\tan\frac{\pi}{8}}{1 - \tan^2\frac{\pi}{8}} \Rightarrow 1 = \frac{2\alpha}{1 - \alpha^2} \Rightarrow \alpha^2 + 2\alpha - 1 = 0$, correct

(D) $\sin(7\cos^{-1}f(5)) = \sin\left(7\cos^{-1}\left(\cos\frac{\pi}{7}\right)\right) = \sin\pi = 0$, correct

(B) $\lim_{n \to \infty} f(n) = \cos\left(\frac{\pi}{n+2}\right) = 1$, incorrect


---

## Q4 · Continuity and Differentiability · OK · PDF page 25

Let $f : R \to R$ be a function. We say that $f$ has

PROPERTY 1 if $\lim_{h \to 0}\dfrac{f(h) - f(0)}{\sqrt{|h|}}$ exist and is finite and

PROPERTY 2 if $\lim_{h \to 0}\dfrac{f(h) - f(0)}{h^2}$ exist and is finite.

Then which of the following options is/are correct?

- **(A)** $f(x) = |x|$ has PROPERTY 1 ✅
- **(B)** $f(x) = x^{2/3}$ has PROPERTY 1 ✅
- **(C)** $f(x) = x|x|$ has PROPERTY 2
- **(D)** $f(x) = \sin x$ has PROPERTY 2

**Answer:** A, B

**Solution:**

(B) $\lim_{h \to 0}\dfrac{h^{2/3} - 0}{\sqrt{|h|}} = 0$

(D) $\lim_{h \to 0}\dfrac{\sin h - 0}{h^2}$ does not exist

(A) $\lim_{h \to 0}\dfrac{|h| - 0}{\sqrt{|h|}} = 0$

(C) $f(x) = x|x| \Rightarrow \lim_{h \to 0}\dfrac{f(h) - f(0)}{h^2} = \lim_{h \to 0}\dfrac{h|h| - 0}{h^2}$ does not exist


---

## Q5 · Application of Derivatives · OK · PDF page 25

Let $f(x) = \dfrac{\sin\pi x}{x^2},\ x \gt 0$.

Let $x_1 \lt x_2 \lt x_3 \lt \cdots \lt x_n \lt \cdots$ be all points of local maximum of $f$ and $y_1 \lt y_2 \lt y_3 \lt \cdots \lt y_n \lt \cdots$ be all the points of local minimum of $f$.

Then which of the following options is/are correct?

- **(A)** $x_1 \lt y_1$
- **(B)** $x_{n+1} - x_n \gt 2$ for every $n$ ✅
- **(C)** $x_n \in \left(2n, 2n + \frac{1}{2}\right)$ for every $n$ ✅
- **(D)** $|x_n - y_n| \gt 1$ for every $n$ ✅

**Answer:** B, C, D

**Solution:**

$f'(x) = \dfrac{2x\cos\pi x\left(\frac{\pi x}{2} - \tan\pi x\right)}{x^4}$

<img src="images/jeeadv-2019-p2-mat-q5/1.png" alt="graph of tan of pi x against the line y = pi x over 2 for x from 0 to 5/2, and the sign line of f'(x) with minima at y1, y2 and maxima at x1, x2">


---

## Q6 · Integrals · OK · PDF page 25

For $a \in R,\ |a| \gt 1$, let

$\lim_{n \to \infty}\left(\dfrac{1 + \sqrt[3]{2} + \cdots + \sqrt[3]{n}}{n^{7/3}\left(\frac{1}{(na+1)^2} + \frac{1}{(na+2)^2} + \cdots + \frac{1}{(na+n)^2}\right)}\right) = 54$. Then possible value(s) of $a$ is/are $-$

- **(A)** $-9$ ✅
- **(B)** $-6$
- **(C)** 7
- **(D)** 8 ✅

**Answer:** A, D

**Solution:**

$\lim_{n \to \infty}\dfrac{\frac{1}{n}\sum_{r=1}^{n}\left(\frac{r}{n}\right)^{1/3}}{\frac{1}{n}\left(\frac{n^2}{(na+1)^2} + \frac{n^2}{(na+2)^2} + \cdots + \frac{n^2}{(na+n)^2}\right)} =$

$\dfrac{\int_0^1 x^{1/3}\,dx}{\int_0^1 \frac{dx}{(a+x)^2}} = \dfrac{\left[\frac{3}{4}x^{4/3}\right]_0^1}{\left[-\frac{1}{a+x}\right]_0^1} = \dfrac{\frac{3}{4}}{\frac{1}{a} - \frac{1}{a+1}} = 54$

$\Rightarrow \frac{1}{a} - \frac{1}{a+1} = \frac{3}{4 \times 54} \Rightarrow \frac{1}{a(a+1)} = \frac{1}{72}$

$a = 8$ or $a = -9$


---

## Q7 · Application of Derivatives · OK · PDF page 26

Let $f : R \to R$ be given by $f(x) = (x-1)(x-2)(x-5)$. Define $F(x) = \int_0^x f(t)\,dt,\ x \gt 0$. Then which of the following options is/are correct?

- **(A)** $F$ has a local minimum at $x = 1$ ✅
- **(B)** $F$ has a local maximum at $x = 2$ ✅
- **(C)** $F$ has two local maxima and one local minimum in $(0, \infty)$
- **(D)** $F(x) \ne 0$ for all $x \in (0, 5)$ ✅

**Answer:** A, B, D

**Solution:**

$f(x) = (x-1)(x-2)(x-5)$

$F(x) = \int_0^x f(t)\,dt$. As $F(1)$ is negative and $F(2)$ is also negative, $F(x)$ cannot be zero for $x \in (0, 5)$. So option (D) is correct.

$\therefore F'(x) = f(x) = (x-1)(x-2)(x-5)$

<img src="images/jeeadv-2019-p2-mat-q7/1.png" alt="number line of the sign of F'(x): negative before 1, positive between 1 and 2, negative between 2 and 5, positive after 5">

$\Rightarrow F(x)$ has two local minima points at $x = 1$ and $x = 5$; $F(x)$ has one local maxima point at $x = 2$.


---

## Q8 · Three Dimensional Geometry · OK · PDF page 26

Three lines

$L_1 : \vec{r} = \lambda\hat{i},\ \lambda \in R$

$L_2 : \vec{r} = \hat{k} + \mu\hat{j},\ \mu \in R$ and

$L_3 : \vec{r} = \hat{i} + \hat{j} + \nu\hat{k},\ \nu \in R$

are given. For which point(s) $Q$ on $L_2$ can we find a point $P$ on $L_1$ and a point $R$ on $L_3$ so that $P, Q$ and $R$ are collinear?

- **(A)** $\hat{k} - \frac{1}{2}\hat{j}$ ✅
- **(B)** $\hat{k}$
- **(C)** $\hat{k} + \frac{1}{2}\hat{j}$ ✅
- **(D)** $\hat{k} + \hat{j}$

**Answer:** A, C

**Solution:**

$P(\lambda, 0, 0)$, $Q(0, \mu, 1)$, $R(1, 1, \gamma)$

$\overrightarrow{PQ} = k\overrightarrow{PR} \Rightarrow \frac{\lambda}{\lambda - 1} = \frac{-\mu}{-1} = \frac{-1}{-\gamma}$

$\Rightarrow 1 + \frac{1}{\lambda - 1} = \mu = \frac{1}{\gamma}\ \Rightarrow \mu$ cannot take value of 1 and 0


---

## Q9 · Binomial Theorem · OK · PDF page 27

Suppose

$\det\begin{bmatrix} \sum_{k=0}^{n} k & \sum_{k=0}^{n} {}^nC_k k^2 \\ \sum_{k=0}^{n} {}^nC_k k & \sum_{k=0}^{n} {}^nC_k 3^k \end{bmatrix} = 0$

holds for some positive integer $n$. Then $\sum_{k=0}^{n}\dfrac{{}^nC_k}{k+1}$ equals \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 6.2 (± 0)

**Solution:**

$\begin{vmatrix} \frac{n(n+1)}{2} & n2^{n-1} + n(n-1)2^{n-2} \\ n2^{n-1} & 4^n \end{vmatrix} = 0$

$\frac{n(n+1)}{2} - \frac{n^2}{4} - \frac{n^2(n-1)}{8} = 0$

$n = 0$ or $4(n+1) - 2n - n(n-1) = 0$

$4n + 4 - 2n - n^2 + n = 0$

$3n - n^2 + 4 = 0 \Rightarrow n^2 - 3n - 4 = 0$

$(n-4)(n+1) = 0$

$n = 4$

$\sum_{r=0}^{4}\dfrac{{}^4C_r}{r+1} = \sum_{r=0}^{4}\dfrac{{}^5C_{r+1}}{5} = \dfrac{2^5 - 1}{5} = \dfrac{31}{5} = 6.20$


---

## Q10 · Permutations and Combinations · OK · PDF page 27

Five persons A, B, C, D and E are seated in a circular arrangement. If each of them is given a hat of one of the three colours red, blue and green, then the numbers of ways of distributing the hats such that the person seated in adjacent seats get different coloured hats is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 30 (± 0)

**Solution:**

Maximum number of hats used of same colour are 2. They can not be 3 otherwise at least 2 hats of same colour are consecutive.

Now, let hats used are R, R, G, G, B (which can be selected in 3 ways. It can be RGGBB or RRGBB also).

Now, numbers of ways of distributing blue hat (single one) in 5 person equal to 5. Let blue hat goes to person A.

<img src="images/jeeadv-2019-p2-mat-q10/1.png" alt="five persons A, B, C, D, E seated round a circle, with A holding the blue hat">

Now either position B and D are filled by green hats and C and E are filled by red hats, or B and D are filled by red hats and C and E are filled by green hats $\Rightarrow$ 2 ways are possible.

Hence total number of ways $= 3 \times 5 \times 2 = 30$ ways


---

## Q11 · Probability · OK · PDF page 27

Let $|X|$ denote the number of elements in a set $X$. Let $S = \{1, 2, 3, 4, 5, 6\}$ be a sample space, where each element is equally likely to occur. If $A$ and $B$ are independent events associated with $S$, then the number of ordered pairs $(A, B)$ such that $1 \le |B| \lt |A|$ equals \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 422 (± 0)

**Solution:**

$A$ and $B$ are independent events

$P(A)P(B) = P(A \cap B) \Rightarrow \dfrac{a}{6} \times \dfrac{b}{6} = \dfrac{c}{6} \Rightarrow ab = 6c$

$|A| = a,\ |B| = b,\ |A \cap B| = c$

$(a, b, c) = (3, 2, 1)$ so ${}^6C_1\,{}^5C_2\,{}^3C_1 = 180$

$= (4, 3, 2)$ so ${}^6C_2\,{}^4C_2\,{}^2C_1 = 180$

$= (6, 1, 1)$ so ${}^6C_1 = 6$

$= (6, 2, 2)$ so ${}^6C_2 = 15$

$= (6, 3, 3)$ so ${}^6C_3 = 20$

$= (6, 4, 4)$ so ${}^6C_4 = 15$

$= (6, 5, 5)$ so ${}^6C_5 = 6$

Total $= 360 + 62 = 422$


---

## Q12 · Inverse Trigonometric Functions · OK · PDF page 28

The value of

$\sec^{-1}\left(\dfrac{1}{4}\sum_{k=0}^{10}\sec\left(\dfrac{7\pi}{12} + \dfrac{k\pi}{2}\right)\sec\left(\dfrac{7\pi}{12} + \dfrac{(k+1)\pi}{2}\right)\right)$ in the interval $\left[-\frac{\pi}{4}, \frac{3\pi}{4}\right]$ equals \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 0 (± 0)

**Solution:**

Evaluate $\sec^{-1}\left[\dfrac{1}{4}\sum_{k=0}^{10}\sec\left(\dfrac{7\pi}{12} + \dfrac{k\pi}{2}\right)\sec\left(\dfrac{7\pi}{12} + (k+1)\dfrac{\pi}{2}\right)\right]$

Given $\exp = \sec^{-1}\left[-\dfrac{1}{4}\sum_{k=0}^{10}\sec\left(\dfrac{7\pi}{12} + \dfrac{k\pi}{2}\right)\operatorname{cosec}\left(\dfrac{7\pi}{12} + \dfrac{k\pi}{2}\right)\right]$

$= \sec^{-1}\left[-\dfrac{1}{4}\sum_{k=0}^{10}\dfrac{2}{\sin\left(\frac{7\pi}{6} + k\pi\right)}\right] = \sec^{-1}\left[-\dfrac{1}{2}\sum_{k=0}^{10}\dfrac{1}{(-1)^{k+1}\sin\frac{\pi}{6}}\right]$

$= \sec^{-1}\left(-\sum_{k=0}^{10}\dfrac{1}{(-1)^{k+1}}\right) = \sec^{-1}(1) = 0$


---

## Q13 · Integrals · OK · PDF page 28

The value of the integral

$\displaystyle\int_0^{\pi/2}\dfrac{3\sqrt{\cos\theta}}{(\sqrt{\cos\theta} + \sqrt{\sin\theta})^5}\,d\theta$

equals \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 0.5 (± 0)

**Solution:**

$I = 3\displaystyle\int_0^{\pi/2}\dfrac{\sqrt{\cos\theta}\,d\theta}{(\sqrt{\sin\theta} + \sqrt{\cos\theta})^5} = 3\int_0^{\pi/2}\dfrac{\sqrt{\sin\theta}\,d\theta}{(\sqrt{\cos\theta} + \sqrt{\sin\theta})^5}$

$\Rightarrow 2I = 3\displaystyle\int_0^{\pi/2}\dfrac{d\theta}{(\sqrt{\sin\theta} + \sqrt{\cos\theta})^4}$

$\dfrac{2I}{3} = \displaystyle\int_0^{\pi/2}\dfrac{\sec^2\theta\,d\theta}{(\sqrt{\tan\theta} + 1)^4}$

let $\tan\theta = t^2 \Rightarrow \sec^2\theta\,d\theta = 2t\,dt$

$\Rightarrow \dfrac{2I}{3} = \displaystyle\int_0^{\infty}\dfrac{2t\,dt}{(t+1)^4} \Rightarrow \dfrac{I}{3} = \int_0^{\infty}\left[\dfrac{1}{(t+1)^3} - \dfrac{1}{(t+1)^4}\right]dt$

$\Rightarrow I = \left|\dfrac{-3}{2(t+1)^2} + \dfrac{1}{(t+1)^3}\right|_0^{\infty} = \dfrac{3}{2} - 1 = \dfrac{1}{2}$


---

## Q14 · Vector Algebra · OK · PDF page 28

Let $\vec{a} = 2\hat{i} + \hat{j} - \hat{k}$ and $\vec{b} = \hat{i} + 2\hat{j} + \hat{k}$ be two vectors. Consider a vector $\vec{c} = \alpha\vec{a} + \beta\vec{b},\ \alpha, \beta \in R$. If the projection of $\vec{c}$ on the vector $(\vec{a} + \vec{b})$ is $3\sqrt{2}$, then the minimum value of $(\vec{c} - (\vec{a} \times \vec{b})) \cdot \vec{c}$ equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 18 (± 0)

**Solution:**

$\vec{c} = \alpha(2\hat{i} + \hat{j} - \hat{k}) + \beta(\hat{i} + 2\hat{j} + \hat{k})$

$\Rightarrow \vec{c} = (2\alpha + \beta)\hat{i} + (\alpha + 2\beta)\hat{j} + (\beta - \alpha)\hat{k}$

$\dfrac{\vec{c} \cdot (\vec{a} + \vec{b})}{|\vec{a} + \vec{b}|} = 3\sqrt{2} \Rightarrow 9(\alpha + \beta) = 18 \Rightarrow \alpha + \beta = 2$

$(\vec{c} - \vec{a} \times \vec{b}) \cdot \vec{c} = (\alpha\vec{a} + \beta\vec{b} - \vec{a} \times \vec{b}) \cdot (\alpha\vec{a} + \beta\vec{b}) = 6\alpha^2 + 6\alpha\beta + 6\beta^2 = 6[\alpha^2 + \alpha(2 - \alpha) + (2 - \alpha)^2]$

$= 6(\alpha^2 - 2\alpha + 4) =$ min value 18


---

## Q15 · Trigonometric Functions · OK · PDF page 30

Let $f(x) = \sin(\pi\cos x)$ and $g(x) = \cos(2\pi\sin x)$ be two functions defined for $x \gt 0$. Define the following sets whose elements are written in increasing order

$X = \{x : f(x) = 0\},\ Y = \{x : f'(x) = 0\}$

$Z = \{x : g(x) = 0\},\ W = \{x : g'(x) = 0\}$

List-I contains sets X, Y, Z and W. List-II contains some information regarding these sets.

List-I

(I) X

(II) Y

(III) Z

(IV) W

List-II

(P) $\supseteq \left\{\frac{\pi}{2}, \frac{3\pi}{2}, 4\pi, 7\pi\right\}$

(Q) an arithmetic progression

(R) NOT an arithmetic progression

(S) $\supseteq \left\{\frac{\pi}{6}, \frac{7\pi}{6}, \frac{13\pi}{6}\right\}$

(T) $\supseteq \left\{\frac{\pi}{3}, \frac{2\pi}{3}, \pi\right\}$

(U) $\supseteq \left\{\frac{\pi}{6}, \frac{3\pi}{4}\right\}$

Which of the following is the only CORRECT combination?

- **(A)** (I) $\to$ (P), (R)
- **(B)** (II) $\to$ (Q), (T) ✅
- **(C)** (I) $\to$ (Q), (U)
- **(D)** (II) $\to$ (R), (S)

**Answer:** B

**Solution:**

$f(x) = 0 \Rightarrow \sin(\pi\cos x) = 0$

$\Rightarrow \pi\cos x = n\pi \Rightarrow \cos x = n$

$\Rightarrow \cos x = -1, 0, 1 \Rightarrow X = \{n\pi, (2n+1)\frac{\pi}{2}\} = \{n\frac{\pi}{2},\ n \in I\}$

$f'(x) = 0 \Rightarrow \cos(\pi\cos x)(-\pi\sin x) = 0$

$\Rightarrow \pi\cos x = (2n+1)\frac{\pi}{2}$ or $x = n\pi$

$\Rightarrow \cos x = n + \frac{1}{2}$ or $x = n\pi \Rightarrow \cos x = \pm\frac{1}{2}$ or $x = n\pi$

$\Rightarrow Y = \{2n\pi \pm \frac{\pi}{3},\ 2n\pi \pm \frac{2\pi}{3},\ n\pi,\ n \in I\}$

$= \{\ldots, -\frac{2\pi}{3}, -\frac{\pi}{3}, 0, \frac{\pi}{3}, \frac{2\pi}{3}, \pi, \frac{4\pi}{3}, \ldots\}$ which is an arithmetic progression

$g(x) = 0 \Rightarrow \cos(2\pi\sin x) = 0 \Rightarrow 2\pi\sin x = (2n+1)\frac{\pi}{2}$

$\Rightarrow \sin x = \frac{2n+1}{4} = \pm\frac{1}{4}, \pm\frac{3}{4}$

$\Rightarrow Z = \{n\pi \pm \sin^{-1}\frac{1}{4},\ n\pi \pm \sin^{-1}\frac{3}{4},\ n \in I\}$

$g'(x) = 0 \Rightarrow -\sin(2\pi\sin x)(2\pi\cos x) = 0$

$\Rightarrow 2\pi\sin x = n\pi$ or $x = (2n+1)\frac{\pi}{2}$

$\Rightarrow \sin x = \frac{n}{2} = 0, \pm\frac{1}{2}, \pm 1$ or $x = (2n+1)\frac{\pi}{2}$

$\Rightarrow W = \{n\pi, (2n+1)\frac{\pi}{2}, n\pi \pm \frac{\pi}{6},\ n \in I\}$


---

## Q16 · Trigonometric Functions · OK · PDF page 30

Let $f(x) = \sin(\pi\cos x)$ and $g(x) = \cos(2\pi\sin x)$ be two functions defined for $x \gt 0$. Define the following sets whose elements are written in increasing order

$X = \{x : f(x) = 0\},\ Y = \{x : f'(x) = 0\}$

$Z = \{x : g(x) = 0\},\ W = \{x : g'(x) = 0\}$

List-I contains sets X, Y, Z and W. List-II contains some information regarding these sets.

List-I

(I) X

(II) Y

(III) Z

(IV) W

List-II

(P) $\supseteq \left\{\frac{\pi}{2}, \frac{3\pi}{2}, 4\pi, 7\pi\right\}$

(Q) an arithmetic progression

(R) NOT an arithmetic progression

(S) $\supseteq \left\{\frac{\pi}{6}, \frac{7\pi}{6}, \frac{13\pi}{6}\right\}$

(T) $\supseteq \left\{\frac{\pi}{3}, \frac{2\pi}{3}, \pi\right\}$

(U) $\supseteq \left\{\frac{\pi}{6}, \frac{3\pi}{4}\right\}$

Which of the following is the only CORRECT combination?

- **(A)** (III) $\to$ (R), (U)
- **(B)** (IV) $\to$ (P), (R), (S) ✅
- **(C)** (III) $\to$ (P), (Q), (U)
- **(D)** (IV) $\to$ (Q), (T)

**Answer:** B

**Solution:**

$f(x) = 0 \Rightarrow \sin(\pi\cos x) = 0$

$\Rightarrow \pi\cos x = n\pi \Rightarrow \cos x = n$

$\Rightarrow \cos x = -1, 0, 1 \Rightarrow X = \{n\pi, (2n+1)\frac{\pi}{2}\} = \{n\frac{\pi}{2},\ n \in I\}$

$f'(x) = 0 \Rightarrow \cos(\pi\cos x)(-\pi\sin x) = 0$

$\Rightarrow \pi\cos x = (2n+1)\frac{\pi}{2}$ or $x = n\pi$

$\Rightarrow \cos x = n + \frac{1}{2}$ or $x = n\pi \Rightarrow \cos x = \pm\frac{1}{2}$ or $x = n\pi$

$\Rightarrow Y = \{2n\pi \pm \frac{\pi}{3},\ 2n\pi \pm \frac{2\pi}{3},\ n\pi,\ n \in I\}$

$= \{\ldots, -\frac{2\pi}{3}, -\frac{\pi}{3}, 0, \frac{\pi}{3}, \frac{2\pi}{3}, \pi, \frac{4\pi}{3}, \ldots\}$ which is an arithmetic progression

$g(x) = 0 \Rightarrow \cos(2\pi\sin x) = 0 \Rightarrow 2\pi\sin x = (2n+1)\frac{\pi}{2}$

$\Rightarrow \sin x = \frac{2n+1}{4} = \pm\frac{1}{4}, \pm\frac{3}{4}$

$\Rightarrow Z = \{n\pi \pm \sin^{-1}\frac{1}{4},\ n\pi \pm \sin^{-1}\frac{3}{4},\ n \in I\}$

$g'(x) = 0 \Rightarrow -\sin(2\pi\sin x)(2\pi\cos x) = 0$

$\Rightarrow 2\pi\sin x = n\pi$ or $x = (2n+1)\frac{\pi}{2}$

$\Rightarrow \sin x = \frac{n}{2} = 0, \pm\frac{1}{2}, \pm 1$ or $x = (2n+1)\frac{\pi}{2}$

$\Rightarrow W = \{n\pi, (2n+1)\frac{\pi}{2}, n\pi \pm \frac{\pi}{6},\ n \in I\}$


---

## Q17 · Conic Sections · OK · PDF page 31

Let the circles $C_1 : x^2 + y^2 = 9$ and $C_2 : (x-3)^2 + (y-4)^2 = 16$, intersect at the points X and Y. Suppose that another circle $C_3 : (x-h)^2 + (y-k)^2 = r^2$ satisfies the following conditions:

(i) centre of $C_3$ is collinear with the centres of $C_1$ and $C_2$,

(ii) $C_1$ and $C_2$ both lie inside $C_3$ and

(iii) $C_3$ touches $C_1$ at M and $C_2$ at N

Let the line through X and Y intersect $C_3$ at Z and W and let a common tangent of $C_1$ and $C_3$ be a tangent to the parabola $x^2 = 8\alpha y$.

There are some expressions given in the List-I whose values are given in List-II below:

List-I

(I) $2h + k$

(II) $\dfrac{\text{length of }ZW}{\text{length of }XY}$

(III) $\dfrac{\text{Area of triangle }MZN}{\text{Area of triangle }ZMW}$

(IV) $\alpha$

List-II

(P) 6

(Q) $\sqrt{6}$

(R) $\frac{5}{4}$

(S) $\frac{21}{5}$

(T) $2\sqrt{6}$

(U) $\frac{10}{3}$

Which of the following is the only CORRECT combination?

- **(A)** (I), (S)
- **(B)** (I), (U)
- **(C)** (II), (Q) ✅
- **(D)** (II), (T)

**Answer:** C

**Solution:**

<img src="images/jeeadv-2019-p2-mat-q17/1.png" alt="circles C1 and C2 meeting at X and Y, with the larger circle C3 touching C1 at M and C2 at N, and the line XY meeting C3 at Z and W">

(I) $2r = MN = 3 + \sqrt{3^2 + 4^2} + 4 = 12 \Rightarrow r = 6$

centre $C$ of circle $C_3$ lies on $y = \frac{4}{3}x$. Let $C\left(h, \frac{4}{3}h\right)$

$OC = MC - OM = \frac{12}{2} - 3 = 3$

$\therefore \sqrt{h^2 + \frac{16}{9}h^2} = 3 \Rightarrow \frac{5h}{3} = 3 \Rightarrow h = \frac{9}{5}$

$k = \frac{4}{3}h = \frac{12}{5}$

$\therefore 2h + k = \frac{18}{5} + \frac{12}{5} = 6$

(II) Equation of line $ZW$: $C_1 - C_2 = 0 \Rightarrow 3x + 4y = 9$

Distance of $ZW$ from $(0, 0)$: $\frac{|-9|}{\sqrt{3^2 + 4^2}} = \frac{9}{5}$

Length of $XY = 2\sqrt{3^2 - \left(\frac{9}{5}\right)^2} = \frac{24}{5}$

Distance of $ZW$ from $C$: $\frac{\left|3 \times \frac{9}{5} + 4 \times \frac{12}{5} - 9\right|}{\sqrt{3^2 + 4^2}} = \frac{6}{5}$

Length of $ZW = 2\sqrt{6^2 - \frac{6^2}{5^2}} = \frac{24\sqrt{6}}{5}$

$\therefore \frac{\text{length of }ZW}{\text{length of }XY} = \sqrt{6}$

(III) Area of $\triangle MZN = \frac{1}{2} \cdot NM\left(\frac{1}{2}ZW\right) = \frac{72\sqrt{6}}{5}$

Area of $\triangle ZMW = \frac{1}{2} \cdot ZW\,(OM + OP) = \frac{1}{2} \cdot \frac{24\sqrt{6}}{5} \cdot \left(3 + \frac{9}{5}\right) = \frac{288\sqrt{6}}{25}$

$\therefore \frac{\text{Area of triangle }MZN}{\text{Area of triangle }ZMW} = \frac{5}{4}$

(IV) Slope of tangent to $C_1$ at $M = \frac{-1}{4/3} = -\frac{3}{4}$

$\therefore$ Equation of tangent $y = mx - 3\sqrt{1 + m^2}$

$y = -\frac{3}{4}x - 3\sqrt{1 + \frac{9}{16}}$

$y = \frac{-3x}{4} - \frac{15}{4} \Rightarrow x = -\frac{4y}{3} - 5$ ....(i)

tangent to $x^2 = 4(2\alpha)y$ is $x = m'y + \frac{2\alpha}{m'}$ ....(ii)

Compare (i) and (ii): $m' = -\frac{4}{3}$ and $\frac{2\alpha}{m'} = -5 \Rightarrow \alpha = \frac{10}{3}$


---

## Q18 · Conic Sections · OK · PDF page 31

Let the circles $C_1 : x^2 + y^2 = 9$ and $C_2 : (x-3)^2 + (y-4)^2 = 16$, intersect at the points X and Y. Suppose that another circle $C_3 : (x-h)^2 + (y-k)^2 = r^2$ satisfies the following conditions:

(i) centre of $C_3$ is collinear with the centres of $C_1$ and $C_2$,

(ii) $C_1$ and $C_2$ both lie inside $C_3$ and

(iii) $C_3$ touches $C_1$ at M and $C_2$ at N

Let the line through X and Y intersect $C_3$ at Z and W and let a common tangent of $C_1$ and $C_3$ be a tangent to the parabola $x^2 = 8\alpha y$.

There are some expressions given in the List-I whose values are given in List-II below:

List-I

(I) $2h + k$

(II) $\dfrac{\text{length of }ZW}{\text{length of }XY}$

(III) $\dfrac{\text{Area of triangle }MZN}{\text{Area of triangle }ZMW}$

(IV) $\alpha$

List-II

(P) 6

(Q) $\sqrt{6}$

(R) $\frac{5}{4}$

(S) $\frac{21}{5}$

(T) $2\sqrt{6}$

(U) $\frac{10}{3}$

Which of the following is the only INCORRECT combination?

- **(A)** (I), (P)
- **(B)** (IV), (U)
- **(C)** (III), (R)
- **(D)** (IV), (S) ✅

**Answer:** D

**Solution:**

<img src="images/jeeadv-2019-p2-mat-q18/1.png" alt="circles C1 and C2 meeting at X and Y, with the larger circle C3 touching C1 at M and C2 at N, and the line XY meeting C3 at Z and W">

(I) $2r = MN = 3 + \sqrt{3^2 + 4^2} + 4 = 12 \Rightarrow r = 6$

centre $C$ of circle $C_3$ lies on $y = \frac{4}{3}x$. Let $C\left(h, \frac{4}{3}h\right)$

$OC = MC - OM = \frac{12}{2} - 3 = 3$

$\therefore \sqrt{h^2 + \frac{16}{9}h^2} = 3 \Rightarrow \frac{5h}{3} = 3 \Rightarrow h = \frac{9}{5}$

$k = \frac{4}{3}h = \frac{12}{5}$

$\therefore 2h + k = \frac{18}{5} + \frac{12}{5} = 6$

(II) Equation of line $ZW$: $C_1 - C_2 = 0 \Rightarrow 3x + 4y = 9$

Distance of $ZW$ from $(0, 0)$: $\frac{|-9|}{\sqrt{3^2 + 4^2}} = \frac{9}{5}$

Length of $XY = 2\sqrt{3^2 - \left(\frac{9}{5}\right)^2} = \frac{24}{5}$

Distance of $ZW$ from $C$: $\frac{\left|3 \times \frac{9}{5} + 4 \times \frac{12}{5} - 9\right|}{\sqrt{3^2 + 4^2}} = \frac{6}{5}$

Length of $ZW = 2\sqrt{6^2 - \frac{6^2}{5^2}} = \frac{24\sqrt{6}}{5}$

$\therefore \frac{\text{length of }ZW}{\text{length of }XY} = \sqrt{6}$

(III) Area of $\triangle MZN = \frac{1}{2} \cdot NM\left(\frac{1}{2}ZW\right) = \frac{72\sqrt{6}}{5}$

Area of $\triangle ZMW = \frac{1}{2} \cdot ZW\,(OM + OP) = \frac{1}{2} \cdot \frac{24\sqrt{6}}{5} \cdot \left(3 + \frac{9}{5}\right) = \frac{288\sqrt{6}}{25}$

$\therefore \frac{\text{Area of triangle }MZN}{\text{Area of triangle }ZMW} = \frac{5}{4}$

(IV) Slope of tangent to $C_1$ at $M = \frac{-1}{4/3} = -\frac{3}{4}$

$\therefore$ Equation of tangent $y = mx - 3\sqrt{1 + m^2}$

$y = -\frac{3}{4}x - 3\sqrt{1 + \frac{9}{16}}$

$y = \frac{-3x}{4} - \frac{15}{4} \Rightarrow x = -\frac{4y}{3} - 5$ ....(i)

tangent to $x^2 = 4(2\alpha)y$ is $x = m'y + \frac{2\alpha}{m'}$ ....(ii)

Compare (i) and (ii): $m' = -\frac{4}{3}$ and $\frac{2\alpha}{m'} = -5 \Rightarrow \alpha = \frac{10}{3}$
