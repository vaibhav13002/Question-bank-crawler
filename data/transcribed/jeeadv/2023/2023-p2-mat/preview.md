# JEE Advanced 2023 Paper 2 · Maths

17 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2023/paper2/resonance_mathematics-11.pdf`


---

## Q1 · Differential Equations · OK · PDF page 3

Let $f:[1,\infty)\rightarrow\mathbb{R}$ be a differentiable function such that $f(1)=\frac{1}{3}$ and $3\displaystyle\int_1^x f(t)\,dt = x f(x)-\frac{x^3}{3},\ x\in[1,\infty)$. Let $e$ denote the base of the natural logarithm. Then the value of $f(e)$ is

- **(A)** $\frac{e^2+4}{3}$
- **(B)** $\frac{\log_e 4+e}{3}$
- **(C)** $\frac{4e^2}{3}$ ✅
- **(D)** $\frac{e^2-4}{3}$

**Answer:** C

**Solution:**

$3\displaystyle\int_1^x f(t)\,dt = x f(x)-\frac{x^3}{3}$

Differentiate w.r.t. $x$:

$3(f(x)\cdot 1-0)=1\cdot f(x)+x f'(x)-\frac{3x^2}{3}$

$\Rightarrow 2f(x)=x f'(x)-x^2$

$x\dfrac{dy}{dx}-2y=x^2\Rightarrow \dfrac{dy}{dx}-\dfrac{2}{x}y=x$

I.F. $=e^{\int -\frac{2}{x}dx}=e^{-2\ln x}=\dfrac{1}{x^2}$

Solution of the differential equation:

$y\cdot\left(\dfrac{1}{x^2}\right)=\displaystyle\int x\cdot\dfrac{1}{x^2}\,dx$

$\dfrac{y}{x^2}=\ln x+c$

$y=x^2\ln x+cx^2$

$\because f(1)=\dfrac{1}{3}\Rightarrow \dfrac{1}{3}=0+c\cdot 1^2\Rightarrow c=\dfrac{1}{3}$

$f(x)=x^2\ln x+\dfrac{x^2}{3}$

$f(e)=e^2+\dfrac{e^2}{3}=\dfrac{4e^2}{3}$


---

## Q2 · Probability · OK · PDF page 4

Consider an experiment of tossing a coin repeatedly until the outcomes of two consecutive tosses are same. If the probability of a random toss resulting in head is $\frac{1}{3}$, then the probability that the experiment stops with head is

- **(A)** $\frac{1}{3}$
- **(B)** $\frac{5}{21}$ ✅
- **(C)** $\frac{4}{21}$
- **(D)** $\frac{2}{7}$

**Answer:** B

**Solution:**

Probability $=(HH+HTHH+HTHTHH+\dots\infty)+(THH+THTHH+THTHTHH+\dots\infty)$

$=\dfrac{HH}{1-HT}+\dfrac{THH}{1-TH}=\dfrac{HH+THH}{1-TH}$

$=\dfrac{\frac{1}{3}\cdot\frac{1}{3}+\frac{2}{3}\cdot\frac{1}{3}\cdot\frac{1}{3}}{1-\frac{2}{3}\times\frac{1}{3}}=\dfrac{\frac{5}{27}}{\frac{7}{9}}=\dfrac{5}{21}$


---

## Q3 · Inverse Trigonometric Functions · OK · PDF page 4

For any $y\in\mathbb{R}$, let $\cot^{-1}(y)\in(0,\pi)$ and $\tan^{-1}(y)\in\left(-\frac{\pi}{2},\frac{\pi}{2}\right)$. Then the sum of all the solutions of the equation $\tan^{-1}\left(\frac{6y}{9-y^2}\right)+\cot^{-1}\left(\frac{9-y^2}{6y}\right)=\frac{2\pi}{3}$ for $0\lt|y|\lt3$, is equal to

- **(A)** $2\sqrt{3}-3$
- **(B)** $3-2\sqrt{3}$
- **(C)** $4\sqrt{3}-6$ ✅
- **(D)** $6-4\sqrt{3}$

**Answer:** C

**Solution:**

Case 1: when $-3\lt y\lt 0$

$\tan^{-1}\left(\dfrac{6y}{9-y^2}\right)+\pi+\tan^{-1}\left(\dfrac{6y}{9-y^2}\right)=\dfrac{2\pi}{3}$

$\Rightarrow 2\tan^{-1}\left(\dfrac{6y}{9-y^2}\right)=-\dfrac{\pi}{3}$

$\Rightarrow \dfrac{6y}{9-y^2}=\dfrac{-1}{\sqrt{3}}$

$\Rightarrow y^2-6\sqrt{3}y-9=0$

$\because -3\lt y\lt 0\Rightarrow y=\dfrac{6\sqrt{3}-12}{2}\Rightarrow y=3\sqrt{3}-6$

Case 2: when $0\lt y\lt 3$

$\tan^{-1}\left(\dfrac{6y}{9-y^2}\right)+\tan^{-1}\left(\dfrac{6y}{9-y^2}\right)=\dfrac{2\pi}{3}$

$\Rightarrow 2\tan^{-1}\left(\dfrac{6y}{9-y^2}\right)=\dfrac{2\pi}{3}$

$\Rightarrow \dfrac{6y}{9-y^2}=\sqrt{3}$

$\sqrt{3}y^2+6y-9\sqrt{3}=0$

$\sqrt{3}y^2+9y-3y-9\sqrt{3}=0$

$\sqrt{3}y(y+3\sqrt{3})-3(y+3\sqrt{3})=0$

So $y=\sqrt{3}$ is selected.

Hence the sum of all solutions $=4\sqrt{3}-6$


---

## Q4 · Vector Algebra · OK · PDF page 5

Let the position vectors of the points $P, Q, R$ and $S$ be $\vec{a}=\hat{i}+2\hat{j}-5\hat{k}$, $\vec{b}=3\hat{i}+6\hat{j}+3\hat{k}$, $\vec{c}=\frac{17}{5}\hat{i}+\frac{16}{5}\hat{j}+7\hat{k}$ and $\vec{d}=2\hat{i}+\hat{j}+\hat{k}$, respectively. Then which of the following statements is true?

- **(A)** The points $P, Q, R$ and $S$ are <b>NOT</b> coplanar
- **(B)** $\dfrac{\vec{b}+2\vec{d}}{3}$ is the position vector of a point which divides $PR$ internally in the ratio $5:4$ ✅
- **(C)** $\dfrac{\vec{b}+2\vec{d}}{3}$ is the position vector of a point which divides $PR$ externally in the ratio $5:4$
- **(D)** The square of the magnitude of the vector $\vec{b}\times\vec{d}$ is 95

**Answer:** B

**Solution:**

$\overrightarrow{PQ}=2\hat{i}+4\hat{j}+8\hat{k}$

$\overrightarrow{PR}=\dfrac{12}{5}\hat{i}+\dfrac{6}{5}\hat{j}+12\hat{k}$

$\overrightarrow{PS}=\hat{i}-\hat{j}+6\hat{k}$

Now $\left[\overrightarrow{PQ}\ \overrightarrow{PR}\ \overrightarrow{PS}\right]=\dfrac{1}{5}\begin{vmatrix}2&4&8\\12&6&60\\1&-1&6\end{vmatrix}=\dfrac{12}{5}\begin{vmatrix}1&2&4\\2&1&10\\1&-1&6\end{vmatrix}=\dfrac{12}{5}(16-4-12)=0$

So option (A) is <b>incorrect</b>.

$\dfrac{\vec{b}+2\vec{d}}{3}=\dfrac{7\hat{i}+8\hat{j}+5\hat{k}}{3}$

$\dfrac{5\vec{c}+4\vec{a}}{9}=\dfrac{21\hat{i}+24\hat{j}+15\hat{k}}{9}=\dfrac{\vec{b}+2\vec{d}}{3}$

So option (B) is <b>correct</b> and option (C) is <b>incorrect</b>.

Now $\vec{b}\times\vec{d}=\begin{vmatrix}\hat{i}&\hat{j}&\hat{k}\\3&6&3\\2&1&1\end{vmatrix}=3\hat{i}+3\hat{j}-9\hat{k}$

$\Rightarrow|\vec{b}\times\vec{d}|^2=9+9+81=99$

So option (D) is <b>incorrect</b>.


---

## Q5 · Matrices · OK · PDF page 7

Let $M=[a_{ij}]$, $i,j\in\{1,2,3\}$, be the $3\times3$ matrix such that $a_{ij}=1$ if $j+1$ is divisible by $i$, otherwise $a_{ij}=0$. Then which of the following statements is(are) true?

- **(A)** $M$ is invertible
- **(B)** There exists a nonzero column matrix $\begin{pmatrix}a_1\\a_2\\a_3\end{pmatrix}$ such that $M\begin{pmatrix}a_1\\a_2\\a_3\end{pmatrix}=\begin{pmatrix}-a_1\\-a_2\\-a_3\end{pmatrix}$ ✅
- **(C)** The set $\{X\in\mathbb{R}^3: MX=\mathbf{0}\}\neq\{\mathbf{0}\}$, where $\mathbf{0}=\begin{pmatrix}0\\0\\0\end{pmatrix}$ ✅
- **(D)** The matrix $(M-2I)$ is invertible, where $I$ is the $3\times3$ identity matrix

**Answer:** B, C

**Solution:**

$M=\begin{bmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}&a_{32}&a_{33}\end{bmatrix}=\begin{bmatrix}1&1&1\\1&0&1\\0&1&0\end{bmatrix}$

$|M|=1(0-1)-(0-1)=-1+1=0\Rightarrow M$ is singular, so option (A) is wrong.

Now $M\begin{bmatrix}a_1\\a_2\\a_3\end{bmatrix}=\begin{bmatrix}-a_1\\-a_2\\-a_3\end{bmatrix}\Rightarrow\begin{bmatrix}1&1&1\\1&0&1\\0&1&0\end{bmatrix}\begin{bmatrix}a_1\\a_2\\a_3\end{bmatrix}=\begin{bmatrix}-a_1\\-a_2\\-a_3\end{bmatrix}$

$\Rightarrow a_1+a_2+a_3=-a_1$, $a_1+a_3=-a_2$, $a_2=-a_3$

$\Rightarrow a_1=0,\ a_2+a_3=0$: infinitely many solutions exist, so option (B) is correct.

Now $MX=0\Rightarrow\begin{bmatrix}1&1&1\\1&0&1\\0&1&0\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix}=\begin{bmatrix}0\\0\\0\end{bmatrix}\Rightarrow x+y+z=0,\ x+z=0,\ y=0$

Infinitely many solutions, so option (C) is correct.

Now $M-2I=\begin{bmatrix}1&1&1\\1&0&1\\0&1&0\end{bmatrix}-2\begin{bmatrix}1&0&0\\0&1&0\\0&0&1\end{bmatrix}=\begin{bmatrix}-1&1&1\\1&-2&1\\0&1&-2\end{bmatrix}$

$\therefore |M-2I|=-3+3=0$, so option (D) is wrong.


---

## Q6 · Continuity and Differentiability · OK · PDF page 8

Let $f:(0,1)\rightarrow\mathbb{R}$ be the function defined as $f(x)=[4x]\left(x-\frac{1}{4}\right)^2\left(x-\frac{1}{2}\right)$, where $[x]$ denotes the greatest integer less than or equal to $x$. Then which of the following statements is(are) true?

- **(A)** The function $f$ is discontinuous exactly at one point in $(0,1)$ ✅
- **(B)** There is exactly one point in $(0,1)$ at which the function $f$ is continuous but <b>NOT</b> differentiable ✅
- **(C)** The function $f$ is <b>NOT</b> differentiable at more than three points in $(0,1)$
- **(D)** The minimum value of the function $f$ is $-\dfrac{1}{512}$

**Answer:** A, B

**Solution:**

$f:(0,1)\rightarrow\mathbb{R},\ f(x)=[4x]\left(x-\frac{1}{4}\right)^2\left(x-\frac{1}{2}\right)$, where $[\cdot]$ is the greatest integer function

$f(x)=\begin{cases}0, & 0\lt x\lt\frac{1}{4}\\ \left(x-\frac{1}{4}\right)^2\left(x-\frac{1}{2}\right), & \frac{1}{4}\le x\lt\frac{1}{2}\\ 2\left(x-\frac{1}{4}\right)^2\left(x-\frac{1}{2}\right), & \frac{1}{2}\le x\lt\frac{3}{4}\\ 3\left(x-\frac{1}{4}\right)^2\left(x-\frac{1}{2}\right), & \frac{3}{4}\le x\lt1\end{cases}$

Clearly $f(x)$ is continuous at $x=\frac{1}{4},\frac{1}{2}$ but not continuous at $x=\frac{3}{4}$.

$f(x)$ is continuous at $x=\frac{1}{2}$ but not differentiable at $x=\frac{1}{2}$.

Clearly $\min f(x)=-\dfrac{1}{432}$ at $x=\dfrac{5}{12}$.


---

## Q7 · Application of Derivatives · OK · PDF page 8

Let $S$ be the set of all twice differentiable functions $f$ from $\mathbb{R}$ to $\mathbb{R}$ such that $\dfrac{d^2f}{dx^2}(x)\gt0$ for all $x\in(-1,1)$. For $f\in S$, let $X_f$ be the number of points $x\in(-1,1)$ for which $f(x)=x$. Then which of the following statements is(are) true?

- **(A)** There exists a function $f\in S$ such that $X_f=0$ ✅
- **(B)** For every function $f\in S$, we have $X_f\le2$ ✅
- **(C)** There exists a function $f\in S$ such that $X_f=2$ ✅
- **(D)** There does <b>NOT</b> exist any function $f$ in $S$ such that $X_f=1$

**Answer:** A, B, C

**Solution:**

<img src="images/jeeadv-2023-p2-mat-q7/1.png" alt="graph of y = x on (-1,1) from (-1,-1) to (1,1), with several convex curves y = f(x) drawn dashed, meeting the line in zero, one or two points">

$f(x)$ is a concave-up (convex) function, so the number of intersection points of $f(x)$ and $y=x$ is at most two and at least zero.


---

## Q8 · Integrals · OK · PDF page 9

For $x\in\mathbb{R}$, let $\tan^{-1}(x)\in\left(-\frac{\pi}{2},\frac{\pi}{2}\right)$. Then the minimum value of the function $f:\mathbb{R}\rightarrow\mathbb{R}$ defined by $f(x)=\displaystyle\int_0^{x\tan^{-1}x}\dfrac{e^{(t-\cos t)}}{1+t^{2023}}\,dt$ is


**Answer:** 0 (± 0)

**Solution:**

$f'(x)=\dfrac{e^{x\tan^{-1}x-\cos(x\tan^{-1}x)}}{1+(x\tan^{-1}x)^{2023}}\left[\dfrac{x}{1+x^2}+\tan^{-1}x\right]$

$f'(x)=0\Rightarrow\dfrac{x}{1+x^2}+\tan^{-1}x=0\Rightarrow x+(1+x^2)\tan^{-1}x=0\Rightarrow x=0$

$f'(x)$ changes sign from $-$ to $+$ at $x=0$, so $x=0$ is the point of minima.

So the minimum value of $f(x)$ is $f(0)=0$.


---

## Q9 · Differential Equations · OK · PDF page 10

For $x\in\mathbb{R}$, let $y(x)$ be a solution of the differential equation $(x^2-5)\dfrac{dy}{dx}-2xy=-2x(x^2-5)^2$ such that $y(2)=7$. Then the maximum value of the function $y(x)$ is


**Answer:** 16 (± 0)

**Solution:**

$(x^2-5)\dfrac{dy}{dx}-2xy=-2x(x^2-5)^2\Rightarrow\dfrac{dy}{dx}-\dfrac{2x}{x^2-5}y=-2x(x^2-5)$

I.F. $=e^{-\int\frac{2x}{x^2-5}dx}=\dfrac{1}{|x^2-5|}$

So the solution is $y\cdot\dfrac{1}{|x^2-5|}=\displaystyle\int\dfrac{1}{|x^2-5|}\{-2x(x^2-5)\}dx+C$

If $x^2\gt5$ then $\dfrac{y}{x^2-5}=-x^2+C$.

If $x^2\lt5$ then $\dfrac{y}{5-x^2}=x^2+C$.

Using $y(2)=7\Rightarrow C=3$

$\Rightarrow y=(3+x^2)(5-x^2)=-x^4+2x^2+15$

$\Rightarrow\dfrac{dy}{dx}=-4x^3+4x=0\Rightarrow x=0,1,-1$

Maximum at $x=1$ or $-1$, and $y_{\max}=16$.


---

## Q10 · Permutations and Combinations · OK · PDF page 10

Let $X$ be the set of all five digit numbers formed using digits 1, 2, 2, 2, 4, 4, 0. For example 22240 is in $X$ while 02244 and 44422 are not in $X$. Suppose that each element of $X$ has an equal chance of being chosen. Let $p$ be the conditional probability that an element chosen at random is a multiple of 20 given that it is a multiple of 5. Then the value of $38p$ is equal to


**Answer:** 31 (± 0)

**Solution:**

$A$ = number of elements in $X$ which are multiples of 5 (last digit 0):

digits 1, 2, 2, 2: $\dfrac{4!}{3!}=4$; digits 1, 4, 2, 2: $\dfrac{4!}{2!}=12$; digits 1, 2, 4, 4: $\dfrac{4!}{2!}=12$; digits 4, 2, 2, 2: $\dfrac{4!}{3!}=4$; digits 2, 2, 4, 4: $\dfrac{4!}{2!2!}=6$

$n(A)=4+12+12+4+6=38$

$B'$ = number of elements in $X$ which are not multiples of 20 (last two digits 10):

digits 2, 2, 2: 1; digits 4, 2, 2: $\dfrac{3!}{2!}=3$; digits 2, 4, 4: $\dfrac{3!}{2!}=3$

So the number of elements in $X$ which are multiples of 20 is $n(B)=(4-1)+(12-3)+(12-3)+4+6=31$

$P\left(\dfrac{B}{A}\right)=\dfrac{n(A\cap B)}{n(A)}$ $[\because n(A\cap B)=n(B)]$

$\Rightarrow p=\dfrac{31}{38}\Rightarrow 38p=31$


---

## Q11 · Complex Numbers and Quadratic Equations · OK · PDF page 11

Let $A_1, A_2, A_3,\dots,A_8$ be the vertices of a regular octagon that lie on a circle of radius 2. Let $P$ be a point on the circle and let $PA_i$ denote the distance between the points $P$ and $A_i$ for $i=1,2,\dots,8$. If $P$ varies over the circle, then the maximum value of the product $PA_1\cdot PA_2\cdots PA_8$ is


**Answer:** 512 (± 0)

**Solution:**

Let $z^8-2^8=0\Rightarrow z=2,2\alpha,2\alpha^2,\dots,2\alpha^7$, where $\alpha=e^{\frac{2\pi i}{8}}$

$z^8-2^8=(z-2)(z-2\alpha)(z-2\alpha^2)\cdots(z-2\alpha^7)$

$|z^8-2^8|=|z-2||z-2\alpha|\cdots|z-2\alpha^7|\le|z|^8+2^8\le2^8+2^8\le2^9$

Max $PA_1\cdot PA_2\cdots PA_8=2^9$; equality holds when $\arg(z^8)=\pi$.


---

## Q12 · Matrices · OK · PDF page 12

Let $R=\left\{\begin{pmatrix}a&3&b\\c&2&d\\0&5&0\end{pmatrix}: a,b,c,d\in\{0,3,5,7,11,13,17,19\}\right\}$. Then the number of invertible matrices in $R$ is


**Answer:** 3780 (± 0)

**Solution:**

$\Delta=\begin{vmatrix}a&3&b\\c&2&d\\0&5&0\end{vmatrix}=-5(ad-bc)$

Number of invertible matrices = total matrices $-$ non-invertible matrices ($\Delta=0$)

Total matrices $=8\times8\times8\times8=4096$

Now $\Delta=0\Rightarrow ad=bc$

Case 1: (i) all four of $a,b,c,d$ are zero: 1 way. (ii) three zero, one non-zero: $7\cdot\dfrac{4!}{3!}=28$. (iii) two zero, two non-zero: ${}^2C_1\cdot{}^2C_1\cdot7\cdot7=196$.

Case 2: all four non-zero: (i) all four the same: 7; (ii) two same and the other two same: ${}^7C_2\cdot{}^2C_1\cdot{}^2C_1=21\times4=84$.

Total non-invertible matrices $=1+28+196+7+84=316$

Number of invertible matrices $=4096-316=3780$


---

## Q13 · Conic Sections · OK · PDF page 12

Let $C_1$ be the circle of radius 1 with center at the origin. Let $C_2$ be the circle of radius $r$ with center at the point $A=(4,1)$, where $1\lt r\lt3$. Two distinct common tangents $PQ$ and $ST$ of $C_1$ and $C_2$ are drawn. The tangent $PQ$ touches $C_1$ at $P$ and $C_2$ at $Q$. The tangent $ST$ touches $C_1$ at $S$ and $C_2$ at $T$. Mid points of the line segments $PQ$ and $ST$ are joined to form a line which meets the $x$-axis at a point $B$. If $AB=\sqrt{5}$, then the value of $r^2$ is


**Answer:** 2 (± 0)

**Solution:**

$C_1: x^2+y^2=1$, $C_2: (x-4)^2+(y-1)^2=r^2\ (1\lt r\lt3)$, $A(4,1)$

<img src="images/jeeadv-2023-p2-mat-q13/1.png" alt="two circles, C1 of radius 1 at the origin and C2 with centre A(4,1), with their two common tangents PQ and ST and the radical axis M1M2 meeting the x-axis at B">

Clearly $M_1M_2$ is the radical axis, so the equation of $M_1M_2$ is $S_1-S_2=0$

$\Rightarrow 8x+2y-18+r^2=0$

$B\left(\dfrac{18-r^2}{8},0\right)$, $A(4,1)$

$AB=\sqrt{5}\therefore\left(\dfrac{18-r^2}{8}-4\right)^2+(0-1)^2=5$

$\Rightarrow r^2=2$


---

## Q14 · Trigonometric Functions · OK · PDF page 14

Consider an obtuse angled triangle $ABC$ in which the difference between the largest and the smallest angle is $\frac{\pi}{2}$ and whose sides are in arithmetic progression. Suppose that the vertices of this triangle lie on a circle of radius 1.

Let $a$ be the area of the triangle $ABC$. Then the value of $(64a)^2$ is


**Answer:** 1008 (± 0.01)

> ⚠️ The official key accepts 1007.99 to 1008.01.

**Solution:**

<img src="images/jeeadv-2023-p2-mat-q14/1.png" alt="triangle ABC with AB = x, BC = x + y, CA = x + 2y, with the obtuse angle at B">

Let $B$ be the greatest angle and $C$ the smallest angle, with $AB=x$, $BC=x+y$ and $CA=x+2y$.

Now $B-C=\dfrac{\pi}{2}$ (given) $\Rightarrow B=\dfrac{\pi}{2}+C$. Since $A+B+C=\pi$, $A+\dfrac{\pi}{2}+C+C=\pi\Rightarrow A=\dfrac{\pi}{2}-2C$.

Since $AB, BC, CA$ are in AP: $2BC=AC+AB\Rightarrow4R\sin A=2R\sin B+2R\sin C\Rightarrow2\sin A=\sin B+\sin C$

$\Rightarrow2\sin\left(\dfrac{\pi}{2}-2C\right)=\sin\left(\dfrac{\pi}{2}+C\right)+\sin C\Rightarrow2\cos2C=\cos C+\sin C$

$\Rightarrow2(\cos^2C-\sin^2C)=\cos C+\sin C\Rightarrow\cos C-\sin C=\dfrac{1}{2}$

$\Rightarrow1-\sin2C=\dfrac{1}{4}\Rightarrow\sin2C=\dfrac{3}{4}$

Area of $\triangle ABC=\dfrac{AB\cdot BC\cdot CA}{4R}=\dfrac{8\sin A\sin B\sin C}{4}=2\sin\left(\dfrac{\pi}{2}-2C\right)\sin\left(\dfrac{\pi}{2}+C\right)\sin C=2\cos2C\cos C\sin C=\cos2C\cdot\sin2C$

Area $a=\sqrt{1-\dfrac{9}{16}}\cdot\dfrac{3}{4}=\dfrac{3\sqrt{7}}{16}\Rightarrow64a=12\sqrt{7}\Rightarrow(64a)^2=1008$


---

## Q15 · Trigonometric Functions · OK · PDF page 14

Consider an obtuse angled triangle $ABC$ in which the difference between the largest and the smallest angle is $\frac{\pi}{2}$ and whose sides are in arithmetic progression. Suppose that the vertices of this triangle lie on a circle of radius 1.

Then the inradius of the triangle $ABC$ is


**Answer:** 0.25 (± 0.01)

> ⚠️ The official key accepts 0.24 to 0.26.

**Solution:**

<img src="images/jeeadv-2023-p2-mat-q15/1.png" alt="triangle ABC with AB = x, BC = x + y, CA = x + 2y, with the obtuse angle at B">

From the working of the previous question: $\sin2C=\dfrac{3}{4}$ and the area $a=\dfrac{3\sqrt{7}}{16}$.

Inradius $r=\dfrac{\Delta}{s}=\dfrac{a}{\sin A+\sin B+\sin C}$

$=\dfrac{a}{\sin\left(\frac{\pi}{2}-2C\right)+\sin\left(\frac{\pi}{2}+C\right)+\sin C}=\dfrac{a}{\cos2C+\cos C+\sin C}=\dfrac{a}{\cos2C+\sqrt{1+\sin2C}}$

$=\dfrac{\frac{3\sqrt{7}}{16}}{\sqrt{1-\frac{9}{16}}+\sqrt{1+\frac{3}{4}}}=\dfrac{\frac{3\sqrt{7}}{16}}{\frac{\sqrt{7}}{4}+\frac{\sqrt{7}}{2}}=\dfrac{3\sqrt{7}}{16}\times\dfrac{4}{3\sqrt{7}}=\dfrac{1}{4}$

$r=0.25$


---

## Q16 · Probability · OK · PDF page 15

Consider the $6\times6$ square in the figure. Let $A_1,A_2,\dots,A_{49}$ be the points of intersections (dots in the picture) in some order. We say that $A_i$ and $A_j$ are friends if they are adjacent along a row or along a column. Assume that each point $A_i$ has an equal chance of being chosen.

<img src="images/jeeadv-2023-p2-mat-q16/1.png" alt="a 6 by 6 square grid with a dot at each of the 49 intersection points">

Let $p_i$ be the probability that a randomly chosen point has $i$ many friends, $i=0,1,2,3,4$. Let $X$ be a random variable such that for $i=0,1,2,3,4$, the probability $P(X=i)=p_i$. Then the value of $7E(X)$ is


**Answer:** 24 (± 0.01)

> ⚠️ The official key accepts 23.99 to 24.01.

**Solution:**

$P(X=0)=0$, $P(X=1)=0$, $P(X=2)=\dfrac{4}{49}$, $P(X=3)=\dfrac{20}{49}$, $P(X=4)=1-\dfrac{24}{49}=\dfrac{25}{49}$

$E(X)=\displaystyle\sum_{i=0}^{4}i\cdot P(X=i)=2\cdot\dfrac{4}{49}+3\cdot\dfrac{20}{49}+4\cdot\dfrac{25}{49}=\dfrac{8+60+100}{49}=\dfrac{168}{49}=\dfrac{24}{7}$

$7E(X)=24$


---

## Q17 · Probability · OK · PDF page 15

Consider the $6\times6$ square in the figure. Let $A_1,A_2,\dots,A_{49}$ be the points of intersections (dots in the picture) in some order. We say that $A_i$ and $A_j$ are friends if they are adjacent along a row or along a column. Assume that each point $A_i$ has an equal chance of being chosen.

<img src="images/jeeadv-2023-p2-mat-q17/1.png" alt="a 6 by 6 square grid with a dot at each of the 49 intersection points">

Two distinct points are chosen randomly out of the points $A_1,A_2,\dots,A_{49}$. Let $p$ be the probability that they are friends. Then the value of $7p$ is


**Answer:** 0.5 (± 0.01)

> ⚠️ The official key accepts 0.49 to 0.51.

**Solution:**

$p=\dfrac{6\times7+6\times7}{{}^{49}C_2}=\dfrac{2\times6\times7\times2}{49\times48}=\dfrac{1}{14}$

$7p=\dfrac{1}{2}=0.5$
