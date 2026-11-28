# 31 Jan 2024 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-01-31-s1/careerpoint_que_1733316087.pdf`


---

## Q61 · Differential Equations · OK · PDF page 19

The solution curve of the differential equation $y\frac{dx}{dy} = x(\log_e x - \log_e y + 1)$, $x \gt 0, y \gt 0$ passing through the point $(e, 1)$ is

- **(A)** $\left|\log_e \frac{x}{y}\right| = y$ ✅
- **(B)** $\left|\log_e \frac{y}{x}\right| = x$
- **(C)** $\left|\log_e \frac{y}{x}\right| = y^2$
- **(D)** $2\left|\log_e \frac{x}{y}\right| = y + 1$

**Answer:** A

**Solution:**

$y\frac{dx}{dy} = x(\log_e x - \log_e y + 1)$

$\frac{dx}{dy} = \frac{x}{y}\left(\log_e \frac{x}{y} + 1\right)$

Let $x = vy$

$\frac{dx}{dy} = v + y\frac{dv}{dy}$

$\Rightarrow v + y\frac{dv}{dy} = v\log_e v + v$

$\Rightarrow y\frac{dv}{dy} = v\log_e v$

$\Rightarrow \int \frac{dv}{v\log_e v} = \int \frac{dy}{y}$

$\Rightarrow \log_e(\log_e v) = \log_e y + \log_e c$

$\Rightarrow |\log_e v| = yc$

$\Rightarrow \left|\log_e\left(\frac{x}{y}\right)\right| = yc$

It passes through $(e, 1)$

$\Rightarrow \log_e e = c \Rightarrow c = 1$

$\Rightarrow y = \left|\log_e\left(\frac{x}{y}\right)\right|$


---

## Q62 · Complex Numbers and Quadratic Equations · OK · PDF page 20

For $0 \lt c \lt b \lt a$, let $(a + b - 2c)x^2 + (b + c - 2a)x + (c + a - 2b) = 0$ and $\alpha \ne 1$ be one of its root. Then, among the two statements

(I) If $\alpha \in (-1, 0)$, then b cannot be the geometric mean of a and c

(II) If $\alpha \in (0, 1)$, then b may be the geometric mean of a and c

- **(A)** Only (I) is true
- **(B)** Only (II) is true
- **(C)** Neither (I) nor (II) is true
- **(D)** Both (I) and (II) are true ✅

**Answer:** D

**Solution:**

$f(x) = (a + b - 2c)x^2 + (b + c - 2a)x + (c + a - 2b)$

Clearly $f(1) = 0 \Rightarrow x = 1$ is a root.

Coefficient of $x^2 = a + b - 2c = (a - c) + (b - c) \gt 0$.

<img src="images/jeemain-2024-01-31-s1-mat-q62/1.png" alt="two upward parabolas through x = 1: one with the other root alpha between 0 and 1, the other with alpha between -1 and 0">

For I, if $\alpha \in (-1, 0) \Rightarrow f(-1)f(0) \lt 0$

$\Rightarrow 2(2a - b - c)(c + a - 2b) \lt 0$

$\Rightarrow c + a - 2b \lt 0$ as $2a - b - c \gt 0$

$\Rightarrow \frac{c + a}{2} \lt b \Rightarrow$ A.M. of a and c is less than b.

Hence b cannot be G.M. of a and c

For II, if $\alpha \in (0, 1) \Rightarrow f(0)f(1^-) \lt 0$

$\Rightarrow c + a - 2b \gt 0$ as $f(1^-) \lt 0$

$\Rightarrow \frac{c + a}{2} \gt b \Rightarrow$ b can be G.M. of a and c.


---

## Q63 · Determinants · OK · PDF page 20

If $f(x) = \begin{vmatrix} x^3 & 2x^2 + 1 & 1 + 3x \\ 3x^2 + 2 & 2x & x^3 + 6 \\ x^3 - x & 4 & x^2 - 2 \end{vmatrix}$ for all $x \in \mathbb{R}$, then $2f(0) + f'(0)$ is equal to

- **(A)** 24
- **(B)** 42 ✅
- **(C)** 48
- **(D)** 18

**Answer:** B

> ⚠️ Solution corrected: the three determinants in f'(0) are -6, 0 and 24 (source printed 6 + 0 + 12); total 18 unchanged

**Solution:**


$$
f'(x) = \begin{vmatrix} 3x^2 & 2x^2 + 1 & 1 + 3x \\ 6x & 2x & x^3 + 6 \\ 3x^2 - 1 & 4 & x^2 - 2 \end{vmatrix} + \begin{vmatrix} x^3 & 4x & 1 + 3x \\ 3x^2 + 2 & 2 & x^3 + 6 \\ x^3 - x & 0 & x^2 - 2 \end{vmatrix} + \begin{vmatrix} x^3 & 2x^2 + 1 & 3 \\ 3x^2 + 2 & 2x & 3x^2 \\ x^3 - x & 4 & 2x \end{vmatrix}
$$



$$
f'(0) = \begin{vmatrix} 0 & 1 & 1 \\ 0 & 0 & 6 \\ -1 & 4 & -2 \end{vmatrix} + \begin{vmatrix} 0 & 0 & 1 \\ 2 & 2 & 6 \\ 0 & 0 & -2 \end{vmatrix} + \begin{vmatrix} 0 & 1 & 3 \\ 2 & 0 & 0 \\ 0 & 4 & 0 \end{vmatrix}
$$


$f'(0) = -6 + 0 + 24$

$f'(0) = 18$


$$
f(0) = \begin{vmatrix} 0 & 1 & 1 \\ 2 & 0 & 6 \\ 0 & 4 & -2 \end{vmatrix}
$$


$f(0) = 12$

$2f(0) + f'(0) = 24 + 18 = 42$


---

## Q64 · Limits and Derivatives · OK · PDF page 21

$\lim\limits_{x \to 0} \frac{e^{2|\sin x|} - 2|\sin x| - 1}{x^2}$

- **(A)** Is equal to −1
- **(B)** Is equal to 2 ✅
- **(C)** Is equal to 1
- **(D)** Does not exist

**Answer:** B

**Solution:**

$\lim\limits_{x \to 0} \frac{e^{2|\sin x|} - 2|\sin x| - 1}{x^2}$

Since, it is an even function

$\Rightarrow$ LHL = RHL

$\text{RHL} = \lim\limits_{x \to 0^+} \frac{e^{2\sin x} - 2\sin x - 1}{x^2}$

$= \lim\limits_{x \to 0^+} \frac{e^{2\sin x}(2\cos x) - 2\cos x}{2x}$

$= \lim\limits_{x \to 0^+} \left(\frac{e^{2\sin x} - 1}{2\sin x}\right)\left(\frac{2\sin x}{x}\right)\cos x$

$= 1 \times 2 \times 1 = 2$


---

## Q65 · Relations and Functions · OK · PDF page 21

If $f(x) = \frac{4x + 3}{6x - 4}, x \ne \frac{2}{3}$ and $(f \circ f)(x) = g(x)$, where $g : \mathbb{R} - \left\lbrace \frac{2}{3} \right\rbrace \to \mathbb{R} - \left\lbrace \frac{2}{3} \right\rbrace$, then $(g \circ g \circ g)(4)$ is equal to

- **(A)** $\frac{19}{20}$
- **(B)** 4 ✅
- **(C)** $-\frac{19}{20}$
- **(D)** −4

**Answer:** B

**Solution:**

Given $f(x) = \frac{4x + 3}{6x - 4}, x \ne \frac{2}{3}$ and $g(x) = (f \circ f)(x)$


$$
= \frac{4\left(\frac{4x + 3}{6x - 4}\right) + 3}{6\left(\frac{4x + 3}{6x - 4}\right) - 4} = \frac{16x + 12 + 18x - 12}{24x + 18 - 24x + 16} = \frac{34x}{34} = x
$$


$\therefore (g \circ g \circ g)(x) = x$

$\Rightarrow (g \circ g \circ g)(4) = 4$


---

## Q66 · Inverse Trigonometric Functions · OK · PDF page 21

For $\alpha, \beta, \gamma \ne 0$, if $\sin^{-1}\alpha + \sin^{-1}\beta + \sin^{-1}\gamma = \pi$ and $(\alpha + \beta + \gamma)(\alpha - \gamma + \beta) = 3\alpha\beta$, then $\gamma$ equals

- **(A)** $\sqrt{3}$
- **(B)** $\frac{\sqrt{3}}{2}$ ✅
- **(C)** $\frac{\sqrt{3} - 1}{2\sqrt{2}}$
- **(D)** $\frac{1}{\sqrt{2}}$

**Answer:** B

**Solution:**

Let $\sin^{-1}\alpha = A$, $\sin^{-1}\beta = B$ and $\sin^{-1}\gamma = C$

$\therefore A + B + C = \pi$

Also, $(\alpha + \beta + \gamma)(\alpha - \gamma + \beta) = 3\alpha\beta$

$\Rightarrow (\alpha + \beta)^2 - \gamma^2 = 3\alpha\beta$

$\Rightarrow \alpha^2 + \beta^2 - \gamma^2 = \alpha\beta$

$\Rightarrow \frac{\alpha^2 + \beta^2 - \gamma^2}{2\alpha\beta} = \frac{1}{2}$

$\Rightarrow \cos C = \frac{1}{2} \Rightarrow C = 60^\circ$

$\therefore \sin C = \frac{\sqrt{3}}{2} = \gamma$


---

## Q67 · Application of Integrals · OK · PDF page 22

The area of the region $\left\lbrace (x, y) : y^2 \le 4x, x \lt 4, \frac{xy(x - 1)(x - 2)}{(x - 3)(x - 4)} \gt 0, x \ne 3 \right\rbrace$ is

- **(A)** $\frac{8}{3}$
- **(B)** $\frac{32}{3}$ ✅
- **(C)** $\frac{16}{3}$
- **(D)** $\frac{64}{3}$

**Answer:** B

**Solution:**

<strong>Case I:</strong> When $y \lt 0$

Then $\frac{xy(x - 1)(x - 2)}{(x - 3)(x - 4)} \gt 0$

$\frac{x(x - 1)(x - 2)}{(x - 3)(x - 4)} \lt 0$

Sign scheme: $-$ before 0, $+$ on $(0, 1)$, $-$ on $(1, 2)$, $+$ on $(2, 3)$, $-$ on $(3, 4)$, $+$ after 4

$x \in (1, 2) \cup (3, 4)$

<strong>Case II:</strong> $y \gt 0$

$\frac{x(x - 1)(x - 2)}{(x - 3)(x - 4)} \gt 0$

$x \in (0, 1) \cup (2, 3)$

Required region

<img src="images/jeemain-2024-01-31-s1-mat-q67/1.png" alt="parabola y^2 = 4x up to x = 4 with strips shaded above the x-axis on (0,1) and (2,3) and below on (1,2) and (3,4)">

So, required area $= \int_0^4 \sqrt{4x}\,dx = \left(2\left(x^{3/2}\right)\frac{2}{3}\right)_0^4 = \frac{4}{3}(4 \times 2 - 0) = \frac{32}{3}$


---

## Q68 · Straight Lines · OK · PDF page 22

Let $\alpha, \beta, \gamma, \delta \in \mathbb{Z}$ and let $A(\alpha, \beta)$, $B(1, 0)$, $C(\gamma, \delta)$ and $D(1, 2)$ be the vertices of a parallelogram ABCD. If $AB = \sqrt{10}$ and the points A and C lie on the line $3y = 2x + 1$, then $2(\alpha + \beta + \gamma + \delta)$ is equal to

- **(A)** 10
- **(B)** 8 ✅
- **(C)** 12
- **(D)** 5

**Answer:** B

**Solution:**

ABCD is a parallelogram so mid-point of AC = mid-point of BD

$\Rightarrow \left(\frac{\alpha + \gamma}{2}, \frac{\beta + \delta}{2}\right) = \left(\frac{1 + 1}{2}, \frac{0 + 2}{2}\right)$

$\Rightarrow \left(\frac{\alpha + \gamma}{2}, \frac{\beta + \delta}{2}\right) = (1, 1)$

$\Rightarrow \alpha + \gamma = 2$ and $\beta + \delta = 2$

So, $2(\alpha + \beta + \gamma + \delta) = 2(2 + 2) = 8$


---

## Q69 · Differential Equations · OK · PDF page 23

Let $y = y(x)$ be the solution of the differential equation $\frac{dy}{dx} = \frac{(\tan x) + y}{\sin x(\sec x - \sin x \tan x)}, x \in \left(0, \frac{\pi}{2}\right)$ satisfying the condition $y\left(\frac{\pi}{4}\right) = 2$. Then $y\left(\frac{\pi}{3}\right)$ is

- **(A)** $\sqrt{3}(2 + \log_e 3)$
- **(B)** $\sqrt{3}(1 + 2\log_e 3)$
- **(C)** $\frac{\sqrt{3}}{2}(2 + \log_e 3)$
- **(D)** $\sqrt{3}(2 + \log_e \sqrt{3})$ ✅

**Answer:** D

**Solution:**

$\frac{dy}{dx} = \frac{\tan x}{\sin x(\sec x - \sin x \tan x)} + \frac{y}{\sin x(\sec x - \sin x \tan x)}$

$\frac{dy}{dx} = \frac{1}{\cos x(\sec x - \sin x \tan x)} + \frac{y}{\sin x(\sec x - \sin^2 x \sec x)}$

$\frac{dy}{dx} = \frac{1}{1 - \sin^2 x} + \frac{y}{\sin x \sec x(1 - \sin^2 x)}$

$\frac{dy}{dx} = \frac{1}{\cos^2 x} + \frac{y}{\sin x \cos x}$

$\frac{dy}{dx} - y(\sec x \,\text{cosec}\, x) = \sec^2 x$

$\text{I.F.} = e^{-\int \frac{1}{\sin x \cos x}dx} = e^{-2\int \text{cosec}\, 2x\, dx} = e^{-\ln \tan x} = \frac{1}{\tan x} = \cot x$

$\therefore y \cot x = \int \frac{1}{\cos^2 x} \cdot \cot x\, dx$

$y \cot x = \int \frac{1}{\sin x \cos x}dx$

$y \cot x = 2\int \text{cosec}\, 2x\, dx$

$y \cot x = \ln \tan x + c$ ...(i)

$y\left(\frac{\pi}{4}\right) = 2$

$\therefore 2\cot \frac{\pi}{4} = \ln \tan \frac{\pi}{4} + c$

$2 = 0 + c \Rightarrow c = 2$

$\therefore y \cot x = \ln \tan x + 2$ (from i)

Put $x = \frac{\pi}{3}$

$y \cot\left(\frac{\pi}{3}\right) = \ln \tan \frac{\pi}{3} + 2$

$y \frac{1}{\sqrt{3}} = \ln \sqrt{3} + 2$

$y = \sqrt{3}\left[\ln(\sqrt{3}) + 2\right]$

Option (4) is correct


---

## Q70 · Continuity and Differentiability · OK · PDF page 24

Let $g(x)$ be a linear function and $f(x) = \begin{cases} g(x), & x \le 0 \\ \left(\frac{1 + x}{2 + x}\right)^{\frac{1}{x}}, & x \gt 0 \end{cases}$, is continuous at $x = 0$. If $f'(1) = f(-1)$, then the value $g(3)$ is

- **(A)** $\log_e\left(\frac{4}{9}\right) - 1$
- **(B)** $\log_e\left(\frac{4}{9e^{1/3}}\right)$ ✅
- **(C)** $\frac{1}{3}\log_e\left(\frac{4}{9}\right) + 1$
- **(D)** $\frac{1}{3}\log_e\left(\frac{4}{9e^{1/3}}\right)$

**Answer:** B

**Solution:**

Let $g(x) = ax + b$; $f(x)$ is continuous at $x = 0$

$\therefore \lim\limits_{x \to 0^+}\left(\frac{1 + x}{2 + x}\right)^{\frac{1}{x}} = \left(\frac{1}{2}\right)^\infty = 0$

$\lim\limits_{x \to 0^-} g(x) = \lim\limits_{x \to 0^-} (ax + b) = b$

So, $b = 0$

Now, $f(x) = \left(\frac{1 + x}{2 + x}\right)^{\frac{1}{x}}$

$\ln f(x) = \frac{1}{x}[\ln(1 + x) - \ln(2 + x)]$

$\frac{1}{f(x)} \cdot f'(x) = \frac{x\left[\frac{1}{1 + x} - \frac{1}{2 + x}\right] - \ln\left(\frac{1 + x}{2 + x}\right)}{x^2}$

$f'(1) = f(1)\left[\frac{\left(\frac{1}{2} - \frac{1}{3}\right) - \ln\left(\frac{2}{3}\right)}{1}\right]$

$f'(1) = \frac{2}{3}\left[\frac{1}{6} - \ln \frac{2}{3}\right]$ ...(1)

Also $f(-1) = a(-1) + b$

$f(-1) = -a$ ...(2)

$\therefore$ from (1) and (2)

$-a = \frac{1}{9} - \frac{2}{3}\ln \frac{2}{3}$

$a = \frac{2}{3}\ln\left(\frac{2}{3}\right) - \frac{1}{9}$

$\therefore g(x) = ax$

$g(3) = 3\left(\frac{2}{3}\ln\left(\frac{2}{3}\right) - \frac{1}{9}\right) = 2\ln\left(\frac{2}{3}\right) - \frac{1}{3}$

$g(3) = \ln \frac{4}{9} - \frac{1}{3} = \ln \frac{4}{9} - \ln e^{1/3} = \ln\left(\frac{4}{9e^{1/3}}\right)$

$g(3) = \log_e\left(\frac{4}{9e^{1/3}}\right)$

Option (2) is correct


---

## Q71 · Three Dimensional Geometry · OK · PDF page 25

The distance of the point $Q(0, 2, -2)$ from the line passing through the point $P(5, -4, 3)$ and perpendicular to the lines $\vec{r} = (-3\hat{i} + 2\hat{k}) + \lambda(2\hat{i} + 3\hat{j} + 5\hat{k}), \lambda \in \mathbb{R}$ and $\vec{r} = (\hat{i} - 2\hat{j} + \hat{k}) + \mu(-\hat{i} + 3\hat{j} + 2\hat{k}), \mu \in \mathbb{R}$ is:

- **(A)** $\sqrt{20}$
- **(B)** $\sqrt{54}$
- **(C)** $\sqrt{86}$
- **(D)** $\sqrt{74}$ ✅

**Answer:** D

**Solution:**


$$
\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 5 \\ -1 & 3 & 2 \end{vmatrix} = \hat{i}(6 - 15) - \hat{j}(4 + 5) + \hat{k}(6 + 3) = -9\hat{i} - 9\hat{j} + 9\hat{k}
$$


Required line

$\frac{x - 5}{1} = \frac{y + 4}{1} = \frac{z - 3}{-1} = \lambda$

$\Rightarrow x = \lambda + 5, y = \lambda - 4, z = -\lambda + 3$

<img src="images/jeemain-2024-01-31-s1-mat-q71/1.png" alt="Q(0, 2, -2) with perpendicular of length d to the line through P(5, -4, 3) meeting it at R(lambda + 5, lambda - 4, -lambda + 3)">

$\overrightarrow{QR} \cdot \vec{l} = (\lambda + 5)1 + (\lambda - 6)1 + (3 - \lambda + 2)(-1) = 0$

$\Rightarrow \lambda = 2$

$R = (7, -2, 1)$

$QR = \sqrt{49 + 16 + 9} = \sqrt{74}$


---

## Q72 · Conic Sections · OK · PDF page 25

If the foci of a hyperbola are same as that of the ellipse $\frac{x^2}{9} + \frac{y^2}{25} = 1$ and the eccentricity of the hyperbola is $\frac{15}{8}$ times the eccentricity of the ellipse, then the smaller focal distance of the point $\left(\sqrt{2}, \frac{14}{3}\sqrt{\frac{2}{5}}\right)$ on the hyperbola, is equal to

- **(A)** $7\sqrt{\frac{2}{5}} + \frac{8}{3}$
- **(B)** $14\sqrt{\frac{2}{5}} - \frac{4}{3}$
- **(C)** $7\sqrt{\frac{2}{5}} - \frac{8}{3}$ ✅
- **(D)** $14\sqrt{\frac{2}{5}} - \frac{16}{3}$

**Answer:** C

> ⚠️ Solution corrected: cross term is (112/3)sqrt(2/5), source printed 28/3

**Solution:**

Foci of hyperbola is same as that of ellipse $\frac{x^2}{9} + \frac{y^2}{25} = 1$

$a_1 = 3, b_1 = 5$

foci $= (0, \pm b_1 e_1)$, $e_1 = \sqrt{1 - \frac{a_1^2}{b_1^2}} = \sqrt{1 - \frac{9}{25}} = \frac{4}{5}$

foci $= \left(0, \pm 5 \cdot \frac{4}{5}\right) = (0, \pm 4)$

Take eccentricity of hyperbola $= e_2$

$e_2 = \frac{15}{8} \times e_1 = \frac{15}{8} \times \frac{4}{5} = \frac{3}{2}$

foci of hyperbola $(0, \pm b_2 e_2) = (0, \pm 4)$

$b_2 \cdot \frac{3}{2} = 4 \Rightarrow b_2 = \frac{8}{3}$

$e_2 = \sqrt{1 + \frac{a_2^2}{b_2^2}} = \sqrt{1 + \frac{9a_2^2}{64}} = \sqrt{\frac{64 + 9a_2^2}{64}}$

$\frac{9}{4} = \frac{64 + 9a_2^2}{64}$

$144 - 64 = 9a_2^2 \Rightarrow a_2^2 = \frac{80}{9}$

Now, smaller focal distance between $\left(\sqrt{2}, \frac{14}{3}\sqrt{\frac{2}{5}}\right)$ and $(0, 4)$


$$
\sqrt{2 + \left(\frac{14}{3}\sqrt{\frac{2}{5}} - 4\right)^2} = \sqrt{\frac{1202}{45} - \frac{112}{3}\sqrt{\frac{2}{5}}}
$$


Which is $7\sqrt{\frac{2}{5}} - \frac{8}{3}$


---

## Q73 · Complex Numbers and Quadratic Equations · OK · PDF page 26

Let a be the sum of all coefficients in the expansion of $(1 - 2x + 2x^2)^{2023}(3 - 4x^2 + 2x^3)^{2024}$ and $b = \lim\limits_{x \to 0}\left(\frac{\int_0^x \frac{\log(1 + t)}{t^{2024} + 1}dt}{x^2}\right)$. If the equations $cx^2 + dx + e = 0$ and $2bx^2 + ax + 4 = 0$ have a common root, where $c, d, e \in \mathbb{R}$, then $d : c : e$ equal

- **(A)** 1 : 1 : 4 ✅
- **(B)** 4 : 1 : 4
- **(C)** 2 : 1 : 4
- **(D)** 1 : 2 : 4

**Answer:** A

**Solution:**

Sum of all coefficients in the expansion of $(1 - 2x + 2x^2)^{2023}(3 - 4x^2 + 2x^3)^{2024}$

Put $x = 1$: $1^{2023} \cdot 1^{2024} = 1$

$a = 1$

$b = \lim\limits_{x \to 0}\left[\frac{\int_0^x \frac{\log(1 + t)}{t^{2024} + 1}dt}{x^2}\right]$

Apply L-Hospital here

$\lim\limits_{x \to 0}\frac{\frac{\log(1 + x)}{x^{2024} + 1}}{2x} = \lim\limits_{x \to 0}\frac{\log(1 + x)}{2x(x^{2024} + 1)}$

Again apply L-Hospital here:

$\lim\limits_{x \to 0}\frac{\frac{1}{1 + x}}{2(x^{2024} + 1) + 2x(2024x^{2023})}$

$b = \frac{1}{2}$

$2bx^2 + ax + 4 = x^2 + x + 4 = 0$

$D \lt 0$

So roots are imaginary. So they occur in pair. So both roots have to be common. It implies ratio of both equations are same as $c, d, e \in \mathbb{R}$; $cx^2 + dx + e = 0$ is same as $x^2 + x + 4 = 0$

$d : c : e = 1 : 1 : 4$


---

## Q74 · Vector Algebra · OK · PDF page 27

Let $\vec{a} = 3\hat{i} + \hat{j} - 2\hat{k}$, $\vec{b} = 4\hat{i} + \hat{j} + 7\hat{k}$ and $\vec{c} = \hat{i} - 3\hat{j} + 4\hat{k}$ be three vectors. If a vector $\vec{p}$ satisfies $\vec{p} \times \vec{b} = \vec{c} \times \vec{b}$ and $\vec{p} \cdot \vec{a} = 0$, then $\vec{p} \cdot (\hat{i} - \hat{j} - \hat{k})$ is equal to

- **(A)** 36
- **(B)** 24
- **(C)** 28
- **(D)** 32 ✅

**Answer:** D

**Solution:**

$\vec{p} \times \vec{b} = \vec{c} \times \vec{b}$

$\Rightarrow (\vec{p} - \vec{c}) \times \vec{b} = 0$

$\Rightarrow \vec{p} = \vec{c} + \lambda\vec{b}$

$\therefore \vec{p} \cdot \vec{a} = 0 \Rightarrow \vec{c} \cdot \vec{a} + \lambda\vec{b} \cdot \vec{a} = 0$

$\Rightarrow \lambda = -\left(\frac{\vec{c} \cdot \vec{a}}{\vec{b} \cdot \vec{a}}\right) = -\frac{(3 \times 1 + 1 \times (-3) + (-2) \times 4)}{(3 \times 4 + 1 \times 1 + (-2) \times 7)} = -8$

Here $\vec{p} = -31\hat{i} - 11\hat{j} - 52\hat{k}$

$\vec{p} \cdot (\hat{i} - \hat{j} - \hat{k}) = 32$


---

## Q75 · Conic Sections · OK · PDF page 27

If one of the diameters of the circle $x^2 + y^2 - 10x + 4y + 13 = 0$ is a chord of another circle C, whose center is the point of intersection of the lines $2x + 3y = 12$ and $3x - 2y = 5$, then the radius of the circle C is:

- **(A)** $3\sqrt{2}$
- **(B)** $\sqrt{20}$
- **(C)** 4
- **(D)** 6 ✅

**Answer:** D

**Solution:**

Given circle $x^2 + y^2 - 10x + 4y + 13 = 0$

<img src="images/jeemain-2024-01-31-s1-mat-q75/1.png" alt="circle with centre O whose diameter PQ is a chord of a larger circle with centre O'(3, 2); O'O is perpendicular to PQ, r marked">

Centre $(O) \equiv (5, -2)$

Radius $(r) = \sqrt{25 + 4 - 13} = 4$

Point of intersection of $2x + 3y = 12$ and $3x - 2y = 5$ is $(3, 2)$

$\Rightarrow$ Centre of C $(O') = (3, 2)$

$d = OO' = \sqrt{(5 - 3)^2 + (-2 - 2)^2} = \sqrt{20}$

Radius of C $= \sqrt{r^2 + d^2} = \sqrt{16 + 20} = 6$


---

## Q76 · Determinants · OK · PDF page 28

If the system of linear equations

$x - 2y + z = -4$

$2x + \alpha y + 3z = 5$

$3x - y + \beta z = 3$

has infinitely many solutions, then $12\alpha + 13\beta$ is equal to

- **(A)** 64
- **(B)** 58 ✅
- **(C)** 60
- **(D)** 54

**Answer:** B

**Solution:**


$$
\Delta_2 = \begin{vmatrix} 1 & -4 & 1 \\ 2 & 5 & 3 \\ 3 & 3 & \beta \end{vmatrix} = 0
$$


$(5\beta - 9) + 4(2\beta - 9) - 9 = 0$

$\Rightarrow \beta = \frac{54}{13}$


$$
\Delta_3 = \begin{vmatrix} 1 & -2 & -4 \\ 2 & \alpha & 5 \\ 3 & -1 & 3 \end{vmatrix} = 0
$$


$\Rightarrow (3\alpha + 5) + 2(-9) - 4(-2 - 3\alpha) = 0$

$\Rightarrow \alpha = \frac{1}{3}$

$\Rightarrow 12\alpha + 13\beta = 4 + 54 = 58$


---

## Q77 · Sequences and Series · OK · PDF page 28

The sum of the series $\frac{1}{1 - 3 \cdot 1^2 + 1^4} + \frac{2}{1 - 3 \cdot 2^2 + 2^4} + \frac{3}{1 - 3 \cdot 3^2 + 3^4} + \ldots$ up to 10-terms is

- **(A)** $-\frac{55}{109}$ ✅
- **(B)** $-\frac{45}{109}$
- **(C)** $\frac{55}{109}$
- **(D)** $\frac{45}{109}$

**Answer:** A

**Solution:**

$T_r = \frac{r}{1 - 3r^2 + r^4} = \frac{r}{(r^4 - 2r^2 + 1) - r^2} = \frac{1}{2}\left[\frac{1}{r^2 - r - 1} - \frac{1}{r^2 + r - 1}\right]$

Sum of 10 terms is


$$
\sum_{r=1}^{10} T_r = \frac{1}{2}[-1 - 1] + \frac{1}{2}\left[1 - \frac{1}{5}\right] + \frac{1}{2}\left[\frac{1}{5} - \frac{1}{11}\right] + \ldots + \frac{1}{2}\left[\frac{1}{89} - \frac{1}{109}\right]
$$


$= \frac{1}{2}\left[-1 - \frac{1}{109}\right] = \frac{-55}{109}$


---

## Q78 · Probability · OK · PDF page 29

Two marbles are drawn in succession from a box containing 10 red, 30 white, 20 blue and 15 orange marbles, with replacement being made after each drawing. Then the probability, that first drawn marble is red and second drawn marble is white, is

- **(A)** $\frac{4}{75}$ ✅
- **(B)** $\frac{2}{3}$
- **(C)** $\frac{2}{25}$
- **(D)** $\frac{4}{25}$

**Answer:** A

**Solution:**

Total marbles $= 10 + 30 + 20 + 15 = 75$

R : drawing a red marble in 1<sup>st</sup>

W : drawing a white marble in 2<sup>nd</sup>

$\Rightarrow P(R \cap W) = \left(\frac{10}{75}\right)\left(\frac{30}{75}\right) = \left(\frac{300}{75}\right) \times \frac{1}{75} = \frac{4}{75}$


---

## Q79 · Complex Numbers and Quadratic Equations · OK · PDF page 29

Let S be the set of positive integral values of a for which $\frac{ax^2 + 2(a + 1)x + 9a + 4}{x^2 - 8x + 32} \lt 0, \forall x \in \mathbb{R}$. Then, the number of elements in S is:

- **(A)** 0 ✅
- **(B)** $\infty$
- **(C)** 3
- **(D)** 1

**Answer:** A

**Solution:**

$x^2 - 8x + 32 \gt 0 \;\forall x \in \mathbb{R}$ as discriminant of this quadratic is $64 - 4 \times 32 \lt 0$

$\Rightarrow ax^2 + 2(a + 1)x + 9a + 4 \lt 0 \;\forall x \in \mathbb{R}$

$\Rightarrow$ Only possible when $a \lt 0$ and $D \lt 0$

$\Rightarrow$ Since S is set of positive values of a $\Rightarrow$ S is a null set

$\Rightarrow n(S) = 0$


---

## Q80 · Probability · OK · PDF page 29

Three rotten apples are accidently mixed with fifteen good apples. Assuming the random variable x to be the number of rotten apples in a draw of two apples, the variance of x is

- **(A)** $\frac{57}{153}$
- **(B)** $\frac{37}{153}$
- **(C)** $\frac{47}{153}$
- **(D)** $\frac{40}{153}$ ✅

**Answer:** D

**Solution:**

<table><tr><th>X</th><th>0</th><th>1</th><th>2</th></tr><tr><td>P(x)</td><td>$\frac{35}{51}$</td><td>$\frac{15}{51}$</td><td>$\frac{1}{51}$</td></tr></table>

$P(X = 0) = \frac{{}^{15}C_2}{{}^{18}C_2} = \frac{35}{51}$

$P(X = 1) = \frac{{}^{15}C_1 \times {}^{3}C_1}{{}^{18}C_2} = \frac{15}{51}$

$P(X = 2) = \frac{{}^{3}C_2}{{}^{18}C_2} = \frac{1}{51}$

$\mu_x = \sum XP(X) = 0 \times \frac{35}{51} + \frac{1 \times 15}{51} + \frac{2 \times 1}{51} = \frac{17}{51}$

$\sigma_x^2 = \text{Variance} = \left(\sum X^2 P(X)\right) - \mu_x^2$

$= \left(0 \times \frac{35}{51} + \frac{1 \times 15}{51} + \frac{4 \times 1}{51}\right) - \left(\frac{17}{51}\right)^2$

$= \frac{19}{51} - \left(\frac{17}{51}\right)^2 = \frac{19}{51} - \frac{1}{9} = \frac{40}{153}$


---

## Q81 · Application of Derivatives · OK · PDF page 30

Let $S = (-1, \infty)$ and $f : S \to \mathbb{R}$ be defined as $f(x) = \int_{-1}^{x} (e^t - 1)^{11}(2t - 1)^5(t - 2)^7(t - 3)^{12}(2t - 10)^{61}\,dt$.

Let p = sum of squares of the values of x, where f(x) attains local maxima on S, and q = sum of the values of x, where f(x) attains local minima on S. Then, the value of $p^2 + 2q$ is \_\_\_\_\_\_


**Answer:** 27 (± 0)

**Solution:**

$f'(x) = (e^x - 1)^{11}(2x - 1)^5(x - 2)^7(x - 3)^{12}(2x - 10)^{61} = 0$

Point of extremum $= 0, \frac{1}{2}, 2, 3, 5$

Sign of $f'(x)$: $+$ on $(-1, 0)$, $-$ on $\left(0, \frac{1}{2}\right)$, $+$ on $\left(\frac{1}{2}, 2\right)$, $-$ on $(2, 3)$, $-$ on $(3, 5)$, $+$ after 5

maxima $= \left\lbrace 0, 2 \right\rbrace$

minima $= \left\lbrace \frac{1}{2}, 5 \right\rbrace$

$p = 0 + (2)^2 = 4$

$q = \frac{1}{2} + 5 = \frac{11}{2}$

$p^2 + 2q = 16 + \frac{11}{2} \times 2 = 27$


---

## Q82 · Complex Numbers and Quadratic Equations · OK · PDF page 30

If $\alpha$ denotes the number of solutions of $|1 - i|^x = 2^x$ and $\beta = \left(\frac{|z|}{\arg(z)}\right)$, where $z = \frac{\pi}{4}(1 + i)^4\left[\frac{1 - \sqrt{\pi}i}{\sqrt{\pi} + i} + \frac{\sqrt{\pi} - i}{1 + \sqrt{\pi}i}\right]$, $i = \sqrt{-1}$, then the distance of the point $(\alpha, \beta)$ from the line $4x - 3y = 7$ is \_\_\_\_\_\_


**Answer:** 3 (± 0)

**Solution:**

$z = \frac{\pi}{4}(1 + i)^4\left[\frac{\sqrt{\pi} - \pi i - i - \sqrt{\pi}}{\pi + 1} + \frac{\sqrt{\pi} - i - \pi i - \sqrt{\pi}}{1 + \pi}\right] = \frac{-\pi}{2}i(1 + i)^4$

$|z| = \left|\frac{-\pi}{2}\right||i||1 + i|^4 = 2\pi$

$z = \frac{-\pi}{2}(-4i) = 2\pi i \Rightarrow \arg(z) = \frac{\pi}{2}$

$\Rightarrow \beta = \frac{2\pi}{\frac{\pi}{2}} = 4$

Also $|1 - i|^x = 2^x$

$(\sqrt{2})^x = 2^x \Rightarrow x = 0$

$\Rightarrow$ 1 solution $\Rightarrow \alpha = 1$

Now perpendicular distance of $4x - 3y = 7$ from $(1, 4)$

$\left|\frac{4(1) - 3(4) - 7}{5}\right| = 3$


---

## Q83 · Permutations and Combinations · OK · PDF page 31

The total number of words (with or without meaning) that can be formed out of the letters of the word 'DISTRIBUTION' taken four at a time, is equal to


**Answer:** 3734 (± 0)

**Solution:**

I $\rightarrow$ 3, T $\rightarrow$ 2, D, S, R, B, U, O, N $\rightarrow$ 1.

All distinct $= {}^9C_4 \times 4! = 3024$

2 Alike + 2 different $= {}^2C_1 \times {}^8C_2 \times \frac{4!}{2!} = 672$

2 Alike + 2 other Alike $= {}^2C_2 \times \frac{4!}{2!2!} = 6$

3 Alike + 1 different $= {}^1C_1 \times {}^8C_1 \times \frac{4!}{3!} = 32$

Total words = 3734


---

## Q84 · Conic Sections · OK · PDF page 31

Let the foci and length of the latus rectum of an ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1, a \gt b$ be $(\pm 5, 0)$ and $\sqrt{50}$, respectively. Then, the square of the eccentricity of the hyperbola $\frac{x^2}{b^2} - \frac{y^2}{a^2b^2} = 1$ equals


**Answer:** 51 (± 0)

**Solution:**

$ae = 5$

$\frac{2b^2}{a} = \sqrt{50} \Rightarrow b^2 = \frac{5\sqrt{2}}{2}a$

$b^2 = a^2(1 - e^2)$

$\frac{5\sqrt{2}}{2} = a(1 - e^2)$

$\Rightarrow \frac{5}{e}(1 - e^2) = \frac{5}{\sqrt{2}}$

$\sqrt{2}(5 - 5e^2) = 5e$

$\Rightarrow 5\sqrt{2}e^2 + 5e - 5\sqrt{2} = 0$

$\sqrt{2}e^2 + e - \sqrt{2} = 0$

$\Rightarrow e = -\sqrt{2}$ (rejected), $e = \frac{1}{\sqrt{2}}$

from $ae = 5 \Rightarrow a = 5\sqrt{2}$ and $b^2 = 25$

Now eccentricity of $\frac{x^2}{b^2} - \frac{y^2}{a^2b^2} = 1$

$e^2 = 1 + \frac{a^2b^2}{b^2} = 1 + a^2 = 51$


---

## Q85 · Relations and Functions · OK · PDF page 32

Let $A = \left\lbrace 1, 2, 3, 4 \right\rbrace$ and $R = \left\lbrace (1, 2), (2, 3), (1, 4) \right\rbrace$ be a relation on A. Let S be the equivalence relation on A such that $R \subset S$ and the number of elements in S is n. Then, the minimum value of n is \_\_\_\_\_\_


**Answer:** 16 (± 0)

**Solution:**

$A = \left\lbrace 1, 2, 3, 4 \right\rbrace$

$R = \left\lbrace (1, 2), (2, 3), (1, 4) \right\rbrace$

S is equivalence for $R \subset S$ and reflexive $\left\lbrace (1, 1), (2, 2), (3, 3), (4, 4) \right\rbrace$

for symmetric $\left\lbrace (2, 1), (4, 1), (3, 2) \right\rbrace$

for transitive $\left\lbrace (1, 3), (3, 1), (4, 2), (2, 4) \right\rbrace$

Now set

$S = \left\lbrace (1, 1), (2, 2), (3, 3), (4, 4), (1, 2), (2, 3), (1, 4), (4, 3), (3, 4), (2, 1), (4, 1), (3, 2), (1, 3), (3, 1), (4, 2), (2, 4) \right\rbrace$

$n(S) = 16$


---

## Q86 · Three Dimensional Geometry · OK · PDF page 32

Let Q and R be the feet of perpendiculars from the point $P(a, a, a)$ on the lines $x = y, z = 1$ and $x = -y, z = -1$ respectively. If $\angle QPR$ is a right angle, then $12a^2$ is equal to \_\_\_\_\_\_


**Answer:** 12 (± 0)

**Solution:**

Q $(\lambda, \lambda, 1)$ is the foot of the perpendicular from $P(a, a, a)$ on the line $\frac{x}{1} = \frac{y}{1} = \frac{z - 1}{0}$

$\overrightarrow{PQ} \cdot (\hat{i} + \hat{j}) = 0$

$\Rightarrow (\lambda - a) + (\lambda - a) = 0$

$\Rightarrow \lambda = a$

$\Rightarrow Q(a, a, 1)$

R $(t, -t, -1)$ is the foot of the perpendicular from $P(a, a, a)$ on the line $\frac{x}{1} = \frac{y}{-1} = \frac{z + 1}{0}$

$\overrightarrow{PR} \cdot (\hat{i} - \hat{j}) = 0$

$\Rightarrow (t - a) - (-t - a) = 0$

$\Rightarrow t = 0$

$\Rightarrow R(0, 0, -1)$

$\therefore \overrightarrow{PQ} \cdot \overrightarrow{PR} = 0$

$((1 - a)\hat{k}) \cdot (-a\hat{i} - a\hat{j} - (a + 1)\hat{k}) = 0$

$\Rightarrow a^2 = 1$

$12a^2 = 12$


---

## Q87 · Binomial Theorem · OK · PDF page 33

In the expansion of $(1 + x)(1 - x^2)\left(1 + \frac{3}{x} + \frac{3}{x^2} + \frac{1}{x^3}\right)^5, x \ne 0$, the sum of the coefficients of $x^3$ and $x^{-13}$ is equal to \_\_\_\_\_\_


**Answer:** 118 (± 0)

**Solution:**

$E(x) = \frac{1}{x^{15}}(1 + x)(1 - x^2)(1 + 3x + 3x^2 + x^3)^5$

$= \frac{1}{x^{15}}(1 + x)(1 - x)(1 + x)(1 + x)^{15}$

$= \frac{1}{x^{15}}(1 - x)(1 + x)^{17}$

$= \frac{(1 + x)^{17}}{x^{15}} - \frac{(1 + x)^{17}}{x^{14}}$

$\Rightarrow$ Coefficient of $x^3$ in $E(x) = 0 - 1 = -1$

Coefficient of $x^{-13}$ in $E(x) = {}^{17}C_2 - {}^{17}C_1 = 136 - 17 = 119$

$\Rightarrow$ Sum = 118


---

## Q88 · Integrals · OK · PDF page 33

If the integral $525\int_0^{\frac{\pi}{2}} \sin 2x \cos^{\frac{11}{2}} x\left(1 + \cos^{\frac{5}{2}} x\right)^{\frac{1}{2}}dx$ is equal to $(n\sqrt{2} - 64)$, then n is equal to \_\_\_\_\_\_


**Answer:** 176 (± 0)

**Solution:**

$I = 525\int_0^{\frac{\pi}{2}} \sin 2x \cos^{\frac{11}{2}} x\left(1 + \cos^{\frac{5}{2}} x\right)^{\frac{1}{2}}dx$

$= 525\int_0^{\frac{\pi}{2}} 2\sin x \cos x \cos^{\frac{11}{2}} x\left(1 + \cos^{\frac{5}{2}} x\right)^{\frac{1}{2}}dx$

$= 1050\int_0^{\frac{\pi}{2}} \sin x \cos^{\frac{13}{2}} x\left(1 + \cos^{\frac{5}{2}} x\right)^{\frac{1}{2}}dx$

Put $\left(1 + \cos^{\frac{5}{2}} x\right) = t \Rightarrow \frac{5}{2}\cos^{\frac{3}{2}} x(-\sin x)dx = dt$

$I = 1050\int_2^1 -\frac{2}{5}\cos^5 x \cdot \sqrt{t}\,dt = -420\int_2^1 (t - 1)^2\sqrt{t}\,dt$

$= 420\int_1^2 \left(t^{\frac{5}{2}} - 2t^{\frac{3}{2}} + t^{\frac{1}{2}}\right)dt$

$= 420\left[\frac{2}{7}t^{\frac{7}{2}} - 2 \times \frac{2}{5}t^{\frac{5}{2}} + \frac{2}{3}t^{\frac{3}{2}}\right]_1^2$

$= 420\left(\sqrt{2}\left(\frac{16}{7} - \frac{16}{5} + \frac{4}{3}\right) - \left(\frac{2}{7} - \frac{4}{5} + \frac{2}{3}\right)\right)$

$= 176\sqrt{2} - 64$

$\Rightarrow n = 176$


---

## Q89 · Integrals · OK · PDF page 34

Let $f : \mathbb{R} \to \mathbb{R}$ be a function defined by $f(x) = \frac{4^x}{4^x + 2}$ and $M = \int_{f(a)}^{f(1-a)} x\sin^4(x(1 - x))dx$, $N = \int_{f(a)}^{f(1-a)} \sin^4(x(1 - x))dx$; $a \ne \frac{1}{2}$. If $\alpha M = \beta N$, $\alpha, \beta \in \mathbb{N}$, then the least value of $\alpha^2 + \beta^2$ is equal to \_\_\_\_\_\_


**Answer:** 5 (± 0)

**Solution:**

$f(x) + f(1 - x) = \frac{4^x}{4^x + 2} + \frac{4^{1-x}}{4^{1-x} + 2} = \frac{4^x}{4^x + 2} + \frac{4}{4 + 2 \cdot 4^x} = \frac{4^x + 2}{4^x + 2} = 1$

$\Rightarrow M = \int_{f(a)}^{f(1-a)} x\sin^4(x(1 - x))dx$

$x \to f(a) + f(1 - a) - x = 1 - x$

$M = \int_{f(a)}^{f(1-a)} (1 - x)\sin^4((1 - x)x)dx$

$M = N - M \Rightarrow \frac{M}{N} = \frac{1}{2} = \frac{\beta}{\alpha}$

$\Rightarrow (\alpha^2 + \beta^2)_{\text{least}} = 1 + 4 = 5$


---

## Q90 · Vector Algebra · OK · PDF page 34

Let $\vec{a}$ and $\vec{b}$ be two vectors such that $|\vec{a}| = 1$, $|\vec{b}| = 4$, and $\vec{a} \cdot \vec{b} = 2$. If $\vec{c} = (2\vec{a} \times \vec{b}) - 3\vec{b}$ and the angle between $\vec{b}$ and $\vec{c}$ is $\alpha$, then $192\sin^2\alpha$ is equal to


**Answer:** 48 (± 0)

**Solution:**

$\vec{c} = (2\vec{a} \times \vec{b}) - 3\vec{b}$

$|\vec{c}|^2 = |(2\vec{a} \times \vec{b}) - 3\vec{b}|^2 = \left(2|\vec{a} \times \vec{b}|\right)^2 + |3\vec{b}|^2 - 12(\vec{a} \times \vec{b}) \cdot \vec{b} = 4\left(|\vec{a}|^2|\vec{b}|^2 - (\vec{a} \cdot \vec{b})^2\right) + 9|\vec{b}|^2$

$= 4(16 - 4) + 144 = 192$

$\vec{b} \cdot \vec{c} = -3\vec{b} \cdot \vec{b} = -48$

$|\vec{b}||\vec{c}|\cos\alpha = -48$

$\cos\alpha = \frac{-48}{4 \times \sqrt{192}} = -\frac{12}{\sqrt{192}}$

$\sin^2\alpha = 1 - \frac{144}{192} \Rightarrow 192\sin^2\alpha = 48$
