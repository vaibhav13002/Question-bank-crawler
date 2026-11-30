# JEE Advanced 2022 Paper 1 · Maths

18 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2022/paper1/resonance_Mathematics.pdf`


---

## Q1 · Inverse Trigonometric Functions · OK · PDF page 2

Considering only the principal values of the inverse trigonometric functions, the value of


$$
\frac{3}{2}\cos^{-1}\sqrt{\frac{2}{2+\pi^2}} + \frac{1}{4}\sin^{-1}\frac{2\sqrt{2}\pi}{2+\pi^2} + \tan^{-1}\frac{\sqrt{2}}{\pi}
$$


is \_\_\_\_\_\_.


**Answer:** 2.36 (± 0.01)

**Solution:**

$\frac{3}{2}\tan^{-1}\frac{\pi}{\sqrt{2}} + \frac{1}{4}\sin^{-1}\left(\frac{2\left(\frac{\pi}{\sqrt{2}}\right)}{1+\left(\frac{\pi}{\sqrt{2}}\right)^2}\right) + \cot^{-1}\left(\frac{\pi}{\sqrt{2}}\right)$

$\Rightarrow \frac{3}{2}\tan^{-1}\frac{\pi}{\sqrt{2}} + \frac{1}{4}\sin^{-1}\left(\frac{2\tan\theta}{1+\tan^2\theta}\right) + \frac{\pi}{2} - \tan^{-1}\frac{\pi}{\sqrt{2}}$

$\Rightarrow \frac{1}{2}\tan^{-1}\frac{\pi}{\sqrt{2}} + \frac{1}{4}\sin^{-1}(\sin 2\theta) + \frac{\pi}{2}$

$\Rightarrow \frac{1}{2}\tan^{-1}\frac{\pi}{\sqrt{2}} + \frac{1}{4}(\pi - 2\theta) + \frac{\pi}{2}$

$\Rightarrow \frac{1}{2}\tan^{-1}\frac{\pi}{\sqrt{2}} + \frac{\pi}{4} - \frac{\theta}{2} + \frac{\pi}{2}$

$\Rightarrow \frac{1}{2}\tan^{-1}\frac{\pi}{\sqrt{2}} + \frac{\pi}{4} - \frac{1}{2}\tan^{-1}\frac{\pi}{\sqrt{2}} + \frac{\pi}{2} = \frac{3\pi}{4}$


---

## Q2 · Limits and Derivatives · OK · PDF page 2

Let $\alpha$ be a positive real number. Let $f: \mathbb{R} \to \mathbb{R}$ and $g: (\alpha, \infty) \to \mathbb{R}$ be the functions defined by


$$
f(x) = \sin\left(\frac{\pi x}{12}\right) \text{ and } g(x) = \frac{2\log_e(\sqrt{x} - \sqrt{\alpha})}{\log_e\left(e^{\sqrt{x}} - e^{\sqrt{\alpha}}\right)}.
$$


Then the value of $\lim_{x \to \alpha^+} f(g(x))$ is \_\_\_\_\_\_.


**Answer:** 0.5 (± 0.01)

**Solution:**

$\lim_{x\to\alpha^+} g(x) = \lim_{x\to\alpha^+}\frac{2\ell n(\sqrt{x}-\sqrt{\alpha})}{\ell n\left(e^{\sqrt{\alpha}}\left(e^{\sqrt{x}-\sqrt{\alpha}}-1\right)\right)} = \lim_{x\to\alpha^+}\frac{2\ell n(\sqrt{x}-\sqrt{\alpha})}{\sqrt{\alpha} + \ell n\left(\frac{e^{\sqrt{x}-\sqrt{\alpha}}-1}{\sqrt{x}-\sqrt{\alpha}}\right) + \ell n(\sqrt{x}-\sqrt{\alpha})}$

$= \lim_{x\to\alpha^+}\frac{2}{\frac{\sqrt{\alpha}}{\ell n(\sqrt{x}-\sqrt{\alpha})} + \frac{\ell n\left(\frac{e^{\sqrt{x}-\sqrt{\alpha}}-1}{\sqrt{x}-\sqrt{\alpha}}\right)}{\ell n(\sqrt{x}-\sqrt{\alpha})} + 1}$

$\because \lim_{x\to\alpha^+}\ell n(\sqrt{x}-\sqrt{\alpha}) \to -\infty$

$\therefore \lim_{x\to\alpha^+} g(x) = \frac{2}{0+0+1} = 2$

and $\lim_{x\to\alpha^+} f(g(x)) = \sin\frac{\pi}{6} = \frac{1}{2}$


---

## Q3 · Probability · OK · PDF page 3

In a study about a pandemic, data of 900 persons was collected. It was found that

190 persons had symptom of fever,

220 persons had symptom of cough,

220 persons had symptom of breathing problem,

330 persons had symptom of fever or cough or both,

350 persons had symptom of cough or breathing problem or both,

340 persons had symptom of fever or breathing problem or both,

30 persons had all three symptoms (fever, cough and breathing problem).

If a person is chosen randomly from these 900 persons, then the probability that the person has at most one symptom is \_\_\_\_\_\_.


**Answer:** 0.8 (± 0.01)

**Solution:**

<img src="images/jeeadv-2022-p1-mat-q3/1.png" alt="Venn diagram of fever (F), cough (C) and breathing problem (B) with regions a, b, c, d, e, f, h and 30 in the centre">

$a + e + d = 160$

$c + d + f = 190$

$b + e + f = 190$

$a + b + c + 2(d + e + f) = 540$

$a + d + c + e + f = 300$

$b + c + d + f + e = 320$

$a + b + d + e + f = 310$

$x + 2y = 540$

$2x + 3y = 930$

$2x + 4y = 1080$

$y = 150$, $x = 240$

$2(a+b+c) + 3(e+f+g) = 930$ (with $x = a+b+c$, $y = d+e+f$)

$a+b+c + d+e+f + 30 + h = 900$, i.e. $240 + 150 + 30 + h = 900$

$h = 480$

$P = \frac{a+b+c+h}{900} = \frac{240+480}{900} = \frac{720}{900} = 0.80$


---

## Q4 · Complex Numbers and Quadratic Equations · OK · PDF page 4

Let $z$ be a complex number with non-zero imaginary part. If


$$
\frac{2 + 3z + 4z^2}{2 - 3z + 4z^2}
$$


is a real number, then the value of $|z|^2$ is \_\_\_\_\_\_.


**Answer:** 0.5 (± 0.01)

**Solution:**

<b>Method-1:</b> Let $w = \frac{4z^2+3z+2}{4z^2-3z+2}$. $\because w$ is purely real, $\therefore w = \bar{w}$

$\Rightarrow \frac{4z^2+3z+2}{4z^2-3z+2} = \overline{\left(\frac{4z^2+3z+2}{4z^2-3z+2}\right)}$

$\Rightarrow \frac{4z^2+3z+2}{4z^2-3z+2} = \frac{4\bar{z}^2+3\bar{z}+2}{4\bar{z}^2-3\bar{z}+2}$

$\Rightarrow 16(z\bar{z})^2 - 12\bar{z}z^2 + 8z^2 + 12z\bar{z}^2 - 9z\bar{z} + 6z + 8\bar{z}^2 - 6\bar{z} + 4 = 16(z\bar{z})^2 + 12\bar{z}z^2 + 8z^2 - 12z\bar{z}^2 - 9z\bar{z} - 6z + 8\bar{z}^2 + 6\bar{z} + 4$

$24\bar{z}z^2 - 24z\bar{z}^2 - 12z + 12\bar{z} = 0$

$24z\bar{z}(z-\bar{z}) - 12(z-\bar{z}) = 0 \Rightarrow 12(z-\bar{z})(2z\bar{z}-1) = 0$

$\because z \neq \bar{z}$, $\therefore z\bar{z} = \frac{1}{2} \Rightarrow |z|^2 = \frac{1}{2}$

<b>Method-2:</b> Let $w = \frac{4z^2+3z+2}{4z^2-3z+2} = 1 + \frac{6z}{4z^2-3z+2} = 1 + \frac{6}{4z - 3 + \frac{2}{z}}$

$\Rightarrow 4z + \frac{2}{z}$ should be real

$\therefore 4z + \frac{2}{z} = 4\bar{z} + \frac{2}{\bar{z}}$

$4(z-\bar{z}) - 2\left(\frac{z-\bar{z}}{z\bar{z}}\right) = 0$

$2(z-\bar{z})\left(2 - \frac{1}{z\bar{z}}\right) = 0$

$\therefore z \neq \bar{z}$, $\therefore \frac{1}{z\bar{z}} = 2$

$\therefore z\bar{z} = \frac{1}{2}$, $\therefore |z|^2 = \frac{1}{2}$


---

## Q5 · Complex Numbers and Quadratic Equations · OK · PDF page 5

Let $\bar{z}$ denote the complex conjugate of a complex number $z$ and let $i = \sqrt{-1}$. In the set of complex numbers, the number of distinct roots of the equation


$$
\bar{z} - z^2 = i(\bar{z} + z^2)
$$


is \_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$\bar{z} - z^2 = i(\bar{z} + z^2)$

$|z|^2 - z^3 = i(|z|^2 + z^3)$

$z^3(1+i) = |z|^2(1-i)$

$z^3 = |z|^2\left(\frac{1-i}{1+i}\right)$

$z^3 = |z|^2(-i)$

$r^3 e^{3i\theta} = r^2 e^{-i\pi/2}$

$r^2 = 0$ and $r e^{3i\theta} = e^{-i\pi/2}$

$z = 0$, $r = 1$, $3\theta = 2n\pi - \frac{\pi}{2}$

$\theta = (4n-1)\frac{\pi}{6}$, where $n = 1, 2, 3$

No. of solutions = 4


---

## Q6 · Sequences and Series · OK · PDF page 5

Let $l_1, l_2, \ldots, l_{100}$ be consecutive terms of an arithmetic progression with common difference $d_1$, and let $w_1, w_2, \ldots, w_{100}$ be consecutive terms of another arithmetic progression with common difference $d_2$, where $d_1 d_2 = 10$. For each $i = 1, 2, \ldots, 100$, let $R_i$ be a rectangle with length $l_i$, width $w_i$ and area $A_i$. If $A_{51} - A_{50} = 1000$, then the value of $A_{100} - A_{90}$ is \_\_\_\_\_\_.


**Answer:** 18900 (± 0)

**Solution:**

$A_{51} - A_{50} = 1000$

$l_{51}w_{51} - l_{50}w_{50} = 1000$

$(l_1 + 50d_1)(w_1 + 50d_2) - (l_1 + 49d_1)(w_1 + 49d_2) = 1000$

$(50-49)l_1 d_2 + (50-49)w_1 d_1 + (50^2 - 49^2)d_1 d_2 = 1000$

$l_1 d_2 + w_1 d_1 + 99 d_1 d_2 = 1000$

$l_1 d_2 + w_1 d_1 = 10$ ... (1)

Now $A_{100} - A_{90} = l_{100}w_{100} - l_{90}w_{90}$

$= (l_1 + 99d_1)(w_1 + 99d_2) - (l_1 + 89d_1)(w_1 + 89d_2)$

$= (99-89)l_1 d_2 + (99-89)w_1 d_1 + (99^2 - 89^2)d_1 d_2$

$= 10 l_1 d_2 + 10 w_1 d_1 + (10)(188)d_1 d_2$

$= 10 \times 10 + 100 \times 188 = 100(189) = 18900$


---

## Q7 · Permutations and Combinations · OK · PDF page 6

The number of 4-digit integers in the closed interval [2022, 4482] formed by using the digits 0, 2, 3, 4, 6, 7 is \_\_\_\_\_\_.


**Answer:** 569 (± 0)

**Solution:**

<img src="images/jeeadv-2022-p1-mat-q7/1.png" alt="Counting cases: 2/3/4 in first place with 6 choices for each other place gives 648; subtract 7 numbers from 2000 to 2020 and 72 numbers from 4(6/7)\_\_ onwards">


---

## Q8 · Conic Sections · OK · PDF page 6

Let $ABC$ be the triangle with $AB = 1$, $AC = 3$ and $\angle BAC = \frac{\pi}{2}$. If a circle of radius $r > 0$ touches the sides $AB$, $AC$ and also touches internally the circumcircle of the triangle $ABC$, then the value of $r$ is \_\_\_\_\_\_.


**Answer:** 0.84 (± 0.01)

**Solution:**

<img src="images/jeeadv-2022-p1-mat-q8/1.png" alt="Right triangle ABC with A at the origin, B(0,1), C(3,0), the circumcircle with centre M and the small circle of radius r with centre E">

$\because AB = 1, AC = 3$

$\therefore BC = \sqrt{1+9} = \sqrt{10}$

$\therefore$ circum-radius of $\Delta ABC$ is $R = \frac{\sqrt{10}}{2}$

and $M\left(\frac{3}{2}, \frac{1}{2}\right)$ will be circum-centre of circle

$\therefore E(r, r)$

$\because ME = R - r$

$(ME)^2 = (R-r)^2$

$\left(r - \frac{3}{2}\right)^2 + \left(r - \frac{1}{2}\right)^2 = (R-r)^2$

$r^2 - 3r + \frac{9}{4} + r^2 - r + \frac{1}{4} = R^2 - 2Rr + r^2$

$r^2 - 4r = -r\sqrt{10}$

$r = 0$ or $r = 4 - \sqrt{10}$


---

## Q9 · Integrals · OK · PDF page 8

Consider the equation


$$
\int_1^e \frac{(\log_e x)^{1/2}}{x\left(a - (\log_e x)^{3/2}\right)^2}\,dx = 1,\quad a \in (-\infty, 0) \cup (1, \infty).
$$


Which of the following statements is/are TRUE?

- **(A)** No $a$ satisfies the above equation
- **(B)** An integer $a$ satisfies the above equation
- **(C)** An irrational number $a$ satisfies the above equation ✅
- **(D)** More than one $a$ satisfy the above equation ✅

**Answer:** C, D

**Solution:**

$I = \int_1^e \frac{(\log_e x)^{1/2}\,dx}{x\left(a - (\log_e x)^{3/2}\right)^2} = 1$

Put $(\log_e x)^{3/2} = t$, so $\frac{3}{2}(\log_e x)^{1/2}\cdot\frac{1}{x}\,dx = dt$

$I = \frac{2}{3}\int_0^1 \frac{dt}{(a-t)^2} = 1$

$\Rightarrow \frac{2}{3}\left(\frac{1}{a-t}\right)\Big|_0^1 = 1$

$\Rightarrow \frac{2}{3}\left(\frac{1}{a-1} - \frac{1}{a}\right) = 1$

$\Rightarrow 3a^2 - 3a - 2 = 0$

$a = \frac{3 \pm \sqrt{9 + 4\cdot 3\cdot 2}}{6} = \frac{3 \pm \sqrt{33}}{6}$


---

## Q10 · Sequences and Series · OK · PDF page 8

Let $a_1, a_2, a_3, \ldots$ be an arithmetic progression with $a_1 = 7$ and common difference 8. Let $T_1, T_2, T_3, \ldots$ be such that $T_1 = 3$ and $T_{n+1} - T_n = a_n$ for $n \ge 1$. Then, which of the following is/are TRUE?

- **(A)** $T_{20} = 1604$
- **(B)** $\sum_{k=1}^{20} T_k = 10510$ ✅
- **(C)** $T_{30} = 3454$ ✅
- **(D)** $\sum_{k=1}^{30} T_k = 35610$

**Answer:** B, C

**Solution:**

$T_1 + T_2 + T_3 + \ldots + T_n$

Since $T_{n+1} - T_n = a_n$

So $T_2 - T_1 = a_1 \Rightarrow T_2 = 10$

$T_3 - T_2 = a_2 \Rightarrow T_3 = 25$ and similarly we get $T_4 = 48$

$T_n = An^2 + Bn + C$

$T_1 = A + B + C = 3$

$T_2 = 4A + 2B + C = 10$

$T_3 = 9A + 3B + C = 25$

now solving $A = 4$, $B = -5$, $C = 4$

$\therefore T_n = 4n^2 - 5n + 4$

$\sum_{k=1}^{n} T_k = \frac{4n(n+1)(2n+1)}{6} - \frac{5n(n+1)}{2} + 4n$

$\sum_{k=1}^{30} T_k = 35615$

$\sum_{k=1}^{20} T_k = 10510$

$T_{20} = 1504$

$T_{30} = 3454$


---

## Q11 · Three Dimensional Geometry · OK · PDF page 9

Let $P_1$ and $P_2$ be two planes given by

$P_1: 10x + 15y + 12z - 60 = 0$,

$P_2: -2x + 5y + 4z - 20 = 0$.

Which of the following straight lines can be an edge of some tetrahedron whose two faces lie on $P_1$ and $P_2$?

- **(A)** $\frac{x-1}{0} = \frac{y-1}{0} = \frac{z-1}{5}$ ✅
- **(B)** $\frac{x-6}{-5} = \frac{y}{2} = \frac{z}{3}$ ✅
- **(C)** $\frac{x}{-2} = \frac{y-4}{5} = \frac{z}{4}$
- **(D)** $\frac{x}{1} = \frac{y-4}{-2} = \frac{z}{3}$ ✅

**Answer:** A, B, D

**Solution:**

Edge of tetrahedron can be (i) common intersection line (ii) line totally in $P_2/P_1$ and meeting intersecting line (iii) line intersecting both $P_1$ and $P_2$.

(i) Common intersecting line is parallel to $\vec{n}_1 \times \vec{n}_2$

$10a + 15b + 12c = 0$

$-2a + 5b + 4c = 0$

i.e. it has direction ratio $0, -4, 5$ and a point on it can be $(0, 0, 5)$

$\frac{x}{0} = \frac{y}{-4} = \frac{z-5}{5}$ Not possible

(ii) Line in $P_2/P_1$ must be perpendicular to their normals. Option 'D': line in plane $P_2$ and it should also cut common line

$\Rightarrow (0, -4\lambda, 5\lambda + 5)$ should lie on D.

$\frac{0}{1} = \frac{-4\lambda - 4}{-2} = \frac{5\lambda + 5}{3}$ which is true for $\lambda = -1$.

Hence 'D' is correct.

(iii) In option 'C' is parallel to normal at 'P<sub>2</sub>' but it is passing through $(0, 4, 0)$ which is a point on intersecting lines. Hence, this can't be an edge of tetrahedron (A) and (B) cuts both $P_1$ and $P_2$ and do not pass through common intersecting lines hence are possible.

(A) and (B) are possible, Hence A, B, D are correct


---

## Q12 · Three Dimensional Geometry · OK · PDF page 10

Let $S$ be the reflection of a point $Q$ with respect to the plane given by


$$
\vec{r} = -(t+p)\hat{i} + t\hat{j} + (1+p)\hat{k}
$$


where $t, p$ are real parameters and $\hat{i}, \hat{j}, \hat{k}$ are the unit vectors along the three positive coordinate axes. If the position vectors of $Q$ and $S$ are $10\hat{i} + 15\hat{j} + 20\hat{k}$ and $\alpha\hat{i} + \beta\hat{j} + \gamma\hat{k}$ respectively, then which of the following is/are TRUE?

- **(A)** $3(\alpha + \beta) = -101$ ✅
- **(B)** $3(\beta + \gamma) = -71$ ✅
- **(C)** $3(\gamma + \alpha) = -86$ ✅
- **(D)** $3(\alpha + \beta + \gamma) = -121$

**Answer:** A, B, C

> ⚠️ Resonance's working has a slip (it writes 10+d+10+d+20+d=1 for the plane x+y+z=1); the numbers used afterwards are correct.

**Solution:**

$\vec{r} = \hat{k} + (-\hat{i} + \hat{k})p + t(-\hat{i} + \hat{j})$

$\vec{n} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -1 & 0 & 1 \\ -1 & 1 & 0 \end{vmatrix} = -\hat{i} - \hat{j} - \hat{k}$

$Q = (10, 15, 20)$

$F = (10+d, 15+d, 20+d)$

$10 + d + 15 + d + 20 + d = 1$

$3d = -44$

$\frac{\alpha + 10}{2} = 10 + d$

$3\alpha = 30 - 2(44) = -58$

$3\beta = 45 - 88 = -43$

$3\gamma = 60 - 88 = -28$


---

## Q13 · Conic Sections · OK · PDF page 10

Consider the parabola $y^2 = 4x$. Let $S$ be the focus of the parabola. A pair of tangents drawn to the parabola from the point $P = (-2, 1)$ meet the parabola at $P_1$ and $P_2$. Let $Q_1$ and $Q_2$ be points on the lines $SP_1$ and $SP_2$ respectively such that $PQ_1$ is perpendicular to $SP_1$ and $PQ_2$ is perpendicular to $SP_2$. Then, which of the following is/are TRUE?

- **(A)** $SQ_1 = 2$
- **(B)** $Q_1Q_2 = \frac{3\sqrt{10}}{5}$ ✅
- **(C)** $PQ_1 = 3$ ✅
- **(D)** $SQ_2 = 1$ ✅

**Answer:** B, C, D

**Solution:**

<img src="images/jeeadv-2022-p1-mat-q13/1.png" alt="Parabola y squared = 4x with focus S(1,0), external point P(-2,1), tangent points P1(4,4) and P2(1,-2), and feet Q1 and Q2 of the perpendiculars from P onto SP1 and SP2">

Let $P_1(t_1^2, 2t_1)$, $P_2(t_2^2, 2t_2)$

$\because at_1t_2 = -2$ and $a(t_1 + t_2) = 1$

$t_1 t_2 = -2$ and $t_1 + t_2 = 1$

therefore $t_1 = 2, t_2 = -1$ or $t_1 = -1, t_2 = 2$

Let $P_1(4, 4)$, and $P_2(1, -2)$

Equation of $P_1S$ and $P_2S$ are $4x - 3y - 4 = 0$ and $x - 1 = 0$ respectively

Let $Q_1(x_1, y_1)$ and $Q_2(x_2, y_2)$

So, $\frac{x_1 + 2}{4} = \frac{y_1 - 1}{-3} = -\left(\frac{-8-3-4}{25}\right) = \frac{3}{5}$

$\Rightarrow x_1 = -2 + \frac{12}{5} = \frac{2}{5}$

$y_1 = -\frac{9}{5} + 1 = -\frac{4}{5}$

So $Q_1\left(\frac{2}{5}, -\frac{4}{5}\right)$

Similarly $x_2 = 1, y_2 = 1$ so $Q_2(1, 1)$

Now $SQ_1 = \sqrt{\frac{9}{25} + \frac{16}{25}} = 1$

$Q_1Q_2 = \sqrt{\frac{9}{25} + \frac{81}{25}} = \frac{3\sqrt{10}}{5}$

$PQ_1 = 3$

$SQ_2 = 1$


---

## Q14 · Determinants · OK · PDF page 11

Let $|M|$ denote the determinant of a square matrix $M$. Let $g: \left[0, \frac{\pi}{2}\right] \to \mathbb{R}$ be the function defined by


$$
g(\theta) = \sqrt{f(\theta) - 1} + \sqrt{f\left(\frac{\pi}{2} - \theta\right) - 1}
$$


where


$$
f(\theta) = \frac{1}{2}\begin{vmatrix} 1 & \sin\theta & 1 \\ -\sin\theta & 1 & \sin\theta \\ -1 & -\sin\theta & 1 \end{vmatrix} + \begin{vmatrix} \sin\pi & \cos\left(\theta + \frac{\pi}{4}\right) & \tan\left(\theta - \frac{\pi}{4}\right) \\ \sin\left(\theta - \frac{\pi}{4}\right) & -\cos\frac{\pi}{2} & \log_e\left(\frac{4}{\pi}\right) \\ \cot\left(\theta + \frac{\pi}{4}\right) & \log_e\left(\frac{\pi}{4}\right) & \tan\pi \end{vmatrix}.
$$


Let $p(x)$ be a quadratic polynomial whose roots are the maximum and minimum values of the function $g(\theta)$, and $p(2) = 2 - \sqrt{2}$. Then, which of the following is/are TRUE?

- **(A)** $p\left(\frac{3+\sqrt{2}}{4}\right) \lt 0$ ✅
- **(B)** $p\left(\frac{1+3\sqrt{2}}{4}\right) \gt 0$
- **(C)** $p\left(\frac{5\sqrt{2}-1}{4}\right) \gt 0$ ✅
- **(D)** $p\left(\frac{5-\sqrt{2}}{4}\right) \lt 0$

**Answer:** A, C

**Solution:**

$f(\theta) = \frac{1}{2}\begin{vmatrix} 1 & \sin\theta & 1 \\ -\sin\theta & 1 & \sin\theta \\ -1 & -\sin\theta & 1 \end{vmatrix} + \begin{vmatrix} \sin\pi & \cos\left(\theta+\frac{\pi}{4}\right) & \tan\left(\theta-\frac{\pi}{4}\right) \\ \sin\left(\theta-\frac{\pi}{4}\right) & -\cos\frac{\pi}{2} & \log_e\frac{4}{\pi} \\ \cot\left(\theta+\frac{\pi}{4}\right) & \log_e\frac{\pi}{4} & \tan\pi \end{vmatrix}$

The second determinant is skew symmetric (of odd order), so it is 0.

$f(\theta) = \frac{1}{2}\begin{vmatrix} 1 & \sin\theta & 1 \\ -\sin\theta & 1 & \sin\theta \\ -1 & -\sin\theta & 1 \end{vmatrix} + 0$

$f(\theta) = \frac{1}{2}\left[2 + 2\sin^2\theta\right] = 1 + \sin^2\theta$

now $g(\theta) = \sqrt{f(\theta) - 1} + \sqrt{f\left(\frac{\pi}{2} - \theta\right) - 1}$

$g(\theta) = \sin\theta + \cos\theta$, $0 \le \theta \le \frac{\pi}{2}$

$g(\theta)_{\max} = \sqrt{2}$ and $g(\theta)_{\min} = 1$

Hence $P(x) = a(x - \sqrt{2})(x - 1)$

$P(2) = 2 - \sqrt{2} \Rightarrow a = 1$.

<img src="images/jeeadv-2022-p1-mat-q14/1.png" alt="Upward parabola with roots at 1 and root 2 (square root of 2)">

Thus $P(x) = (x - \sqrt{2})(x - 1)$

clearly A and C are correct options


---

## Q15 · Trigonometric Functions · OK · PDF page 13

Consider the following lists:

List-I

(I) $\{x \in \left[-\frac{2\pi}{3}, \frac{2\pi}{3}\right] : \cos x + \sin x = 1\}$

(II) $\{x \in \left[-\frac{5\pi}{18}, \frac{5\pi}{18}\right] : \sqrt{3}\tan 3x = 1\}$

(III) $\{x \in \left[-\frac{6\pi}{5}, \frac{6\pi}{5}\right] : 2\cos(2x) = \sqrt{3}\}$

(IV) $\{x \in \left[-\frac{7\pi}{4}, \frac{7\pi}{4}\right] : \sin x - \cos x = 1\}$

List-II

(P) has two elements

(Q) has three elements

(R) has four elements

(S) has five elements

(T) has six elements

The correct option is :

- **(A)** (I) $\to$ (P); (II) $\to$ (S); (III) $\to$ (P); (IV) $\to$ (S)
- **(B)** (I) $\to$ (P); (II) $\to$ (P); (III) $\to$ (T); (IV) $\to$ (R) ✅
- **(C)** (I) $\to$ (Q); (II) $\to$ (P); (III) $\to$ (T); (IV) $\to$ (S)
- **(D)** (I) $\to$ (Q); (II) $\to$ (S); (III) $\to$ (P); (IV) $\to$ (R)

**Answer:** B

> ⚠️ Resonance's solution covers only (I) and (II); the working for (III) and (IV) is not printed.

**Solution:**

I. $\cos x + \sin x = 1$

$\cos\left(x - \frac{\pi}{4}\right) = \frac{1}{\sqrt{2}}$

$x - \frac{\pi}{4} = 2n\pi \pm \frac{\pi}{4}$

$x = 2n\pi,\ 2n\pi + \frac{\pi}{2}$

$x = 0, \frac{\pi}{2}$ only 2 sol.

II. $\tan 3x = \frac{1}{\sqrt{3}}$

$3x = n\pi + \frac{\pi}{6}$

$x = (6n+1)\frac{\pi}{18}$

$x = -\frac{5\pi}{18}, \frac{\pi}{18}$, only 2 sol.


---

## Q16 · Probability · OK · PDF page 14

Two players, $P_1$ and $P_2$ play a game against each other. In every round of the game, each player rolls a fair die once, where the six faces of the die have six distinct numbers. Let $x$ and $y$ denote the readings on the die rolled by $P_1$ and $P_2$, respectively. If $x \gt y$, then $P_1$ scores 5 points and $P_2$ scores 0 point. If $x = y$, then each player scores 2 points. If $x \lt y$, then $P_1$ scores 0 point and $P_2$ scores 5 points. Let $X_i$ and $Y_i$ be the total scores of $P_1$ and $P_2$, respectively, after playing the $i^{th}$ round.

List-I

(I) Probability of $(X_2 \ge Y_2)$ is

(II) Probability of $(X_2 \gt Y_2)$ is

(III) Probability of $(X_3 = Y_3)$ is

(IV) Probability of $(X_3 \gt Y_3)$ is

List-II

(P) $\frac{3}{8}$

(Q) $\frac{11}{16}$

(R) $\frac{5}{16}$

(S) $\frac{355}{864}$

(T) $\frac{77}{432}$

The correct option is :

- **(A)** (I) $\to$ (Q); (II) $\to$ (R); (III) $\to$ (T); (IV) $\to$ (S) ✅
- **(B)** (I) $\to$ (Q); (II) $\to$ (R); (III) $\to$ (T); (IV) $\to$ (T)
- **(C)** (I) $\to$ (P); (II) $\to$ (R); (III) $\to$ (Q); (IV) $\to$ (S)
- **(D)** (I) $\to$ (P); (II) $\to$ (R); (III) $\to$ (Q); (IV) $\to$ (T)

**Answer:** A

**Solution:**

Scores: $P_1$ win: $P_1 = 5, P_2 = 0$; Draw: $2, 2$; $P_1$ lose: $0, 5$.

Probability that $P_1$ wins $= \frac{15}{36} = \frac{5}{12}$

Probability that $P_1$ lose $= \frac{5}{12}$

Probability that $P_1$ draw $= \frac{1}{6}$

Now $x_2 \ge y_2 \Rightarrow P_1$:

(i) WW $\to \left(\frac{5}{12}\right)^2$

(ii) WD $\to \frac{5}{12} \times \frac{1}{6} \times 2$

(iii) WL $\to \frac{5}{12} \times \frac{5}{12} \times 2$

(iv) DD $\to \frac{1}{6} \times \frac{1}{6}$

Adding all $\frac{25 + 20 + 50 + 4}{144} = \frac{99}{144} = \frac{11}{16}$

I $\to$ Q

Prob. $x_3 \gt y_3$:

(i) WWW $\to \left(\frac{5}{12}\right)^3$

(ii) WWL $\to \left(\frac{5}{12}\right)^3 \times 3$

(iii) WWD $\to \left(\frac{5}{12}\right)^2 \times \frac{1}{6} \times 3$

(iv) WDD $\to \frac{5}{12} \times \left(\frac{1}{6}\right)^2 \times 3$

Adding all $= \frac{125 + 375 + 150 + 60}{12^3} = \frac{710}{12 \times 144} = \frac{355}{864}$

IV $\to$ S

Thus (A) is correct


---

## Q17 · Determinants · OK · PDF page 16

Let $p, q, r$ be nonzero real numbers that are, respectively, the $10^{th}$, $100^{th}$ and $1000^{th}$ terms of a harmonic progression. Consider the system of linear equations

$x + y + z = 1$

$10x + 100y + 1000z = 0$

$qrx + pry + pqz = 0$

List-I

(I) If $\frac{q}{r} = 10$, then the system of linear equation has

(II) If $\frac{p}{r} \ne 100$, then the system of linear equations has

(III) If $\frac{p}{q} \ne 10$, then the system of linear equations has

(IV) If $\frac{p}{q} = 10$, then the system of linear equations has

List-II

(P) $x = 0,\ y = \frac{10}{9},\ z = -\frac{1}{9}$ as a solution

(Q) $x = \frac{10}{9},\ y = -\frac{1}{9},\ z = 0$ as a solution

(R) infinitely many solutions

(S) no solution

(T) at least one solution

The correct option is :

- **(A)** (I) $\to$ (T); (II) $\to$ (R); (III) $\to$ (S); (IV) $\to$ (T)
- **(B)** (I) $\to$ (Q); (II) $\to$ (S); (III) $\to$ (S); (IV) $\to$ (R) ✅
- **(C)** (I) $\to$ (Q); (II) $\to$ (R); (III) $\to$ (P); (IV) $\to$ (R)
- **(D)** (I) $\to$ (T); (II) $\to$ (S); (III) $\to$ (P); (IV) $\to$ (T)

**Answer:** B

**Solution:**

If $d$ is common difference of A.P. then $\frac{1}{q} - \frac{1}{p} = 90d$ and $\frac{1}{r} - \frac{1}{p} = 990d$.

equation (3) can be written as $\frac{x}{p} + \frac{y}{q} + \frac{z}{r} = 0$

by augmented matrix method

$\begin{bmatrix} 1 & 1 & 1 & 1 \\ 10 & 100 & 1000 & 0 \\ \frac{1}{p} & \frac{1}{q} & \frac{1}{r} & 0 \end{bmatrix}$

$R_2 \to R_2 - 10R_1$ and $R_3 \to R_3 - \frac{1}{p}R_1$

$\begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & 90 & 990 & -10 \\ 0 & 90d & 990d & -\frac{1}{p} \end{bmatrix}$

$R_3 \to R_3 - dR_2$

$\begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & 90 & 990 & -10 \\ 0 & 0 & 0 & 10d - \frac{1}{p} \end{bmatrix}$

Now if $10d - \frac{1}{p} = 0 \Rightarrow$ infinite solution and $10d - \frac{1}{p} \ne 0 \Rightarrow$ no solution

$\Rightarrow \frac{1}{9}\left(\frac{1}{q} - \frac{1}{p}\right) = \frac{1}{p} \Rightarrow \frac{p}{q} = 10$ hence IV $\to$ R

also, $\frac{1}{99}\left(\frac{1}{r} - \frac{1}{p}\right) = \frac{1}{p} \Rightarrow 100 = \frac{p}{r}$ therefore (II) $\to$ (S)


---

## Q18 · Conic Sections · OK · PDF page 17

Consider the ellipse $\frac{x^2}{4} + \frac{y^2}{3} = 1$. Let $H(\alpha, 0)$, $0 \lt \alpha \lt 2$, be a point. A straight line drawn through $H$ parallel to the y-axis crosses the ellipse and its auxiliary circle at points $E$ and $F$ respectively, in the first quadrant. The tangent to the ellipse at the point $E$ intersects the positive x-axis at a point $G$. Suppose the straight line joining $F$ and the origin makes an angle $\phi$ with the positive x-axis.

List-I

(I) If $\phi = \frac{\pi}{4}$, then the area of the triangle FGH is

(II) If $\phi = \frac{\pi}{3}$, then the area of the triangle FGH is

(III) If $\phi = \frac{\pi}{6}$, then the area of the triangle FGH is

(IV) If $\phi = \frac{\pi}{12}$, then the area of the triangle FGH is

List-II

(P) $\frac{(\sqrt{3}-1)^4}{8}$

(Q) 1

(R) $\frac{3}{4}$

(S) $\frac{1}{2\sqrt{3}}$

(T) $\frac{3\sqrt{3}}{2}$

The correct option is :

- **(A)** (I) $\to$ (R); (II) $\to$ (S); (III) $\to$ (Q); (IV) $\to$ (P)
- **(B)** (I) $\to$ (R); (II) $\to$ (T); (III) $\to$ (S); (IV) $\to$ (P)
- **(C)** (I) $\to$ (Q); (II) $\to$ (T); (III) $\to$ (S); (IV) $\to$ (P) ✅
- **(D)** (I) $\to$ (Q); (II) $\to$ (S); (III) $\to$ (Q); (IV) $\to$ (P)

**Answer:** C

**Solution:**

$H(\alpha, 0)$, $F(2\cos\phi, 2\sin\phi)$ and $E(2\cos\phi, \sqrt{3}\sin\phi)$

tangent at E: $\frac{x}{2}\cos\phi + \frac{y}{\sqrt{3}}\sin\phi = 1$

Hence $G(2\sec\phi, 0)$

area of $\Delta FGH = \frac{1}{2}(2\sec\phi - 2\cos\phi)\cdot 2\sin\phi = 2\sin^2\phi\tan\phi$

<img src="images/jeeadv-2022-p1-mat-q18/1.png" alt="Ellipse with its auxiliary circle, points F(2cos phi, 2sin phi), E(2cos phi, root 3 sin phi), H and G(2sec phi, 0)">

When $\phi = \frac{\pi}{4} \Rightarrow \Delta FGH = 1$

$\phi = \frac{\pi}{3} \Rightarrow \Delta FGH = 2\left(\frac{\sqrt{3}}{2}\right)^2\cdot\sqrt{3} = \frac{3\sqrt{3}}{2}$

Now no need to check (C) option is Answer

$\phi = \frac{\pi}{6} \Rightarrow \Delta FGH = 2\left(\frac{1}{2}\right)^2 \times \frac{1}{\sqrt{3}} = \frac{1}{2\sqrt{3}}$

$\phi = \frac{\pi}{12} \Rightarrow \Delta FGH = 2\sin^2\frac{\pi}{12}\tan\frac{\pi}{12} = \frac{(\sqrt{3}-1)^4}{8}$
