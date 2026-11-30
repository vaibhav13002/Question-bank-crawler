"""12 Apr 2019 Shift 1, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-12-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(31)

q(1, "Integrals",
  p(r"The integral \(\displaystyle\int \frac{2x^3 - 1}{x^4 + x}\,dx\) is equal to :",
    r"(Here C is a constant of integration)"),
  opts(r"\(\log_e\left|\dfrac{x^3 + 1}{x^2}\right| + C\)", r"\(\dfrac{1}{2}\log_e\left|\dfrac{x^3 + 1}{x^2}\right| + C\)",
       r"\(\log_e\left|\dfrac{x^3 + 1}{x}\right| + C\)", r"\(\dfrac{1}{2}\log_e\dfrac{(x^3 + 1)^2}{|x^3|} + C\)"),
  ["C"],
  p(r"\(\displaystyle\int \frac{2x^3 - 1}{x^4 + x}\,dx\)",
    r"\(\Rightarrow \displaystyle\int \frac{(4x^3 + 1) - (2x^3 + 2)}{x^4 + x}\,dx\)",
    r"\(\Rightarrow \displaystyle\int \frac{4x^3 + 1}{x^4 + x}\,dx - 2\int \frac{1}{x}\,dx\)",
    r"\(x^4 + x = t \Rightarrow (4x^3 + 1)\,dx = dt\)",
    r"\(\Rightarrow \displaystyle\int \frac{dt}{t} - 2\int \frac{1}{x}\,dx\)",
    r"\(\Rightarrow \ln|t| - 2\ln x + C\)",
    r"\(\Rightarrow \ln\left|\dfrac{x^4 + x}{x^2}\right| + C \Rightarrow \ln\left|\dfrac{x^3 + 1}{x}\right| + C\)"))

q(2, "Relations and Functions",
  p(r"For \(x \in (0, 3/2)\), let \(f(x) = \sqrt{x}\), \(g(x) = \tan x\) and \(h(x) = \dfrac{1 - x^2}{1 + x^2}\). If \(\phi(x) = ((h \circ f) \circ g)(x)\), then \(\phi\left(\dfrac{\pi}{3}\right)\) is equal to :"),
  opts(r"\(\tan\dfrac{7\pi}{12}\)", r"\(\tan\dfrac{11\pi}{12}\)", r"\(\tan\dfrac{\pi}{12}\)", r"\(\tan\dfrac{5\pi}{12}\)"),
  ["B"],
  p(r"\(\phi(x) = [(h \circ f) \circ g](x)\)",
    r"\((h \circ f)(x) = \dfrac{1 - x}{1 + x}\)",
    r"\((h \circ f) \circ g(x) = \dfrac{1 - \tan x}{1 + \tan x}\)",
    r"\(\phi\left(\dfrac{\pi}{3}\right) = \dfrac{1 - \tan\frac{\pi}{3}}{1 + \tan\left(\frac{\pi}{3}\right)}\)",
    r"\(\phi\left(\dfrac{\pi}{3}\right) = \tan\left(\dfrac{\pi}{4} - \dfrac{\pi}{3}\right) = \tan\left(\dfrac{11\pi}{12}\right)\)"))

at(32)

q(3, "Conic Sections",
  p(r"Let P be the point of intersection of the common tangents to the parabola \(y^2 = 12x\) and the hyperbola \(8x^2 - y^2 = 8\). If S and S' denote the foci of the hyperbola where S lies on the positive x-axis then P divides SS' in a ratio :"),
  opts("14 : 13", "13 : 11", "5 : 4", "2 : 1"),
  ["C"],
  p(r"\(C_1 : y^2 = 12x\)",
    r"\(C_2 : x^2 - \dfrac{y^2}{8} = 1\)",
    r"Tangent of \(C_1 : y = mx + \dfrac{3}{m}\)",
    r"\(C_2 : y = mx \pm \sqrt{1(m^2) - 8}\)",
    r"Both same \(\Rightarrow \left(\dfrac{3}{m}\right)^2 = m^2 - 8\)",
    r"\(9 = m^2(m^2 - 8)\)",
    r"let \(m^2 = t\)",
    r"\(\Rightarrow t(t - 8) = 9\)",
    r"\(\Rightarrow t^2 - 8t - 9 = 0\)",
    r"\(\Rightarrow (t - 9)(t + 1) = 0\)",
    r"\(m^2 = 9\)",
    r"\(\Rightarrow m = -3, 3\)",
    r"common tangent \(y = 3x + 1\)",
    r"\(y = -3x - 1\)",
    r"P intersection of tangents \(P\left(-\dfrac{1}{3}, 0\right)\)",
    r"foci of hyperbola \(a = 1, b = 2\sqrt{2}\)",
    r"\(8 = 1(e^2 - 1) \Rightarrow e = 3\)",
    r"is \(S(3, 0), S'(-3, 0)\)",
    img(3, 32, (185, 1225, 495, 1310), "the segment from S(3, 0) on the left to S'(-3, 0) on the right with the point P(-1/3, 0) between them, the part SP marked k and the part PS' marked 1"),
    r"\(-\dfrac{1}{3} = \dfrac{-3k + 3}{k + 1}\)",
    r"\(\Rightarrow k = 5 : 4\)"))

at(33)

q(4, "Integrals",
  p(r"If \(\displaystyle\int_0^{\pi/2} \frac{\cot x}{\cot x + \operatorname{cosec} x}\,dx = m(\pi + n)\), then \(m \cdot n\) is equal to"),
  opts(r"\(-1\)", "1", r"\(-\dfrac{1}{2}\)", r"\(\dfrac{1}{2}\)"),
  ["A"],
  p(r"\(I = \displaystyle\int_0^{\pi/2} \frac{\cot x}{\cot x + \operatorname{cosec} x}\,dx\)",
    r"\(I = \displaystyle\int_0^{\pi/2} \frac{\cos x}{1 + \cos x}\,dx = \int_0^{\pi/2} \frac{2\cos^2\frac{x}{2} - 1}{2\cos^2\frac{x}{2}}\,dx\)",
    r"\(I = \displaystyle\int_0^{\pi/2} \left(1 - \frac{1}{2}\sec^2\frac{x}{2}\right)dx\)",
    r"\(I = \left[x - \dfrac{2}{2}\tan\left(\dfrac{x}{2}\right)\right]_0^{\pi/2}\)",
    r"\(\Rightarrow \left(\dfrac{\pi}{2} - 1\right) = \dfrac{(\pi - 2)}{2}\)",
    r"\(m = \dfrac{1}{2}, n = -2\)",
    r"\(m \cdot n = -1\)"))

q(5, "Sequences and Series",
  p(r"If \(\alpha\) and \(\beta\) are the roots of the equation \(375x^2 - 25x - 2 = 0\), then \(\displaystyle\lim_{n \to \infty} \sum_{r=1}^{n} \alpha^r + \lim_{n \to \infty} \sum_{r=1}^{n} \beta^r\) is equal to :"),
  opts(r"\(\dfrac{7}{116}\)", r"\(\dfrac{29}{358}\)", r"\(\dfrac{1}{12}\)", r"\(\dfrac{21}{346}\)"),
  ["C"],
  p(r"\(\alpha + \beta = \dfrac{25}{375}\)",
    r"\(\alpha\beta = \dfrac{-2}{375}\)",
    r"\(\alpha\) & \(\beta \in (-1, 1)\), then",
    r"\(\displaystyle\lim_{n \to \infty} \sum_{r=1}^{n} (\alpha^r + \beta^r)\)",
    r"\(\Rightarrow \alpha + \alpha^2 + \ldots\) infinite \(+ \beta + \beta^2 + \ldots\) infinite",
    r"\(\Rightarrow \dfrac{\alpha}{1 - \alpha} + \dfrac{\beta}{1 - \beta}\)",
    r"\(\Rightarrow \dfrac{\alpha(1 - \beta) + \beta(1 - \alpha)}{(1 - \alpha)(1 - \beta)} = \dfrac{1}{12}\)"))

at(34)

q(6, "Trigonometric Functions",
  p(r"The number of solutions of the equation \(1 + \sin^4 x = \cos^2 3x\), \(x \in \left[-\dfrac{5\pi}{2}, \dfrac{5\pi}{2}\right]\) is :"),
  opts("5", "3", "7", "4"),
  ["A"],
  p(r"\(1 + \sin^4 x = \cos^2 3x\); \(x \in \left[-\dfrac{5\pi}{2}, \dfrac{5\pi}{2}\right]\)",
    r"\(\Rightarrow\) L.H.S. \(\geq 1\)",
    r"R.H.S. \(\leq 1\)",
    r"Both satisfy when",
    r"L.H.S. = R.H.S. = 1",
    r"\(\sin^4 x = 0\); \(\cos^2 3x = 1\)",
    r"\(x = -2\pi, -\pi, 0, \pi, 2\pi\) total 5 solution"))

q(7, "Complex Numbers and Quadratic Equations",
  p(r"The equation \(|z - i| = |z - 1|\), \(i = \sqrt{-1}\), represents :"),
  opts("a circle of radius 1.", "the line through the origin with slope – 1",
       r"a circle of radius \(\dfrac{1}{2}\).", "the line through the origin with slope 1."),
  ["D"],
  p(r"\(|z - i| = |z - 1|\)",
    r"\(z = x + iy\)",
    r"\(|x + i(y - 1)| = |(x - 1) + iy|\)",
    r"\(\Rightarrow x^2 + (y - 1)^2 = (x - 1)^2 + y^2\)",
    r"\(\Rightarrow y = x\) straight line having slope (+)ve 1, pass origin (0, 0)"))

q(8, "Continuity and Differentiability",
  p(r"If \(e^y + xy = e\), the ordered pair \(\left(\dfrac{dy}{dx}, \dfrac{d^2y}{dx^2}\right)\) at \(x = 0\) is equal to :"),
  opts(r"\(\left(\dfrac{-1}{e}, \dfrac{1}{e^2}\right)\)", r"\(\left(\dfrac{1}{e}, -\dfrac{1}{e^2}\right)\)",
       r"\(\left(\dfrac{1}{e}, \dfrac{1}{e^2}\right)\)", r"\(\left(-\dfrac{1}{e}, -\dfrac{1}{e^2}\right)\)"),
  ["A"],
  p(r"\(e^y + xy = e\)",
    r"at \(x = 0\); \(e^y + 0 = e\)",
    r"\(y = 1\), \(y(0) = 1\)",
    r"diff. w.r.t. x",
    r"\(e^y \cdot y_1 + xy_1 + y = 0\)",
    r"\(e^{(1)} \cdot y_1 + 0 + 1 = 0\)",
    r"\(y_1 = -1/e\) at \(x = 0\)",
    r"diff again w.r.t. to x",
    r"\(e^y \cdot y_2 + y_1 e^y \cdot y_1 + xy_2 + y_1 + y_1 = 0\)",
    r"at \(x = 0\)",
    r"\(\Rightarrow e^{(1)}(y_2) + \left(\dfrac{-1}{e}\right)^2 e^1 + 0 \cdot y_2 + 2\left(\dfrac{-1}{e}\right) = 0\)",
    r"\(y_2 = 1/e^2\), \(x = 0\)",
    r"\(\left(\dfrac{-1}{e}, \dfrac{1}{e^2}\right)\)"))

at(35)

q(9, "Permutations and Combinations",
  p(r"The number of ways of choosing 10 objects out of 31 objects of which 10 are identical and the remaining 21 are distinct, is :"),
  opts(r"\(2^{20} - 1\)", r"\(2^{20}\)", r"\(2^{21}\)", r"\(2^{20} + 1\)"),
  ["B"],
  p(r"total 31 \(\Rightarrow\) 21 distinct & 10 identical",
    r"\(S = {}^{21}C_{10} + {}^{21}C_9(1) + {}^{21}C_8(1) + {}^{21}C_7 + {}^{21}C_6 \ldots\ldots {}^{21}C_0(1)\)",
    r"\(S = {}^{21}C_{11} + {}^{21}C_{12} + {}^{21}C_{13} \ldots\ldots {}^{21}C_{21}\)",
    r"\(2S = 2^{21}\)",
    r"\(S = 2^{20}\)"))

q(10, "Relations and Functions",
  p(r"For \(x \in R\), let \([x]\) denote the greatest integer \(\leq x\), then the sum of the series",
    r"\(\left[-\dfrac{1}{3}\right] + \left[-\dfrac{1}{3} - \dfrac{1}{100}\right] + \left[-\dfrac{1}{3} - \dfrac{2}{100}\right] + \ldots + \left[-\dfrac{1}{3} - \dfrac{99}{100}\right]\) is :"),
  opts(r"\(-153\)", r"\(-135\)", r"\(-133\)", r"\(-131\)"),
  ["C"],
  p(r"\(\left[-\dfrac{1}{3}\right] + \left[-\dfrac{1}{3} - \dfrac{1}{100}\right] + \ldots + \left[-\dfrac{1}{3} - \dfrac{66}{100}\right]\) \(= -1\) (67 times)",
    r"\(+ \left[-\dfrac{1}{3} - \dfrac{67}{100}\right] + \left[-\dfrac{1}{3} - \dfrac{68}{100}\right] + \ldots + \left[-\dfrac{1}{3} - \dfrac{99}{100}\right]\) \(= -2\) (33 times)",
    r"\(= -67 - 66 = -133\)"))

q(11, "Application of Derivatives",
  p(r"If m is the minimum value of k for which the function \(f(x) = x\sqrt{kx - x^2}\) is increasing in the interval [0, 3] and M is the maximum value of f in [0, 3] when \(k = m\), then the ordered pair (m, M) is equal to :"),
  opts(r"\((5, 3\sqrt{6})\)", r"\((4, 3\sqrt{3})\)", r"\((4, 3\sqrt{2})\)", r"\((3, 3\sqrt{3})\)"),
  ["B"],
  p(r"\(f(x)\uparrow : f'(x) \geq 0\); & \(f(x_1) \leq f(x_2)\), \(x \in [0, 3]\)",
    r"\(\Rightarrow f(0) \leq f(3)\)",
    r"\(0 \leq 3\sqrt{3k - 9}\)",
    r"\(k \geq 3\)",
    r"\(f'(x) = \dfrac{x(k - 2x)}{2\sqrt{kx - x^2}} + \sqrt{kx - x^2}\)",
    r"\(= \dfrac{x(k - 2x) + 2(kx - x^2)}{2\sqrt{kx - x^2}} \geq 0\)",
    r"\(= \dfrac{3kx - 4x^2}{2\sqrt{kx - x^2}} \geq 0\)",
    r"& \(kx - x^2 \geq 0\)",
    r"\(3kx - 4x^2 \geq 0\)",
    r"\(x(3k - 4x) \geq 0\), \(x \in [0, 3]\)",
    r"\(x(4x - 3k) \leq 0\)",
    r"\(k \geq 4\)",
    r"\(k = 4 \Rightarrow\) minimum value of k",
    r"\(m = 4\)",
    r"\(f(3) = M = 3\sqrt{4(3) - 9} = 3\sqrt{3}\)",
    r"\(M = 3\sqrt{3}\)",
    r"\((m, M) = (4, 3\sqrt{3})\)"))

at(36)

q(12, "Conic Sections",
  p(r"If the angle of intersection at a point where the two circles with radii 5 cm and 12 cm intersect is \(90^\circ\), then the length (in cm) of their common chord is :"),
  opts(r"\(\dfrac{13}{5}\)", r"\(\dfrac{60}{13}\)", r"\(\dfrac{120}{13}\)", r"\(\dfrac{13}{2}\)"),
  ["C"],
  p(img(12, 36, (175, 635, 450, 805), "two intersecting circles with centres C1 and C2 and common chord AB meeting the line of centres at D; AC1 = 5, AC2 = 12, C1C2 = 13, and the angle at C1 in triangle AC1C2 is marked theta"),
    r"\(\Delta AC_1C_2\)",
    r"\(\tan\theta = \dfrac{12}{5} \Rightarrow \sin\theta = \dfrac{12}{13}\) \(\ldots\ldots\)(i)",
    r"\(\Delta ACD\):",
    r"\(\sin\theta = \dfrac{AB/2}{5}\) \(\ldots\ldots\)(ii)",
    r"(i) & (ii)",
    r"\(\Rightarrow \dfrac{AB}{2.5} = \dfrac{12}{13}\)",
    r"\(AB = \dfrac{120}{13}\)"))

q(13, "Binomial Theorem",
  p(r"The coefficient of \(x^{18}\) in the product \((1 + x)(1 - x)^{10}(1 + x + x^2)^9\) is :"),
  opts("126", r"\(-84\)", r"\(-126\)", "84"),
  ["D"],
  p(r"coefficient of \(x^{18}\)",
    r"\((1 + x)(1 - x)^{10}(1 + x + x^2)^9\)",
    r"\(\Rightarrow (1 + x)(1 - x)(1 - x)^9(1 + x + x^2)^9\)",
    r"\(\Rightarrow (1 - x^2)(1 - x^3)^9\)",
    r"\(\Rightarrow (1 - x^2)\left[{}^9C_r(-1)^r(x^{3r})\right]\)",
    r"\(\Rightarrow {}^9C_r(-1)^r x^{3r} - {}^9C_r(-1)^r x^{3r+2}\)",
    r"for \(x^{18}\): \(3r = 18\), \(r = 6\); \(3r + 2 = 18\), r not possible",
    r"then coefficient of \(x^{18}\) is \({}^9C_6(-1)^6 = 84\)"))

at(37)

q(14, "Differential Equations",
  p(r"Consider the differential equation, \(y^2\,dx + \left(x - \dfrac{1}{y}\right)dy = 0\). If value of y is 1 when \(x = 1\), then the value of x for which \(y = 2\), is :"),
  opts(r"\(\dfrac{3}{2} - \dfrac{1}{\sqrt{e}}\)", r"\(\dfrac{3}{2} - \sqrt{e}\)", r"\(\dfrac{1}{2} + \dfrac{1}{\sqrt{e}}\)", r"\(\dfrac{5}{2} + \dfrac{1}{\sqrt{e}}\)"),
  ["A"],
  p(r"\(\dfrac{dx}{dy} + \dfrac{x}{y^2} = \dfrac{1}{y^3}\)",
    r"I.F. \(= e^{\int 1/y^2\,dy} = e^{-1/y}\)",
    r"sol. \(xe^{-1/y} = \displaystyle\int e^{-1/y}(1/y^3)\,dy\)",
    r"\(-\dfrac{1}{y} = t\)",
    r"\(\Rightarrow \dfrac{1}{y^2}\,dy = dt\)",
    r"\(xe^t = \displaystyle\int e^t(-t)\,dt\)",
    r"\(x \cdot e^t = -\left[t \cdot e^t - e^t\right] + c\)",
    r"\(x = -t + 1 + c \cdot e^{-t}\)",
    r"\(x = \dfrac{1}{y} + 1 + c \cdot e^{1/y}\)",
    r"given \(y(1) = 1\)",
    r"\(1 = 1 + 1 + c \cdot e^{1/1}\)",
    r"\(c = -e^{-1}\)",
    r"\(x = \dfrac{1}{y} + 1 + (-)e^{-1} \cdot e^{1/y}\)",
    r"at \(y = 2\)",
    r"\(x = \dfrac{3}{2} - \dfrac{1}{\sqrt{e}}\)"))

at(38)

q(15, "Application of Integrals",
  p(r"If the area (in sq. units) of the region \(\{(x, y) : y^2 \leq 4x,\ x + y \leq 1,\ x \geq 0,\ y \geq 0\}\) is \(a\sqrt{2} + b\), then \(a - b\) is equal to :"),
  opts(r"\(\dfrac{8}{3}\)", "6", r"\(\dfrac{10}{3}\)", r"\(-\dfrac{2}{3}\)"),
  ["B"],
  p(r"\(C_1 : y^2 \leq 4x\)",
    r"\(C_2 : x + y \leq 1\)",
    r"\(x \geq 0\)",
    r"\(y \geq 0\)",
    img(15, 38, (205, 425, 430, 645), "the parabola y squared equals 4x and the line x plus y equals 1 in the first quadrant, meeting at A(2 root 2 minus 2); the line meets the y-axis at P(0, 1) and the x-axis at B(1, 0); the region under both curves is shaded"),
    r"\(\Rightarrow y^2 = 4x\); \(y^2 = 4(1 - y)\)",
    r"\(y^2 + 4y + 4 = 0\)",
    r"\(y = 2\sqrt{2} - 2, -2\sqrt{2} - 2\)",
    r"Area : shaded region of curve OAB",
    r"\(A = \) Area of \(\Delta_{OBP} - \) Area of region OAP",
    r"\(\Delta_{OBP} = \dfrac{1}{2} \times 1 \times 1 = \dfrac{1}{2}\)",
    r"Area of OAP \(= \displaystyle\int_0^{2\sqrt{2}-2} \frac{y^2}{4}\,dy + \int_{2\sqrt{2}-2}^{1} (1 - y)\,dy\)",
    r"\(= \dfrac{1}{12}\left[y^3\right]_0^{2\sqrt{2}-2} + \left[y - \dfrac{y^2}{2}\right]_{2\sqrt{2}-2}^{1}\)",
    r"\(= \dfrac{1}{12}\left[(2\sqrt{2} - 2)^3\right] + \left[\left(1 - \dfrac{1}{2}\right) - \left\{(2\sqrt{2} - 2) - \dfrac{(2\sqrt{2} - 2)^2}{2}\right\}\right]\)",
    r"\(= \dfrac{23}{6} - \dfrac{8}{3}\sqrt{2}\)",
    r"\(A = \dfrac{1}{2} - \dfrac{23}{6} + \dfrac{8\sqrt{2}}{3}\)",
    r"\(a = \dfrac{8}{3}, b = -\dfrac{20}{6}\)",
    r"\(\therefore a - b = 6\)"))

at(39)

q(16, "Statistics",
  p(r"If the data \(x_1, x_2, \ldots\ldots x_{10}\) is such that the mean of first four of these is 11, the mean of the remaining six is 16 and the sum of squares of all of these is 2,000 ; then the standard deviation of this data is :"),
  opts(r"\(\sqrt{2}\)", "2", r"\(2\sqrt{2}\)", "4"),
  ["B"],
  p(r"\(x_1 + x_2 + x_3 + x_4 = 44\)",
    r"\(x_5 + x_6 + \ldots\ldots + x_{10} = 96\)",
    r"\(\sum x_i = 140\)",
    r"\(\bar{x} = \dfrac{140}{10} = 14\)",
    r"\(\sum x_i^2 = 2000\)",
    r"\(SD = \sqrt{\dfrac{\sum x_i^2}{n} - \left(\dfrac{\sum x_i}{n}\right)^2}\)",
    r"\(= \sqrt{\dfrac{2000}{10} - \left(\dfrac{140}{10}\right)^2} = \sqrt{200 - 196} = 2\)"))

q(17, "Matrices",
  p(r"If A is a symmetric matrix and B is a skew-symmetric matrix such that \(A + B = \begin{bmatrix} 2 & 3 \\ 5 & -1 \end{bmatrix}\), then AB is equal to :"),
  opts(r"\(\begin{bmatrix} 4 & -2 \\ 1 & -4 \end{bmatrix}\)", r"\(\begin{bmatrix} -4 & -2 \\ -1 & 4 \end{bmatrix}\)",
       r"\(\begin{bmatrix} -4 & 2 \\ 1 & 4 \end{bmatrix}\)", r"\(\begin{bmatrix} 4 & -2 \\ -1 & -4 \end{bmatrix}\)"),
  ["D"],
  p(r"A is symmetric \(A^T = A\)",
    r"B is skew symmetry \(B^T = -B\)",
    r"\(A + B = \begin{bmatrix} 2 & 3 \\ 5 & -1 \end{bmatrix}\) \(\ldots\)(i)",
    r"Transpose",
    r"\(A^T + B^T = \begin{bmatrix} 2 & 5 \\ 3 & -1 \end{bmatrix}\)",
    r"\(A - B = \begin{bmatrix} 2 & 5 \\ 3 & -1 \end{bmatrix}\) \(\ldots\)(ii)",
    r"From (i) + (ii)",
    r"\(A = \begin{bmatrix} 2 & 4 \\ 4 & -1 \end{bmatrix}\)",
    r"From (i) – (ii)",
    r"\(B = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\)",
    r"then \(AB = \begin{bmatrix} 4 & -2 \\ -1 & -4 \end{bmatrix}\)"))

at(40)

q(18, "Conic Sections",
  p(r"If the normal to the ellipse \(3x^2 + 4y^2 = 12\) at a point P on it is parallel to the line, \(2x + y = 4\) and the tangent to the ellipse at P passes through Q(4, 4) then PQ is equal to :"),
  opts(r"\(\dfrac{\sqrt{61}}{2}\)", r"\(\dfrac{\sqrt{221}}{2}\)", r"\(\dfrac{\sqrt{157}}{2}\)", r"\(\dfrac{5\sqrt{5}}{2}\)"),
  ["D"],
  p(r"Ellipse : \(\dfrac{x^2}{4} + \dfrac{y^2}{3} = 1\)",
    r"Normal at P : \((2\cos\theta, \sqrt{3}\sin\theta)\) is \(2x\sec\theta - \sqrt{3}\operatorname{cosec}\theta\, y = 4 - 3 = 1\)",
    r"Normal at P: \(2x\sec\theta - \sqrt{3}\,y\operatorname{cosec}\theta = 1\)",
    r"Slope of normal \(= \dfrac{-2\sec\theta}{-\sqrt{3}\operatorname{cosec}\theta} = \dfrac{2}{\sqrt{3}}\dfrac{\sin\theta}{\cos\theta}\)",
    r"Normal parallel to \(2x + y = 4\)",
    r"then \(\dfrac{2}{\sqrt{3}}\tan\theta = -2\); \(\tan\theta = -\sqrt{3}\)",
    r"\(\theta = \dfrac{2\pi}{3}\)",
    r"Point \(P\left(-1, \dfrac{3}{2}\right)\), Q(4, 4)",
    r"\(PQ = \sqrt{(4 + 1)^2 + \left(4 - \dfrac{3}{2}\right)^2} = \sqrt{\dfrac{125}{4}} = \dfrac{5\sqrt{5}}{2}\)"))

q(19, "Vector Algebra",
  p(r"Let \(\vec{a} = 3\hat{i} + 2\hat{j} + 2\hat{k}\) and \(\vec{b} = \hat{i} + 2\hat{j} - 2\hat{k}\) be two vectors. If a vector perpendicular to both the vectors \(\vec{a} + \vec{b}\) and \(\vec{a} - \vec{b}\) has the magnitude 12 then one such vector is :"),
  opts(r"\(4(2\hat{i} - 2\hat{j} - \hat{k})\)", r"\(4(-2\hat{i} - 2\hat{j} + \hat{k})\)",
       r"\(4(2\hat{i} + 2\hat{j} + \hat{k})\)", r"\(4(2\hat{i} + 2\hat{j} - \hat{k})\)"),
  ["A"],
  p(r"\(\vec{a} = 3\hat{i} + 2\hat{j} + 2\hat{k}\)",
    r"\(\vec{b} = \hat{i} + 2\hat{j} - 2\hat{k}\)",
    r"\(\vec{a} + \vec{b} = 4\hat{i} + 4\hat{j}\)",
    r"\(\vec{a} - \vec{b} = 2\hat{i} + 4\hat{k}\)",
    r"A vector \(\vec{r}\) perpendicular to \((\vec{a} + \vec{b})\) & \((\vec{a} - \vec{b})\) & magnitude 12",
    r"\(\vec{r} = 12 \cdot \hat{n}\)",
    r"\(\therefore \hat{n} = \dfrac{(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})}{|(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})|}\)",
    r"\((\vec{a} + \vec{b}) \times (\vec{a} - \vec{b}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 4 & 4 & 0 \\ 2 & 0 & 4 \end{vmatrix}\)",
    r"\(= \hat{i}(16) - \hat{j}(16) + \hat{k}(-8) = 8[2\hat{i} - 2\hat{j} - \hat{k}]\)",
    r"\(|(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})| = 8 \cdot 3\)",
    r"\(\hat{n} = \dfrac{(2\hat{i} - 2\hat{j} - \hat{k})}{3}\)",
    r"\(\vec{r} = 4 \cdot (2\hat{i} - 2\hat{j} - \hat{k})\)"))

at(41)

q(20, "Determinants",
  p(r"If \(B = \begin{bmatrix} 5 & 2\alpha & 1 \\ 0 & 2 & 1 \\ \alpha & 3 & -1 \end{bmatrix}\) is the inverse of a \(3 \times 3\) matrix A, then the sum of all values of \(\alpha\) for which \(\det(A) + 1 = 0\), is :"),
  opts("2", r"\(-1\)", "0", "1"),
  ["D"],
  p(r"If B is inverse of A then",
    r"\(AB = I\)",
    r"\(\det(AB) = \det(I)\)",
    r"\(\det(A) \cdot \det(B) = 1\)",
    r"Given \(\det(A) = -1\)",
    r"then \(\det(B) = -1\)",
    r"\(\begin{vmatrix} 5 & 2\alpha & 1 \\ 0 & 2 & 1 \\ \alpha & 3 & -1 \end{vmatrix} = -1\)",
    r"\(5(-2 - 3) - 2\alpha[0 - \alpha] + 1[-2\alpha] = -1\)",
    r"\(2\alpha^2 - 2\alpha - 25 = -1\)",
    r"\(2\alpha^2 - 2\alpha - 24 = 0\)",
    r"\((\alpha - 4)(\alpha + 3) = 0\); \(\alpha = 4, -3\)",
    r"Sum of value of \(\alpha = 4 - 3 = 1\)"))

q(21, "Application of Derivatives",
  p(r"A 2 m ladder leans against a vertical wall. If the top of the ladder begins to slide down the wall at the rate 25 cm/sec, then the rate (in cm/sec.) at which the bottom of the ladder slides away from the wall on the horizontal ground when the top of the ladder is 1 m above the ground is :"),
  opts(r"\(\dfrac{25}{3}\)", "25", r"\(25\sqrt{3}\)", r"\(\dfrac{25}{\sqrt{3}}\)"),
  ["D"],
  p(r"\(x^2 + y^2 = 4\)",
    r"Diff. w.r.t. t",
    r"\(2x\dfrac{dx}{dt} + 2y\dfrac{dy}{dt} = 0\)",
    r"Here the ladder is 2 m long, x is the distance of its foot from the wall, y is the height of its top, and \(\dfrac{dy}{dt} = -25\) cm/s",
    r"At \(y = 1\); \(x = \sqrt{3}\)",
    r"then \(\dfrac{dx}{dt} = \dfrac{25}{\sqrt{3}}\) cm/sec"))

at(42)

q(22, "Trigonometric Functions",
  p(r"The equation \(y = \sin x \sin(x + 2) - \sin^2(x + 1)\) represents a straight line lying in :"),
  opts("first, second and fourth quadrants", "first, third and fourth quadrants",
       "second and third quadrants only", "third and fourth quadrants only"),
  ["D"],
  p(r"\(y = \sin x \sin(x + 2) - \sin^2(x + 1)\)",
    r"\(y = \dfrac{1}{2}[2\sin x \sin(x + 2)] - \dfrac{1}{2}[2\sin^2(x + 1)]\)",
    r"\(y = \dfrac{1}{2}[\cos(2) - \cos(2x + 2)] - \dfrac{1}{2}[1 - \cos 2(x + 1)]\)",
    r"\(y = \dfrac{1}{2}[\cos 2 - 1]\)",
    r"\(y = (-)\dfrac{1}{2}(2)\sin^2 1\)",
    r"\(y = -\sin^2 1\)",
    r"Graph of the line \(y = -\sin^2 1\) lies in III<sup>rd</sup> & IV<sup>th</sup> quadrants"))

q(23, "Sets",
  p(r"If the truth value of the statement \(p \rightarrow (\sim q \vee r)\) is false (F), then the truth values of the statements p, q, r are respectively :"),
  opts("T, F, T", "F, T, T", "T, T, F", "T, F, F"),
  ["C"],
  p(r"\(p \rightarrow (\sim q \vee r)\) is false",
    r"It is true when",
    r"\(p \rightarrow T\) & \((\sim q \vee r) = \) false",
    r"It will true : \(\sim q\) false & r false",
    r"\(\sim q \rightarrow F\) | \(r \rightarrow F\)",
    r"\(\Rightarrow q \rightarrow T\)",
    r"Truth value of p, q, r \(\Rightarrow\) T, T, F"))

q(24, "Probability",
  p(r"Let a random variable X have a binomial distribution with mean 8 and variance 4. If \(P(X \leq 2) = \dfrac{k}{2^{16}}\), then k is equal to :"),
  opts("17", "1", "137", "121"),
  ["C"],
  p(r"Given : \(np = 8\); \(nqp = 4\)",
    r"\(q = \dfrac{1}{2} \Rightarrow p = \dfrac{1}{2} \Rightarrow n = 16\)",
    r"\(P(x \leq 2) = P(x = 0) + P(x = 1) + P(x = 2)\)",
    r"\(= {}^{16}C_0\left(\dfrac{1}{2}\right)^{16}\left(\dfrac{1}{2}\right)^0 + {}^{16}C_1\left(\dfrac{1}{2}\right)^{15}\left(\dfrac{1}{2}\right)^1 + {}^{16}C_2\left(\dfrac{1}{2}\right)^{14}\left(\dfrac{1}{2}\right)^2 = \left(\dfrac{1}{2}\right)^{16}[1 + 16 + 120] = \dfrac{137}{2^{16}}\)",
    r"\(\therefore k = 137\)"))

at(43)

q(25, "Sequences and Series",
  p(r"Let \(S_n\) denote the sum of the first n terms of an A.P. If \(S_4 = 16\) and \(S_6 = -48\), then \(S_{10}\) is equal to :"),
  opts(r"\(-320\)", r"\(-380\)", r"\(-410\)", r"\(-260\)"),
  ["A"],
  p(r"\(S_n\) = Sum of n terms of an A.P.",
    r"\(S_4 = 16 = a + 3d\) \(\ldots\ldots\)(i)",
    r"\(S_6 = -48 = a + 5d\) \(\ldots\ldots\)(ii)",
    r"From (i) & (ii)",
    r"\(d = -32\), \(a = 112\)",
    r"\(S_{10} = \dfrac{10}{2}[2 \cdot (112) + (10 - 1)(-32)] = 5[-64]\)",
    r"\(S_{10} = -320\)"),
  note="The printed working writes S4 = a + 3d and S6 = a + 5d (it should be S4 = 2(2a + 3d) and S6 = 3(2a + 5d), giving a = 22, d = -12); the working is kept as printed, the answer -320 is correct either way.")

q(26, "Limits and Derivatives",
  p(r"Let \(f : R \rightarrow R\) be a continuously differentiable function such that \(f(2) = 6\) and \(f'(2) = \dfrac{1}{48}\). If \(\displaystyle\int_6^{f(x)} 4t^3\,dt = (x - 2)g(x)\), then \(\displaystyle\lim_{x \to 2} g(x)\) is equal to :"),
  opts("18", "36", "12", "24"),
  ["A"],
  p(r"\(\displaystyle\int_6^{f(x)} 4t^3\,dt = (x - 2)g(x)\); \(f(2) = 6\); \(f'(2) = \dfrac{1}{48}\)",
    r"\(g(x) = \dfrac{\displaystyle\int_6^{f(x)} 4t^3\,dt}{(x - 2)}\)",
    r"\(\displaystyle\lim_{x \to 2} \frac{\displaystyle\int_6^{f(x)} 4t^3\,dt}{(x - 2)}\) at \(x = 2\), \(\dfrac{0}{0}\) form",
    r"L-hospital rule",
    r"\(\displaystyle\lim_{x \to 2} \frac{4[f(x)]^3 \cdot f'(x)}{1}\)",
    r"At \(x = 2\), \(4[f(2)]^3 \cdot f'(2)\)",
    r"\(\Rightarrow 4(6)^3\left(\dfrac{1}{48}\right) = 18\)"))

q(27, "Inverse Trigonometric Functions",
  p(r"The value of \(\sin^{-1}\left(\dfrac{12}{13}\right) - \sin^{-1}\left(\dfrac{3}{5}\right)\) is equal to :"),
  opts(r"\(\pi - \sin^{-1}\left(\dfrac{63}{65}\right)\)", r"\(\dfrac{\pi}{2} - \cos^{-1}\left(\dfrac{9}{65}\right)\)",
       r"\(\pi - \cos^{-1}\left(\dfrac{33}{65}\right)\)", r"\(\dfrac{\pi}{2} - \sin^{-1}\left(\dfrac{56}{65}\right)\)"),
  ["D"],
  p(r"\(\sin^{-1}\left(\dfrac{12}{13}\right) - \sin^{-1}\left(\dfrac{3}{5}\right)\)",
    r"\(= \sin^{-1}\left[\dfrac{12}{13}\sqrt{1 - \dfrac{9}{25}} - \dfrac{3}{5}\sqrt{1 - \dfrac{144}{169}}\right]\)",
    r"\(= \sin^{-1}\left(\dfrac{33}{65}\right)\)",
    r"\(= \cos^{-1}\left(\dfrac{56}{65}\right)\)",
    r"\(= \dfrac{\pi}{2} - \sin^{-1}\left(\dfrac{56}{65}\right)\)"))

at(44)

q(28, "Vector Algebra",
  p(r"If the volume of parallelopiped formed by the vectors \(\hat{i} + \lambda\hat{j} + \hat{k}\), \(\hat{j} + \lambda\hat{k}\) and \(\lambda\hat{i} + \hat{k}\) is minimum, then \(\lambda\) is equal to :"),
  opts(r"\(-\dfrac{1}{\sqrt{3}}\)", r"\(\sqrt{3}\)", r"\(\dfrac{1}{\sqrt{3}}\)", r"\(-\sqrt{3}\)"),
  ["C"],
  p(r"Volume of parallelopiped",
    r"\(\begin{vmatrix} 1 & \lambda & 1 \\ 0 & 1 & \lambda \\ \lambda & 0 & 1 \end{vmatrix} = 1[1 - 0] - \lambda[-\lambda^2] + 1[-\lambda]\)",
    r"\(V = |1 + \lambda^3 - \lambda|\)",
    r"\(\dfrac{dV}{d\lambda} = 3\lambda^2 - 1 \Rightarrow \dfrac{dV}{d\lambda} = 0 \Rightarrow \lambda = \dfrac{1}{\sqrt{3}}, -\dfrac{1}{\sqrt{3}}\)",
    r"\(\dfrac{d^2V}{d\lambda^2} = 6\lambda\) for minimum",
    r"\(\dfrac{d^2V}{d\lambda^2} > 0\) at \(\lambda = \dfrac{1}{\sqrt{3}}\)"))

q(29, "Probability",
  p(r"If three of the six vertices of a regular hexagon are chosen at random, then the probability that the triangle formed with these chosen vertices is equilateral is :"),
  opts(r"\(\dfrac{1}{10}\)", r"\(\dfrac{3}{10}\)", r"\(\dfrac{3}{20}\)", r"\(\dfrac{1}{5}\)"),
  ["A"],
  p(r"Number of total triangle \(= {}^6C_3\)",
    r"Equilateral \(\Delta = 2\)",
    img(29, 44, (180, 1150, 300, 1285), "a regular hexagon with its two equilateral triangles drawn as dashed lines, forming a six-pointed star"),
    r"Prob. \(= \dfrac{2}{{}^6C_3} = \dfrac{1}{10}\)"))

at(45)

q(30, "Three Dimensional Geometry",
  p(r"If the line \(\dfrac{x - 2}{3} = \dfrac{y + 1}{2} = \dfrac{z - 1}{-1}\) intersects the plane \(2x + 3y - z + 13 = 0\) at a point P and the plane \(3x + y + 4z = 16\) at a point Q, then PQ is equal to :"),
  opts(r"\(2\sqrt{7}\)", "14", r"\(2\sqrt{14}\)", r"\(\sqrt{14}\)"),
  ["C"],
  p(r"\(\dfrac{x - 2}{3} = \dfrac{y + 1}{2} = \dfrac{z - 1}{-1} = \lambda\)",
    r"General point \((3\lambda + 2, 2\lambda - 1, -\lambda + 1)\) = intersect plane",
    r"\(2x + 3y - z + 13 = 0\) at P then",
    r"\(2(3\lambda + 2) + 3(2\lambda - 1) - (-\lambda + 1) + 13 = 0\)",
    r"\(\lambda = -1\)",
    r"\(P(-1, -3, 2)\)",
    r"Line intersect plane : \(3x + y + 4z = 16\) at Q then",
    r"\(3(3\lambda + 2) + 2\lambda - 1 + 4(-\lambda + 1) = 16 \Rightarrow \lambda = 1\)",
    r"\(Q(5, 1, 0)\) then \(PQ = \sqrt{(5 + 1)^2 + (1 + 3)^2 + (0 - 2)^2}\)",
    r"\(PQ = 2\sqrt{14}\)"))

paper.save()
