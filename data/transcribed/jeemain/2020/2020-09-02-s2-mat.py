"""2 Sep 2020 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-02-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Sequences and Series",
  p(r"Let S be the sum of the first 9 term of the series : \(\{x + ka\} + \{x^2 + (k + 2)a\} + \{x^3 + (k + 4)a\} + \{x^4 + (k + 6)a\} + \ldots\) where \(a \ne 0\) and \(x \ne 1\).",
    r"If \(S = \frac{x^{10} - x + 45a(x - 1)}{x - 1}\), then k is equal to"),
  opts("-3", "1", "-5", "3"),
  ["A"],
  p(r"\(\frac{x(x^9 - 1)}{(x - 1)} + a \cdot \frac{9}{2}[2k + 8 \cdot 2] = \frac{x^{10} - x + 9a(k + 8)(x - 1)}{(x - 1)}\)",
    r"so \(45 = 9(k + 8) \Rightarrow k = -3\)"))

q(2, "Complex Numbers and Quadratic Equations",
  p(r"The imaginary part of \(\left(3 + 2\sqrt{-54}\right)^{\frac{1}{2}} - \left(3 - 2\sqrt{-54}\right)^{\frac{1}{2}}\) can be"),
  opts(r"\(\sqrt{-6}\)", r"\(\sqrt{6}\)", r"\(-2\sqrt{6}\)", "6"),
  ["C"],
  p(r"\(\left|3 + 2\sqrt{-54}\right| = \sqrt{9 + 216} = 15\)",
    r"\(\Rightarrow \left(3 + 2\sqrt{-54}\right)^{1/2} = \pm\left(\sqrt{\frac{15 + 3}{2}} + i\sqrt{\frac{15 - 3}{2}}\right)\)",
    r"\(= \pm\left(3 + i\sqrt{6}\right)\)",
    r"and \(\left(3 - 2\sqrt{-54}\right)^{1/2} = \pm\left(3 - i\sqrt{6}\right)\)",
    r"Hence \(\left\{\left(3 + 2\sqrt{-54}\right)^{1/2} - \left(3 - 2\sqrt{-54}\right)^{1/2}\right\}\)",
    r"\(= \pm 2i\sqrt{6}\) or \(\pm 6\)",
    r"Hence imaginary part \(= \pm 2\sqrt{6}\)"))

q(3, "Three Dimensional Geometry",
  p(r"A plane passing through the point \((3, 1, 1)\) contains two lines whose direction ratios are \(1, -2, 2\) and \(2, 3, -1\) respectively. If this plane also passes through the point \((\alpha, -3, 5)\), then \(\alpha\) is equal to"),
  opts("5", "10", "-5", "-10"),
  ["A"],
  p(r"Plane is \(a(x - 3) + b(y - 1) + c(z - 1) = 0\)",
    r"dr's lines are \((1, -2, 2) + (2, 3, -1)\) \(\therefore\) dr's of normal of plane \((4, -5, -7)\)",
    r"\(\therefore\) plane is \(4x - 5y - 7z = 0\)",
    r"\((\alpha, -3, 5)\) lies on plane",
    r"\(\therefore \alpha = 5\)"))

at(4)

q(4, "Application of Derivatives",
  p(r"The equation of the normal to the curve \(y = (1 + x)^{2y} + \cos^2(\sin^{-1}x)\) at \(x = 0\) is :"),
  opts(r"\(y = 4x + 2\)", r"\(y + 4x = 2\)", r"\(x + 4y = 8\)", r"\(2y + x = 4\)"),
  ["C"],
  p(r"\(y = (1 + x)^{2y} + \cos^2(\sin^{-1}x)\)",
    r"\(x = 0,\ y = 2\)",
    r"\(y = e^{2y\ln(1 + x)} + (1 - x^2)\)",
    r"\(\frac{dy}{dx} = e^{2y\ln(1 + x)}\left\{\frac{2y}{1 + x} + \ln(1 + x) \cdot 2y'\right\} - 2x\)",
    r"\(y' = \left(\frac{2 \times 2}{1 + 0} + 0\right)\)",
    r"\(y' = 4\)",
    r"\(y - 2 = -\frac{1}{4}(x - 0)\)",
    r"\(4y - 8 = -x\)",
    r"\(x + 4y = 8\)"))

q(5, "Limits and Derivatives",
  p(r"\(\lim_{x \to 0}\left(\tan\left(\frac{\pi}{4} + x\right)\right)^{1/x}\) is equal to"),
  opts("2", "1", "e", r"\(e^2\)"),
  ["D"],
  p(r"\(e^{\lim_{x \to 0}\frac{1}{x}\left(\tan\left(\frac{\pi}{4} + x\right) - 1\right)} = e^{\lim_{x \to 0}\frac{1}{x}\left(\frac{1 + \tan x}{1 - \tan x} - 1\right)} \Rightarrow e^{\lim_{x \to 0}\frac{2\tan x}{x(1 - \tan x)}} = e^{\lim_{x \to 0}\left(\frac{\tan x}{x}\right)\left(\frac{2}{1 - \tan x}\right)}\)",
    r"\(\Rightarrow e^{(1)\left(\frac{2}{1 - 0}\right)} = e^2\)"))

q(6, "Conic Sections",
  p(r"For some \(\theta \in \left(0, \frac{\pi}{2}\right)\), if the eccentricity of the hyperbola, \(x^2 - y^2\sec^2\theta = 10\) is \(\sqrt{5}\) times the eccentricity of the ellipse, \(x^2\sec^2\theta + y^2 = 5\), then the length of the latus rectum of the ellipse, is"),
  opts(r"\(\frac{2\sqrt{5}}{3}\)", r"\(2\sqrt{6}\)", r"\(\frac{4\sqrt{5}}{3}\)", r"\(\sqrt{30}\)"),
  ["C"],
  p(r"\(\frac{x^2}{10} - \frac{y^2}{10\cos^2\theta} = 1 \Rightarrow e_H = \sqrt{1 + \cos^2\theta}\) and \(\frac{x^2}{5\cos^2\theta} + \frac{y^2}{5} = 1 \Rightarrow e_E = \sqrt{1 - \cos^2\theta} = \sin\theta\)",
    r"as given \(e_H = \sqrt{5}\,e_E\)",
    r"\(\Rightarrow 1 + \cos^2\theta = 5\sin^2\theta \Rightarrow \cos^2\theta = 2/3\)",
    r"Now length of L.R. of ellipse \(= \frac{10\cos^2\theta}{\sqrt{5}} = \frac{20}{3\sqrt{5}} = \frac{4\sqrt{5}}{3}\)"))

q(7, "Sets",
  p(r"Which of the following is a tautology ?"),
  opts(r"\((\sim p) \wedge (p \vee q) \to q\)", r"\((q \to p) \vee \sim(p \to q)\)",
       r"\((\sim q) \vee (p \wedge q) \to q\)", r"\((p \to q) \wedge (q \to p)\)"),
  ["A"],
  p(r"(i) \(\sim p \wedge (p \vee q) \to q\)",
    r"\((\sim p \wedge p) \vee (\sim p \wedge q) \to q\)",
    r"\(C \vee (\sim p \wedge q) \to q\)",
    r"\((\sim p \wedge q) \to q\)",
    r"\(\sim(\sim p \wedge q) \vee q\)",
    r"\(= (p \vee \sim q) \vee q = p \vee t = t\)",
    r"(iii) \((\sim q) \vee (p \wedge q) \to q\) &emsp; use \(\sim(p \to q) = p \wedge \sim q \Rightarrow p \to q = \sim p \vee q\)",
    r"\(= (\sim q \vee p) \wedge (\sim q \vee q) \to q\)",
    r"\(= (\sim q \vee p) \to q\)",
    r"\(= (q \wedge \sim p) \vee q\)",
    r"\(= q\)",
    "(ii) and (iv)",
    "<table><tr><th>p</th><th>q</th><th>p→q</th><th>q→p</th><th>~(p→q)</th><th>(p→q)∧(q→p)</th><th>(q→p)∨~(p→q)</th></tr>"
    "<tr><td>T</td><td>T</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td></tr>"
    "<tr><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td></tr>"
    "<tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td></tr>"
    "<tr><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr></table>"))

at(5)

q(8, "Probability",
  p(r"Let \(E^C\) denote the complement of an event E. Let \(E_1, E_2\) and \(E_3\) be any pairwise independent events with \(P(E_1) \gt 0\) and \(P(E_1 \cap E_2 \cap E_3) = 0\) then \(\left(E_2^C \cap E_3^C / E_1\right)\) is equal to"),
  opts(r"\(P(E_3^C) - P(E_2)\)", r"\(P(E_3^C) - P(E_2^C)\)", r"\(P(E_3) - P(E_2^C)\)", r"\(P(E_2^C) + P(E_3)\)"),
  ["A"],
  p(r"\(P((B^C \cap C^C)/A) = \frac{P(A \cap (B^C \cap C^C))}{P(A)}\)",
    r"\(= \frac{P(A) - \{P(A \cap B) + P(A \cap C) - P(A \cap B \cap C)\}}{P(A)}\)",
    r"\(= \frac{P(A) - P(A) \cdot P(B) - P(A) \cdot P(C) + 0}{P(A)}\)",
    r"\(= 1 - P(B) - P(C)\)",
    r"\(= P(C^C) - P(B)\) or \(P(B^C) - P(C)\)"),
  note=r"The printed question has \(E_3^C \cap E_3^C\); it is corrected to \(E_2^C \cap E_3^C\), as the solution uses B and C for E2 and E3.")

q(9, "Determinants",
  p(r"Let \(A = \{x = (x, y, z)^T : PX = 0 \text{ and } x^2 + y^2 + z^2 = 1\}\), where \(P = \begin{bmatrix} 1 & 2 & 1 \\ -2 & 3 & -4 \\ 1 & 9 & -1 \end{bmatrix}\) then the set A :"),
  opts("is a singleton.", "contains more than two elements", "contains exactly two elements", "is an empty set."),
  ["C"],
  p(r"\(\because |P| = 0\)",
    r"\(\therefore\) system of equations",
    r"\(x + 2y + z = 0\)",
    r"\(2x - 3y + 4z = 0\)",
    r"\(x + 9y - z = 0\) has",
    r"infinitely many solution let \(z = k \in R\)",
    r"then \(x = -\frac{11k}{7},\ y = \frac{2k}{7},\ z = k\)",
    r"but \(x^2 + y^2 + z^2 = 1\)",
    r"\(\therefore k = \pm\frac{7}{\sqrt{174}}\)",
    r"\(\therefore\) two solutions only"))

at(6)

q(10, "Differential Equations",
  p(r"If a curve \(y = f(x)\), passing through the point \((1, 2)\), is the solution of the differential equation, \(2x^2dy = (2xy + y^2)dx\), then \(f\left(\frac{1}{2}\right)\) is equal to"),
  opts(r"\(\frac{1}{1 - \log_e 2}\)", r"\(1 + \log_e 2\)", r"\(\frac{1}{1 + \log_e 2}\)", r"\(\frac{-1}{1 + \log_e 2}\)"),
  ["C"],
  p(r"\(\frac{dy}{dx} = \frac{y}{x} + \frac{y^2}{2x^2} \Rightarrow y^{-2}\frac{dy}{dx} - \frac{1}{y} \cdot \frac{1}{x} = \frac{1}{2x^2}\)",
    r"Put \(-\frac{1}{y} = t \Rightarrow \frac{1}{y^2}\frac{dy}{dx} = \frac{dt}{dx} \Rightarrow \frac{dt}{dx} + \left(\frac{1}{x}\right)t = \frac{1}{2x^2}\)",
    "Linear differential equation",
    r"I.F. \(e^{\int\frac{1}{x}dx} = e^{\ln x} = x\)",
    "so solution of the linear differential equation is",
    r"\(tx = \int\frac{1}{2x^2} \cdot x\,dx + C \Rightarrow -\frac{x}{y} = \frac{1}{2}\ln x + C\)",
    r"The curve passes through \((1, 2)\)",
    r"\(\Rightarrow \frac{1}{2} = \frac{1}{2}\ln 1 + C \Rightarrow C = -\frac{1}{2}\)",
    r"Hence \(-\frac{x}{y} = \frac{1}{2}\ln x - \frac{1}{2}\)",
    r"or \(\frac{x}{y} = \frac{1 - \ln x}{2} \Rightarrow y = \frac{2x}{1 - \ln x}\)",
    r"\(\Rightarrow f\left(\frac{1}{2}\right) = \frac{2x\frac{1}{2}}{1 - \ln\frac{1}{2}} = \frac{1}{1 + \ln 2}\)"))

q(11, "Matrices",
  p(r"Let a, b, \(c \in R\) be all non-zero satisfy \(a^3 + b^3 + c^3 = 2\). If the matrix \(A = \begin{bmatrix} a & b & c \\ b & c & a \\ c & a & b \end{bmatrix}\) satisfies \(A^TA = I\), then a value of abc can be :"),
  opts(r"\(\frac{1}{3}\)", r"\(-\frac{1}{3}\)", "3", r"\(\frac{2}{3}\)"),
  ["A"],
  p(r"\(A^TA = \begin{bmatrix} a & b & c \\ b & c & a \\ c & a & b \end{bmatrix}\begin{bmatrix} a & b & c \\ b & c & a \\ c & a & b \end{bmatrix} = \begin{bmatrix} a^2 + b^2 + c^2 & ab + bc + ac & ab + bc + ac \\ ab + bc + ac & a^2 + b^2 + c^2 & ab + bc + ac \\ ab + bc + ac & ab + bc + ac & a^2 + b^2 + c^2 \end{bmatrix} = I\)",
    r"So \(\Sigma a^2 = 1\) and \(\Sigma ab = 0\)",
    r"\(a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ac)\)",
    r"\(= (a + b + c) \cdot 1\)",
    r"\(= \sqrt{\Sigma a^2 + 2\Sigma ab}\)",
    r"\(= \sqrt{1 + 0}\)",
    r"\(\Rightarrow 2 - 3abc = 1\)",
    r"\(\Rightarrow 3abc = 1 \Rightarrow abc = \frac{1}{3}\)"))

at(7)

q(12, "Trigonometric Functions",
  p(r"If the equation \(\cos^4\theta + \sin^4\theta + \lambda = 0\) has real solutions for \(\theta\), then \(\lambda\) lies in interval :"),
  opts(r"\(\left(-\frac{5}{4}, -1\right)\)", r"\(\left[-1, -\frac{1}{2}\right]\)", r"\(\left(-\frac{1}{2}, -\frac{1}{4}\right]\)", r"\(\left[-\frac{3}{2}, -\frac{5}{4}\right]\)"),
  ["B"],
  p(r"\(-\lambda = \sin^4\theta + \cos^4\theta\)",
    r"\(= (\sin^2\theta + \cos^2\theta)^2 - 2\sin^2\theta\cos^2\theta\)",
    r"\(= 1 - \frac{4\sin^2\theta\cos^2\theta}{2}\)",
    r"\(= 1 - \frac{\sin^2 2\theta}{2}\)",
    r"\(\lambda = \frac{\sin^2 2\theta}{2} - 1\)",
    r"\(\lambda \in \left[-1, -\frac{1}{2}\right]\)"))

q(13, "Application of Integrals",
  p(r"Consider a region \(R = \{(x, y) \in R^2 : x^2 \le y \le 2x\}\). If a line \(y = \alpha\) divides the area of region R into two equal parts, then which of the following is true ?"),
  opts(r"\(3\alpha^2 - 8\alpha + 8 = 0\)", r"\(\alpha^3 - 6\alpha^{3/2} - 16 = 0\)",
       r"\(\alpha^3 - 6\alpha^2 + 16 = 0\)", r"\(3\alpha^2 - 8\alpha^{3/2} + 8 = 0\)"),
  ["D"],
  p(img(13, 7, (170, 897, 525, 1145),
        r"The parabola y = x^2 and the line y = 2x meet at the origin and at (2, 4); the region between them is shaded, and the horizontal line y = alpha cuts through the region."),
    r"\(\int_0^4\left(\sqrt{y} - \frac{y}{2}\right)dy = 2\int_0^{\alpha}\left(\sqrt{y} - \frac{y}{2}\right)dy\)",
    r"\(\Rightarrow \left(\frac{2y^{3/2}}{3} - \frac{y^2}{4}\right)\Big|_0^4 = 2\left(\frac{2y^{3/2}}{3} - \frac{y^2}{4}\right)\Big|_0^{\alpha} \Rightarrow \frac{16}{3} - 4 = 2\left(\frac{2}{3}\alpha^{3/2} - \frac{\alpha^2}{4}\right)\)",
    r"\(\Rightarrow \frac{4}{3} = 2\left(\frac{2}{3}\alpha^{3/2} - \frac{\alpha^2}{4}\right) \Rightarrow \frac{2}{3} = \frac{8\alpha^{3/2} - 3\alpha^2}{12}\)",
    r"\(\Rightarrow 8\alpha^{3/2} - 3\alpha^2 = 8\)"))

at(8)

q(14, "Straight Lines",
  p(r"The set of all possible values of \(\theta\) in the interval \((0, \pi)\) for which the points \((1, 2)\) and \((\sin\theta, \cos\theta)\) lie on the same side of the line \(x + y = 1\) is"),
  opts(r"\(\left(0, \frac{\pi}{2}\right)\)", r"\(\left(0, \frac{\pi}{4}\right)\)", r"\(\left(\frac{\pi}{4}, \frac{3\pi}{4}\right)\)", r"\(\left(0, \frac{3\pi}{4}\right)\)"),
  ["A"],
  p(r"L : \(x + y - 1 = 0\), A \((1, 2)\), B \((\sin\theta, \cos\theta)\)",
    "A & B are on same side",
    r"\(\therefore (1 + 2 - 1)(\sin\theta + \cos\theta - 1) \gt 0\)",
    r"\(\Rightarrow \sin\theta + \cos\theta \gt 1\)",
    r"\(\Rightarrow \sin\left(\theta + \frac{\pi}{4}\right) \gt \frac{1}{2}\)",
    r"\(\Rightarrow \theta \in \left(0, \frac{\pi}{2}\right)\)"))

q(15, "Complex Numbers and Quadratic Equations",
  p(r"Let \(f(x)\) be a quadratic polynomial such that \(f(-1) + f(2) = 0\). If one of the roots of \(f(x) = 0\) is 3, then its other root lies in :"),
  opts(r"\((1, 3)\)", r"\((-1, 0)\)", r"\((-3, -1)\)", r"\((0, 1)\)"),
  ["B"],
  p(r"Let \(f(x) = ax^2 + bx + c\)",
    r"\(f(2) + f(-1) = 0 \Rightarrow 5a + b + 2c = 0\)",
    r"and \(f(3) = 0 \Rightarrow 9a + 3b + c = 0 \Rightarrow \frac{a}{-5} = \frac{b}{13} = \frac{c}{6}\)",
    r"Product of roots \(\alpha\beta = \frac{c}{a} = -\frac{6}{5}\)",
    r"and \(\alpha = 3 \Rightarrow \beta = -\frac{2}{5} \in (-1, 0)\)"))

q(16, "Conic Sections",
  p(r"The area (in sq. units) of an equilateral triangle inscribed in the parabola \(y^2 = 8x\), with one of its vertices on the vertex of this parabola is :"),
  opts(r"\(64\sqrt{3}\)", r"\(192\sqrt{3}\)", r"\(128\sqrt{3}\)", r"\(256\sqrt{3}\)"),
  ["B"],
  p(img(16, 8, (230, 1070, 620, 1385),
        r"Parabola y^2 = 8x with an equilateral triangle OAB inscribed, O at the vertex, A (2t^2, 4t) above the axis and B below it; M is the foot of the perpendicular from A on the axis, and angle AOM is 30 degrees."),
    r"\(y^2 = 8x,\ a = 2\)",
    r"\(A \equiv (2t^2,\ 2(2)t) \equiv (2t^2,\ 4t)\)",
    r"\(\tan 30^\circ = \frac{4t}{2t^2} = \frac{2}{t} = \frac{1}{\sqrt{3}}\)",
    r"\(t = 2\sqrt{3}\)",
    r"Area of \(\triangle OAB = 2 \cdot \triangle OMA = 2 \cdot \frac{1}{2}(2t^2)(4t) = 8t^3 = 8(2\sqrt{3})^3 = 192\sqrt{3}\)"),
  note=r"The printed working has a stray minus sign: \(8t^3 = -8(2\sqrt{3})^3\); the sign is dropped here.")

at(9)

q(17, "Relations and Functions",
  p(r"Let \(f : R \to R\) be a function which satisfies \(f(x + y) = f(x) + f(y)\ \forall\ x, y \in R\). If \(f(1) = 2\) and \(g(n) = \sum_{k=1}^{(n-1)} f(k)\), \(n \in N\) then the value of n, for which \(g(n) = 20\), is"),
  opts("9", "20", "5", "4"),
  ["C"],
  p(r"\(\because f(x + y) = f(x) + f(y)\)",
    r"\(\therefore f(x) = kx\ \forall\ x \in R\)",
    r"Now \(f(1) = 2\ \therefore k = 2\)",
    r"\(\therefore f(x) = 2x\ \forall\ x \in R\)",
    r"\(g(n) = f(1) + f(2) + \ldots + f(n - 1)\)",
    r"\(= 2[1 + 2 + 3 + \ldots + (n - 1)]\)",
    r"\(= 2 \cdot \frac{(n - 1)}{2} \cdot n = 20\)",
    r"\(\Rightarrow n^2 - n - 20 = 0\)",
    r"\(\Rightarrow n = 5\)"))

q(18, "Sequences and Series",
  p(r"If the sum of first 11 terms of an A.P., \(a_1, a_2, a_3 \ldots\) is 0 \((a_1 \ne 0)\), then the sum of the A.P., \(a_1, a_3, a_5, \ldots a_{23}\) is \(ka_1\), where k is equal to :"),
  opts(r"\(\frac{121}{10}\)", r"\(-\frac{121}{10}\)", r"\(-\frac{72}{5}\)", r"\(\frac{72}{5}\)"),
  ["C"],
  p(r"\(\therefore S_{11} = 0\ \therefore a + 5d = 0\)",
    "Now",
    r"\(a_1 + a_3 + a_5 + \ldots + a_{23} = \frac{12}{2}(2a + (12 - 1)2d)\)",
    r"\(= 12(a + 11d)\)",
    r"\(= 12(-5d + 11d)\)",
    r"\(= 72d\)",
    r"\(= -\frac{72}{5}a_1\)"),
  note=r"The printed working ends with \(-\frac{75}{5}\); \(-\frac{72}{5}\) is correct and matches option (3).")

q(19, "Permutations and Combinations",
  p(r"Let \(n \gt 2\) be an integer. Suppose that there are n Metro stations in a city located around a circular path. Each pair of nearest stations is connected by a straight track only. Further, each pair of nearest station is connected by blue line, whereas all remaining pairs of stations are connected by red line. If number of red lines is 99 times the number of blue lines, then the value of n is"),
  opts("199", "101", "201", "200"),
  ["C"],
  p("Two consecutive stations = n",
    r"Two non consecutive stations \(= {}^nC_2 - n\)",
    r"\({}^nC_2 - n = 99n \Rightarrow \frac{n(n - 1)}{2} - n = 99n\)",
    r"\(\Rightarrow \frac{n^2 - n}{2} = 100n \Rightarrow n^2 = 201n \Rightarrow n = 201\)"))

at(10)

q(20, "Application of Derivatives",
  p(r"Let \(f : (-1, \infty) \to R\) be defined by \(f(0) = 1\) and \(f(x) = \frac{1}{x}\log_e(1 + x),\ x \ne 0\). Then the function f :"),
  opts(r"increases in \((-1, 0)\) and decreases in \((0, \infty)\).", r"decreases in \((-1, \infty)\).",
       r"decreases in \((-1, 0)\) and increases in \((0, \infty)\).", r"increases in \((-1, \infty)\)."),
  ["B"],
  p(r"\(f'(x) = \frac{\frac{x}{1 + x} - \ln(1 + x)}{x^2} = \frac{x - (1 + x)\ln(1 + x)}{x^2(1 + x)}\)",
    r"Let \(g(x) = x - (1 + x)\ln(1 + x)\)",
    r"\(\Rightarrow g'(x) = 1 - 1 - \ln(1 + x)\)",
    r"\(= -\ln(1 + x) \Rightarrow g'(x) = \begin{cases} \gt 0 & \forall\ x \in (-1, 0) \\ \lt 0 & \forall\ x \in (0, \infty) \end{cases}\)",
    r"\(g_{max}\) at \(x = 0 \Rightarrow g(0) = 0\)",
    r"\(g(x) \lt 0\ \forall\ x \in (-1, \infty) \Rightarrow f'(x) \lt 0\ \forall\ x \in (-1, \infty)\)",
    r"\(f(x)\) decreasing \(\forall\ x \in (-1, \infty)\)"))

at(11)

q(21, "Vector Algebra",
  p(r"Let the position vectors of points 'A' and 'B' be \(\hat{i} + \hat{j} + \hat{k}\) and \(2\hat{i} + \hat{j} + 3\hat{k}\), respectively. A point 'P' divides the line segment AB internally in the ratio \(\lambda : 1\) \((\lambda \gt 0)\). If O is the origin and \(\overrightarrow{OB} \cdot \overrightarrow{OP} - 3\left|\overrightarrow{OA} \times \overrightarrow{OP}\right|^2 = 6\), then \(\lambda\) is equal to"),
  [],
  {"value": 0.8, "tolerance": 0},
  p(r"P.V. of P is \(\overrightarrow{OP} = \frac{\vec{a} + \lambda\vec{b}}{\lambda + 1}\)",
    r"\(\because \overrightarrow{OB} \cdot \overrightarrow{OP} - 3\left|\overrightarrow{OA} \times \overrightarrow{OP}\right|^2 = 6\)",
    r"\(\Rightarrow \vec{b} \cdot \left(\frac{\vec{a} + \lambda\vec{b}}{\lambda + 1}\right) - 3\left|\vec{a} \times \left(\frac{\vec{a} + \lambda\vec{b}}{\lambda + 1}\right)\right|^2 = 6 \Rightarrow \frac{\vec{a} \cdot \vec{b} + \lambda|\vec{b}|^2}{\lambda + 1} - \frac{3\lambda^2}{(\lambda + 1)^2}\left|\vec{a} \times \vec{b}\right|^2 = 6\)",
    r"\(\Rightarrow \frac{6 + \lambda \cdot 14}{\lambda + 1} - \frac{3\lambda^2}{(\lambda + 1)^2} \cdot 6 = 6 \Rightarrow \frac{18\lambda^2}{(\lambda + 1)^2} + 6 = 6 + \frac{8\lambda}{\lambda + 1}\)",
    r"\(\Rightarrow 18\left(\frac{\lambda}{\lambda + 1}\right)^2 - \frac{8\lambda}{\lambda + 1} = 0\) &emsp; \(\left(\frac{\lambda}{\lambda + 1} \ne 0\right)\)",
    r"\(\Rightarrow 10\lambda = 8 \Rightarrow \lambda = 0.8\)"))

q(22, "Integrals",
  p(r"Let [t] denote the greatest integer less than or equal to t. Then the value of \(\int_1^2 |2x - [3x]|\,dx\) is"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\int_1^2 |(3x - [3x]) - x|\,dx \Rightarrow \int_1^2 |\{3x\} - x|\,dx = \int_1^2 (x - \{3x\})\,dx \Rightarrow \int_1^2 x\,dx - \int_1^2 \{3x\}\,dx\)",
    r"\(\Rightarrow \left(\frac{x^2}{2}\right)_1^2 - 3 \cdot \int_0^{1/3} 3x\,dx = \left(\frac{4}{2} - \frac{1}{2}\right) - 9\left(\frac{x^2}{2}\right)_0^{1/3} \Rightarrow \frac{3}{2} - \frac{9}{2}(1/3)^2 - 0^2 = 1\)"))

q(23, "Binomial Theorem",
  p(r"For a positive integer n, \(\left(1 + \frac{1}{x}\right)^n\) is expanded in increasing powers of x. If three consecutive coefficients in this expansion are in the ratio, 2 : 5 : 12, then n is equal to ______"),
  [],
  {"value": 118, "tolerance": 0},
  p(r"\({}^nC_{r-1} : {}^nC_r : {}^nC_{r+1} = 2 : 5 : 12\)",
    r"\(\Rightarrow \frac{{}^nC_r}{{}^nC_{r-1}} = \frac{5}{2}\) and \(\frac{{}^nC_{r+1}}{{}^nC_r} = \frac{12}{5}\)",
    r"\(\Rightarrow \frac{n - r + 1}{r} = \frac{5}{2}\) and \(\frac{n - r}{r + 1} = \frac{12}{5}\)",
    r"\(\Rightarrow 2n - 7r + 2 = 0\) and \(5n - 17r - 12 = 0\)",
    r"on solving \(n = 118\) and \(r = 34\)"))

q(24, "Continuity and Differentiability",
  p(r"If \(y = \sum_{k=1}^{6} k\cos^{-1}\left\{\frac{3}{5}\cos kx - \frac{4}{5}\sin kx\right\}\) then \(\frac{dy}{dx}\) at \(x = 0\) is"),
  [],
  {"value": 91, "tolerance": 0},
  p(r"\(y = \sum_{k=1}^{6} K\cos^{-1}(\cos kx \cdot \cos\alpha - \sin kx \cdot \sin\alpha)\)",
    r"\(= \Sigma k \cdot \cos^{-1}\cos(kx + \alpha)\)",
    r"\(= \Sigma K(kx + \alpha) = \Sigma(k^2x + k\alpha)\)",
    r"\(\frac{dy}{dx} = \sum_{k=1}^{6} k^2 = \frac{6(7)(13)}{6} = 91\)"))

at(12)

q(25, "Statistics",
  p(r"If the variance of the terms in an increasing A.P. \(b_1, b_2, b_3, \ldots\ldots, b_{11}\) is 90, then the common difference of this A.P. is"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Given \(b_1, b_2, b_3, \ldots, b_{11}\), are in A.P.",
    r"\(\therefore\) variance of \((b_1, b_2, \ldots, b_{11})\) = variance of \((0, d, 2d, \ldots, 10d) = 90\)",
    r"\(\Rightarrow \frac{\sum_{i=1}^{11} b_i^2}{11} - \left(\frac{\sum_{i=1}^{11} b_i}{11}\right)^2 = 90\)",
    r"\(\Rightarrow \frac{d^2}{11} \cdot \frac{10 \cdot 11 \cdot 21}{6} - d^2 \cdot \frac{55}{11} \cdot \frac{55}{11} = 90\)",
    r"\(\Rightarrow 35d^2 - 25d^2 = 90\)",
    r"\(\Rightarrow d^2 = 9\)",
    r"\(\Rightarrow d = 3\)"),
  note=r"The printed working has \(\frac{d^2}{10}\) in the first term; \(\frac{d^2}{11}\) is what gives \(35d^2\).")

paper.save()
