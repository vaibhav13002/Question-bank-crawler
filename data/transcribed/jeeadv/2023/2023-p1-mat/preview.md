# JEE Advanced 2023 Paper 1 · Maths

17 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2023/paper1/resonance_mathematics-10.pdf`


---

## Q1 · Relations and Functions · OK · PDF page 3

Let $S=(0,1)\cup(1,2)\cup(3,4)$ and $T=\{0,1,2,3\}$. Then which of the following statements is(are) true?

- **(A)** There are infinitely many functions from $S$ to $T$ ✅
- **(B)** There are infinitely many strictly increasing functions from $S$ to $T$
- **(C)** The number of continuous functions from $S$ to $T$ is at most 120 ✅
- **(D)** Every continuous function from $S$ to $T$ is differentiable ✅

**Answer:** A, C, D

**Solution:**

The domain $S$ contains infinitely many elements while the co-domain $T$ contains only four (finite) elements, so there is no strictly increasing function from $S$ to $T$, and there are infinitely many functions from $S$ to $T$.

For a continuous function, each of the intervals $(0,1)$, $(1,2)$ and $(3,4)$ must map to exactly one element of $\{0,1,2,3\}$, so every continuous function is also differentiable on its domain, and the number of continuous functions is $4\times4\times4=64$.


---

## Q2 · Conic Sections · OK · PDF page 4

Let $T_1$ and $T_2$ be two distinct common tangents to the ellipse $E:\dfrac{x^2}{6}+\dfrac{y^2}{3}=1$ and the parabola $P: y^2=12x$. Suppose that the tangent $T_1$ touches $P$ and $E$ at the points $A_1$ and $A_2$, respectively and the tangent $T_2$ touches $P$ and $E$ at the points $A_4$ and $A_3$, respectively. Then which of the following statements is(are) true?

- **(A)** The area of the quadrilateral $A_1A_2A_3A_4$ is 35 square units ✅
- **(B)** The area of the quadrilateral $A_1A_2A_3A_4$ is 36 square units
- **(C)** The tangents $T_1$ and $T_2$ meet the $x$-axis at the point $(-3,0)$ ✅
- **(D)** The tangents $T_1$ and $T_2$ meet the $x$-axis at the point $(-6,0)$

**Answer:** A, C

**Solution:**

$P: y^2=12x$ ...(1)

$E: \dfrac{x^2}{6}+\dfrac{y^2}{3}=1$ ...(2)

Since $y=mx+\dfrac{3}{m}$ ...(3) is any tangent of $P$, for a common tangent $c^2=a^2m^2+b^2$

$\Rightarrow \dfrac{9}{m^2}=6m^2+3\ \Rightarrow\ \dfrac{3}{m^2}=2m^2+1$

$\Rightarrow 2m^4+m^2-3=0$

$2m^4+3m^2-2m^2-3=0$

$2m^2(m^2-1)+3(m^2-1)=0$

<img src="images/jeeadv-2023-p1-mat-q2/1.png" alt="the ellipse and the parabola with their two common tangents y = x + 3 and y = x - 3 meeting at (-3, 0); the tangents touch the parabola at A1(3, 6) and A4(3, -6) and the ellipse at A2(-2, 1) and A3(-2, -1)">

$\Rightarrow m=\pm1$

$\therefore$ the common tangents are $y=x+3$ and $y=-x-3$.

The tangents intersect each other at $(-3,0)$.

Since $A_1\left(\dfrac{a}{m^2},\dfrac{2a}{m}\right)\equiv A_1(3,6)$, we get $A_4(3,-6)$.

Finding $A_2$: the tangent $y=x+3$, i.e. $x-y+3=0$, is compared with $\dfrac{xx_1}{6}+\dfrac{yy_1}{3}=1$:

$\dfrac{x_1/6}{1}=\dfrac{y_1/3}{-1}=\dfrac{1}{-3}$

$\dfrac{x_1}{6}=\dfrac{y_1}{-3}=\dfrac{1}{-3}$

$\therefore x_1=-2,\ y_1=1$

$\therefore A_2(-2,1)$

$\therefore A_3(-2,-1)$

$\therefore$ Area of the quadrilateral $=\dfrac{1}{2}(2+12)\times5=7\times5=35$


---

## Q3 · Application of Integrals · OK · PDF page 5

Let $f:[0,1]\to[0,1]$ be the function defined by $f(x)=\dfrac{x^3}{3}-x^2+\dfrac{5}{9}x+\dfrac{17}{36}$. Consider the square region $S=[0,1]\times[0,1]$. Let $G=\{(x,y)\in S: y>f(x)\}$ be called the green region and $R=\{(x,y)\in S: y\lt f(x)\}$ be called the red region. Let $L_h=\{(x,h)\in S: x\in[0,1]\}$ be the horizontal line drawn at a height $h\in[0,1]$. Then which of the following statements is(are) true?

- **(A)** There exists an $h\in\left[\dfrac{1}{4},\dfrac{2}{3}\right]$ such that the area of the green region above the line $L_h$ equals the area of the green region below the line $L_h$
- **(B)** There exists an $h\in\left[\dfrac{1}{4},\dfrac{2}{3}\right]$ such that the area of the red region above the line $L_h$ equals the area of the red region below the line $L_h$ ✅
- **(C)** There exists an $h\in\left[\dfrac{1}{4},\dfrac{2}{3}\right]$ such that the area of the green region above the line $L_h$ equals the area of the red region below the line $L_h$ ✅
- **(D)** There exists an $h\in\left[\dfrac{1}{4},\dfrac{2}{3}\right]$ such that the area of the red region above the line $L_h$ equals the area of the green region below the line $L_h$ ✅

**Answer:** B, C, D

**Solution:**

$f(x)=\dfrac{x^3}{3}-x^2+\dfrac{5}{9}x+\dfrac{17}{36}$

<img src="images/jeeadv-2023-p1-mat-q3/1.png" alt="graph of y = f(x) on [0, 1]: it starts at 17/36, rises to a maximum value 181/324 at x = 1/3 and then falls to 13/36 at x = 1; the heights 1/4, 2/3, 3/4 and 1 are marked on the y-axis">

$f'(x)=x^2-2x+\dfrac{5}{9}=(x-1)^2-1+\dfrac{5}{9}=(x-1)^2-\left(\dfrac{2}{3}\right)^2$

$=\left(x-1-\dfrac{2}{3}\right)\left(x-1+\dfrac{2}{3}\right)=\left(x-\dfrac{5}{3}\right)\left(x-\dfrac{1}{3}\right)$

$f'(x)$ is positive for $x\lt\dfrac{1}{3}$, negative for $\dfrac{1}{3}\lt x\lt\dfrac{5}{3}$, so $f$ has its maximum on $[0,1]$ at $x=\dfrac{1}{3}$.

$f\left(\dfrac{1}{3}\right)=\dfrac{1}{81}-\dfrac{1}{9}+\dfrac{5}{27}+\dfrac{17}{36}=\dfrac{4-36+60+153}{324}=\dfrac{181}{324}$

$R=\displaystyle\int_0^1\left(\dfrac{x^3}{3}-x^2+\dfrac{5}{9}x+\dfrac{17}{36}\right)dx=\dfrac{1}{12}-\dfrac{1}{3}+\dfrac{5}{18}+\dfrac{17}{36}=\dfrac{3-12+10+17}{36}=\dfrac{1}{2}$, so $G=R=\dfrac{1}{2}$.

Let the line be $y=h$.

For option (A): $(1-h)\times1=\dfrac{1}{4}\Rightarrow h=\dfrac{3}{4}$, which is not in $\left[\dfrac{1}{4},\dfrac{2}{3}\right]$, so option (A) is incorrect.

For option (B): $h\times1=\dfrac{1}{4}\Rightarrow h=\dfrac{1}{4}$, so option (B) is correct.

For options (C) and (D): let $A(h)=R_h-G_h$, where $R_h$ is the area of the red region above the line $L_h$ and $G_h$ is the area of the green region below the line $L_h$.

At $h=\dfrac{13}{36}$, $G_h=0\Rightarrow A\left(\dfrac{13}{36}\right)=R_h-0>0$.

At $h=\dfrac{181}{324}$, $R_h=0\Rightarrow A\left(\dfrac{181}{324}\right)=0-G_h\lt0$.

So by the intermediate value property there exists $h=h_1$ where $A(h_1)=0$ and $h_1\in\left(\dfrac{13}{36},\dfrac{181}{324}\right)$,

as $\dfrac{9}{36}=\dfrac{1}{4}\lt\dfrac{13}{36}$ and $\dfrac{181}{324}\lt\dfrac{216}{324}=\dfrac{2}{3}$.

Options (C) and (D) are correct.


---

## Q4 · Limits and Derivatives · OK · PDF page 7

Let $f:(0,1)\to\mathbb{R}$ be the function defined as $f(x)=\sqrt{n}$ if $x\in\left[\dfrac{1}{n+1},\dfrac{1}{n}\right)$ where $n\in\mathbb{N}$. Let $g:(0,1)\to\mathbb{R}$ be a function such that $\displaystyle\int_{x^2}^{x}\sqrt{\dfrac{1-t}{t}}\,dt\lt g(x)\lt2\sqrt{x}$ for all $x\in(0,1)$. Then $\displaystyle\lim_{x\to0}f(x)g(x)$

- **(A)** does NOT exist
- **(B)** is equal to 1
- **(C)** is equal to 2 ✅
- **(D)** is equal to 3

**Answer:** C

**Solution:**

$f(x)=\sqrt{n},\ x\in\left[\dfrac{1}{n+1},\dfrac{1}{n}\right)$ and $\displaystyle\int_{x^2}^{x}\sqrt{\dfrac{1-t}{t}}\,dt\lt g(x)\lt2\sqrt{x}$

$\Rightarrow\displaystyle\lim_{x\to0}g(x)=0$

also $\displaystyle\lim_{x\to0}f(x)=\lim_{n\to\infty}f(x)=\infty$

$\displaystyle\lim_{x\to0}f(x)\cdot g(x)$ is of the form $0\times\infty$.

Since $\dfrac{1}{n+1}\le x\lt\dfrac{1}{n}$, $n+1\ge\dfrac{1}{x}>n$, so $\sqrt{\dfrac{1-x}{x}}\lt f(x)\le\dfrac{1}{\sqrt{x}}$.

$\displaystyle\lim_{x\to0^+}\left(\int_{x^2}^{x}\sqrt{\dfrac{1-t}{t}}\,dt\right)\sqrt{\dfrac{1-x}{x}}\lt\lim_{x\to0^+}f(x)g(x)\lt\lim_{x\to0^+}2\sqrt{x}\,\dfrac{1}{\sqrt{x}}=2$

Consider $\displaystyle\lim_{x\to0^+}\left(\int_{x^2}^{x}\sqrt{\dfrac{1-t}{t}}\,dt\right)\sqrt{\dfrac{1-x}{x}}=\lim_{x\to0^+}\dfrac{\displaystyle\int_{x^2}^{x}\sqrt{\dfrac{1-t}{t}}\,dt}{\sqrt{\dfrac{x}{1-x}}}$

$=\displaystyle\lim_{x\to0^+}\dfrac{1\cdot\sqrt{\dfrac{1-x}{x}}-2x\sqrt{\dfrac{1-x^2}{x^2}}}{\dfrac{1}{2}\sqrt{\dfrac{1-x}{x}}\left(\dfrac{1\cdot(1-x)-x(-1)}{(1-x)^2}\right)}$

$=\displaystyle\lim_{x\to0^+}\dfrac{2-4x\sqrt{\dfrac{1+x}{x}}}{\dfrac{1}{(1-x)^2}}=2$

$\therefore\displaystyle\lim_{x\to0^+}f(x)g(x)=2$


---

## Q5 · Three Dimensional Geometry · OK · PDF page 8

Let $Q$ be the cube with the set of vertices $\{(x_1,x_2,x_3)\in\mathbb{R}^3: x_1,x_2,x_3\in\{0,1\}\}$. Let $F$ be the set of all twelve lines containing the diagonals of the six faces of the cube $Q$. Let $S$ be the set of all four lines containing the main diagonals of the cube $Q$; for instance, the line passing through the vertices $(0,0,0)$ and $(1,1,1)$ is in $S$. For lines $\ell_1$ and $\ell_2$, let $d(\ell_1,\ell_2)$ denote the shortest distance between them. Then the maximum value of $d(\ell_1,\ell_2)$, as $\ell_1$ varies over $F$ and $\ell_2$ varies over $S$, is

- **(A)** $\dfrac{1}{\sqrt{6}}$ ✅
- **(B)** $\dfrac{1}{\sqrt{8}}$
- **(C)** $\dfrac{1}{\sqrt{3}}$
- **(D)** $\dfrac{1}{\sqrt{12}}$

**Answer:** A

**Solution:**

<img src="images/jeeadv-2023-p1-mat-q5/1.png" alt="the unit cube with vertices O(0,0,0), A(1,0,0), B(0,1,0), C(0,0,1), D(1,0,1), E(1,1,0), F(0,1,1) and G(1,1,1)">

DR's of $OG$: 1, 1, 1

DR's of $AF$: $-1$, 1, 1

DR's of $CE$: 1, 1, $-1$

DR's of $BD$: 1, $-1$, 1

Equation of line $OG$: $\dfrac{x}{1}=\dfrac{y}{1}=\dfrac{z}{1}$

Equation of line $AB$: $\dfrac{x-1}{1}=\dfrac{y}{-1}=\dfrac{z}{0}$

Normal to both the lines $=\begin{vmatrix}\hat{i}&\hat{j}&\hat{k}\\1&1&1\\1&-1&0\end{vmatrix}=\hat{i}+\hat{j}-2\hat{k}$

$\overrightarrow{OA}=\hat{i}$

S.D. $=\dfrac{\left|\hat{i}\cdot(\hat{i}+\hat{j}-2\hat{k})\right|}{\left|\hat{i}+\hat{j}-2\hat{k}\right|}=\dfrac{1}{\sqrt{6}}$


---

## Q6 · Probability · OK · PDF page 9

Let $X=\left\{(x,y)\in\mathbb{Z}\times\mathbb{Z}:\dfrac{x^2}{8}+\dfrac{y^2}{20}\lt1\text{ and }y^2\lt5x\right\}$. Three distinct points $P$, $Q$ and $R$ are randomly chosen from $X$. Then the probability that $P$, $Q$ and $R$ form a triangle whose area is a positive integer, is

- **(A)** $\dfrac{71}{220}$
- **(B)** $\dfrac{73}{220}$ ✅
- **(C)** $\dfrac{79}{220}$
- **(D)** $\dfrac{83}{220}$

**Answer:** B

**Solution:**

$\dfrac{x^2}{8}+\dfrac{y^2}{20}\lt1$ and $y^2\lt5x$

<img src="images/jeeadv-2023-p1-mat-q6/1.png" alt="the ellipse x^2/8 + y^2/20 = 1 and the parabola y^2 = 5x intersecting at the points (2, root 10) and (2, minus root 10); the point (1, root 5) is marked on the parabola and (2 root 2, 0) on the x-axis">

Solving the corresponding equations: $\dfrac{x^2}{8}+\dfrac{x}{4}=1\Rightarrow x^2+2x=8\Rightarrow x=2,-4$.

$X=\{(1,1),(1,0),(1,-1),(1,2),(1,-2),(2,3),(2,2),(2,1),(2,0),(2,-1),(2,-2),(2,-3)\}$

$n(S)={}^{12}C_3$

$E$ = the event of selecting three points in which two points are either on $x=1$ or $x=2$ but the distance between them is even.

$n(E)=4\times7+9\times5=28+45=73$

$P(E)=\dfrac{73}{{}^{12}C_3}=\dfrac{73}{220}$


---

## Q7 · Conic Sections · OK · PDF page 9

Let $P$ be a point on the parabola $y^2=4ax$, where $a>0$. The normal to the parabola at $P$ meets the $x$-axis at a point $Q$. The area of the triangle $PFQ$, where $F$ is the focus of the parabola, is 120. If the slope $m$ of the normal and $a$ are both positive integers, then the pair $(a,m)$ is

- **(A)** $(2,3)$ ✅
- **(B)** $(1,3)$
- **(C)** $(2,4)$
- **(D)** $(3,4)$

**Answer:** A

**Solution:**

$2yy'=4a$

The slope of the normal to the parabola at the point $P(at^2,2at)$ is $m=-\dfrac{2at\times2}{4a}$, so $m=-t$.

The equation of the normal at $P(at^2,2at)$ is $y-2at=-t(x-at^2)$, so $Q(2a+at^2,0)$.

Area of $\triangle PFQ=\dfrac{1}{2}\left|\begin{matrix}at^2&2at&1\\2a+at^2&0&1\\a&0&1\end{matrix}\right|=120$

$\left|\dfrac{2at}{2}\left(a+at^2\right)\right|=120$

$\left|a^2t(1+t^2)\right|=120$

$\left|2^2\times3(1+3^2)\right|=120$

So $m=3,\ a=2$.


---

## Q8 · Inverse Trigonometric Functions · OK · PDF page 10

Let $\tan^{-1}(x)\in\left(-\dfrac{\pi}{2},\dfrac{\pi}{2}\right)$, for $x\in\mathbb{R}$. Then the number of real solutions of the equation $\sqrt{1+\cos(2x)}=\sqrt{2}\tan^{-1}(\tan x)$ in the set $\left(-\dfrac{3\pi}{2},-\dfrac{\pi}{2}\right)\cup\left(-\dfrac{\pi}{2},\dfrac{\pi}{2}\right)\cup\left(\dfrac{\pi}{2},\dfrac{3\pi}{2}\right)$ is equal to


**Answer:** 3 (± 0)

**Solution:**

$\sqrt{1+\cos2x}=\sqrt{2}\tan^{-1}(\tan x)$

$\Rightarrow\sqrt{2}\,|\cos x|=\sqrt{2}\tan^{-1}(\tan x)$

$\Rightarrow|\cos x|=\tan^{-1}(\tan x)$

<img src="images/jeeadv-2023-p1-mat-q8/1.png" alt="graphs of y = |cos x| (three arches) and y = tan^-1(tan x) (three rising line segments with open ends) on the interval from -3 pi/2 to 3 pi/2, intersecting at three points">

The graphs intersect at 3 points, so the number of solutions is 3.


---

## Q9 · Application of Integrals · OK · PDF page 10

Let $n\ge2$ be a natural number and $f:[0,1]\to\mathbb{R}$ be the function defined by


$$
f(x)=\begin{cases}n(1-2nx)&\text{if }0\le x\le\dfrac{1}{2n}\\2n(2nx-1)&\text{if }\dfrac{1}{2n}\le x\le\dfrac{3}{4n}\\4n(1-nx)&\text{if }\dfrac{3}{4n}\le x\le\dfrac{1}{n}\\\dfrac{n}{n-1}(nx-1)&\text{if }\dfrac{1}{n}\le x\le1\end{cases}
$$


If $n$ is such that the area of the region bounded by the curves $x=0$, $x=1$, $y=0$ and $y=f(x)$ is 4, then the maximum value of the function $f$ is


**Answer:** 8 (± 0)

**Solution:**

<img src="images/jeeadv-2023-p1-mat-q9/1.png" alt="graph of y = f(x) on [0, 1]: it falls from (0, n) to zero at x = 1/(2n), rises to a peak at x = 3/(4n), falls to zero at x = 1/n and rises again to (1, n); the maximum height n is marked by a dashed line">

$4=\dfrac{1}{2}\cdot n\cdot\dfrac{1}{2n}+\dfrac{1}{2}\cdot\dfrac{1}{2n}\cdot n+\dfrac{1}{2}\left(1-\dfrac{1}{n}\right)\cdot n$

$n=8$

Maximum value of $f(x)=n$

$\Rightarrow\left(f(x)\right)_{\max}=8$


---

## Q10 · Sequences and Series · OK · PDF page 11

Let $7\overbrace{5\ldots5}^{r}7$ denote the $(r+2)$ digit number where the first and the last digits are 7 and the remaining $r$ digits are 5. Consider the sum $S=77+757+7557+\ldots+7\overbrace{5\ldots5}^{98}7$. If $S=\dfrac{7\overbrace{5\ldots5}^{99}7+m}{n}$, where $m$ and $n$ are natural numbers less than 3000, then the value of $m+n$ is


**Answer:** 1219 (± 0)

**Solution:**

LHS $=7(10+10^2+10^3+\ldots+10^{99})+50\left(1+11+111+\ldots+\underbrace{11\ldots11}_{98}\right)+99\times7$

$=\dfrac{7\times10^{100}}{9}-\dfrac{70}{9}+\dfrac{50}{9}\left[(10-1)+(10^2-1)+\ldots+(10^{98}-1)\right]+99\times7$

$=\dfrac{7\times10^{100}}{9}+\dfrac{50}{9}\left[\dfrac{10^{99}-10}{9}-98\right]+99\times7-\dfrac{70}{9}$

$=\dfrac{7\times10^{100}}{9}+\dfrac{50}{9}\left[\dfrac{10^{99}-1}{9}-99\right]+693-\dfrac{70}{9}$

$=\dfrac{7\overbrace{5\ldots5}^{99}7}{9}+693-\dfrac{5020}{9}-\dfrac{7}{9}$

$=\dfrac{7\overbrace{5\ldots5}^{99}7+1210}{9}$

$m+n=1210+9=1219$


---

## Q11 · Complex Numbers and Quadratic Equations · OK · PDF page 12

Let $A=\left\{\dfrac{1967+1686\,i\sin\theta}{7-3i\cos\theta}:\theta\in\mathbb{R}\right\}$. If $A$ contains exactly one positive integer $n$, then the value of $n$ is


**Answer:** 281 (± 0)

**Solution:**

$\dfrac{1967+1686\sin\theta\,i}{7-3\cos\theta\,i}=\dfrac{(1967+1686\sin\theta\,i)(7+3\cos\theta\,i)}{49+9\cos^2\theta}=$ integer ...(i)

$1967\times3\cos\theta+1686\sin\theta\times7=0$

$\Rightarrow2\sin\theta+\cos\theta=0\Rightarrow\tan\theta=-\dfrac{1}{2}$

$I=\dfrac{1967\times7-1686\sin\theta\times3\cos\theta}{49+9\cos^2\theta}$

$I=\dfrac{1967\times7+1686\times6\sin^2\theta}{49+36\sin^2\theta}$

Put $\sin^2\theta=\dfrac{1}{5}$:

$\Rightarrow I=\dfrac{1967\times7+1686\times6\times\dfrac{1}{5}}{49+36\times\dfrac{1}{5}}=281$


---

## Q12 · Vector Algebra · OK · PDF page 12

Let $P$ be the plane $\sqrt{3}x+2y+3z=16$ and let $S=\left\{\alpha\hat{i}+\beta\hat{j}+\gamma\hat{k}:\alpha^2+\beta^2+\gamma^2=1\text{ and the distance of }(\alpha,\beta,\gamma)\text{ from the plane }P\text{ is }\dfrac{7}{2}\right\}$. Let $\vec{u}$, $\vec{v}$ and $\vec{w}$ be three distinct vectors in $S$ such that $|\vec{u}-\vec{v}|=|\vec{v}-\vec{w}|=|\vec{w}-\vec{u}|$. Let $V$ be the volume of the parallelepiped determined by vectors $\vec{u}$, $\vec{v}$ and $\vec{w}$. Then the value of $\dfrac{80}{\sqrt{3}}V$ is


**Answer:** 45 (± 0)

**Solution:**

$\sqrt{3}x+2y+3z=16$

Distance of the point from the plane $=\dfrac{7}{2}$

$|\vec{u}-\vec{v}|=|\vec{v}-\vec{w}|=|\vec{w}-\vec{u}|\Rightarrow|\vec{u}-\vec{v}|^2=|\vec{v}-\vec{w}|^2=|\vec{w}-\vec{u}|^2$

Since $|\vec{v}|=|\vec{u}|=|\vec{w}|=1$ (given), $\vec{u}\cdot\vec{v}=\vec{v}\cdot\vec{w}=\vec{w}\cdot\vec{u}=\lambda$ (say).

<img src="images/jeeadv-2023-p1-mat-q12/1.png" alt="the plane through P and R, and the sphere points A(u), B(v), C(w) on a circle with centre Q below the plane; O is the origin, OP = 4, the distance from the plane to the circle is 7/2, OQ = 4 - 7/2 = 1/2 and AQ = root 3 / 2">

$OP=4$, $OQ=4-\dfrac{7}{2}=\dfrac{1}{2}\Rightarrow AQ=\dfrac{\sqrt{3}}{2}$

The points $A(\vec{u})$, $B(\vec{v})$, $C(\vec{w})$ are vertices of an equilateral triangle $\triangle ABC$, since $|\vec{u}-\vec{v}|=|\vec{v}-\vec{w}|=|\vec{w}-\vec{u}|$ and $OA=OB=OC=1$ (given).

In $\triangle ABC$, $G=O=I=H$, so $Q$ is the circumcentre.

So $\cos120^\circ=\dfrac{(QA)^2+(QB)^2-AB^2}{2(QA)(QB)}$

$\Rightarrow AB=\dfrac{3}{2}=|\vec{u}-\vec{v}|$

$\Rightarrow1+1-2\vec{u}\cdot\vec{v}=\dfrac{9}{4}\Rightarrow\lambda=-\dfrac{1}{8}$

Volume $=\left|[\vec{u}\ \vec{v}\ \vec{w}]\right|$

Since $[\vec{u}\ \vec{v}\ \vec{w}]^2=\begin{vmatrix}1&\vec{u}\cdot\vec{v}&\vec{u}\cdot\vec{w}\\\vec{w}\cdot\vec{u}&1&\vec{v}\cdot\vec{w}\\\vec{w}\cdot\vec{u}&\vec{w}\cdot\vec{v}&1\end{vmatrix}=(1-\lambda^2)-\lambda(\lambda-\lambda^2)+\lambda(\lambda^2-\lambda)$

$\Rightarrow[\vec{u}\ \vec{v}\ \vec{w}]^2=(1-\lambda)^2(2\lambda+1)=\dfrac{81}{64}\times\dfrac{3}{4}$

$\Rightarrow$Volume $=\left|[\vec{u}\ \vec{v}\ \vec{w}]\right|=\dfrac{9\sqrt{3}}{16}$

So $\dfrac{80V}{\sqrt{3}}=\dfrac{80}{\sqrt{3}}\cdot\dfrac{9}{8}\cdot\dfrac{\sqrt{3}}{2}=45$


---

## Q13 · Binomial Theorem · OK · PDF page 13

Let $a$ and $b$ be two nonzero real numbers. If the coefficient of $x^5$ in the expansion of $\left(ax^2+\dfrac{70}{27bx}\right)^4$ is equal to the coefficient of $x^{-5}$ in the expansion of $\left(ax-\dfrac{1}{bx^2}\right)^7$, then the value of $2b$ is


**Answer:** 3 (± 0)

**Solution:**

For $\left(ax^2+\dfrac{70}{27bx}\right)^4$: $T_{r+1}={}^4C_r(ax^2)^{4-r}\left(\dfrac{70}{27bx}\right)^r$ ...(1)

For the coefficient of $x^5$, put $8-2r-r=5\Rightarrow r=1$.

So the coefficient of $x^5$ in $\left(ax^2+\dfrac{70}{27bx}\right)^4$ is ${}^4C_1\dfrac{a^3\cdot(70)^1}{27\cdot b}$.

The general term of $\left(ax-\dfrac{1}{bx^2}\right)^7$ is $T_{r+1}={}^7C_r(ax)^{7-r}\left(-\dfrac{1}{bx^2}\right)^r$.

For the coefficient of $x^{-5}$, put $7-r-2r=-5\Rightarrow r=4$.

$\therefore$ the coefficient of $x^{-5}$ in $\left(ax-\dfrac{1}{bx^2}\right)^7$ is ${}^7C_4\dfrac{a^3(-1)^4}{b^4}$.

Now ${}^4C_1\dfrac{a^3(70)}{27(b)}={}^7C_4\dfrac{a^3}{b^4}$

$\dfrac{4\times70}{27(b)}=\dfrac{35}{b^4}\Rightarrow b^3=\dfrac{27}{8}\Rightarrow b=\dfrac{3}{2}$

$\therefore2b=3$


---

## Q14 · Determinants · OK · PDF page 14

Let $\alpha,\beta$ and $\gamma$ be real numbers. Consider the following system of linear equations

$x+2y+z=7$

$x+\alpha z=11$

$2x-3y+\beta z=\gamma$

Match each entry in List-I to the correct entries in List-II.

List-I

(P) If $\beta=\dfrac{1}{2}(7\alpha-3)$ and $\gamma=28$, then the system has

(Q) If $\beta=\dfrac{1}{2}(7\alpha-3)$ and $\gamma\ne28$, then the system has

(R) If $\beta\ne\dfrac{1}{2}(7\alpha-3)$ where $\alpha=1$ and $\gamma\ne28$, then the system has

(S) If $\beta\ne\dfrac{1}{2}(7\alpha-3)$ where $\alpha=1$ and $\gamma=28$, then the system has

List-II

(1) a unique solution

(2) no solution

(3) infinitely many solutions

(4) $x=11,\ y=-2$ and $z=0$ as a solution

(5) $x=-15,\ y=4$ and $z=0$ as a solution

The correct option is:

- **(A)** (P) $\to$ (3), (Q) $\to$ (2), (R) $\to$ (1), (S) $\to$ (4) ✅
- **(B)** (P) $\to$ (3), (Q) $\to$ (2), (R) $\to$ (5), (S) $\to$ (4)
- **(C)** (P) $\to$ (2), (Q) $\to$ (1), (R) $\to$ (4), (S) $\to$ (5)
- **(D)** (P) $\to$ (2), (Q) $\to$ (1), (R) $\to$ (1), (S) $\to$ (3)

**Answer:** A

**Solution:**

$x+2y+z=7,\ x+\alpha z=11,\ 2x-3y+\beta z=\gamma$

$\Delta=\begin{vmatrix}1&2&1\\1&0&\alpha\\2&-3&\beta\end{vmatrix}=1(0+3\alpha)+2(2\alpha-\beta)+1(-3-0)=3\alpha+4\alpha-2\beta-3=7\alpha-2\beta-3$

$\Delta_x=\begin{vmatrix}7&2&1\\11&0&\alpha\\\gamma&-3&\beta\end{vmatrix}=7(0+3\alpha)+2(\alpha\gamma-11\beta)+1(-33-0)=21\alpha+2\alpha\gamma-22\beta-33$

$\Delta_y=\begin{vmatrix}1&7&1\\1&11&\alpha\\2&\gamma&\beta\end{vmatrix}=1(11\beta-\alpha\gamma)+7(2\alpha-\beta)+1(\gamma-22)=4\beta-\alpha\gamma+14\alpha+\gamma-22$

$\Delta_z=\begin{vmatrix}1&2&7\\1&0&11\\2&-3&\gamma\end{vmatrix}=1(0+33)+2(22-\gamma)+7(-3-0)=56-2\gamma$

For a unique solution: $\Delta\ne0\Rightarrow7\alpha-2\beta-3\ne0\Rightarrow\beta\ne\dfrac{1}{2}(7\alpha-3)$.

For infinitely many solutions: $\Delta=\Delta_x=\Delta_y=\Delta_z=0$.

$\Delta=0\Rightarrow\beta=\dfrac{1}{2}(7\alpha-3)$ and $\Delta_z=0\Rightarrow\gamma=28$.

$\Delta_x=21\alpha+56\alpha-22\beta-33=11(7\alpha-2\beta-3)=0$

$\Delta_y=4\beta-28\alpha+14\alpha+28-22=4\beta-14\alpha+6=2(2\beta-7\alpha+3)=0$

For no solution: $\Delta=0\Rightarrow\beta=\dfrac{1}{2}(7\alpha-3)$ and at least one of $\Delta_x,\Delta_y,\Delta_z$ is non-zero $\Rightarrow\Delta_z\ne0\Rightarrow\gamma\ne28$.

If $\beta\ne\dfrac{1}{2}(7\alpha-3)\Rightarrow\Delta\ne0$ and $\gamma=28$: $x=\dfrac{\Delta_x}{\Delta}=11,\ y=\dfrac{\Delta_y}{\Delta}=-2,\ z=0$.

If $\beta\ne\dfrac{1}{2}(7\alpha-3)\Rightarrow\Delta\ne0,\ \gamma\ne28\Rightarrow\Delta_z\ne0,\ z\ne0\Rightarrow$ the system has a unique solution.


---

## Q15 · Statistics · OK · PDF page 16

Consider the given data with frequency distribution

$x_i$: 3, 8, 11, 10, 5, 4

$f_i$: 5, 2, 3, 2, 4, 4

Match each entry in List-I to the correct entries in List-II.

List-I

(P) The mean of the above data is

(Q) The median of the above data is

(R) The mean deviation about the mean of the above data is

(S) The mean deviation about the median of the above data is

List-II

(1) 2.5

(2) 5

(3) 6

(4) 2.7

(5) 2.4

The correct option is:

- **(A)** (P) $\to$ (3), (Q) $\to$ (2), (R) $\to$ (4), (S) $\to$ (5) ✅
- **(B)** (P) $\to$ (3), (Q) $\to$ (2), (R) $\to$ (1), (S) $\to$ (5)
- **(C)** (P) $\to$ (2), (Q) $\to$ (3), (R) $\to$ (4), (S) $\to$ (1)
- **(D)** (P) $\to$ (3), (Q) $\to$ (3), (R) $\to$ (5), (S) $\to$ (5)

**Answer:** A

**Solution:**

<table><tr><th>$x_i$</th><th>$f_i$</th><th>$f_ix_i$</th><th>C.f</th><th>$|x_i-m|$</th><th>$f_i|x_i-m|$</th><th>$f_i|x_i-\bar{x}|$</th></tr>
<tr><td>3</td><td>5</td><td>15</td><td>5</td><td>2</td><td>10</td><td>15</td></tr>
<tr><td>4</td><td>4</td><td>16</td><td>9</td><td>1</td><td>4</td><td>8</td></tr>
<tr><td>5</td><td>4</td><td>20</td><td>13</td><td>0</td><td>0</td><td>4</td></tr>
<tr><td>8</td><td>2</td><td>16</td><td>15</td><td>3</td><td>6</td><td>4</td></tr>
<tr><td>10</td><td>2</td><td>20</td><td>17</td><td>5</td><td>10</td><td>8</td></tr>
<tr><td>11</td><td>3</td><td>33</td><td>20</td><td>6</td><td>18</td><td>15</td></tr>
<tr><td></td><td>$\sum f_i=20$</td><td>$\sum f_ix_i=120$</td><td></td><td></td><td>$\sum f_i|x_i-m|=48$</td><td>$\sum f_i|x_i-\bar{x}|=54$</td></tr></table>

Mean $\bar{x}=\dfrac{\sum x_if_i}{\sum f_i}=\dfrac{120}{20}=6$

Median $=\left(\dfrac{20}{2}\right)^{\text{th}}$ observation $=10^{\text{th}}$ observation, so Median $=5$.

Mean deviation about the median $=\dfrac{\sum f_i|x_i-m|}{\sum f_i}=\dfrac{48}{20}=2.4$

Mean deviation about the mean $=\dfrac{\sum f_i|x_i-\bar{x}|}{\sum f_i}=\dfrac{54}{20}=2.7$

Mean $=6$, Median $=5$, mean deviation about the mean $=2.7$, mean deviation about the median $=2.4$


---

## Q16 · Three Dimensional Geometry · OK · PDF page 17

Let $\ell_1$ and $\ell_2$ be the lines $\vec{r}_1=\lambda(\hat{i}+\hat{j}+\hat{k})$ and $\vec{r}_2=(\hat{j}-\hat{k})+\mu(\hat{i}+\hat{k})$, respectively. Let $X$ be the set of all the planes $H$ that contain the line $\ell_1$. For a plane $H$, let $d(H)$ denote the smallest possible distance between the points of $\ell_2$ and $H$. Let $H_0$ be a plane in $X$ for which $d(H_0)$ is the maximum value of $d(H)$ as $H$ varies over all planes in $X$.

Match each entry in List-I to the correct entries in List-II.

List-I

(P) The value of $d(H_0)$ is

(Q) The distance of the point $(0,1,2)$ from $H_0$ is

(R) The distance of origin from $H_0$ is

(S) The distance of origin from the point of intersection of planes $y=z$, $x=1$ and $H_0$ is

List-II

(1) $\sqrt{3}$

(2) $\dfrac{1}{\sqrt{3}}$

(3) 0

(4) $\sqrt{2}$

(5) $\dfrac{1}{\sqrt{2}}$

The correct option is:

- **(A)** (P) $\to$ (2), (Q) $\to$ (4), (R) $\to$ (5), (S) $\to$ (1)
- **(B)** (P) $\to$ (5), (Q) $\to$ (4), (R) $\to$ (3), (S) $\to$ (1) ✅
- **(C)** (P) $\to$ (2), (Q) $\to$ (1), (R) $\to$ (3), (S) $\to$ (2)
- **(D)** (P) $\to$ (5), (Q) $\to$ (1), (R) $\to$ (4), (S) $\to$ (2)

**Answer:** B

**Solution:**

The plane containing $\ell_1$ and parallel to $\ell_2$ is $\begin{vmatrix}x-0&y-0&z-0\\1&1&1\\1&0&1\end{vmatrix}=0\Rightarrow x-z=0$.

(P) $d(H_0)$ = distance of the point $(0,1,-1)$ from $x-z=0$ is $\dfrac{1}{\sqrt{2}}$.

(Q) The distance of the point $(0,1,2)$ from $H_0$ is $\left|\dfrac{0-2}{\sqrt{2}}\right|=\sqrt{2}$.

(R) The distance of the origin from $H_0$ is $\left|\dfrac{0-0}{\sqrt{2}}\right|=0$.

(S) The point of intersection of $y=z$, $x=1$ and $x-z=0$ is $(1,1,1)$. Its distance from $(0,0,0)$ is $\sqrt{3}$.


---

## Q17 · Complex Numbers and Quadratic Equations · OK · PDF page 17

Let $z$ be a complex number satisfying $|z|^3+2z^2+4\bar{z}-8=0$, where $\bar{z}$ denotes the complex conjugate of $z$. Let the imaginary part of $z$ be non-zero.

Match each entry in List-I to the correct entries in List-II.

List-I

(P) $|z|^2$ is equal to

(Q) $|z-\bar{z}|^2$ is equal to

(R) $|z|^2+|z+\bar{z}|^2$ is equal to

(S) $|z+1|^2$ is equal to

List-II

(1) 12

(2) 4

(3) 8

(4) 10

(5) 7

The correct option is:

- **(A)** (P) $\to$ (1), (Q) $\to$ (3), (R) $\to$ (5), (S) $\to$ (4)
- **(B)** (P) $\to$ (2), (Q) $\to$ (1), (R) $\to$ (3), (S) $\to$ (5) ✅
- **(C)** (P) $\to$ (2), (Q) $\to$ (4), (R) $\to$ (5), (S) $\to$ (1)
- **(D)** (P) $\to$ (2), (Q) $\to$ (3), (R) $\to$ (5), (S) $\to$ (4)

**Answer:** B

**Solution:**

Let $z=r(\cos\theta+i\sin\theta)$.

$r^3+2r^2e^{2i\theta}+4re^{-i\theta}-8=0$

Comparing the real and imaginary parts:

$r^3+2r^2\cos2\theta+4r\cos\theta=8$ .....(i)

$4r^2\sin\theta\cos\theta=4r\sin\theta$ .........(ii)

$\Rightarrow r\cos\theta=1$; put in (i):

$\Rightarrow\cos2\theta=2\cos^2\theta-1=\dfrac{2-r^2}{r^2}$

$\Rightarrow r^3+2(2-r^2)+4=8\Rightarrow r=2$

(P) $|z|^2=4$

(Q) $|z-\bar{z}|^2=|2ir\sin\theta|^2=4r^2(1-\cos^2\theta)=16-4=12$

(R) $|z|^2+|z+\bar{z}|^2=4+4=8$

(S) $|z+1|^2=(z+1)(\bar{z}+1)=z\bar{z}+z+\bar{z}+1=4+2+1=7$
