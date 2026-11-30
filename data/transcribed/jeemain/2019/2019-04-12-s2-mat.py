"""12 Apr 2019 Shift 2, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-12-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(26)

q(1, "Integrals",
  p(r"Let \(\alpha \in \left(0, \frac{\pi}{2}\right)\) be fixed. If the integral \(\displaystyle\int \frac{\tan x + \tan\alpha}{\tan x - \tan\alpha}\,dx = A(x)\cos 2\alpha + B(x)\sin 2\alpha + C\), where C is a constant of integration, then the functions A(x) and B(x) are respectively :"),
  opts(r"\(x - \alpha\) and \(\log_e|\cos(x - \alpha)|\)", r"\(x + \alpha\) and \(\log_e|\sin(x - \alpha)|\)",
       r"\(x + \alpha\) and \(\log_e|\sin(x + \alpha)|\)", r"\(x - \alpha\) and \(\log_e|\sin(x - \alpha)|\)"),
  ["D"],
  p(r"\(\displaystyle\int \frac{\sin x\cos\alpha + \cos x\sin\alpha}{\sin x\cos\alpha - \cos x\sin\alpha}\,dx\)",
    r"\(= \displaystyle\int \frac{\sin(x + \alpha)}{\sin(x - \alpha)}\,dx\)",
    r"\(= \displaystyle\int \frac{\sin(x - \alpha + 2\alpha)}{\sin(x - \alpha)}\,dx\)",
    r"\(= \displaystyle\int \frac{\sin(x - \alpha)\cos 2\alpha}{\sin(x - \alpha)}\,dx + \int \frac{\cos(x - \alpha)\sin 2\alpha}{\sin(x - \alpha)}\,dx\)",
    r"\(= (x - \alpha)\cos 2\alpha + \sin 2\alpha\,\log|\sin(x - \alpha)| + C\)"))

q(2, "Differential Equations",
  p(r"The general solution of the differential equation \((y^2 - x^3)\,dx - xy\,dy = 0\) \((x \ne 0)\) is : (where c is a constant of integration)"),
  opts(r"\(y^2 + 2x^2 + cx^3 = 0\)", r"\(y^2 + 2x^3 + cx^2 = 0\)",
       r"\(y^2 - 2x + cx^3 = 0\)", r"\(y^2 - 2x^3 + cx^2 = 0\)"),
  ["B"],
  p(r"\((y^2 - x^3)\,dx - xy\,dy = 0 \quad (x \ne 0)\)",
    r"\(y^2 - x^3 - xy\dfrac{dy}{dx} = 0\)",
    r"\(xy\dfrac{dy}{dx} - y^2 = -x^3\)",
    r"\(y\dfrac{dy}{dx} - \dfrac{1}{x}y^2 = -x^2 \quad \ldots(i)\)",
    r"Let \(y^2 = v\), \(2y\dfrac{dy}{dx} = \dfrac{dv}{dx}\); put in eq<sup>n</sup> (i)",
    r"\(\dfrac{1}{2}\dfrac{dv}{dx} - \dfrac{1}{x}v = -x^2\)",
    r"\(\dfrac{dv}{dx} + \left(-\dfrac{2}{x}\right)v = -2x^2 \quad \ldots(ii)\)",
    r"I.F. \(= e^{\int -\frac{2}{x}dx} = e^{-2\ln x} = \dfrac{1}{x^2}\)",
    r"solution of eq<sup>n</sup> (ii)",
    r"\(v \times \dfrac{1}{x^2} = \displaystyle\int -2x^2 \times \dfrac{1}{x^2}\,dx - C\)",
    r"\(\dfrac{v}{x^2} = -2x - C\)",
    r"\(y^2 = -2x^3 - cx^2\)",
    r"\(y^2 + 2x^3 + cx^2 = 0\)"))

at(27)

q(3, "Conic Sections",
  p(r"The equation of common tangent to the curves \(y^2 = 16x\) and \(xy = -4\), is :"),
  opts(r"\(x - y + 4 = 0\)", r"\(x + y + 4 = 0\)", r"\(x - 2y + 16 = 0\)", r"\(2x - y + 2 = 0\)"),
  ["A"],
  p(r"\(y = mx + \dfrac{4}{m}\) is always tangent to \(y^2 = 16x\) \(\quad \ldots(i)\)",
    r"if it is tangent to the \(xy = -4\)",
    r"\(x\left(mx + \dfrac{4}{m}\right) = -4\)",
    r"\(m^2x^2 + 4x = -4m\)",
    r"\(m^2x^2 + 4x + 4m = 0\)",
    r"for tangent \(D = 0\)",
    r"\(16 - 16m^3 = 0 \Rightarrow m = 1\), put in eq<sup>n</sup> (i)",
    r"\(y = x + 4\)"))

q(4, "Three Dimensional Geometry",
  p(r"A plane which bisects the angle between the two given planes \(2x - y + 2z - 4 = 0\) and \(x + 2y + 2z - 2 = 0\), passes through the point :"),
  opts(r"\((1, -4, 1)\)", r"\((1, 4, -1)\)", r"\((2, 4, 1)\)", r"\((2, -4, 1)\)"),
  ["D"],
  p(r"Eq<sup>n</sup> of angle bisectors are",
    r"\(\dfrac{2x - y + 2z - 4}{\sqrt{2^2 + (-1)^2 + 2^2}} = \pm\left(\dfrac{x + 2y + 2z - 2}{\sqrt{1^2 + 2^2 + 2^2}}\right) \quad \ldots(i)\)",
    r"Case I : take positive sign",
    r"\(2x - y + 2z - 4 = x + 2y + 2z - 2\)",
    r"\(x - 3y - 2 = 0 \quad \ldots(ii)\)",
    r"Case-II : take negative sign",
    r"\(2x - y + 2z - 4 = -(x + 2y + 2z - 2)\)",
    r"\(2x - y + 2z - 4 = -x - 2y - 2z + 2\)",
    r"\(3x + y + 4z - 6 = 0 \quad \ldots(iii)\)",
    r"option (4) satisfy eq<sup>n</sup> (iii)",
    r"\(\Rightarrow (2, -4, 1)\)"))

at(28)

q(5, "Straight Lines",
  p(r"A triangle has a vertex at \((1, 2)\) and the mid points of the two sides through it are \((-1, 1)\) and \((2, 3)\). Then the centroid of this triangle is :"),
  opts(r"\(\left(\frac{1}{3}, 2\right)\)", r"\(\left(\frac{1}{3}, \frac{5}{3}\right)\)",
       r"\(\left(1, \frac{7}{3}\right)\)", r"\(\left(\frac{1}{3}, 1\right)\)"),
  ["A"],
  p(img(5, 28, (180, 320, 430, 495), "triangle ABC with A(1, 2) at the top, B(x2, y2) at bottom left and C(x3, y3) at bottom right; E(-1, 1) is the midpoint of AB and F(2, 3) is the midpoint of AC"),
    r"\(\dfrac{x_2 + 1}{2} = -1,\ \dfrac{y_2 + 2}{2} = 1\)",
    r"\(x_2 = -3,\ y_2 = 0\), \(B(-3, 0)\)",
    r"\(\dfrac{x_3 + 1}{2} = 2\) & \(\dfrac{y_3 + 2}{2} = 3\)",
    r"\(x_3 = 3,\ y_3 = 4\), \(C(3, 4)\)",
    r"centroid \(\left(\dfrac{x_1 + x_2 + x_3}{3}, \dfrac{y_1 + y_2 + y_3}{3}\right)\)",
    r"\(\left(\dfrac{1 - 3 + 3}{3}, \dfrac{2 + 0 + 4}{3}\right) = \left(\dfrac{1}{3}, 2\right)\)"))

q(6, "Sets",
  p(r"The Boolean expression \(\sim(p \Rightarrow (\sim q))\) is equivalent to :"),
  opts(r"\(p \wedge q\)", r"\((\sim p) \Rightarrow q\)", r"\(q \Rightarrow \sim p\)", r"\(p \vee q\)"),
  ["A"],
  p(r"\(\sim(p \to \sim q) = p \wedge q\)"))

q(7, "Sets",
  p(r"Let A, B and C be sets such that \(\phi \ne A \cap B \subseteq C\). Then which of the following statements is not true ?"),
  opts(r"If \((A - B) \subseteq C\), then \(A \subseteq C\)", r"\(B \cap C \ne \phi\)",
       r"\((C \cup A) \cap (C \cup B) = C\)", r"If \((A - C) \subseteq B\), then \(A \subseteq B\)"),
  ["D"],
  p(r"Let \(A = \{1, 2, 3, 4\}\), \(B = \{3, 4, 5, 6\}\), \(C = \{1, 2, 3, 4, 7, 8\}\)",
    r"Here \(A \cap B = \{3, 4\} \subseteq C\)",
    r"\(A - C = \phi \subseteq B\)",
    r"but \(A \not\subseteq B\)",
    r"So not true (wrong) statement is 4<sup>th</sup>",
    r"If \(A - C \subseteq B\) then \(A \subseteq B\)"))

at(29)

q(8, "Application of Integrals",
  p(r"If the area (in sq. units) bounded by the parabola \(y^2 = 4\lambda x\) and the line \(y = \lambda x\), \(\lambda \gt 0\), is \(\frac{1}{9}\), then \(\lambda\) is equal to :"),
  opts(r"\(4\sqrt{3}\)", r"\(2\sqrt{6}\)", "48", "24"),
  ["D"],
  p(img(8, 29, (180, 245, 440, 458), "parabola y squared equals 4 lambda x opening to the right with vertex at the origin, and the straight line y equals lambda x through the origin cutting the parabola again in the first quadrant"),
    r"\(y^2 = 4\lambda x\) & \(y = \lambda x\)",
    r"\(\lambda^2 x^2 = 4\lambda x\)",
    r"\(x = 0\) & \(x = \dfrac{4}{\lambda}\)",
    r"Area \(= \displaystyle\int_0^{4/\lambda} (\sqrt{4\lambda x} - \lambda x)\,dx = \dfrac{1}{9}\)",
    r"\(\Rightarrow 2\sqrt{\lambda} \times \left(\dfrac{x^{3/2}}{\frac{3}{2}}\right)_0^{4/\lambda} - \lambda\left(\dfrac{x^2}{2}\right)_0^{4/\lambda} = \dfrac{1}{9}\)",
    r"\(\dfrac{4}{3}\sqrt{\lambda} \times \dfrac{(2^2)^{3/2}x}{\lambda^{3/2}} - \dfrac{\lambda}{2} \times \dfrac{16}{\lambda^2} = \dfrac{1}{9}\)",
    r"\(\Rightarrow \dfrac{32}{3\lambda} - \dfrac{8}{\lambda} = \dfrac{1}{9}\)",
    r"\(\Rightarrow \dfrac{8}{3\lambda} = \dfrac{1}{9}\) \(\Rightarrow \lambda = 24\)"))

q(9, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\), \(\beta\) and \(\gamma\) are three consecutive terms of a non-constant G.P. such that the equations \(\alpha x^2 + 2\beta x + \gamma = 0\) and \(x^2 + x - 1 = 0\) have a common root, then \(\alpha(\beta + \gamma)\) is equal to :"),
  opts(r"\(\alpha\gamma\)", "0", r"\(\alpha\beta\)", r"\(\beta\gamma\)"),
  ["D"],
  p(r"\(\alpha, \beta, \gamma\) are in G.P.",
    r"\(\alpha x^2 + 2\beta x + \gamma = 0\) & \(x^2 + x - 1 = 0\) have a common roots. Both roots will be common",
    r"\(\dfrac{\alpha}{1} = \dfrac{2\beta}{1} = \dfrac{\gamma}{-1} = \lambda\)",
    r"\(\alpha = \lambda,\ \beta = \dfrac{\lambda}{2},\ \gamma = -\lambda\)",
    r"\(\alpha(\beta + \gamma) = \lambda\left(\dfrac{\lambda}{2} - \lambda\right) = \dfrac{-\lambda^2}{2} = \beta\gamma\)"))

at(30)

q(10, "Binomial Theorem",
  p(r"If \({}^{20}C_1 + (2^2)\,{}^{20}C_2 + (3^2)\,{}^{20}C_3 + \ldots + (20^2)\,{}^{20}C_{20} = A(2^{\beta})\), then the ordered pair \((A, \beta)\) is equal to :"),
  opts("(420, 19)", "(420, 18)", "(380, 18)", "(380, 19)"),
  ["B"],
  p(r"\((1 + x)^{20} = {}^{20}C_0 + {}^{20}C_1 x + {}^{20}C_2 x^2 + \ldots + {}^{20}C_{20}x^{20} \quad \ldots(i)\)",
    r"differentiate eq<sup>n</sup> (i) w.r.t. x",
    r"\(20(1 + x)^{19} = {}^{20}C_1 \cdot 1 + 2 \cdot {}^{20}C_2 x + \ldots + 20\,{}^{20}C_{20}x^{19} \quad \ldots(ii)\)",
    r"Multiply eq<sup>n</sup> (ii) by x",
    r"\(20x(1 + x)^{19} = {}^{20}C_1 x + 2 \cdot {}^{20}C_2 x^2 + \ldots + 20\,{}^{20}C_{20}x^{20} \quad \ldots(iii)\)",
    r"diff. eq<sup>n</sup> (iii) w.r.t. x",
    r"\(20[(1 + x)^{19} + 19x(1 + x)^{18}] = 1 \cdot {}^{20}C_1 + 2^2 \cdot {}^{20}C_2 x + \ldots + (20^2)\,{}^{20}C_{20}x^{19} \quad \ldots(iv)\)",
    r"put \(x = 1\) in eq<sup>n</sup> (iv)",
    r"\(20(2^{19} + 19 \cdot 2^{18}) = 1^2 \cdot {}^{20}C_1 + 2^2 \cdot {}^{20}C_2 + \ldots + (20^2)\,{}^{20}C_{20}\)",
    r"\(= 20 \times 2^{18}(2 + 19) = 20 \times 21 \times 2^{18} = 420 \times 2^{18}\)",
    r"\(A = 420,\ \beta = 18\)"))

q(11, "Three Dimensional Geometry",
  p(r"The length of the perpendicular drawn from the point \((2, 1, 4)\) to the plane containing the lines \(\vec{r} = (\hat{i} + \hat{j}) + \lambda(\hat{i} + 2\hat{j} - \hat{k})\) and \(\vec{r} = (\hat{i} + \hat{j}) + \mu(-\hat{i} + \hat{j} - 2\hat{k})\) is :"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{1}{\sqrt{3}}\)", "3", r"\(\sqrt{3}\)"),
  ["D"],
  p(r"Equation of plane containing both lines is",
    r"\(\begin{vmatrix} x - 1 & y - 1 & z \\ 1 & 2 & -1 \\ -1 & 1 & -2 \end{vmatrix} = 0\)",
    r"\((x - 1)(-4 + 1) + (y - 1)(1 + 2) + z(1 + 2) = 0\)",
    r"\(-3(x - 1) + 3(y - 1) + 3z = 0\)",
    r"\(-x + 1 + y - 1 + z = 0\)",
    r"\(-x + y + z = 0\), distance from point \((2, 1, 4)\) is",
    r"\(\left|\dfrac{-2 + 1 + 4}{\sqrt{1^2 + 1^2 + 1^2}}\right| = \sqrt{3}\)"))

q(12, "Conic Sections",
  p(r"A circle touching the x-axis at \((3, 0)\) and making an intercept of length 8 on the y-axis passes through the point :"),
  opts("(1, 5)", "(2, 3)", "(3, 5)", "(3, 10)"),
  ["D"],
  p(r"Equation of required circle will be",
    r"\((x - 3)^2 + (y \pm r)^2 = r^2\)",
    r"\(x^2 - 6x + 9 + y^2 \pm 2ry + r^2 = r^2\)",
    r"\(x^2 + y^2 - 6x \pm 2ry + 9 = 0 \quad \ldots(i)\)",
    r"Length of y intercept \(= 2\sqrt{f^2 - c}\), \(f = \pm r\)",
    r"\(8 = 2\sqrt{r^2 - 9}\)",
    r"\(16 = r^2 - 9\)",
    r"\(r = 5\)",
    r"So eq<sup>n</sup> of required circle will be \(x^2 + y^2 - 6x \pm 10y + 9 = 0\) (two circles)",
    r"\(x^2 + y^2 - 6x + 10y + 9 = 0 \quad \ldots(ii)\)  and  \(x^2 + y^2 - 6x - 10y + 9 = 0 \quad \ldots(iii)\)",
    r"option 4<sup>th</sup> \((3, 10)\) satisfy eq<sup>n</sup> (iii)"))

at(31)

q(13, "Probability",
  p(r"A person throws two fair dice. He wins Rs. 15 for throwing a doublet (same numbers on the two dice), wins Rs. 12 when the throw results in the sum of 9, and loses Rs. 6 for any other outcome on the throw. Then the expected gain/loss (in Rs.) of the person is :"),
  opts(r"\(\frac{1}{4}\) loss", r"\(\frac{1}{2}\) gain", r"\(\frac{1}{2}\) loss", "2 gain"),
  ["C"],
  p(r"win: \(+15\), \(+12\), \(-6\)",
    r"Prob.: \(\dfrac{6}{36}\), \(\dfrac{4}{36}\), \(\dfrac{26}{36}\)",
    r"Probability of doublet \(= \dfrac{6}{36}\)",
    r"Probability of sum of 9 \(= \dfrac{4}{36}\)",
    r"Other probability \(= \dfrac{26}{36}\)",
    r"Expected gain/loss \(= 15 \times \dfrac{6}{36} + 12 \times \dfrac{4}{36} - 6 \times \dfrac{26}{36}\)",
    r"\(= \dfrac{90}{36} + \dfrac{48}{36} - \dfrac{156}{36} = \dfrac{-1}{2}\)",
    r"So, \(\dfrac{1}{2}\) loss"))

q(14, "Vector Algebra",
  p(r"Let \(\alpha \in R\) and the three vectors \(\vec{a} = \alpha\hat{i} + \hat{j} + 3\hat{k}\), \(\vec{b} = 2\hat{i} + \hat{j} - \alpha\hat{k}\) and \(\vec{c} = \alpha\hat{i} - 2\hat{j} + 3\hat{k}\). Then the set \(S = \{\alpha : \vec{a}, \vec{b}\) and \(\vec{c}\) are coplanar\}"),
  opts("contains exactly two numbers only one of which is positive", "is singleton",
       "contains exactly two positive numbers", "is empty"),
  ["D"],
  p(r"\([\vec{a}\ \vec{b}\ \vec{c}] = 0\)",
    r"\(\begin{vmatrix} \alpha & 1 & 3 \\ 2 & 1 & -\alpha \\ \alpha & -2 & 3 \end{vmatrix} = 0\)",
    r"\(\alpha(3 - 2\alpha) + 1(-\alpha^2 - 6) + 3(-4 - \alpha) = 0\)",
    r"\(3\alpha - 2\alpha^2 - \alpha^2 - 6 - 12 - 3\alpha = 0\)",
    r"\(-3\alpha^2 - 18 = 0\)",
    r"\(\alpha^2 + 6 = 0\), not possible for real \(\alpha\)",
    r"S is empty set"))

at(32)

q(15, "Application of Derivatives",
  p(r"The tangents to the curve \(y = (x - 2)^2 - 1\) at its points of intersection with the line \(x - y = 3\), intersect at the point :"),
  opts(r"\(\left(\frac{5}{2}, -1\right)\)", r"\(\left(-\frac{5}{2}, -1\right)\)",
       r"\(\left(\frac{5}{2}, 1\right)\)", r"\(\left(-\frac{5}{2}, 1\right)\)"),
  ["A"],
  p(r"\(x - y - 3 = 0 \ldots(i)\) will be chord of contact of parabola \(y = x^2 - 4x + 3\)",
    r"Let the required point is \(P(x_1, y_1)\), chord of contact for point P is",
    r"\(\dfrac{y + y_1}{2} = xx_1 - 4\dfrac{(x + x_1)}{2} + 3\)",
    r"\(y + y_1 = 2x_1 x - 4x - 4x_1 + 6\)",
    r"\((2x_1 - 4)x - y + (-4x_1 - y_1 + 6) = 0 \quad \ldots(ii)\)",
    r"eq<sup>n</sup> (i) & (ii) are same line",
    r"\(\dfrac{2x_1 - 4}{1} = \dfrac{-1}{-1} = \dfrac{-4x_1 - y_1 + 6}{-3}\)",
    r"\(\Rightarrow 2x_1 - 4 = 1\), \(x_1 = \dfrac{5}{2}\)",
    r"\(-4x_1 - y_1 + 6 = -3\)",
    r"\(-10 - y_1 + 9 = 0\), \(y_1 = -1\)",
    r"Ans. \(\left(\dfrac{5}{2}, -1\right)\)"))

q(16, "Determinants",
  p(r"If \([x]\) denotes the greatest integer \(\le x\), then the system of linear equations \([\sin\theta]x + [-\cos\theta]y = 0\), \([\cot\theta]x + y = 0\)"),
  opts(r"has a unique solution if \(\theta \in \left(\frac{\pi}{2}, \frac{2\pi}{3}\right)\) and have infinitely many solutions if \(\theta \in \left(\pi, \frac{7\pi}{6}\right)\)",
       r"have infinitely many solutions if \(\theta \in \left(\frac{\pi}{2}, \frac{2\pi}{3}\right)\) and has a unique solution if \(\theta \in \left(\pi, \frac{7\pi}{6}\right)\)",
       r"have infinitely many solutions if \(\theta \in \left(\frac{\pi}{2}, \frac{2\pi}{3}\right) \cup \left(\pi, \frac{7\pi}{6}\right)\)",
       r"has a unique solution if \(\theta \in \left(\frac{\pi}{2}, \frac{2\pi}{3}\right) \cup \left(\pi, \frac{7\pi}{6}\right)\)"),
  ["B"],
  p(r"\([\sin\theta]x + [-\cos\theta]y = 0 \quad \ldots(i)\)",
    r"\([\cot\theta]x + y = 0 \quad \ldots(ii)\)",
    r"Case-I : When \(\theta \in \left(\dfrac{\pi}{2}, \dfrac{2\pi}{3}\right)\)",
    r"\(\sin\theta \in \left(\dfrac{\sqrt{3}}{2}, 1\right)\)",
    r"\(\cos\theta \in \left(-\dfrac{1}{2}, 0\right)\), \(-\cos\theta \in \left(0, \dfrac{1}{2}\right)\)",
    r"\(\cot\theta \in \left(\dfrac{-1}{\sqrt{3}}, 0\right)\)",
    r"\([\sin\theta] = 0,\ [-\cos\theta] = 0,\ [\cot\theta] = -1\)",
    r"eq<sup>n</sup> (i) & (ii) will be \(0x + 0y = 0\) and \(-x + y = 0\); system will have infinitely many solution",
    r"Case-II : When \(\theta \in \left(\pi, \dfrac{7\pi}{6}\right)\)",
    r"\(\sin\theta \in \left(-\dfrac{1}{2}, 0\right)\)",
    r"\(\cos\theta \in \left(-1, \dfrac{-\sqrt{3}}{2}\right)\)",
    r"\(\cot\theta \in (\sqrt{3}, \infty)\)",
    r"\([\sin\theta] = -1,\ [\cos\theta] = -1\)",
    r"\([\cot\theta] = \{1, 2, 3, \ldots\}\)",
    r"\(-x - y = 0\)",
    r"\(Ix + y = 0\), \(I = \{1, 2, \ldots\}\)",
    r"It will have unique solution is all cases \(x = 0,\ y = 0\)"))

at(33)

q(17, "Permutations and Combinations",
  p(r"A group of students comprises of 5 boys and n girls. If the number of ways, in which a team of 3 students can randomly be selected from this group such that there is at least one boy and at least one girl in each team, is 1750, then n is equal to :"),
  opts("24", "25", "27", "28"),
  ["B"],
  p(r"Given 5 boys and n girls",
    r"total ways of forming team of 3 member under given condition \(= {}^5C_1 \cdot {}^nC_2 + {}^5C_2 \cdot {}^nC_1\)",
    r"\(\Rightarrow {}^5C_1 \cdot {}^nC_2 + {}^5C_2 \cdot {}^nC_1 = 1750\)",
    r"\(\Rightarrow \dfrac{5n(n - 1)}{2} + 10n = 1750\)",
    r"\(\Rightarrow \dfrac{n(n - 1)}{2} + 2n = 350\)",
    r"\(\Rightarrow n^2 + 3n = 700\)",
    r"\(\Rightarrow n^2 + 3n - 700 = 0\)",
    r"\(\Rightarrow n = 25\)"))

q(18, "Conic Sections",
  p(r"An ellipse, with foci at \((0, 2)\) and \((0, -2)\) and minor axis of length 4, passes through which of the following points ?"),
  opts(r"\((2, \sqrt{2})\)", r"\((2, 2\sqrt{2})\)", r"\((\sqrt{2}, 2)\)", r"\((1, 2\sqrt{2})\)"),
  ["C"],
  p(r"Given \(2a = 4\) and \(2be = 4\)",
    r"\(\Rightarrow a = 2,\ be = 2\)",
    r"\(\Rightarrow b^2e^2 = 4\)",
    r"\(\Rightarrow b^2 - a^2 = 4\)",
    r"\(\Rightarrow b^2 = 8\)",
    r"\(\Rightarrow\) equation of ellipse",
    r"\(\dfrac{x^2}{4} + \dfrac{y^2}{8} = 1\)",
    r"Clearly option (3) satisfy the given curve."))

at(34)

q(19, "Probability",
  p(r"For an initial screening of an admission test, a candidate is given fifty problems to solve. If the probability that the candidate solve any problem is \(\frac{4}{5}\), then the probability that he is unable to solve less than two problems is :"),
  opts(r"\(\frac{164}{25}\left(\frac{1}{5}\right)^{48}\)", r"\(\frac{316}{25}\left(\frac{4}{5}\right)^{48}\)",
       r"\(\frac{201}{5}\left(\frac{1}{5}\right)^{49}\)", r"\(\frac{54}{5}\left(\frac{4}{5}\right)^{49}\)"),
  ["D"],
  p(r"Total problems = 50",
    r"P(Solving) \(= \dfrac{4}{5}\)",
    r"P(Not solving) \(= \dfrac{1}{5}\)",
    r"P(unable to solve less than two problems) = P(not solving one problem) + P(not solving zero problem)",
    r"\(= {}^{50}C_0\left(\dfrac{1}{5}\right)^0\left(\dfrac{4}{5}\right)^{50} + {}^{50}C_1\left(\dfrac{1}{5}\right)^1\left(\dfrac{4}{5}\right)^{49}\)",
    r"\(= \dfrac{4^{50}}{5^{50}} + 50 \cdot \dfrac{4^{49}}{5 \cdot 5^{49}}\)",
    r"\(= \left(\dfrac{4}{5}\right)^{50} + 10\left(\dfrac{4}{5}\right)^{49}\)",
    r"\(= \left(\dfrac{4}{5}\right)^{49}\left(\dfrac{4}{5} + 10\right)\)",
    r"\(= \dfrac{54}{5} \cdot \left(\dfrac{4}{5}\right)^{49}\)"))

q(20, "Straight Lines",
  p(r"A straight line L at a distance of 4 units from the origin makes positive intercepts on the coordinate axes and the perpendicular from the origin to this line makes an angle of \(60^\circ\) with the line \(x + y = 0\). Then an equation of the line L is :"),
  opts(r"\(x + \sqrt{3}\,y = 8\)", r"\(\sqrt{3}\,x + y = 8\)",
       r"\((\sqrt{3} + 1)x + (\sqrt{3} - 1)y = 8\sqrt{2}\)", r"\((\sqrt{3} - 1)x + (\sqrt{3} + 1)y = 8\sqrt{2}\)"),
  ["C", "D"],
  p(img(20, 34, (180, 1150, 455, 1355), "line L cutting the y-axis at B and the x-axis at A; OP is the perpendicular of length 4 from the origin O to L, meeting it at P at a right angle, and making angle alpha with the x-axis"),
    r"\(OP = 4\)",
    r"Given OP makes \(60^\circ\) with \(x + y = 0\)"))

at(35)

q(21, "Integrals",
  p(r"A value of \(\alpha\) such that \(\displaystyle\int_{\alpha}^{\alpha + 1} \frac{dx}{(x + \alpha)(x + \alpha + 1)} = \log_e\left(\frac{9}{8}\right)\) is :"),
  opts("2", "-2", r"\(\frac{1}{2}\)", r"\(-\frac{1}{2}\)"),
  ["B"],
  p(r"\(\displaystyle\int_{\alpha}^{\alpha + 1} \dfrac{dx}{(x + \alpha)(x + \alpha + 1)} = \log_e\left(\dfrac{9}{8}\right)\)",
    r"\(\Rightarrow \displaystyle\int_{\alpha}^{\alpha + 1} \dfrac{(x + \alpha + 1) - (x + \alpha)}{(x + \alpha)(x + \alpha + 1)}\,dx = \log_e\left(\dfrac{9}{8}\right)\)",
    r"\(\Rightarrow \displaystyle\int_{\alpha}^{\alpha + 1} \dfrac{dx}{x + \alpha} - \int_{\alpha}^{\alpha + 1} \dfrac{dx}{x + \alpha + 1} = \log_e\left(\dfrac{9}{8}\right)\)",
    r"\(\Rightarrow \log_e\left(\dfrac{x + \alpha}{x + \alpha + 1}\right)\Bigg|_{\alpha}^{\alpha + 1} = \log_e\left(\dfrac{9}{8}\right)\)",
    r"\(\Rightarrow \log_e\left(\dfrac{2\alpha + 1}{2\alpha + 2}\right) - \log\left(\dfrac{2\alpha}{2\alpha + 1}\right) = \log_e\left(\dfrac{9}{8}\right)\)",
    r"\(\Rightarrow \log\left[\left(\dfrac{2\alpha + 1}{2\alpha + 2}\right)\left(\dfrac{2\alpha + 1}{2\alpha}\right)\right] = \log_e\dfrac{9}{8}\)",
    r"\(\Rightarrow \dfrac{(2\alpha + 1)^2}{4\alpha(\alpha + 1)} = \dfrac{9}{8}\)",
    r"\(\Rightarrow 8[4\alpha^2 + 4\alpha + 1] = 9[4\alpha^2 + 4\alpha]\)",
    r"\(\Rightarrow 32\alpha^2 + 32\alpha + 8 = 36\alpha^2 + 36\alpha\)",
    r"\(\Rightarrow 4\alpha^2 + 4\alpha - 8 = 0\)",
    r"\(\Rightarrow \alpha^2 + \alpha - 2 = 0\)",
    r"\(\Rightarrow (\alpha + 2)(\alpha - 1) = 0\)",
    r"\(\Rightarrow \alpha = 1, -2\)"))

at(36)

q(22, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 0} \frac{x + 2\sin x}{\sqrt{x^2 + 2\sin x + 1} - \sqrt{\sin^2 x - x + 1}}\) is :"),
  opts("6", "1", "3", "2"),
  ["D"],
  p(r"\(\displaystyle\lim_{x \to 0} \dfrac{x + 2\sin x}{\sqrt{x^2 + 2\sin x + 1} - \sqrt{\sin^2 x - x + 1}}\)",
    r"\(= \displaystyle\lim_{x \to 0} \dfrac{x + 2\sin x}{x^2 + 2\sin x + 1 - \sin^2 x + x - 1} \times \left(\sqrt{x^2 + 2\sin x + 1} + \sqrt{\sin^2 x - x + 1}\right)\)",
    r"\(= \displaystyle\lim_{x \to 0} \dfrac{x + 2\sin x}{x^2 + 2\sin x - \sin^2 x + x} \times (2)\)",
    r"Applying L'H Rule",
    r"\(= \displaystyle\lim_{x \to 0} \dfrac{2(1 + 2\cos x)}{2x + 2\cos x - 2\sin x\cos x + 1} = \dfrac{2(3)}{2 + 1} = 2\)"))

q(23, "Continuity and Differentiability",
  p(r"The derivative of \(\tan^{-1}\left(\dfrac{\sin x - \cos x}{\sin x + \cos x}\right)\), with respect to \(\dfrac{x}{2}\), where \(\left(x \in \left(0, \dfrac{\pi}{2}\right)\right)\) is :"),
  opts(r"\(\frac{2}{3}\)", "1", "2", r"\(\frac{1}{2}\)"),
  ["C"],
  p(r"Given \(y = \tan^{-1}\left(\dfrac{\sin x - \cos x}{\sin x + \cos x}\right)\)",
    r"\(\Rightarrow y = \tan^{-1}\left(\dfrac{\tan x - 1}{\tan x + 1}\right)\)",
    r"\(\Rightarrow y = -\tan^{-1}\left(\dfrac{1 - \tan x}{1 + \tan x}\right)\)",
    r"\(\Rightarrow y = -\tan^{-1}\left[\tan\left(\dfrac{\pi}{4} - x\right)\right]\)",
    r"\(\because 0 \lt x \lt \dfrac{\pi}{2}\)",
    r"\(\Rightarrow -\dfrac{\pi}{2} \lt -x \lt 0\)",
    r"\(\Rightarrow -\dfrac{\pi}{4} \lt \dfrac{\pi}{4} - x \lt 0\)",
    r"\(\Rightarrow y = -\left(\dfrac{\pi}{4} - x\right)\) \(\left\{\because \tan^{-1}\tan x = x\ \forall\ x \in \left(\dfrac{-\pi}{2}, \dfrac{\pi}{2}\right)\right\}\)",
    r"\(\Rightarrow y = x - \dfrac{\pi}{4}\)",
    r"\(\dfrac{dy}{d(x/2)} = \dfrac{1}{(1/2)} = 2\)"))

at(37)

q(24, "Trigonometric Functions",
  p(r"Let S be the set of all \(\alpha \in R\) such that the equation, \(\cos 2x + \alpha\sin x = 2\alpha - 7\) has a solution. Then S is equal to :"),
  opts("[2, 6]", "[3, 7]", "[1, 4]", "R"),
  ["A"],
  p(r"Given \(\cos 2x + \alpha\sin x = 2\alpha - 7\)",
    r"\(\Rightarrow 1 - 2\sin^2 x + \alpha\sin x = 2\alpha - 7\)",
    r"\(\Rightarrow 2\sin^2 x - \alpha\sin x + 2\alpha - 8 = 0\)",
    r"\(\Rightarrow \sin x = \dfrac{\alpha \pm \sqrt{\alpha^2 - 8(2\alpha - 8)}}{4}\)",
    r"\(\Rightarrow \sin x = \dfrac{\alpha \pm (\alpha - 8)}{4}\)",
    r"\(\Rightarrow \sin x = \dfrac{\alpha + \alpha - 8}{4},\ \dfrac{\alpha - \alpha + 8}{4}\)",
    r"\(\sin x = 2\) (Not possible)",
    r"for solution",
    r"\(-1 \le \dfrac{2\alpha - 8}{4} \le 1\)",
    r"\(-4 \le 2\alpha - 8 \le 4\)",
    r"\(\Rightarrow 4 \le 2\alpha \le 12\)",
    r"\(\Rightarrow \alpha \in [2, 6]\)"))

q(25, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z \in C\) with \(\text{Im}(z) = 10\) and it satisfies \(\dfrac{2z - n}{2z + n} = 2i - 1\) for some natural number n. Then :"),
  opts(r"\(n = 20\) and \(\text{Re}(z) = -10\)", r"\(n = 40\) and \(\text{Re}(z) = 10\)",
       r"\(n = 40\) and \(\text{Re}(z) = -10\)", r"\(n = 20\) and \(\text{Re}(z) = 10\)"),
  ["C"],
  p(r"Let \(z = x + 10i\)",
    r"given \(\dfrac{2z - n}{2z + n} = 2i - 1\)",
    r"\(\Rightarrow \dfrac{2(x + 10i) - n}{2(x + 10i) + n} = 2i - 1\)",
    r"\(\Rightarrow (2x - n) + 20i = (2i - 1)[(2x + n) + 20i]\)",
    r"Comparing real and imaginary part",
    r"\(\Rightarrow 2x - n = 2(-20) - (2x + n)\) and \(20 = 2(2x + n) - 20\)",
    r"\(\Rightarrow 2x - n = -40 - 2x - n\) and \(20 = 4x + 2n - 20\)",
    r"\(\Rightarrow 4x = -40\) and \(4x + 2n = 40\)",
    r"\(\Rightarrow x = -10\) and \(-40 + 2n = 40\)",
    r"\(\Rightarrow n = +40\)",
    r"\(\Rightarrow n = 40\) and \(\text{Re}(z) = -10\)"))

q(26, "Limits and Derivatives",
  p(r"Let \(f(x) = 5 - |x - 2|\) and \(g(x) = |x + 1|\), \(x \in R\). If \(f(x)\) attains minimum value at \(\beta\), then \(\displaystyle\lim_{x \to -\alpha\beta} \frac{(x - 1)(x^2 - 5x + 6)}{x^2 - 6x + 8}\) is equal to :"),
  opts(r"\(\frac{1}{2}\)", r"\(-\frac{1}{2}\)", r"\(\frac{3}{2}\)", r"\(-\frac{3}{2}\)"),
  ["A"],
  p(r"\(f(x) = 5 - |x - 2|\)",
    r"\(f(x)\) attains maximum value when \(|x - 2| = 0 \Rightarrow x = 2 = \alpha\)",
    r"\(g(x) = |x + 1|\)",
    r"\(g(x)\) attains minimum value of \(x = -1 = \beta\)",
    r"\(\displaystyle\lim_{x \to -\alpha\beta} \dfrac{(x - 1)(x^2 - 5x + 6)}{x^2 - 6x + 8}\)",
    r"\(= \displaystyle\lim_{x \to 2} \dfrac{(x - 1)(x - 2)(x - 3)}{(x - 2)(x - 4)}\)",
    r"\(= \dfrac{(2 - 1)(2 - 3)}{(2 - 4)} = \dfrac{1}{2}\)"),
  status="NEEDS_REVIEW",
  note="The question as printed says f(x) attains a minimum at beta and never defines alpha. f(x) = 5 - |x - 2| has no minimum; the solution (and the key, option 1) take alpha = 2 as the point where f attains its maximum and beta = -1 as the point where g attains its minimum, so the limit is as x tends to 2. The question statement appears to be misprinted (it should refer to f's maximum at alpha and g's minimum at beta).")

at(38)

q(27, "Trigonometric Functions",
  p(r"The angle of elevation of the top of a vertical tower standing on a horizontal plane is observed to be \(45^\circ\) from a point A on the plane. Let B be the point 30 m vertically above the point A. If the angle of elevation of the top of the tower from B be \(30^\circ\), then the distance (in m) of the foot of the tower from the point A is :"),
  opts(r"\(15(1 + \sqrt{3})\)", r"\(15(3 - \sqrt{3})\)", r"\(15(3 + \sqrt{3})\)", r"\(15(5 - \sqrt{3})\)"),
  ["C"],
  p(img(27, 38, (180, 675, 425, 890), "vertical tower NM with foot N and top M on a horizontal ground line; point A on the ground sees M at an elevation of 45 degrees; point B above A sees M at an elevation of 30 degrees, and a dashed horizontal line from B meets the tower at P"),
    r"\(AB = 30\) m \(= NP\)",
    r"In \(\triangle ANM\)",
    r"\(\tan 45^\circ = \dfrac{MN}{AN} = 1\)",
    r"\(\Rightarrow MN = AN\)",
    r"\(PM = MN - 30 = AN - 30\)",
    r"In \(\triangle BPM\)",
    r"\(\tan 30^\circ = \dfrac{PM}{PB} = \dfrac{AN - 30}{AN}\)",
    r"\(\dfrac{1}{\sqrt{3}} = \dfrac{AN - 30}{AN}\)",
    r"\(AN = \sqrt{3}\,AN - 30\sqrt{3}\)",
    r"\(AN = \dfrac{30\sqrt{3}}{\sqrt{3} - 1} = \dfrac{30\sqrt{3}(\sqrt{3} + 1)}{2} = 15(3 + \sqrt{3})\)"))

at(39)

q(28, "Determinants",
  p(r"A value of \(\theta \in \left(0, \dfrac{\pi}{3}\right)\), for which \(\begin{vmatrix} 1 + \cos^2\theta & \sin^2\theta & 4\cos 6\theta \\ \cos^2\theta & 1 + \sin^2\theta & 4\cos 6\theta \\ \cos^2\theta & \sin^2\theta & 1 + 4\cos 6\theta \end{vmatrix} = 0\), is :"),
  opts(r"\(\frac{\pi}{18}\)", r"\(\frac{\pi}{9}\)", r"\(\frac{7\pi}{24}\)", r"\(\frac{7\pi}{36}\)"),
  ["B"],
  p(r"\(\theta \in \left(0, \dfrac{\pi}{3}\right)\)",
    r"\(\begin{vmatrix} 1 + \cos^2\theta & \sin^2\theta & 4\cos 6\theta \\ \cos^2\theta & 1 + \sin^2\theta & 4\cos 6\theta \\ \cos^2\theta & \sin^2\theta & 1 + 4\cos 6\theta \end{vmatrix} = 0\)",
    r"\(R_2 \to R_2 - R_1,\ R_3 \to R_3 - R_1\)",
    r"\(\Rightarrow \begin{vmatrix} 1 + \cos^2\theta & \sin^2\theta & 4\cos 6\theta \\ -1 & 1 & 0 \\ -1 & 0 & 1 \end{vmatrix} = 0\)",
    r"\(C_1 \to C_1 + C_2\)",
    r"\(\Rightarrow \begin{vmatrix} 2 & \sin^2\theta & 4\cos 6\theta \\ 0 & 1 & 0 \\ -1 & 0 & 1 \end{vmatrix} = 0\)",
    r"Expanding along first column",
    r"\(\Rightarrow 2[1 - 0] - 1[-4\cos 6\theta] = 0\)",
    r"\(\Rightarrow 2 + 4\cos 6\theta = 0\)",
    r"\(\Rightarrow \cos 6\theta = -\dfrac{1}{2}\)",
    r"\(\Rightarrow 6\theta = \dfrac{2\pi}{3} \Rightarrow \theta = \dfrac{\pi}{9}\)"))

q(29, "Sequences and Series",
  p(r"If \(a_1, a_2, a_3, \ldots\) are in A.P. such that \(a_1 + a_7 + a_{16} = 40\), then the sum of the first 15 terms of this A.P. is :"),
  opts("120", "150", "280", "200"),
  ["D"],
  p(r"\(a_1, a_2, a_3, \ldots, a_n\) are in A.P.",
    r"\(a_1 + a_7 + a_{16} = 40\)",
    r"\(\Rightarrow a + a + 6d + a + 15d = 40\)",
    r"\(\Rightarrow 3a + 21d = 40\)",
    r"\(\Rightarrow a + 7d = \dfrac{40}{3}\)",
    r"\(S_{15} = \dfrac{15}{2}[2a + 14d]\)",
    r"\(= 15[a + 7d]\)",
    r"\(= 15 \times \dfrac{40}{3}\)",
    r"\(= 200\)"))

at(40)

q(30, "Binomial Theorem",
  p(r"The term independent of x in the expansion of \(\left(\dfrac{1}{60} - \dfrac{x^8}{81}\right) \cdot \left(2x^2 - \dfrac{3}{x^2}\right)^6\) is equal to :"),
  opts("-36", "-108", "36", "-72"),
  ["A"],
  p(r"\(\left(\dfrac{1}{60} - \dfrac{x^8}{81}\right) \cdot \left(2x^2 - \dfrac{3}{x^2}\right)^6\)",
    r"term independent of x will be",
    r"\(\dfrac{1}{60} \times\) term independent of x in \(\left(2x^2 - \dfrac{3}{x^2}\right)^6 - \dfrac{1}{81} \times\) term of \(x^{-8}\) in \(\left(2x^2 - \dfrac{3}{x^2}\right)^6\)",
    r"\(T_{r+1}\) in \(\left(2x^2 - \dfrac{3}{x^2}\right)^6\) will be",
    r"\(T_{r+1} = {}^6C_r(2x^2)^{6-r}\left(-\dfrac{3}{x^2}\right)^r\)",
    r"\(= {}^6C_r\, 2^{6-r}(-1)^r \times 3^r \times x^{12 - 2r - 2r}\)",
    r"Case-I : For term independent of x is \(12 - 4r = 0 \Rightarrow r = 3\)",
    r"\(T_4 = -{}^6C_3 \times 2^3 \times 3^3 x^0 = -20 \times 2^3 \times 3^3\)",
    r"Case-II : For term of \(x^{-8}\), \(12 - 4r = -8 \Rightarrow 4r = 20 \Rightarrow r = 5\)",
    r"\(T_6 = {}^6C_5 \cdot 2^1 \cdot (-1) \cdot 3^5 \cdot x^{-8}\)",
    r"Required ans. \(= \dfrac{1}{60} \times (-20)2^3 \times 3^3 - \dfrac{1}{81} \times 6 \times 2 \times (-1) \times 3^5\)",
    r"\(= -72 + 36 = -36\)"))

paper.save()
