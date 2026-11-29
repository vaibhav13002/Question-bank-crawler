"""26 Jun 2022 Shift 2, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-26-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(17)

q(61, "Relations and Functions",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be defined as \(f(x) = x - 1\) and \(g : \mathbb{R} - \{1, -1\} \to \mathbb{R}\) be defined as \(g(x) = \frac{x^2}{x^2 - 1}\). Then the function \(f \circ g\) is:"),
  opts("One-one but not onto", "Onto but not one-one", "Both one-one and onto", "Neither one-one nor onto"),
  ["D"],
  p(r"\(f : \mathbb{R} \to \mathbb{R}\) defined as",
    r"\(f(x) = x - 1\) and \(g : \mathbb{R} - \{1, -1\} \to \mathbb{R},\ g(x) = \frac{x^2}{x^2 - 1}\)",
    r"Now \(f \circ g(x) = \frac{x^2}{x^2 - 1} - 1 = \frac{1}{x^2 - 1}\)",
    r"\(\therefore\) Domain of \(f \circ g(x) = \mathbb{R} - \{-1, 1\}\)",
    r"And range of \(f \circ g(x) = (-\infty, -1] \cup (0, \infty)\)",
    r"Now, \(\frac{d}{dx}(f \circ g(x)) = \frac{-1}{x^2 - 1} \cdot 2x = \frac{2x}{1 - x^2}\)",
    r"\(\therefore \frac{d}{dx}(f \circ g(x)) \gt 0\) for \(\frac{2x}{(1 - x)(1 + x)} \gt 0\)",
    r"\(\Rightarrow \frac{x}{(x - 1)(x + 1)} \lt 0\)",
    r"\(\therefore x \in (-\infty, -1) \cup (0, 1)\)",
    r"and \(\frac{d}{dx}(f \circ g(x)) \lt 0\) for \(x \in (-1, 0) \cup (1, \infty)\)",
    r"\(\therefore f \circ g(x)\) is neither one-one nor onto."))

q(62, "Determinants",
  p(r"If the system of equations \(\alpha x + y + z = 5\), \(x + 2y + 3z = 4\), \(x + 3y + 5z = \beta\) has infinitely many solutions, then the ordered pair \((\alpha, \beta)\) is equal to:"),
  opts(r"\((1, -3)\)", r"\((-1, 3)\)", r"\((1, 3)\)", r"\((-1, -3)\)"),
  ["C"],
  p(r"Given system of equations",
    r"\(\alpha x + y + z = 5\)",
    r"\(x + 2y + 3z = 4\), has infinite solution",
    r"\(x + 3y + 5z = \beta\)",
    r"\(\therefore \Delta = \begin{vmatrix} \alpha & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & 5 \end{vmatrix} = 0 \quad \Rightarrow \alpha(1) - 1(2) + 1(1) = 0\)",
    r"\(\Rightarrow \alpha = 1\)",
    r"and \(\Delta_1 = \begin{vmatrix} 5 & 1 & 1 \\ 4 & 2 & 3 \\ \beta & 3 & 5 \end{vmatrix} = 0\)",
    r"\(\Rightarrow 5(1) - 1(20 - 3\beta) + 1(12 - 2\beta) = 0\)",
    r"\(\Rightarrow \beta = 3\)",
    r"And \(\Delta_2 = \begin{vmatrix} 1 & 5 & 1 \\ 1 & 4 & 3 \\ 1 & \beta & 5 \end{vmatrix} = 0 \quad \Rightarrow (20 - 3\beta) - 5(2) + 1(\beta - 4) = 0\)",
    r"\(\Rightarrow -2\beta + 6 = 0\)",
    r"\(\Rightarrow \beta = 3\)",
    r"Similarly,",
    r"\(\Rightarrow \Delta_3 = \begin{vmatrix} 1 & 1 & 5 \\ 1 & 2 & 4 \\ 1 & 3 & \beta \end{vmatrix} = 0 \quad \Rightarrow \beta = 3\)",
    r"\(\therefore (\alpha, \beta) = (1, 3)\)"))

at(18)

q(63, "Sequences and Series",
  p(r"If \(A = \displaystyle\sum_{n=1}^{\infty} \frac{1}{(3 + (-1)^n)^n}\) and \(B = \displaystyle\sum_{n=1}^{\infty} \frac{(-1)^n}{(3 + (-1)^n)^n}\), then \(\frac{A}{B}\) is equal to :"),
  opts(r"\(\frac{11}{9}\)", "1", r"\(-\frac{11}{9}\)", r"\(-\frac{11}{3}\)"),
  ["C"],
  p(r"\(A = \displaystyle\sum_{n=1}^{\infty} \frac{1}{(3 + (-1)^n)^n}\) and \(B = \displaystyle\sum_{n=1}^{\infty} \frac{(-1)^n}{(3 + (-1)^n)^n}\)",
    r"\(A = \frac{1}{2} + \frac{1}{4^2} + \frac{1}{2^3} + \frac{1}{4^4} + \ldots\)",
    r"\(B = \frac{-1}{2} + \frac{1}{4^2} - \frac{1}{2^3} + \frac{1}{4^4} + \ldots\)",
    r"\(A = \frac{\frac{1}{2}}{1 - \frac{1}{4}} + \frac{\frac{1}{16}}{1 - \frac{1}{16}},\quad B = \frac{-\frac{1}{2}}{1 - \frac{1}{4}} + \frac{\frac{1}{16}}{1 - \frac{1}{16}}\)",
    r"\(A = \frac{11}{15},\ B = \frac{-9}{15}\)",
    r"\(\therefore \frac{A}{B} = \frac{-11}{9}\)"))

q(64, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 0} \frac{\cos(\sin x) - \cos x}{x^4}\) is equal to -"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{6}\)", r"\(\frac{1}{12}\)"),
  ["C"],
  p(r"\(\displaystyle\lim_{x \to 0} \frac{\cos(\sin x) - \cos x}{x^4} = \lim_{x \to 0} \frac{2\sin(x + \sin x)\cdot\sin\left(\frac{x - \sin x}{2}\right)}{x^4}\)",
    r"\(= \displaystyle\lim_{x \to 0} 2 \cdot \left(\frac{\left(\frac{x + \sin x}{2}\right)\left(\frac{x - \sin x}{2}\right)}{x^4}\right)\)",
    r"\(= \displaystyle\lim_{x \to 0} \frac{1}{2} \cdot \left(\frac{\left(x + x - \frac{x^3}{3!} + \frac{x^5}{5!} \ldots\right)\left(x - x + \frac{x^3}{3!} \ldots\right)}{x^4}\right)\)",
    r"\(= \displaystyle\lim_{x \to 0} \frac{1}{2} \cdot \left(2 - \frac{x^2}{3!} + \frac{x^4}{5!} \ldots\right)\left(\frac{1}{3!} - \frac{x^2}{5!} - 1\right) = \frac{1}{6}\)"),
  note="The last line of the printed solution has a stray '- 1' in the second bracket (it should be 1/3! - x^2/5! + ...); the value 1/6 is unaffected.")

at(19)

q(65, "Continuity and Differentiability",
  p(r"Let \(f(x) = \min\{1,\ 1 + x\sin x\},\ 0 \le x \le 2\pi\). If m is the number of points, where f is not differentiable and n is the number of points, where f is not continuous, then the ordered pair (m, n) is equal to"),
  opts("(2, 0)", "(1, 0)", "(1, 1)", "(2, 1)"),
  ["B"],
  p(r"\(f(x) = \min\{1, 1 + x\sin x\},\ 0 \le x \le 2\pi\)",
    r"\(f(x) = \begin{cases} 1, & 0 \le x \lt \pi \\ 1 + x\sin x, & \pi \le x \le 2\pi \end{cases}\)",
    r"Now at \(x = \pi,\ \displaystyle\lim_{x \to \pi^-} f(x) = 1 = \lim_{x \to \pi^+} f(x)\)",
    r"\(\therefore f(x)\) is continuous in \([0, 2\pi]\)",
    r"Now, at \(x = \pi\) L.H.D \(= \displaystyle\lim_{h \to 0} \frac{f(\pi - h) - f(\pi)}{-h} = 0\)",
    r"R.H.D. \(= \displaystyle\lim_{h \to 0} \frac{f(\pi + h) - f(\pi)}{h} = 1 - \frac{(\pi + h)\sin h - 1}{h} = -\pi\)",
    r"\(\therefore f(x)\) is not differentiable at \(x = \pi\)",
    r"\(\therefore (m, n) = (1, 0)\)"),
  note="The printed R.H.D. expression is garbled (it should be ((π + h) sin(π + h))/h, which tends to -π); the conclusion is unaffected.")

q(66, "Application of Derivatives",
  p(r"Consider a cuboid of sides 2x, 4x and 5x and a closed hemisphere of radius r. If the sum of their surface areas is a constant k, then the ratio x : r, for which the sum of their volumes is maximum, is"),
  opts("2 : 5", "19 : 45", "3 : 8", "19 : 15"),
  ["B"],
  p(r"\(\because s_1 + s_2 = k\)",
    r"\(76x^2 + 3\pi r^2 = k\)",
    r"\(\therefore 152x\frac{dx}{dr} + 6\pi r = 0\)",
    r"\(\therefore \frac{dx}{dr} = \frac{-6\pi r}{152x}\)",
    r"Now \(V = 40x^3 + \frac{2}{3}\pi r^3\)",
    r"\(\therefore \frac{dv}{dr} = 120x^2 \cdot \frac{dx}{dr} + 2\pi r^2 = 0\)",
    r"\(\Rightarrow 120x^2 \cdot \left(\frac{-6\pi}{152}\frac{r}{x}\right) + 2\pi r^2 = 0\)",
    r"\(\Rightarrow 120\left(\frac{x}{r}\right) = 2\pi\left(\frac{152}{6\pi}\right)\)",
    r"\(\Rightarrow \left(\frac{x}{r}\right) = \frac{152}{3} \cdot \frac{1}{120} = \frac{19}{45}\)"))

at(20)

q(67, "Application of Integrals",
  p(r"The area of the region bounded by \(y^2 = 8x\) and \(y^2 = 16(3 - x)\) is equal to"),
  opts(r"\(\frac{32}{3}\)", r"\(\frac{40}{3}\)", "16", "19"),
  ["C"],
  p(r"\(c_1 : y^2 = 8x\)",
    r"\(c_2 : y^2 = 16(3 - x)\)",
    img(67, 20, (185, 290, 480, 585), "the parabolas y squared equals 8x opening to the right and y squared equals 16(3 minus x) opening to the left, meeting at A(2, 4) and B(2, -4); the lens-shaped region between them is shaded"),
    r"Solving \(c_1\) and \(c_2\)",
    r"\(48 - 16x = 8x\)",
    r"\(x = 2\)",
    r"\(\therefore y = \pm 4\)",
    r"\(\therefore\) Area of shaded region",
    r"\(= 2\displaystyle\int_0^4 \left\{\left(\frac{48 - y^2}{16}\right) - \left(\frac{y^2}{8}\right)\right\} dy\)",
    r"\(= \frac{1}{8}\left[48y - y^3\right]_0^4 = 16\)"))

q(68, "Integrals",
  p(r"If \(\displaystyle\int \frac{1}{x}\sqrt{\frac{1 - x}{1 + x}}\,dx = g(x) + c,\ g(1) = 0\), then \(g\left(\frac{1}{2}\right)\) is equal to"),
  opts(r"\(\log_e\left(\frac{\sqrt{3} - 1}{\sqrt{3} + 1}\right) + \frac{\pi}{3}\)", r"\(\log_e\left(\frac{\sqrt{3} + 1}{\sqrt{3} - 1}\right) + \frac{\pi}{3}\)",
       r"\(\log_e\left(\frac{\sqrt{3} + 1}{\sqrt{3} - 1}\right) - \frac{\pi}{3}\)", r"\(\frac{1}{2}\log_e\left(\frac{\sqrt{3} - 1}{\sqrt{3} + 1}\right) - \frac{\pi}{6}\)"),
  ["A"],
  p(r"\(\because \displaystyle\int \frac{1}{x}\sqrt{\frac{1 - x}{1 + x}}\,dx = g(x) + c\)",
    r"\(\displaystyle\int_1^{1/2} \frac{1}{x}\sqrt{\frac{1 - x}{1 + x}}\,dx = g\left(\frac{1}{2}\right) - g(1)\)",
    r"\(\therefore g\left(\frac{1}{2}\right) = \displaystyle\int_1^{1/2} \frac{1}{x}\sqrt{\frac{1 - x}{1 + x}}\,dx\)",
    r"Put \(x = \cos 2\theta\)",
    r"\(= \displaystyle\int_0^{\pi/6} \frac{1}{\cos 2\theta} \cdot \frac{\sin\theta}{\cos\theta}(-2\sin 2\theta)\,d\theta\)",
    r"\(= -\displaystyle\int_0^{\pi/6} \frac{4\sin^2\theta}{\cos 2\theta}\,d\theta\)",
    r"\(= 2\displaystyle\int_0^{\pi/6} \frac{(1 - 2\sin^2\theta) - 1}{\cos 2\theta}\,d\theta\)",
    r"\(= 2\displaystyle\int_0^{\pi/6} (1 - \sec 2\theta)\,d\theta\)",
    r"\(= \frac{\pi}{3} - 2 \cdot \frac{1}{2}\left[\ln|\sec 2\theta + \tan 2\theta|\right]_0^{\pi/6}\)",
    r"\(= \frac{\pi}{3} - \left[\ln|2 + \sqrt{3}| - \ln 1\right]\)",
    r"\(= \frac{\pi}{3} + \ln\left(\frac{1}{2 + \sqrt{3}}\right)\)",
    r"\(= \frac{\pi}{3} + \ln\left|\frac{\sqrt{3} - 1}{\sqrt{3} + 1}\right|\)"))

at(21)

q(69, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution of the differential equation \(x\frac{dy}{dx} + 2y = xe^x,\ y(1) = 0\) then the local maximum value of the function \(z(x) = x^2 y(x) - e^x,\ x \in \mathbb{R}\) is"),
  opts(r"\(1 - e\)", "0", r"\(\frac{1}{2}\)", r"\(\frac{4}{e} - e\)"),
  ["D"],
  p(r"\(x\frac{dy}{dx} + 2y = xe^x,\ y(1) = 0\)",
    r"\(\frac{dy}{dx} + \frac{2}{x}y = e^x\), then \(e^{\int \frac{2}{x}dx} = x^2\)",
    r"\(y \cdot x^2 = \displaystyle\int x^2 e^x\,dx\)",
    r"\(yx^2 = x^2 e^x - \displaystyle\int 2xe^x\,dx\)",
    r"\(= x^2 e^x - 2(xe^x - e^x) + c\)",
    r"\(yx^2 = x^2 e^x - 2xe^x + 2e^x + c\)",
    r"\(yx^2 = (x^2 - 2x + 2)e^x + c\)",
    r"\(0 = e + c \Rightarrow c = -e\)",
    r"\(y(x) \cdot x^2 - e^x = (x - 1)^2 e^x - e\)",
    r"\(z(x) = (x - 1)^2 e^x - e\)",
    r"For local maximum \(z'(x) = 0\)",
    r"\(\therefore 2(x - 1)e^x + (x - 1)^2 e^x = 0\)",
    r"\(\therefore x = -1\)",
    r"And local maximum value \(= z(-1) = \frac{4}{e} - e\)"))

at(22)

q(70, "Differential Equations",
  p(r"If the solution of the differential equation \(\frac{dy}{dx} + e^x(x^2 - 2)y = (x^2 - 2x)(x^2 - 2)e^{2x}\) satisfies \(y(0) = 0\), then the value of \(y(2)\) is ____________."),
  opts("-1", "1", "0", "e"),
  ["C"],
  p(r"\(\because \frac{dy}{dx} + e^x(x^2 - 2)y = (x^2 - 2x)(x^2 - 2)e^{2x}\)",
    r"Here, I.F. \(= e^{\int e^x(x^2 - 2)dx}\)",
    r"\(= e^{(x^2 - 2x)e^x}\)",
    r"\(\therefore\) Solution of the differential equation is",
    r"\(y \cdot e^{(x^2 - 2x)e^x} = \displaystyle\int (x^2 - 2x)(x^2 - 2)e^{2x} \cdot e^{(x^2 - 2x)e^x}\,dx\)",
    r"\(= \displaystyle\int (x^2 - 2x)e^x \cdot (x^2 - 2)e^x \cdot e^{(x^2 - 2x)e^x}\,dx\)",
    r"Let \((x^2 - 2x)e^x = t\)",
    r"\(\therefore (x^2 - 2)e^x\,dx = dt\)",
    r"\(y \cdot e^{(x^2 - 2x)e^x} = \displaystyle\int t \cdot e^t\,dt\)",
    r"\(y \cdot e^{(x^2 - 2x)e^x} = (x^2 - 2x - 1)\,e^{(x^2 - 2x)e^x} + c\)",
    r"\(\therefore y(0) = 0\)",
    r"\(\therefore c = 1\)",
    r"\(\therefore y = (x^2 - 2x - 1) + e^{(2x - x^2)e^x}\)",
    r"\(\therefore y(2) = -1 + 1 = 0\)"),
  note="The printed working drops a factor e^x in the integration result: it should be ((x^2 - 2x)e^x - 1) in place of (x^2 - 2x - 1), and likewise in y. The value y(2) = 0 is unaffected.")

q(71, "Conic Sections",
  p(r"If m is the slope of a common tangent to the curves \(\frac{x^2}{16} + \frac{y^2}{9} = 1\) and \(x^2 + y^2 = 12\), then \(12m^2\) is equal to :"),
  opts("6", "9", "10", "12"),
  ["B"],
  p(r"\(C_1 : \frac{x^2}{16} + \frac{y^2}{9} = 1\) and \(C_2 : x^2 + y^2 = 12\)",
    r"Let \(y = mx \pm \sqrt{16m^2 + 9}\) be any tangent to \(C_1\) and if this is also tangent to \(C_2\) then",
    r"\(\left|\frac{\sqrt{16m^2 + 9}}{\sqrt{m^2 + 1}}\right| = \sqrt{12}\)",
    r"\(\Rightarrow 16m^2 + 9 = 12m^2 + 12\)",
    r"\(\Rightarrow 4m^2 = 3\)",
    r"\(\Rightarrow 12m^2 = 9\)"))

q(72, "Conic Sections",
  p(r"The locus of the mid-point of the line segment joining the point (4, 3) and the points on the ellipse \(x^2 + 2y^2 = 4\) is an ellipse with eccentricity :"),
  opts(r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{1}{2\sqrt{2}}\)", r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{2}\)"),
  ["C"],
  p(r"Let \(P(2\cos\theta, \sqrt{2}\sin\theta)\) be any point on ellipse \(\frac{x^2}{4} + \frac{y^2}{2} = 1\) and \(Q(4, 3)\) and let \((h, k)\) be the mid point of PQ",
    r"then \(h = \frac{2\cos\theta + 4}{2},\ k = \frac{\sqrt{2}\sin\theta + 3}{2}\)",
    r"\(\therefore \cos\theta = h - 2,\ \sin\theta = \frac{2k - 3}{\sqrt{2}}\)",
    r"\(\therefore (h - 2)^2 + \left(\frac{2k - 3}{\sqrt{2}}\right)^2 = 1\)",
    r"\(\Rightarrow \frac{(x - 2)^2}{1} + \frac{\left(y - \frac{3}{2}\right)^2}{\frac{1}{2}} = 1\)",
    r"\(\therefore e = \sqrt{1 - \frac{1}{2}} = \frac{1}{\sqrt{2}}\)"))

at(23)

q(73, "Conic Sections",
  p(r"The normal to the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{9} = 1\) at the point \((8, 3\sqrt{3})\) on it passes through the point :"),
  opts(r"\((15, -2\sqrt{3})\)", r"\((9, 2\sqrt{3})\)", r"\((-1, 9\sqrt{3})\)", r"\((-1, 6\sqrt{3})\)"),
  ["C"],
  p(r"Given hyperbola : \(\frac{x^2}{a^2} - \frac{y^2}{9} = 1\)",
    r"\(\because\) It passes through \((8, 3\sqrt{3})\)",
    r"\(\because \frac{64}{a^2} - \frac{27}{9} = 1 \Rightarrow a^2 = 16\)",
    r"Now, equation of normal to hyperbola",
    r"\(\frac{16x}{8} + \frac{9y}{3\sqrt{3}} = 16 + 9\)",
    r"\(\Rightarrow 2x + \sqrt{3}\,y = 25 \qquad \ldots\) (i)",
    r"\((-1, 9\sqrt{3})\) satisfies (i)"))

q(74, "Three Dimensional Geometry",
  p(r"If the plane \(2x + y - 5z = 0\) is rotated about its line of intersection with the plane \(3x - y + 4z - 7 = 0\) by an angle of \(\frac{\pi}{2}\), then the plane after the rotation passes through the point :"),
  opts("(2, -2, 0)", "(-2, 2, 0)", "(1, 0, 2)", "(-1, 0, -2)"),
  ["C"],
  p(r"\(P_1 : 2x + y - 5z = 0,\ P_2 : 3x - y + 4z - 7 = 0\)",
    r"Family of planes \(P_1\) and \(P_2\)",
    r"\(P : P_1 + \lambda P_2\)",
    r"\(\therefore P : (2 + 3\lambda)x + (1 - \lambda)y + (-5 + 4\lambda)z - 7\lambda = 0\)",
    r"\(\because P \perp P_1 \therefore 4 + 6\lambda + 1 - \lambda + 25 - 20\lambda = 0\)",
    r"\(\lambda = 2\)",
    r"\(\therefore P : 8x - y + 3z - 14 = 0\)",
    r"It passes through the point (1, 0, 2)"))

at(24)

q(75, "Three Dimensional Geometry",
  p(r"If the lines \(\vec{r} = (\hat{i} - \hat{j} + \hat{k}) + \lambda(3\hat{j} - \hat{k})\) and \(\vec{r} = (\alpha\hat{i} - \hat{j}) + \mu(2\hat{j} - 3\hat{k})\) are co-planar, then the distance of the plane containing these two lines from the point \((\alpha, 0, 0)\) is :"),
  opts(r"\(\frac{2}{9}\)", r"\(\frac{2}{11}\)", r"\(\frac{4}{11}\)", "2"),
  ["B"],
  p(r"\(\because\) Both lines are coplanar, so",
    r"\(\begin{vmatrix} \alpha - 1 & 0 & -1 \\ 0 & 3 & -1 \\ 2 & 0 & -3 \end{vmatrix} = 0\)",
    r"\(\Rightarrow \alpha = \frac{5}{3}\)",
    r"Equation of plane containing both lines",
    r"\(\begin{vmatrix} x - 1 & y + 1 & z - 1 \\ 0 & 3 & -1 \\ 2 & 0 & -3 \end{vmatrix} = 0\)",
    r"\(\Rightarrow 9x + 2y + 6z = 13\)",
    r"So, distance of \(\left(\frac{5}{3}, 0, 0\right)\) from this plane",
    r"\(= \frac{2}{\sqrt{81 + 4 + 36}} = \frac{2}{11}\)"))

q(76, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + \hat{j} + 2\hat{k}\), \(\vec{b} = 2\hat{i} - 3\hat{j} + \hat{k}\) and \(\vec{c} = \hat{i} - \hat{j} + \hat{k}\) be three given vectors. Let \(\vec{v}\) be a vector in the plane of \(\vec{a}\) and \(\vec{b}\) whose projection on \(\vec{c}\) is \(\frac{2}{\sqrt{3}}\). If \(\vec{v} \cdot \hat{j} = 7\), then \(\vec{v} \cdot (\hat{i} + \hat{k})\) is equal to :"),
  opts("6", "7", "8", "9"),
  ["D"],
  p(r"Let \(\vec{v} = \lambda_1\vec{a} + \lambda_2\vec{b}\), where \(\lambda_1, \lambda_2 \in \mathbb{R}\)",
    r"\(= (\lambda_1 + 2\lambda_2)\hat{i} + (\lambda_1 - 3\lambda_2)\hat{j} + (2\lambda_1 + \lambda_2)\hat{k}\)",
    r"\(\because\) Projection of \(\vec{v}\) on \(\vec{c}\) is \(\frac{2}{\sqrt{3}}\)",
    r"\(\therefore \frac{\lambda_1 + 2\lambda_2 - \lambda_1 + 3\lambda_2 + 2\lambda_1 + \lambda_2}{\sqrt{3}} = \frac{2}{\sqrt{3}}\)",
    r"\(\therefore \lambda_1 + 3\lambda_2 = 1 \qquad \ldots\) (i)",
    r"and \(\vec{v} \cdot \hat{j} = 7 \Rightarrow \lambda_1 - 3\lambda_2 = 7 \qquad \ldots\) (ii)",
    r"from equation (i) and (ii)",
    r"\(\lambda_1 = 4,\ \lambda_2 = -1\)",
    r"\(\therefore \vec{v} = 2\hat{i} + 7\hat{j} + 7\hat{k}\)",
    r"\(\therefore \vec{v} \cdot (\hat{i} + \hat{k}) = 2 + 7 = 9\)"))

at(25)

q(77, "Statistics",
  p(r"The mean and standard deviation of 50 observations are 15 and 2 respectively. It was found that one incorrect observation was taken such that the sum of correct and incorrect observations is 70. If the correct mean is 16, then the correct variance is equal to :"),
  opts("10", "36", "43", "60"),
  ["C"],
  p(r"Given \(\bar{x} = 15,\ \sigma = 2 \Rightarrow \sigma^2 = 4\)",
    r"\(\therefore x_1 + x_2 + \ldots + x_{50} = 15 \times 50 = 750\)",
    r"\(4 = \frac{x_1^2 + x_2^2 + \ldots + x_{50}^2}{50} - 225\)",
    r"\(\therefore x_1^2 + x_2^2 + \ldots + x_{50}^2 = 50 \times 229\)",
    r"Let a be the correct observation and b is the incorrect observation",
    r"then \(a + b = 70\)",
    r"and \(16 = \frac{750 - b + a}{50}\)",
    r"\(\therefore a - b = 50 \Rightarrow a = 60,\ b = 10\)",
    r"\(\therefore\) Correct variance \(= \frac{50 \times 229 + 60^2 - 10^2}{50} - 256 = 43\)"))

q(78, "Trigonometric Functions",
  p(r"\(16\sin(20^\circ)\sin(40^\circ)\sin(80^\circ)\) is equal to :"),
  opts(r"\(\sqrt{3}\)", r"\(2\sqrt{3}\)", "3", r"\(4\sqrt{3}\)"),
  ["B"],
  p(r"\(16\sin 20^\circ \cdot \sin 40^\circ \cdot \sin 80^\circ\)",
    r"\(= 4\sin 60^\circ\ \{\because 4\sin\theta \cdot \sin(60^\circ - \theta) \cdot \sin(60^\circ + \theta) = \sin 3\theta\}\)",
    r"\(= 2\sqrt{3}\)"))

q(79, "Inverse Trigonometric Functions",
  p(r"If the inverse trigonometric functions take principal values, then",
    r"\(\cos^{-1}\left(\frac{3}{10}\cos\left(\tan^{-1}\left(\frac{4}{3}\right)\right) + \frac{2}{5}\sin\left(\tan^{-1}\left(\frac{4}{3}\right)\right)\right)\) is equal to :"),
  opts("0", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{6}\)"),
  ["C"],
  p(r"\(\cos^{-1}\left(\frac{3}{10}\cos\left(\tan^{-1}\left(\frac{4}{3}\right)\right) + \frac{2}{5}\sin\left(\tan^{-1}\left(\frac{4}{3}\right)\right)\right)\)",
    r"\(= \cos^{-1}\left(\frac{3}{10} \cdot \frac{3}{5} + \frac{2}{5} \cdot \frac{4}{5}\right) = \cos^{-1}\left(\frac{1}{2}\right) = \frac{\pi}{3}\)"))

q(80, "Sets",
  p(r"Let \(r \in \{p, q, \sim p, \sim q\}\) be such that the logical statement \(r \vee (\sim p) \Rightarrow (p \wedge q) \vee r\) is a tautology. Then r is equal to :"),
  opts(r"\(p\)", r"\(q\)", r"\(\sim p\)", r"\(\sim q\)"),
  ["C"],
  p(r"Clearly r must be equal to \(\sim p\)",
    r"\(\because \sim p \vee \sim p = \sim p\)",
    r"and \((p \wedge q) \vee \sim p = p\)",
    r"\(\therefore \sim p \Rightarrow p\) = tautology."))

at(26)

q(81, "Limits and Derivatives",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) satisfy \(f(x + y) = 2^x f(y) + 4^y f(x),\ \forall x, y \in \mathbb{R}\). If \(f(2) = 3\), then \(14 \cdot \frac{f'(4)}{f'(2)}\) is equal to ______."),
  [],
  {"value": 248, "tolerance": 0},
  p(r"\(\because f(x + y) = 2^x f(y) + 4^y f(x) \qquad \ldots(1)\)",
    r"Now, \(f(y + x) = 2^y f(x) + 4^x f(y) \qquad \ldots(2)\)",
    r"\(\therefore 2^x f(y) + 4^y f(x) = 2^y f(x) + 4^x f(y)\)",
    r"\((4^y - 2^y) f(x) = (4^x - 2^x) f(y)\)",
    r"\(\frac{f(x)}{4^x - 2^x} = \frac{f(y)}{4^y - 2^y} = k\) (Say)",
    r"\(\therefore f(x) = k(4^x - 2^x)\)",
    r"\(\because f(2) = 3\) then \(k = \frac{1}{4}\)",
    r"\(\therefore f(x) = \frac{4^x - 2^x}{4}\)",
    r"\(\therefore f'(x) = \frac{4^x \ln 4 - 2^x \ln 2}{4}\)",
    r"\(f'(x) = \frac{(2 \cdot 4^x - 2^x)\ln 2}{4}\)",
    r"\(\therefore \frac{f'(4)}{f'(2)} = \frac{2 \cdot 256 - 16}{2 \cdot 16 - 4}\)",
    r"\(\therefore 14\frac{f'(4)}{f'(2)} = 248\)"))

q(82, "Complex Numbers and Quadratic Equations",
  p(r"Let p and q be two real numbers such that \(p + q = 3\) and \(p^4 + q^4 = 369\). Then \(\left(\frac{1}{p} + \frac{1}{q}\right)^{-2}\) is equal to _______."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\because p + q = 3 \qquad \ldots\) (i)",
    r"and \(p^4 + q^4 = 369 \qquad \ldots\) (ii)",
    r"\(\{(p + q)^2 - 2pq\}^2 - 2p^2q^2 = 369\)",
    r"or \((9 - 2pq)^2 - 2(pq)^2 = 369\)",
    r"or \((pq)^2 - 18pq - 144 = 0\)",
    r"\(\therefore pq = -6\) or \(24\)",
    r"But \(pq = 24\) is not possible",
    r"\(\therefore pq = -6\)",
    r"Hence, \(\left(\frac{1}{p} + \frac{1}{q}\right)^{-2} = \left(\frac{pq}{p + q}\right)^2 = (-2)^2 = 4\)"))

at(27)

q(83, "Complex Numbers and Quadratic Equations",
  p(r"If \(z^2 + z + 1 = 0,\ z \in \mathbb{C}\), then \(\left|\displaystyle\sum_{n=1}^{15}\left(z^n + (-1)^n \frac{1}{z^n}\right)^2\right|\) is equal to _________ ."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\because z^2 + z + 1 = 0 \quad \Rightarrow \omega\) or \(\omega^2\)",
    r"\(\therefore \left|\displaystyle\sum_{n=1}^{15}\left(z^n + (-1)^n \frac{1}{z^n}\right)^2\right|\)",
    r"\(= \left|\displaystyle\sum_{n=1}^{15} z^{2n} + \sum_{n=1}^{15} z^{-2n} + 2\sum_{n=1}^{15} (-1)^n\right| = |0 + 0 - 2| = 2\)"))

q(84, "Matrices",
  p(r"Let \(X = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}\), \(Y = \alpha I + \beta X + \gamma X^2\) and \(Z = \alpha^2 I - \alpha\beta X + (\beta^2 - \alpha\gamma)X^2,\ \alpha, \beta, \gamma \in \mathbb{R}\).",
    r"If \(Y^{-1} = \begin{bmatrix} \frac{1}{5} & \frac{-2}{5} & \frac{1}{5} \\ 0 & \frac{1}{5} & \frac{-2}{5} \\ 0 & 0 & \frac{1}{5} \end{bmatrix}\), then \((\alpha - \beta + \gamma)^2\) is equal to ___________."),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\(\because X = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}\)",
    r"\(\therefore X^2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}\)",
    r"\(\therefore Y = \alpha I + \beta X + \gamma X^2 = \begin{bmatrix} \alpha & \beta & \gamma \\ 0 & \alpha & \beta \\ 0 & 0 & \alpha \end{bmatrix}\)",
    r"\(\therefore Y \cdot Y^{-1} = I\)",
    r"\(\therefore \begin{bmatrix} \alpha & \beta & \gamma \\ 0 & \alpha & \beta \\ 0 & 0 & \alpha \end{bmatrix} \begin{bmatrix} \frac{1}{5} & \frac{-2}{5} & \frac{1}{5} \\ 0 & \frac{1}{5} & \frac{-2}{5} \\ 0 & 0 & \frac{1}{5} \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}\)",
    r"\(\therefore \begin{bmatrix} \frac{\alpha}{5} & \frac{\beta - 2\alpha}{5} & \frac{\alpha - 2\beta + \gamma}{5} \\ 0 & \frac{\alpha}{5} & \frac{\beta - 2\alpha}{5} \\ 0 & 0 & \frac{\alpha}{5} \end{bmatrix} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}\)",
    r"\(\therefore \alpha = 5,\ \beta = 10,\ \gamma = 15\)",
    r"\(\therefore (\alpha - \beta + \gamma)^2 = 100\)"),
  note="The printed working shows the first row of the right-hand identity matrix as 0 0 0 (it should be 1 0 0); the values of alpha, beta, gamma are correct.")

at(28)

q(85, "Permutations and Combinations",
  p(r"The total number of 3-digit numbers, whose greatest common divisor with 36 is 2, is ___________."),
  [],
  {"value": 150, "tolerance": 0},
  p(r"\(\because x \in [100, 999],\ x \in N\)",
    r"Then \(x \in [50, 499],\ \frac{x}{2} \in N\)",
    r"Number whose G.C.D with 18 is 1 in this range have the required condition. There are 6 such number from \(18 \times 3\) to \(18 \times 4\). Similarly from \(18 \times 4\) to \(18 \times 5\) ......, \(26 \times 18\) to \(27 \times 18\)",
    r"\(\therefore\) Total numbers \(= 24 \times 6 + 6 = 150\)",
    r"The extra numbers are 53, 487, 491, 493, 497 and 499."))

q(86, "Binomial Theorem",
  p(r"If \((^{40}C_0) + (^{41}C_1) + (^{42}C_2) + \ldots + (^{60}C_{20}) = \frac{m}{n}\,{}^{60}C_{20}\), m and n are coprime, then \(m + n\) is equal to ________."),
  [],
  {"value": 102, "tolerance": 0},
  p(r"\(^{40}C_0 + {}^{41}C_1 + {}^{42}C_2 + \ldots + {}^{60}C_{20}\)",
    r"\(= {}^{40}C_{20} + {}^{41}C_{40} + {}^{42}C_{40} + \ldots + {}^{60}C_{40}\)",
    r"\(= {}^{61}C_{41}\)",
    r"\(\frac{61}{41} \cdot {}^{60}C_{40}\)",
    r"\(\therefore m = 61,\ n = 41\)",
    r"\(\therefore m + n = 102\)"),
  note="In the second line of the printed working the first term is misprinted as 40C20 (it should be 40C40); the result is unaffected.")

q(87, "Sequences and Series",
  p(r"If \(a_1\ (\gt 0), a_2, a_3, a_4, a_5\) are in a G.P., \(a_2 + a_4 = 2a_3 + 1\) and \(3a_2 + a_3 = 2a_4\), then \(a_2 + a_4 + 2a_5\) is equal to _______."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"Let G.P. be \(a_1 = a,\ a_2 = ar,\ a_3 = ar^2, \ldots\)",
    r"\(\because 3a_2 + a_3 = 2a_4\)",
    r"\(\Rightarrow 3ar + ar^2 = 2ar^3\)",
    r"\(\Rightarrow 2r^2 - r - 3 = 0\)",
    r"\(\therefore r = -1\) or \(\frac{3}{2}\)",
    r"\(\because a_1 = a \gt 0\) then \(r \ne -1\)",
    r"Now, \(a_2 + a_4 = 2a_3 + 1\)",
    r"\(ar + ar^3 = 2ar^2 + 1\)",
    r"\(a\left(\frac{3}{2} + \frac{27}{8} - \frac{9}{2}\right) = 1\)",
    r"\(\therefore a = \frac{8}{3}\)",
    r"\(\therefore a_2 + a_4 + 2a_5 = a(r + r^3 + 2r^4)\)",
    r"\(= \frac{8}{3}\left(\frac{3}{2} + \frac{27}{8} + \frac{81}{8}\right) = 40\)"))

q(88, "Integrals",
  p(r"The integral \(\frac{24}{\pi}\displaystyle\int_0^{\sqrt{2}} \frac{(2 - x^2)\,dx}{(2 + x^2)\sqrt{4 + x^4}}\) is equal to __________ ."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(I = \frac{24}{\pi}\displaystyle\int_0^{\sqrt{2}} \frac{2 - x^2}{(2 + x^2)\sqrt{4 + x^4}}\,dx\)",
    r"Let \(x = \sqrt{2}\,t \Rightarrow dx = \sqrt{2}\,dt\)",
    r"\(I = \frac{24}{\pi}\displaystyle\int_0^1 \frac{(2 - 2t^2)\cdot\sqrt{2}\,dt}{(2 + 2t^2)\sqrt{4 + 4t^4}}\)",
    r"\(= \frac{12\sqrt{2}}{\pi}\displaystyle\int_0^1 \frac{\left(\frac{1}{t^2} - 1\right)dt}{\left(t + \frac{1}{t}\right)\sqrt{\left(t + \frac{1}{t}\right)^2 - 2}}\)",
    r"Let \(t + \frac{1}{t} = u\)",
    r"\(\Rightarrow \left(1 - \frac{1}{t^2}\right)dt = du\)",
    r"\(= \frac{12\sqrt{2}}{\pi}\displaystyle\int_\infty^2 \frac{-du}{u\sqrt{u^2 - 2}}\)",
    r"\(= \frac{12\sqrt{2}}{\pi}\displaystyle\int_2^\infty \frac{du}{u^2\sqrt{1 - \left(\frac{\sqrt{2}}{u}\right)^2}} = \frac{12\sqrt{2}}{\pi}\displaystyle\int_{1/\sqrt{2}}^0 \frac{-\frac{1}{\sqrt{2}}\,dp}{\sqrt{1 - p^2}}\)",
    r"\(= \frac{12}{\pi}\left[\sin^{-1}p\right]_0^{1/\sqrt{2}} = \frac{12}{\pi} \cdot \frac{\pi}{4} = 3\)"))

at(29)

q(89, "Conic Sections",
  p(r"Let a line \(L_1\) be tangent to the hyperbola \(\frac{x^2}{16} - \frac{y^2}{4} = 1\) and let \(L_2\) be the line passing through the origin and perpendicular to \(L_1\). If the locus of the point of intersection of \(L_1\) and \(L_2\) is \((x^2 + y^2)^2 = \alpha x^2 + \beta y^2\), then \(\alpha + \beta\) is equal to ______."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"Equation of \(L_1\) is",
    r"\(\frac{x\sec\theta}{4} - \frac{y\tan\theta}{2} = 1 \qquad \ldots\) (i)",
    r"Equation of line \(L_2\) is",
    r"\(\frac{x\tan\theta}{2} + \frac{y\sec\theta}{4} = 0 \qquad \ldots\) (ii)",
    r"\(\therefore\) Required point of intersection of \(L_1\) and \(L_2\) is \((x_1, y_1)\) then",
    r"\(\frac{x_1\sec\theta}{4} - \frac{y_1\tan\theta}{2} - 1 = 0 \qquad \ldots\) (iii)",
    r"and \(\frac{y_1\sec\theta}{4} + \frac{x_1\tan\theta}{2} = 0 \qquad \ldots\) (iv)",
    r"From equations (iii) and (iv)",
    r"\(\sec\theta = \frac{4x_1}{x_1^2 + y_1^2}\) and \(\tan\theta = \frac{-2y_1}{x_1^2 + y_1^2}\)",
    r"\(\therefore\) Required locus of \((x_1, y_1)\) is",
    r"\((x^2 + y^2)^2 = 16x^2 - 4y^2\)",
    r"\(\therefore \alpha = 16,\ \beta = -4\)",
    r"\(\therefore \alpha + \beta = 12\)"))

at(30)

q(90, "Probability",
  p(r"If the probability that a randomly chosen 6-digit number formed by using digits 1 and 8 only is a multiple of 21 is p, then 96 p is equal to _________ ."),
  [],
  {"value": 33, "tolerance": 0},
  p(r"Total number of numbers from given",
    r"Condition \(= n(s) = 2^6\).",
    r"Every required number is of the form",
    r"\(A = 7 \cdot (10^{a_1} + 10^{a_2} + 10^{a_3} + \ldots\ldots) + 111111\)",
    r"Here 111111 is always divisible by 21.",
    r"\(\therefore\) If A is divisible by 21 then",
    r"\(10^{a_1} + 10^{a_2} + 10^{a_3} + \ldots\ldots\) must be divisible by 3.",
    r"For this we have \(^6C_0 + {}^6C_3 + {}^6C_6\) cases are there",
    r"\(\therefore n(E) = {}^6C_0 + {}^6C_3 + {}^6C_6 = 22\)",
    r"\(\therefore\) Required probability \(= \frac{22}{2^6} = p\)",
    r"\(\therefore \frac{11}{32} = p\)",
    r"\(\therefore 96p = 33\)"))

paper.save()
