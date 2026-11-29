"""29 Jun 2022 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-29-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha\) be a root of the equation \(1 + x^2 + x^4 = 0\).",
    r"Then the value of \(\alpha^{1011} + \alpha^{2022} - \alpha^{3033}\) is equal to:"),
  opts("1", r"\(\alpha\)", r"\(1 + \alpha\)", r"\(1 + 2\alpha\)"),
  ["A"],
  p(r"\(x^4 + x^2 + 1 = 0\)",
    r"\(\alpha\) is a root \(\therefore\ \alpha^4 + \alpha^2 + 1 = 0\)",
    r"\(\Rightarrow \alpha^2 = \omega\) or \(\omega^2\)",
    r"Now \(\alpha^{1011} + \alpha^{2022} - \alpha^{3033}\)",
    r"\(= \alpha\cdot(\alpha^2)^{505} + (\alpha^2)^{1011} - \alpha\cdot(\alpha^2)^{1516}\)",
    r"\(= \alpha\cdot\omega^{505} + \omega^{1011} - \alpha\cdot\omega^{1516}\)",
    r"\(= \alpha\omega + 1 - \alpha\omega\)",
    r"\(= 1\)"))

q(2, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\arg(z)\) represent the principal argument of the complex number \(z\). Then, \(|z| = 3\) and \(\arg(z - 1) - \arg(z + 1) = \frac{\pi}{4}\) intersect"),
  opts("exactly at one point.", "exactly at two points.", "nowhere.", "at infinitely many points."),
  ["C"],
  None)

q(3, "Matrices",
  p(r"Let \(A = \begin{pmatrix} 2 & -1 \\ 0 & 2 \end{pmatrix}\). If \(B = I - {}^5C_1(\operatorname{adj}A) + {}^5C_2(\operatorname{adj}A)^2 - \ldots - {}^5C_5(\operatorname{adj}A)^5\), then the sum of all elements of the matrix \(B\) is"),
  opts("-5", "-6", "-7", "-8"),
  ["C"],
  p(r"\(B = (I - \operatorname{adj}A)^5 = \left(\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} - \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}\right)^5 = \begin{pmatrix} -1 & -1 \\ 0 & -1 \end{pmatrix}^5 = C^5\)",
    r"\(C^2 = \begin{pmatrix} -1 & -1 \\ 0 & -1 \end{pmatrix}\begin{pmatrix} -1 & -1 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}\)",
    r"\(C^4 = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}\)",
    r"\(B = C^4 C = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} -1 & -1 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} -1 & -5 \\ 0 & -1 \end{pmatrix}\)",
    r"Sum of elements \(= (-1) + (-5) + (-1) = -7\)"))

at(3)

q(4, "Sequences and Series",
  p(r"The sum of the infinite series \(1 + \frac{5}{6} + \frac{12}{6^2} + \frac{22}{6^3} + \frac{35}{6^4} + \frac{51}{6^5} + \frac{70}{6^6} + \ldots\) is equal to:"),
  opts(r"\(\frac{425}{216}\)", r"\(\frac{429}{216}\)", r"\(\frac{288}{125}\)", r"\(\frac{280}{125}\)"),
  ["C"],
  p(r"Let \(S = 1 + \frac{5}{6} + \frac{12}{6^2} + \frac{22}{6^3} + \ldots\) ................ (1)",
    r"\(\frac{S}{6} = \frac{1}{6} + \frac{5}{6^2} + \frac{12}{6^3} + \ldots\) ................ (2)",
    "Equation (1) – (2)",
    r"\(\frac{5S}{6} = 1 + \frac{4}{6} + \frac{7}{6^2} + \frac{10}{6^3} + \ldots\) ................ (3)",
    r"\(\frac{5S}{36} = \frac{1}{6} + \frac{4}{6^2} + \frac{7}{6^3} + \ldots\) ................ (4)",
    "Equation (3) – (4)",
    r"\(\frac{25S}{36} = 1 + \frac{3}{6} + \frac{3}{6^2} + \frac{3}{6^3} + \ldots\)",
    r"\(= 1 + \frac{\frac{3}{6}}{1 - \frac{1}{6}} = 1 + \frac{3}{5}\)",
    r"\(\frac{25S}{36} = \frac{8}{5} \Rightarrow S = \frac{288}{125}\)"))

at(4)

q(5, "Limits and Derivatives",
  p(r"The value of \(\displaystyle\lim_{x \to 1} \frac{(x^2 - 1)\sin^2(\pi x)}{x^4 - 2x^3 + 2x - 1}\) is equal to:"),
  opts(r"\(\frac{\pi^2}{6}\)", r"\(\frac{\pi^2}{3}\)", r"\(\frac{\pi^2}{2}\)", r"\(\pi^2\)"),
  ["D"],
  p("Given",
    r"\(\displaystyle\lim_{x \to 1} \frac{(x^2 - 1)\sin^2 \pi x}{x^4 - 2x^3 + 2x - 1}\)",
    r"\(= \displaystyle\lim_{x \to 1} \frac{(x - 1)(x + 1)\sin^2 \pi x}{(x - 1)^3(x + 1)}\)",
    r"Put \(x = 1 + h\)",
    r"\(= \displaystyle\lim_{h \to 0} \frac{\sin^2 \pi(1 + h)}{(1 + h - 1)^2}\)",
    r"\(\displaystyle\lim_{h \to 0} \pi^2 \frac{\sin^2 \pi h}{\pi^2 h^2} = \pi^2\)"))

q(6, "Application of Derivatives",
  p(r"Let \(f : \mathbf{R} \to \mathbf{R}\) be a function defined by \(f(x) = (x - 3)^{n_1}(x - 5)^{n_2}\), \(n_1, n_2 \in \mathbf{N}\). Then, which of the following is NOT true?"),
  opts(r"For \(n_1 = 3,\ n_2 = 4\), there exists \(\alpha \in (3, 5)\) where \(f\) attains local maxima.",
       r"For \(n_1 = 4,\ n_2 = 3\), there exists \(\alpha \in (3, 5)\) where \(f\) attains local minima.",
       r"For \(n_1 = 3,\ n_2 = 5\), there exists \(\alpha \in (3, 5)\) where \(f\) attains local maxima.",
       r"For \(n_1 = 4,\ n_2 = 6\), there exists \(\alpha \in (3, 5)\) where \(f\) attains local maxima."),
  ["C"],
  None)

at(5)

q(7, "Integrals",
  p(r"Let \(f\) be a real valued continuous function on \([0, 1]\) and \(f(x) = x + \int_0^1 (x - t)f(t)\,dt\).",
    r"Then, which of the following points \((x, y)\) lies on the curve \(y = f(x)\)?"),
  opts(r"\((2, 4)\)", r"\((1, 2)\)", r"\((4, 17)\)", r"\((6, 8)\)"),
  ["D"],
  None)

q(8, "Application of Integrals",
  p(r"If \(\int_0^2 \left(\sqrt{2x} - \sqrt{2x - x^2}\right)dx = \int_0^1 \left(1 - \sqrt{1 - y^2} - \frac{y^2}{2}\right)dy + \int_1^2 \left(2 - \frac{y^2}{2}\right)dy + I\), then \(I\) equals"),
  opts(r"\(\int_0^1 \left(1 + \sqrt{1 - y^2}\right)dy\)",
       r"\(\int_0^1 \left(\frac{y^2}{2} - \sqrt{1 - y^2} + 1\right)dy\)",
       r"\(\int_0^1 \left(1 - \sqrt{1 - y^2}\right)dy\)",
       r"\(\int_0^1 \left(\frac{y^2}{2} + \sqrt{1 - y^2} + 1\right)dy\)"),
  ["C"],
  None)

at(6)

q(9, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution of the differential equation \(\left(1 + e^{2x}\right)\frac{dy}{dx} + 2\left(1 + y^2\right)e^x = 0\) and \(y(0) = 0\), then \(6\left[y'(0) + \left(y\left(\log_e \sqrt{3}\right)\right)^2\right]\) is equal to"),
  opts("2", "-2", "-4", "-1"),
  ["C"],
  None)

q(10, "Conic Sections",
  p(r"Let \(P : y^2 = 4ax,\ a \gt 0\) be a parabola with focus \(S\). Let the tangents to the parabola \(P\) make an angle of \(\frac{\pi}{4}\) with the line \(y = 3x + 5\) touch the parabola \(P\) at \(A\) and \(B\). Then the value of \(a\) for which \(A\), \(B\) and \(S\) are collinear is"),
  opts(r"8 only", r"2 only", r"\(\frac{1}{4}\) only", r"any \(a \gt 0\)"),
  ["D"],
  None)

q(11, "Conic Sections",
  p(r"Let a triangle \(ABC\) be inscribed in the circle \(x^2 - \sqrt{2}(x + y) + y^2 = 0\) such that \(\angle BAC = \frac{\pi}{2}\). If the length of side \(AB\) is \(\sqrt{2}\), then the area of the \(\Delta ABC\) is equal to :"),
  opts(r"\(\left(\sqrt{2} + \sqrt{6}\right)/3\)", r"\(\left(\sqrt{6} + \sqrt{3}\right)/2\)", r"\(\left(3 + \sqrt{3}\right)/4\)", r"\(\left(\sqrt{6} + 2\sqrt{3}\right)/4\)"),
  ["A", "B", "C", "D"],
  None,
  status="BONUS",
  key="Bonus (marks to all) in both the NTA and Resonance keys; no option is marked correct",
  note=r"Both NTA and Resonance give Bonus. No solution is printed. (The circle has radius 1, so \(BC = 2\) and \(AC = \sqrt{2}\), giving area 1, which is not among the options.)")

at(7)

q(12, "Three Dimensional Geometry",
  p(r"Let \(\frac{x - 2}{3} = \frac{y + 1}{-2} = \frac{z + 3}{-1}\) lie on the plane \(px - qy + z = 5\), for some \(p, q \in \mathbf{R}\). The shortest distance of the plane from the origin is:"),
  opts(r"\(\sqrt{\frac{3}{109}}\)", r"\(\sqrt{\frac{5}{142}}\)", r"\(\frac{5}{\sqrt{71}}\)", r"\(\frac{1}{\sqrt{142}}\)"),
  ["B"],
  None)

q(13, "Straight Lines",
  p(r"The distance of the origin from the centroid of the triangle whose two sides have the equations \(x - 2y + 1 = 0\) and \(2x - y - 1 = 0\) and whose orthocenter is \(\left(\frac{7}{3}, \frac{7}{3}\right)\) is:"),
  opts(r"\(\sqrt{2}\)", "2", r"\(2\sqrt{2}\)", "4"),
  ["C"],
  p(r"The sides \(2x - y - 1 = 0\) and \(x - 2y + 1 = 0\) meet at \(A(1, 1)\). Let the triangle be \(ABC\) with \(B(2, 3)\) and \(C(3, 2)\) on these sides, and orthocenter \(\left(\frac{7}{3}, \frac{7}{3}\right)\).",
    r"Altitude through \(B\) is \(2x + y + \lambda = 0\)",
    r"\(\Rightarrow \frac{14}{3} + \frac{7}{3} + \lambda = 0\)",
    r"\(\lambda = -7\)",
    r"\(\therefore\) altitude is \(2x + y - 7 = 0\)",
    r"Equation of \(AB\) is \(2x - y - 1 = 0\)",
    r"\(\therefore B(2, 3)\), similarly \(C(3, 2)\)",
    r"\(\therefore\) centroid \(G(2, 2)\)",
    r"\(\therefore OG = \sqrt{4 + 4} = 2\sqrt{2}\)"))

at(8)

q(14, "Three Dimensional Geometry",
  p(r"Let \(Q\) be the mirror image of the point \(P(1, 2, 1)\) with respect to the plane \(x + 2y + 2z = 16\). Let \(T\) be a plane passing through the point \(Q\) and contains the line \(\vec{r} = -\hat{k} + \lambda(\hat{i} + \hat{j} + 2\hat{k}),\ \lambda \in \mathbf{R}\). Then, which of the following points lies on \(T\)?"),
  opts(r"\((2, 1, 0)\)", r"\((1, 2, 1)\)", r"\((1, 2, 2)\)", r"\((1, 3, 2)\)"),
  ["B"],
  None)

q(15, "Vector Algebra",
  p(r"Let \(A, B, C\) be three points whose position vectors respectively are",
    r"\(\vec{a} = \hat{i} + 4\hat{j} + 3\hat{k}\)",
    r"\(\vec{b} = 2\hat{i} + \alpha\hat{j} + 4\hat{k},\ \alpha \in \mathbf{R}\)",
    r"\(\vec{c} = 3\hat{i} - 2\hat{j} + 5\hat{k}\)",
    r"If \(\alpha\) is the smallest positive integer for which \(\vec{a}, \vec{b}, \vec{c}\) are noncollinear, then the length of the median, in \(\Delta ABC\), through \(A\) is :"),
  opts(r"\(\frac{\sqrt{82}}{2}\)", r"\(\frac{\sqrt{62}}{2}\)", r"\(\frac{\sqrt{69}}{2}\)", r"\(\frac{\sqrt{66}}{2}\)"),
  ["A"],
  None)

at(9)

q(16, "Probability",
  p(r"The probability that a relation \(R\) from \(\{x, y\}\) to \(\{x, y\}\) is both symmetric and transitive, is equal to"),
  opts(r"\(\frac{5}{16}\)", r"\(\frac{9}{16}\)", r"\(\frac{11}{16}\)", r"\(\frac{13}{16}\)"),
  ["A"],
  None)

q(17, "Statistics",
  p(r"The number of values of \(a \in \mathbf{N}\) such that the variance of \(3, 7, 12, a, 43 - a\) is a natural number is:"),
  opts("0", "2", "5", "infinite"),
  ["A"],
  None)

q(18, "Trigonometric Functions",
  p(r"From the base of a pole of height 20 meter, the angle of elevation of the top of a tower is \(60^\circ\). The pole subtends an angle \(30^\circ\) at the top of the tower. Then the height of the tower is:"),
  opts(r"\(15\sqrt{3}\)", r"\(20\sqrt{3}\)", r"\(20 + 10\sqrt{3}\)", "30"),
  ["D"],
  p(img(18, 10, (340, 140, 760, 430), "Tower AB with top A and pole CD of height 20 on level ground, BD = x; E on AB level with C, EB = 20, AE = y, AC = 20; angle ADB = 60 degrees, angle ADC = 30 degrees, and 30 degrees at A on each side of AD"),
    r"In \(\Delta ABD\)",
    r"\(\tan 60^\circ = \frac{20 + y}{x}\) ........(1)",
    r"In \(\Delta AEC\)",
    r"\(\cos 60^\circ = \frac{y}{20} = \frac{1}{2} \Rightarrow y = 10\) ........(2)",
    r"height of tower \(= 20 + y = 30\) m"))

at(10)

q(19, "Sets",
  p(r"Negation of the Boolean statement \((p \vee q) \Rightarrow ((\sim r) \vee p)\) is equivalent to"),
  opts(r"\(p \wedge (\sim q) \wedge r\)", r"\((\sim p) \wedge (\sim q) \wedge r\)", r"\((\sim p) \wedge q \wedge r\)", r"\(p \wedge q \wedge (\sim r)\)"),
  ["C"],
  p(r"Given \((p \vee q) \Rightarrow (\sim r) \vee p\)",
    r"\(\therefore\) Negation is \((p \vee q) \wedge \sim(\sim r \vee p)\)",
    r"\(= (p \vee q) \wedge (r \wedge \sim p)\)",
    r"\(= (q \wedge \sim p) \wedge r\)"))

at(11)

q(20, "Binomial Theorem",
  p(r"Let \(n \ge 5\) be an integer. If \(9^n - 8n - 1 = 64\alpha\) and \(6^n - 5n - 1 = 25\beta\), then \(\alpha - \beta\) is equal to"),
  opts(r"\(1 + {}^nC_2(8 - 5) + {}^nC_3(8^2 - 5^2) + \ldots + {}^nC_n(8^{n-1} - 5^{n-1})\)",
       r"\(1 + {}^nC_3(8 - 5) + {}^nC_4(8^2 - 5^2) + \ldots + {}^nC_n(8^{n-2} - 5^{n-2})\)",
       r"\({}^nC_3(8 - 5) + {}^nC_4(8^2 - 5^2) + \ldots + {}^nC_n(8^{n-2} - 5^{n-2})\)",
       r"\({}^nC_4(8 - 5) + {}^nC_5(8^2 - 5^2) + \ldots + {}^nC_n(8^{n-3} - 5^{n-3})\)"),
  ["C"],
  None)

q(21, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} - 2\hat{j} + 3\hat{k},\ \vec{b} = \hat{i} + \hat{j} + \hat{k}\) and \(\vec{c}\) be a vector such that \(\vec{a} + \left(\vec{b} \times \vec{c}\right) = \vec{0}\) and \(\vec{b} \cdot \vec{c} = 5\). Then, the value of \(3\left(\vec{c} \cdot \vec{a}\right)\) is equal to ___."),
  [],
  {"value": 10, "tolerance": 0},
  None)

q(22, "Differential Equations",
  p(r"Let \(y = y(x),\ x \gt 1\), be the solution of the differential equation \((x - 1)\frac{dy}{dx} + 2xy = \frac{1}{x - 1}\), with \(y(2) = \frac{1 + e^4}{2e^4}\). If \(y(3) = \frac{e^\alpha + 1}{\beta e^\alpha}\), then the value of \(\alpha + \beta\) is equal to ___."),
  [],
  {"value": 14, "tolerance": 0},
  None)

q(23, "Sequences and Series",
  p(r"Let 3, 6, 9, 12, … upto 78 terms and 5, 9, 13, 17, … upto 59 terms be two series. Then, the sum of the terms common to both the series is equal to ___.".replace(r"…", "…")),
  [],
  {"value": 2223, "tolerance": 0},
  p(r"3, 6, 9 ……… upto 78th term".replace(r"…", "…"),
    r"\(t_{78} = 3 + (78 - 1)\,3 = 234\)",
    "5, 9, 13, 17 … upto 59th term",
    r"\(T_{59} = 5 + (59 - 1)\,4 = 237\)",
    "Now series of common term is",
    "9, 21, 33 …",
    r"\(t_n = 9 + (n - 1)\,12 \le 234\)",
    r"\(12n \le 237\)",
    r"\(n \le 19.75 \Rightarrow n = 19\)",
    r"\(\therefore S_{19} = \frac{19}{2}\,[18 + (19 - 1)12] = 19 \times 117 = 2223\)"))

at(12)

q(24, "Trigonometric Functions",
  p(r"The number of solutions of the equation \(\sin x = \cos^2 x\) in the interval \((0, 10)\) is ___."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Given equation \(\sin x = \cos^2 x\)",
    r"\(\Rightarrow \sin^2 x + \sin x - 1 = 0\)",
    r"\(\Rightarrow \sin x = \frac{-1 \pm \sqrt{5}}{2}\)",
    r"\(\Rightarrow \sin x = \frac{\sqrt{5} - 1}{2}\)",
    img(24, 12, (310, 585, 820, 790), "Graph of y = sin x from 0 to 10 with the horizontal line y = (sqrt 5 - 1)/2 cutting the curve at four points"),
    r"\(\therefore\) Number of solutions \(= 4\)"))

q(25, "Application of Integrals",
  p(r"For real numbers \(a, b\ (a \gt b \gt 0)\), let",
    r"\(\text{Area}\left\{(x, y) : x^2 + y^2 \le a^2 \text{ and } \frac{x^2}{a^2} + \frac{y^2}{b^2} \ge 1\right\} = 30\pi\)",
    "and",
    r"\(\text{Area}\left\{(x, y) : x^2 + y^2 \ge b^2 \text{ and } \frac{x^2}{a^2} + \frac{y^2}{b^2} \le 1\right\} = 18\pi\)",
    r"Then the value of \((a - b)^2\) is equal to ___."),
  [],
  {"value": 12, "tolerance": 0},
  None)

at(13)

q(26, "Application of Derivatives",
  p(r"Let \(f\) and \(g\) be twice differentiable even functions on \((-2, 2)\) such that \(f\left(\frac{1}{4}\right) = 0,\ f\left(\frac{1}{2}\right) = 0,\ f(1) = 1\) and \(g\left(\frac{3}{4}\right) = 0,\ g(1) = 2\).",
    r"Then, the minimum number of solutions of \(f(x)g''(x) + f'(x)g'(x) = 0\) in \((-2, 2)\) is equal to ___."),
  [],
  {"value": 4, "tolerance": 0},
  None)

q(27, "Binomial Theorem",
  p(r"Let the coefficients of \(x^{-1}\) and \(x^{-3}\) in the expansion of \(\left(2x^{\frac{1}{5}} - \frac{1}{x^{\frac{1}{5}}}\right)^{15},\ x \gt 0\), be \(m\) and \(n\) respectively. If \(r\) is a positive integer such that \(mn^2 = {}^{15}C_r \cdot 2^r\), then the value of \(r\) is equal to ___."),
  [],
  {"value": 5, "tolerance": 0},
  None)

q(28, "Permutations and Combinations",
  p(r"The total number of four digit numbers such that each of first three digits is divisible by the last digit, is equal to ___."),
  [],
  {"value": 1086, "tolerance": 0},
  None)

q(29, "Matrices",
  p(r"Let \(M = \begin{bmatrix} 0 & -\alpha \\ \alpha & 0 \end{bmatrix}\), where \(\alpha\) is a non-zero real number and \(N = \sum_{k=1}^{49} M^{2k}\). If \((I - M^2)N = -2I\), then the positive integral value of \(\alpha\) is ___."),
  [],
  {"value": 1, "tolerance": 0},
  None)

q(30, "Relations and Functions",
  p(r"Let \(f(x)\) and \(g(x)\) be two real polynomials of degree 2 and 1 respectively. If \(f(g(x)) = 8x^2 - 2x\), and \(g(f(x)) = 4x^2 + 6x + 1\), then the value of \(f(2) + g(2)\) is ___."),
  [],
  {"value": 18, "tolerance": 0},
  None)

paper.save()
