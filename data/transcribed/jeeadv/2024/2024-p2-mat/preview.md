# JEE Advanced 2024 Paper 2 · Maths

17 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2024/paper2/resonance_mathematics.pdf`


---

## Q1 · Inverse Trigonometric Functions · OK · PDF page 2

Considering only the principal values of the inverse trigonometric functions, the value of


$$
\tan\left(\sin^{-1}\left(\frac{3}{5}\right)-2\cos^{-1}\left(\frac{2}{\sqrt{5}}\right)\right)
$$


is

- **(A)** $\frac{7}{24}$
- **(B)** $\frac{-7}{24}$ ✅
- **(C)** $\frac{-5}{24}$
- **(D)** $\frac{5}{24}$

**Answer:** B

**Solution:**

Let $\sin^{-1}\left(\frac{3}{5}\right)=\theta \Rightarrow \sin\theta=\frac{3}{5} \Rightarrow \tan\theta=\frac{3}{4}$

Let $\cos^{-1}\left(\frac{2}{\sqrt{5}}\right)=\phi \Rightarrow \tan\phi=\frac{1}{2}$, so $\tan 2\phi=\frac{2\tan\phi}{1-\tan^2\phi}=\frac{4}{3}$

$\tan(\theta-2\phi)=\dfrac{\tan\theta-\tan2\phi}{1+\tan\theta\tan2\phi}=\dfrac{\frac{3}{4}-\frac{4}{3}}{1+\frac{3}{4}\cdot\frac{4}{3}}=\dfrac{-7}{24}$


---

## Q2 · Application of Integrals · OK · PDF page 2

Let $S=\{(x,y)\in\mathbb{R}\times\mathbb{R}: x\ge 0,\ y\ge 0,\ y^2\le 4x,\ y^2\le 12-2x$ and $3y+\sqrt{8}\,x\le 5\sqrt{8}\}$. If the area of the region $S$ is $\alpha\sqrt{2}$, then $\alpha$ is equal to

- **(A)** $\frac{17}{2}$
- **(B)** $\frac{17}{3}$ ✅
- **(C)** $\frac{17}{4}$
- **(D)** $\frac{17}{5}$

**Answer:** B

**Solution:**

<img src="images/jeeadv-2024-p2-mat-q2/1.png" alt="the region bounded by the parabolas y^2 = 4x and y^2 = 12 - 2x and the line 3y + sqrt(8) x = 5 sqrt(8), with the points (0,0), (2,0), (5,0), (6,0) and (2, sqrt(8)) marked">

$\text{Area}=\displaystyle\int_0^2 2\sqrt{x}\,dx+\frac{1}{2}(3)\sqrt{8}=\frac{2}{3}(2)\sqrt{8}+\frac{1}{2}(3)\sqrt{8}=\frac{17\sqrt{2}}{3}$

$\text{Area}=\alpha\sqrt{2}=\dfrac{17\sqrt{2}}{3}\Rightarrow \alpha=\dfrac{17}{3}$


---

## Q3 · Limits and Derivatives · OK · PDF page 3

Let $k\in\mathbb{R}$. If $\displaystyle\lim_{x\to 0^+}\left(\sin(\sin kx)+\cos x+x\right)^{\frac{2}{x}}=e^{6}$, then the value of $k$ is

- **(A)** 1
- **(B)** 2 ✅
- **(C)** 3
- **(D)** 4

**Answer:** B

**Solution:**

$\displaystyle\lim_{x\to0^+}\left(\sin(\sin kx)+\cos x+x\right)^{\frac{2}{x}}=e^{6}$  ($1^\infty$ form)

$\displaystyle\lim_{x\to0^+}2\left(\frac{\sin(\sin kx)+\cos x+x-1}{x}\right)=6$

L'H&ocirc;pital's rule:

$6=\displaystyle\lim_{x\to0^+}2\left(\cos(\sin kx)\cos(kx)\,k-\sin x+1\right)$

$6=2(1\cdot1\cdot k-0+1)\Rightarrow k=3-1=2$


---

## Q4 · Relations and Functions · OK · PDF page 3

Let $f:\mathbb{R}\to\mathbb{R}$ be a function defined by


$$
f(x)=\begin{cases}x^{2}\sin\left(\dfrac{\pi}{x^{2}}\right), & \text{if } x\neq 0,\\ 0, & \text{if } x=0.\end{cases}
$$


Then which of the following statements is TRUE?

- **(A)** $f(x)=0$ has infinitely many solutions in the interval $\left[\frac{1}{10^{10}},\infty\right)$.
- **(B)** $f(x)=0$ has no solutions in the interval $\left[\frac{1}{\pi},\infty\right)$.
- **(C)** The set of solutions of $f(x)=0$ in the interval $\left(0,\frac{1}{10^{10}}\right)$ is finite.
- **(D)** $f(x)=0$ has more than 25 solutions in the interval $\left(\frac{1}{\pi^{2}},\frac{1}{\pi}\right)$. ✅

**Answer:** D

**Solution:**

If $x\neq0$, then $x^{2}\sin\left(\dfrac{\pi}{x^{2}}\right)=0\Rightarrow \dfrac{\pi}{x^{2}}=n\pi\Rightarrow x^{2}=\dfrac{1}{n}$

(A) $\dfrac{1}{10^{10}}\le x\lt\infty\Rightarrow (10^{10})^{2}\ge n\gt0\Rightarrow$ finite values of $n$

(B) $\dfrac{1}{\pi}\le x\lt\infty\Rightarrow(\pi)^{2}\ge n\gt0\Rightarrow$ finite values of $n$

(C) $0\lt x\lt\dfrac{1}{10^{10}}\Rightarrow\infty\gt n\gt(10^{10})^{2}\Rightarrow$ infinite values of $n$

(D) $\dfrac{1}{\pi^{2}}\le x\le\dfrac{1}{\pi}\Rightarrow\pi^{4}\ge n\ge\pi^{2}\Rightarrow n=10,11,12,13,\ldots,99$


---

## Q5 · Limits and Derivatives · OK · PDF page 4

Let $S$ be the set of all $(\alpha,\beta)\in\mathbb{R}\times\mathbb{R}$ such that


$$
\lim_{x\to\infty}\frac{\sin(x^{2})(\log_e x)^{\alpha}\sin\left(\frac{1}{x^{2}}\right)}{x^{\alpha\beta}(\log_e(1+x))^{\beta}}=0.
$$


Then which of the following is (are) correct?

- **(A)** $(-1,3)\in S$
- **(B)** $(-1,1)\in S$ ✅
- **(C)** $(1,-1)\in S$ ✅
- **(D)** $(1,-2)\in S$

**Answer:** B, C

**Solution:**

$\displaystyle\lim_{x\to\infty}\frac{\sin(x^{2})(\ln x)^{\alpha}\dfrac{\sin\left(\frac{1}{x^{2}}\right)}{\frac{1}{x^{2}}}\cdot\dfrac{1}{x^{2}}}{x^{\alpha\beta}(\ln(1+x))^{\beta}}=0$

$\displaystyle\lim_{x\to\infty}\frac{\sin(x^{2})(\ln x)^{\alpha-\beta}}{x^{\alpha\beta+2}}=0$, since when $x\to\infty$, $\sin x^{2}$ is finite and $\ln x\simeq\ln(1+x)$.

(A) $\alpha=-1,\beta=3$: $\displaystyle\lim_{x\to\infty}\frac{x}{(\ln x)^{4}}\left(\frac{\infty}{\infty}\text{ form}\right)\to\infty$

(B) $\alpha=-1,\beta=1$: $\displaystyle\lim_{x\to\infty}\frac{1}{x(\ln x)^{2}}\left(\frac{1}{\infty}\right)\to0$

(C) $\alpha=1,\beta=-1$: $\displaystyle\lim_{x\to\infty}\frac{(\ln x)^{2}}{x}\left(\frac{\infty}{\infty}\text{ form}\right)\to0$

(D) $\alpha=1,\beta=-2$: $\displaystyle\lim_{x\to\infty}\frac{(\ln x)^{3}}{1}\to\infty$


---

## Q6 · Three Dimensional Geometry · OK · PDF page 4

A straight line drawn from the point $P(1,3,2)$, parallel to the line $\frac{x-2}{1}=\frac{y-4}{2}=\frac{z-6}{1}$, intersects the plane $L_1: x-y+3z=6$ at the point $Q$. Another straight line which passes through $Q$ and is perpendicular to the plane $L_1$ intersects the plane $L_2: 2x-y+z=-4$ at the point $R$.

Then which of the following statements is (are) TRUE?

- **(A)** The length of the line segment $PQ$ is $\sqrt{6}$ ✅
- **(B)** The coordinates of $R$ are $(1,6,3)$
- **(C)** The centroid of the triangle $PQR$ is $\left(\frac{4}{3},\frac{14}{3},\frac{5}{3}\right)$ ✅
- **(D)** The perimeter of the triangle $PQR$ is $\sqrt{2}+\sqrt{6}+\sqrt{11}$

**Answer:** A, C

**Solution:**

The line through $P(1,3,2)$ parallel to the given line is $\dfrac{x-1}{1}=\dfrac{y-3}{2}=\dfrac{z-2}{1}=\lambda$, so $Q(\lambda+1,2\lambda+3,\lambda+2)$.

$Q$ lies on $x-y+3z=6$: $\lambda+1-2\lambda-3+3\lambda+6=6\Rightarrow2\lambda=2\Rightarrow\lambda=1$, so $Q(2,5,3)$.

The line through $Q(2,5,3)$ perpendicular to the plane $L_1$ is $\dfrac{x-2}{1}=\dfrac{y-5}{-1}=\dfrac{z-3}{3}=\mu$, so $R(\mu+2,-\mu+5,3\mu+3)$.

$R$ lies on $2x-y+z=-4$: $2\mu+4+\mu-5+3\mu+3=-4\Rightarrow6\mu=-6\Rightarrow\mu=-1$, so $R(1,6,0)$.

Centroid of $\triangle PQR$: $\left(\dfrac{4}{3},\dfrac{14}{3},\dfrac{5}{3}\right)$

$PQ=\sqrt{1+4+1}=\sqrt{6}$; perimeter of $\triangle PQR=\sqrt{6}+\sqrt{11}+\sqrt{13}$


---

## Q7 · Conic Sections · OK · PDF page 4

Let $A_1,B_1,C_1$ be three points in the $xy$-plane. Suppose that the lines $A_1C_1$ and $B_1C_1$ are tangents to the curve $y^2=8x$ at $A_1$ and $B_1$, respectively. If $O=(0,0)$ and $C_1=(-4,0)$, then which of the following statements is (are) TRUE?

- **(A)** The length of the line segment $OA_1$ is $4\sqrt{3}$ ✅
- **(B)** The length of the line segment $A_1B_1$ is 16
- **(C)** The orthocentre of the triangle $A_1B_1C_1$ is $(0,0)$ ✅
- **(D)** The orthocentre of the triangle $A_1B_1C_1$ is $(1,0)$

**Answer:** A, C

**Solution:**

<img src="images/jeeadv-2024-p2-mat-q7/1.png" alt="the parabola y^2 = 8x with the tangents from C1 on the negative x-axis touching it at A1 above and B1 below the axis">

$a=2$, $A_1(2t_1^2,4t_1)$, $B_1(2t_2^2,4t_2)$, $C_1(2t_1t_2,\,2(t_1+t_2))=(-4,0)$

$t_1t_2=-2$, $t_1+t_2=0\Rightarrow t_1=-t_2$, so $t_1^2=2$, $t_1=\pm\sqrt{2}$

$A_1(4,4\sqrt{2})$, $B_1(4,-4\sqrt{2})$

(A) $OA_1=\sqrt{16+16\times2}=4\sqrt{3}$

(B) $A_1B_1=8\sqrt{2}$

(C)

<img src="images/jeeadv-2024-p2-mat-q7/2.png" alt="the triangle A1 B1 C1 with C1(-4, 0), A1(4, 4 sqrt 2), B1(4, -4 sqrt 2), the line y = 0 and the altitude from A1 meeting C1B1 at M at a right angle">

Equation of $AM$: $y-4\sqrt{2}=\sqrt{2}(x-4)$; at $y=0$: $-4\sqrt{2}=\sqrt{2}(x-4)\Rightarrow x=0$

Orthocentre is (0, 0).


---

## Q8 · Relations and Functions · OK · PDF page 7

Let $f:\mathbb{R}\to\mathbb{R}$ be a function such that $f(x+y)=f(x)+f(y)$ for all $x,y\in\mathbb{R}$, and $g:\mathbb{R}\to(0,\infty)$ be a function such that $g(x+y)=g(x)g(y)$ for all $x,y\in\mathbb{R}$. If $f\left(\frac{-3}{5}\right)=12$ and $g\left(\frac{-1}{3}\right)=2$, then the value of


$$
\left(f\left(\frac{1}{4}\right)+g(-2)-8\right)g(0)
$$


is \_\_\_\_\_\_\_\_.


**Answer:** 51 (± 0)

**Solution:**

Since $f(x+y)=f(x)+f(y)$, $f(x)=kx$. But $f\left(\frac{-3}{5}\right)=12\Rightarrow k=-20$, so $f(x)=-20x$.

Again $g(x+y)=g(x)g(y)\Rightarrow g(x)=a^{x}$. But $g\left(\frac{-1}{3}\right)=2\Rightarrow a=\frac{1}{8}$, so $g(x)=\left(\frac{1}{8}\right)^{x}$.

Now $\left[f\left(\frac{1}{4}\right)+g(-2)-8\right]g(0)=(-5+64-8)\cdot1=51$


---

## Q9 · Probability · OK · PDF page 7

A bag contains $N$ balls out of which 3 balls are white, 6 balls are green, and the remaining balls are blue. Assume that the balls are identical otherwise. Three balls are drawn randomly one after the other without replacement. For $i=1,2,3$, let $W_i$, $G_i$ and $B_i$ denote the events that the ball drawn in the $i^{\text{th}}$ draw is a white ball, green ball, and blue ball, respectively. If the probability $P(W_1\cap G_2\cap B_3)=\frac{2}{5N}$ and the conditional probability $P(B_3\mid W_1\cap G_2)=\frac{2}{9}$, then $N$ equals \_\_\_\_\_\_.


**Answer:** 11 (± 0)

**Solution:**

There are 3 white, 6 green and $(N-9)$ blue balls.

$P(W_1\cap G_2\cap B_3)=\dfrac{2}{5N}\Rightarrow\dfrac{3}{N}\cdot\dfrac{6}{N-1}\cdot\dfrac{N-9}{N-2}=\dfrac{2}{5N}\Rightarrow5\times9(N-9)=(N-1)(N-2)$

$\Rightarrow45N-405=N^{2}-3N+2\Rightarrow N^{2}-48N+407=0\Rightarrow(N-11)(N-37)=0$, so $N=11,37$

Again $P\left(\dfrac{B_3}{W_1\cap G_2}\right)=\dfrac{2}{9}\Rightarrow\dfrac{P(W_1\cap G_2\cap B_3)}{P(W_1\cap G_2)}=\dfrac{2}{9}\Rightarrow\dfrac{\frac{2}{5N}}{\frac{3}{N}\cdot\frac{6}{N-1}}=\dfrac{2}{9}$

$\dfrac{N-1}{5\times3\times6}=\dfrac{1}{9}\Rightarrow N-1=10\Rightarrow N=11$


---

## Q10 · Application of Derivatives · OK · PDF page 8

Let the function $f:\mathbb{R}\to\mathbb{R}$ be defined by


$$
f(x)=\frac{\sin x}{e^{\pi x}}\cdot\frac{x^{2023}+2024x+2025}{x^{2}-x+3}+\frac{2}{e^{\pi x}}\cdot\frac{x^{2023}+2024x+2025}{x^{2}-x+3}.
$$


Then the number of solutions of $f(x)=0$ in $\mathbb{R}$ is \_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$f(x)=\dfrac{(\sin x+2)(x^{2023}+2024x+2025)}{e^{\pi x}(x^{2}-x+3)}$

Clearly $\sin x+2\gt0$, $x^{2}-x+3\gt0$ and $e^{\pi x}\gt0$ for all $x\in\mathbb{R}$.

$f(x)=0\Rightarrow x^{2023}+2024x+2025=0$. Let $g(x)=x^{2023}+2024x+2025$; $g'(x)=2023x^{2022}+2024\gt0$.

So $g(x)$ is strictly increasing, and $f(x)=0$ has only one real root.


---

## Q11 · Vector Algebra · OK · PDF page 8

Let $\vec{p}=2\hat{i}+\hat{j}+3\hat{k}$ and $\vec{q}=\hat{i}-\hat{j}+\hat{k}$. If for some real numbers $\alpha$, $\beta$, and $\gamma$, we have


$$
15\hat{i}+10\hat{j}+6\hat{k}=\alpha(2\vec{p}+\vec{q})+\beta(\vec{p}-2\vec{q})+\gamma(\vec{p}\times\vec{q}),
$$


then the value of $\gamma$ is \_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$\vec{p}\times\vec{q}=\begin{vmatrix}\hat{i}&\hat{j}&\hat{k}\\2&1&3\\1&-1&1\end{vmatrix}=4\hat{i}+\hat{j}-3\hat{k}$

$15\hat{i}+10\hat{j}+6\hat{k}=\alpha(5\hat{i}+\hat{j}+7\hat{k})+\beta(3\hat{j}+\hat{k})+\gamma(4\hat{i}+\hat{j}-3\hat{k})$

$5\alpha+4\gamma=15$  ...(1)

$\alpha+3\beta+\gamma=10$  ...(2)

$7\alpha+\beta-3\gamma=6\Rightarrow21\alpha+3\beta-9\gamma=18$  ...(3)

(3) $-$ (2): $20\alpha-10\gamma=8$

(1) $\times4$: $20\alpha+16\gamma=60$

Subtracting: $26\gamma=52\Rightarrow\gamma=2$


---

## Q12 · Conic Sections · OK · PDF page 8

A normal with slope $\frac{1}{\sqrt{6}}$ is drawn from the point $(0,-\alpha)$ to the parabola $x^{2}=-4ay$, where $a\gt0$. Let $L$ be the line passing through $(0,-\alpha)$ and parallel to the directrix of the parabola. Suppose that $L$ intersects the parabola at two points $A$ and $B$. Let $r$ denote the length of the latus rectum and $s$ denote the square of the length of the line segment $AB$. If $r:s=1:16$, then the value of $24a$ is \_\_\_\_.


**Answer:** 12 (± 0)

**Solution:**

<img src="images/jeeadv-2024-p2-mat-q12/1.png" alt="the downward parabola x^2 = -4ay with its vertex at the origin, the normal through the point (0, -alpha) and the horizontal dashed line y = -alpha">

Slope of normal $=\dfrac{4a}{2x_1}\Rightarrow\dfrac{2a}{x_1}=\dfrac{1}{\sqrt{6}}$

$x_1=2a\sqrt{6}$ and $y_1=\dfrac{4a^{2}\times6}{-4a}=-6a$, where $(x_1,y_1)$ is the point of contact.

Equation of normal: $y+6a=\dfrac{1}{\sqrt{6}}(x-2a\sqrt{6})$

$y$-intercept $=-6a-2a=-8a=-\alpha$, so $\alpha=8a$  ...(1)

Now $r=4a$, and for $AB$, solve $y=-\alpha$ with $x^{2}=-4ay$: $x=\pm2\sqrt{a\alpha}$.

So $AB=4\sqrt{a\alpha}$ and $AB^{2}=16a\alpha$.

$\dfrac{r}{s}=\dfrac{1}{16}\Rightarrow\dfrac{4a}{16a\alpha}=\dfrac{1}{16}\Rightarrow\alpha=4$, and from (1) $8a=4$, so $a=\dfrac{1}{2}$.

Hence $24a=12$.


---

## Q13 · Integrals · OK · PDF page 9

Let the function $f:[1,\infty)\to\mathbb{R}$ be defined by


$$
f(t)=\begin{cases}(-1)^{n+1}2, & \text{if } t=2n-1,\ n\in\mathbb{N}, \dfrac{(2n+1-t)}{2}f(2n-1)+\dfrac{(t-(2n-1))}{2}f(2n+1), & \text{if } 2n-1\lt t\lt2n+1,\ n\in\mathbb{N}.\end{cases}
$$


Define $g(x)=\displaystyle\int_1^x f(t)\,dt$, $x\in(1,\infty)$. Let $\alpha$ denote the number of solutions of the equation $g(x)=0$ in the interval $(1,8]$ and $\beta=\displaystyle\lim_{x\to1^+}\frac{g(x)}{x-1}$. Then the value of $\alpha+\beta$ is equal to \_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

$f(1)=2$ ($t=1,n=1$), $f(3)=-2$ ($t=3,n=2$), $f(5)=2$ ($t=5,n=3$).

When $t\in(1,3)$, $n=1$: $f(t)=\dfrac{3-t}{2}f(1)+\dfrac{t-1}{2}f(3)=3-t-t+1=4-2t$.

Similarly we can form f(x):


$$
f(x)=\begin{cases}2, & x=1\\4-2x, & x\in(1,3)\\-2, & x=3\\2x-8, & x\in(3,5)\\2, & x=5\\12-2x, & x\in(5,7)\\-2, & x=7\\2x-16, & x\in(7,9)\end{cases}
$$


The graph of f(x) is:

<img src="images/jeeadv-2024-p2-mat-q13/1.png" alt="graph of f(x): a zigzag starting at 2 at x = 1, falling to -2 at x = 3, rising to 2 at x = 5, falling to -2 at x = 7 and rising again towards x = 9">

$g(x)=\displaystyle\int_1^x f(t)\,dt=0$ when the signed area is 0. Obviously at $x=3,5,7$ the area is 0 (3 solutions), so $g(x)=0$ at $x=3,5,7$ and $\alpha=3$.

Now $\beta=\displaystyle\lim_{x\to1^+}\frac{g(x)}{x-1}$. By L'H&ocirc;pital's rule $=\displaystyle\lim_{x\to1^+}g'(x)=\lim_{x\to1^+}f(x)=\lim_{x\to1^+}(4-2x)=2$.

Hence $\alpha+\beta=5$.


---

## Q14 · Relations and Functions · OK · PDF page 10

Let $S=\{1,2,3,4,5,6\}$ and $X$ be the set of all relations $R$ from $S$ to $S$ that satisfy both the following properties:

i. $R$ has exactly 6 elements.

ii. For each $(a,b)\in R$, we have $|a-b|\ge2$.

Let $Y=\{R\in X:$ The range of $R$ has exactly one element$\}$ and $Z=\{R\in X: R$ is a function from $S$ to $S\}$.

Let $n(A)$ denote the number of elements in a set $A$.

If $n(X)={}^{m}C_{6}$, then the value of $m$ is \_\_\_\_\_\_\_\_.


**Answer:** 20 (± 0.01)

**Solution:**

Elements in $R$ can be $(1,3),(1,4),(1,5),(1,6),(2,4),(2,5),(2,6),(3,5),(3,6),(4,6)$ and $(3,1),(4,1),(5,1),(6,1),(4,2),(5,2),(6,2),(5,3),(6,3),(6,4)$.

Now there are 20 elements in total, so $n(X)={}^{20}C_{6}$. Hence $m=20$.


---

## Q15 · Relations and Functions · OK · PDF page 10

Let $S=\{1,2,3,4,5,6\}$ and $X$ be the set of all relations $R$ from $S$ to $S$ that satisfy both the following properties:

i. $R$ has exactly 6 elements.

ii. For each $(a,b)\in R$, we have $|a-b|\ge2$.

Let $Y=\{R\in X:$ The range of $R$ has exactly one element$\}$ and $Z=\{R\in X: R$ is a function from $S$ to $S\}$.

Let $n(A)$ denote the number of elements in a set $A$.

If the value of $n(Y)+n(Z)$ is $k^{2}$, then $|k|$ is \_\_\_\_\_\_\_\_.


**Answer:** 36 (± 0.01)

**Solution:**

$n(Y)=0$.

For $n(Z)$, a function from $S$ to $S$ is formed by choosing exactly one element for each first coordinate. For 1, exactly one element can be selected from $(1,3),(1,4),(1,5),(1,6)$, that is 4 ways. Similarly for the others.

So the total is $4\times3\times3\times3\times3\times4$, so $n(Z)=16\times81$.

Now $n(Y)+n(Z)=k^{2}\Rightarrow0+16\times81=k^{2}\Rightarrow|k|=36$.


---

## Q16 · Integrals · OK · PDF page 11

Let $f:\left[0,\frac{\pi}{2}\right]\to[0,1]$ be the function defined by $f(x)=\sin^{2}x$ and let $g:\left[0,\frac{\pi}{2}\right]\to[0,\infty)$ be the function defined by $g(x)=\sqrt{\frac{\pi x}{2}-x^{2}}$.

The value of $2\displaystyle\int_0^{\pi/2}f(x)g(x)\,dx-\int_0^{\pi/2}g(x)\,dx$ is \_\_\_\_\_\_\_\_.


**Answer:** 0 (± 0)

**Solution:**

$g(x)=\sqrt{\dfrac{\pi^{2}}{16}-\left(\dfrac{\pi}{4}-x\right)^{2}}=g\left(\dfrac{\pi}{2}-x\right)$

Let $I=\displaystyle\int_0^{\pi/2}f(x)g(x)\,dx$. By the property $\displaystyle\int_0^{2a}h(x)\,dx=\int_0^{a}\left(h(x)+h(2a-x)\right)dx$:

$I=\displaystyle\int_0^{\pi/4}\left(\sin^{2}x\,g(x)+\cos^{2}x\,g\left(\frac{\pi}{2}-x\right)\right)dx=\int_0^{\pi/4}g(x)\,dx$

$\displaystyle\int_0^{\pi/2}g(x)\,dx=2\int_0^{\pi/4}g(x)\,dx=2I$

So $2\displaystyle\int_0^{\pi/2}f(x)g(x)\,dx-\int_0^{\pi/2}g(x)\,dx=2I-2I=0$.


---

## Q17 · Integrals · OK · PDF page 11

Let $f:\left[0,\frac{\pi}{2}\right]\to[0,1]$ be the function defined by $f(x)=\sin^{2}x$ and let $g:\left[0,\frac{\pi}{2}\right]\to[0,\infty)$ be the function defined by $g(x)=\sqrt{\frac{\pi x}{2}-x^{2}}$.

The value of $\dfrac{16}{\pi^{3}}\displaystyle\int_0^{\pi/2}f(x)g(x)\,dx$ is \_\_\_\_\_\_\_\_.


**Answer:** 0.25 (± 0.01)

**Solution:**

Let $y=g(x)\Rightarrow y=\sqrt{\dfrac{\pi^{2}}{16}-\left(x-\dfrac{\pi}{4}\right)^{2}}$, that is $\left(x-\dfrac{\pi}{4}\right)^{2}+y^{2}=\dfrac{\pi^{2}}{16}$, a semicircle of radius $\dfrac{\pi}{4}$.

<img src="images/jeeadv-2024-p2-mat-q17/1.png" alt="a circle of radius pi/4 centred at x = pi/4 on the x-axis, the upper half shaded, with the origin O on its left edge">

The area of the semicircle is $\displaystyle\int_0^{\pi/2}g(x)\,dx=\dfrac{\pi}{2}\left(\dfrac{\pi}{4}\right)^{2}$, and $I=\displaystyle\int_0^{\pi/2}f(x)g(x)\,dx=\dfrac{1}{2}\int_0^{\pi/2}g(x)\,dx=\dfrac{\pi}{4}\left(\dfrac{\pi}{4}\right)^{2}$.

$\dfrac{16}{\pi^{3}}\displaystyle\int_0^{\pi/2}f(x)g(x)\,dx=\dfrac{16}{\pi^{3}}\times\dfrac{\pi}{4}\left(\dfrac{\pi}{4}\right)^{2}=\dfrac{1}{4}=0.25$
