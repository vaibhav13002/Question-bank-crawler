"""2 Sep 2020 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-02-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Sequences and Series",
  p(r"The sum of the first three terms of a G.P. is S and their product is 27. Then all such S lie in"),
  opts(r"\((-\infty, -3] \cup [9, \infty)\)", r"\((-\infty, -9] \cup [3, \infty)\)", r"\([-3, \infty)\)", r"\((-\infty, 9]\)"),
  ["A"],
  p(r"Let terms are \(\frac{a}{r},\ a,\ ar\)",
    r"then \(a^3 = 27 \Rightarrow a = 3\)",
    r"Now \(\frac{3}{r} + 3 + 3r = S\)",
    r"\(3\left(\frac{1}{r} + r\right) + 3 = S\)",
    r"\(r + \frac{1}{r} \ge 2\)",
    r"\(3\left(\frac{1}{r} + r\right) + 3 \in (-\infty, -3] \cup [9, \infty)\)"))

q(2, "Probability",
  p(r"Box I contains 30 cards numbered 1 to 30 and Box II contains 20 cards numbered 31 to 50. A box is selected at random and a card is drawn from it. The number on the card is found to be a non-prime number. The probability that the card was drawn from Box I is :"),
  opts(r"\(\frac{2}{3}\)", r"\(\frac{2}{5}\)", r"\(\frac{8}{17}\)", r"\(\frac{4}{17}\)"),
  ["C"],
  p(r"\(P(B_1) = \frac{1}{2} = P(B_2)\)",
    r"\(P(\text{Non-prime}) = P(B_1) \cdot P(N.P/B_1) + P(B_2) \cdot P(N.P/B_2)\)",
    r"\(= \frac{1}{2} \cdot \frac{20}{30} + \frac{1}{2} \cdot \frac{15}{20}\)",
    r"\(P(B_1/N.P) = \dfrac{\frac{1}{2} \cdot \frac{20}{30}}{\frac{1}{2} \cdot \frac{20}{30} + \frac{1}{2} \cdot \frac{15}{20}} = \frac{8}{17}\)"))

q(3, "Application of Integrals",
  p(r"Area (in sq. units) of the region outside \(\frac{|x|}{2} + \frac{|y|}{3} = 1\) and inside the ellipse \(\frac{x^2}{4} + \frac{y^2}{9} = 1\) is :"),
  opts(r"\(3(\pi - 2)\)", r"\(3(4 - \pi)\)", r"\(6(\pi - 2)\)", r"\(6(4 - \pi)\)"),
  ["C"],
  p(img(3, 4, (165, 115, 420, 355), "The ellipse x squared over 4 plus y squared over 9 equals 1, with the rhombus |x|/2 + |y|/3 = 1 inscribed in it. The rhombus has vertices (0, 3), (2, 0), (0, -3) and (-2, 0); the four regions between the rhombus and the ellipse are shaded."),
    r"Area of ellipse \(= \pi ab = 6\pi\)",
    r"Area enclosed by \(\frac{|x|}{2} + \frac{|y|}{3} = 1\) is",
    r"\(= \frac{1}{2}(d_1 d_2) = \frac{1}{2}(4)(6) = 12\)",
    r"so required area is \(= 6\pi - 12\)"))

at(4)

q(4, "Relations and Functions",
  p(r"The domain of the function \(f(x) = \sin^{-1}\left(\frac{|x| + 5}{x^2 + 1}\right)\) is \((-\infty, -a] \cup [a, \infty)\), Then a is equal to :"),
  opts(r"\(\frac{1 + \sqrt{17}}{2}\)", r"\(\frac{\sqrt{17} - 1}{2}\)", r"\(\frac{\sqrt{17}}{2}\)", r"\(\frac{\sqrt{17}}{2} + 1\)"),
  ["A"],
  p(r"\(\left|\frac{|x| + 5}{x^2 + 1}\right| \le 1\)",
    r"\(|x| + 5 \le x^2 + 1\)",
    r"\(x^2 - |x| - 4 \ge 0\)",
    r"Let \(|x| = t \Rightarrow t^2 - t - 4 \ge 0\)",
    r"\(\left(|x| + \frac{\sqrt{17} - 1}{2}\right)\left(|x| - \frac{\sqrt{17} + 1}{2}\right) \ge 0\)",
    r"\(x \in \left(-\infty, -\frac{\sqrt{17} + 1}{2}\right] \cup \left[\frac{\sqrt{17} + 1}{2}, \infty\right)\)",
    r"\(a = \frac{1 + \sqrt{17}}{2}\)"))

q(5, "Sequences and Series",
  p(r"If \(|x| \lt 1,\ |y| \lt 1\) and \(x \ne y\), then the sum to infinity of the following series \((x + y) + (x^2 + xy + y^2) + (x^3 + x^2 y + xy^2 + y^3) + \ldots\) is :"),
  opts(r"\(\frac{x + y + xy}{(1 - x)(1 - y)}\)", r"\(\frac{x + y - xy}{(1 - x)(1 - y)}\)", r"\(\frac{x + y - xy}{(1 - x)(1 + y)}\)", r"\(\frac{x + y + xy}{(1 + x)(1 + y)}\)"),
  ["B"],
  p(r"\((x + y) + (x^2 + xy + y^2) + (x^3 + x^2 y + xy^2 + y^3) + \ldots\)",
    r"\(= \frac{1}{x - y}\left(\frac{x^2}{1 - x} - \frac{y^2}{1 - y}\right)\)",
    r"\(= \frac{1}{x - y}\left(\frac{x^2 - x^2 y - y^2 + xy^2}{(1 - x)(1 - y)}\right)\)",
    r"\(= \frac{x + y - xy}{(1 - x)(1 - y)}\)"))

at(5)

q(6, "Complex Numbers and Quadratic Equations",
  p(r"The value of \(\left(\frac{1 + \sin\frac{2\pi}{9} + i\cos\frac{2\pi}{9}}{1 + \sin\frac{2\pi}{9} - i\cos\frac{2\pi}{9}}\right)^3\) is :"),
  opts(r"\(-\frac{1}{2}(\sqrt{3} - i)\)", r"\(\frac{1}{2}(\sqrt{3} - i)\)", r"\(\frac{1}{2}(1 - i\sqrt{3})\)", r"\(-\frac{1}{2}(1 - i\sqrt{3})\)"),
  ["A"],
  p(r"\(\left(\frac{1 + \cos\frac{5\pi}{18} + i\sin\frac{5\pi}{18}}{1 + \cos\frac{5\pi}{18} - i\sin\frac{5\pi}{18}}\right)^3 = \left(\frac{2\cos^2\frac{5\pi}{36} + 2i\sin\frac{5\pi}{36}\cos\frac{5\pi}{36}}{2\cos^2\frac{5\pi}{36} - 2i\sin\frac{5\pi}{36}\cos\frac{5\pi}{36}}\right)^3\)",
    r"\(= \left(\frac{\cos\frac{5\pi}{36} + i\sin\frac{5\pi}{36}}{\cos\frac{5\pi}{36} - i\sin\frac{5\pi}{36}}\right)^3 = \left(\cos\frac{5\pi}{36} + i\sin\frac{5\pi}{36}\right)^6\)",
    r"\(= \cos\left(6 \times \frac{5\pi}{36}\right) + i\sin\left(6 \times \frac{5\pi}{36}\right) = \cos\frac{5\pi}{6} + i\sin\frac{5\pi}{6}\)",
    r"\(\Rightarrow -\frac{\sqrt{3}}{2} + \frac{i}{2}\)"))

q(7, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation, \(\frac{2 + \sin x}{y + 1} \cdot \frac{dy}{dx} = -\cos x\), \(y \gt 0\), \(y(0) = 1\). If \(y(\pi) = a\) and \(\frac{dy}{dx}\) at \(x = \pi\) is b, then the ordered pair (a, b) is equal to :"),
  opts(r"\(\left(2, \frac{3}{2}\right)\)", r"\((1, -1)\)", r"\((2, 1)\)", r"\((1, 1)\)"),
  ["D"],
  p(r"\(\frac{dy}{1 + y} = \frac{-\cos x}{2 + \sin x}dx\)",
    r"\(\ln(1 + y) = -\ln(2 + \sin x) + \ln c\)",
    r"\((1 + y)(2 + \sin x) = c\)",
    r"\(4 \cdot 1 = c \Rightarrow c = 4\)",
    r"\(1 + y = \frac{4}{2 + \sin x} \Rightarrow y = \frac{4}{2 + \sin x} - 1\)",
    r"\(y(\pi) = 2 - 1 = 1 = a\)",
    r"\(\frac{dy}{dx} = \frac{-4}{(2 + \sin x)^2} \cdot \cos x = 1\) at \(x = \pi \Rightarrow b = 1\)",
    r"\((a, b) = (1, 1)\)"))

q(8, "Three Dimensional Geometry",
  p(r"The plane passing through the points (1, 2, 1), (2, 1, 2) and parallel to the line, \(2x = 3y,\ z = 1\) also passes through the point :"),
  opts(r"\((2, 0, -1)\)", r"\((0, 6, -2)\)", r"\((0, -6, 2)\)", r"\((-2, 0, 1)\)"),
  ["D"],
  p(r"Plane passing through (2, 1, 2) is",
    r"\(a(x - 2) + b(y - 1) + c(z - 2) = 0\)",
    r"it also passes through (1, 2, 1)",
    r"\(\therefore -a + b - c = 0 \Rightarrow a - b + c = 0 \quad \ldots (1)\)",
    r"given line \(\frac{x}{3} = \frac{y}{2} = \frac{z - 1}{0}\) is parallel to (1)",
    r"\(\therefore 3a + 2b + c \cdot 0 = 0 \Rightarrow\)",
    r"\(\frac{a}{0 - 2} = \frac{b}{3 - 0} = \frac{c}{2 + 3}\)",
    r"\(\frac{a}{2} = \frac{b}{-3} = \frac{c}{2 + 3}\)",
    r"\(\frac{a}{2} = \frac{b}{-3} = \frac{c}{-5}\)",
    r"\(\therefore\) plane is \(2x - 4 - 3y + 3 - 5z + 10 = 0 \Rightarrow 2x - 3y - 5z + 9 = 0\)"))

at(6)

q(9, "Binomial Theorem",
  p(r"Let \(\alpha \gt 0,\ \beta \gt 0\) be such that \(\alpha^3 + \beta^2 = 4\). If the maximum value of the term independent of x in the binomial expansion of \(\left(\alpha x^{1/9} + \beta x^{-1/6}\right)^{10}\) is 10k, then k is equal to :"),
  opts("176", "336", "352", "84"),
  ["B"],
  p(r"\(T_{r+1} = {}^{10}C_r(\alpha x^{1/9})^{10-r}(\beta x^{-1/6})^r\)",
    r"\(T_{r+1} = {}^{10}C_r\, \alpha^{10-r} \beta^r (x)^{\frac{10-r}{9} - \frac{r}{6}}\)",
    r"Term independent of x",
    r"\(\frac{10 - r}{9} - \frac{r}{6} = 0 \Rightarrow r = 4\)",
    r"\(T_5 = {}^{10}C_4\, \alpha^6 \beta^4\)",
    r"Now let \(\alpha^3, \beta^2\) are 2 numbers.",
    r"A.M. \(\ge\) G.M.",
    r"\(\Rightarrow \frac{\alpha^3 + \beta^2}{2} \ge (\alpha^3 \beta^2)^{1/2}\)",
    r"\(\Rightarrow \alpha^3 \beta^2 \le 4\)",
    r"\(\Rightarrow \alpha^6 \beta^4 \le 16\)",
    r"\(\Rightarrow \frac{T_5}{{}^{10}C_4} \le 16\)",
    r"\(\Rightarrow T_5 \le 16 \cdot {}^{10}C_4\)",
    r"\(\Rightarrow T_{5\,\max} = 16 \times {}^{10}C_4 = 10k\)",
    r"\(\Rightarrow k = 336\)"))

q(10, "Relations and Functions",
  p(r"If \(R = \{(x, y) : x, y \in Z,\ x^2 + 3y^2 \le 8\}\) is a relation on the set of integers Z, then the domain \(R^{-1}\) is ;"),
  opts(r"\(\{-1, 0, 1\}\)", r"\(\{-2, -1, 1, 2\}\)", r"\(\{0, 1\}\)", r"\(\{-2, -1, 0, 1, 2\}\)"),
  ["A"],
  p(r"\(\frac{x^2}{8} + \frac{y^2}{8/3} \le 1\)",
    img(10, 7, (170, 180, 490, 445), "The ellipse x squared over 8 plus y squared over 8/3 equals 1 drawn on axes, crossing the x-axis at (-2 root 2, 0) and (2 root 2, 0) and the y-axis at (0, root of 8/3) and (0, minus root of 8/3)."),
    r"Domain of \(R^{-1} \equiv\) Range of \(R \equiv\) Value of \(y \equiv \{-1, 0, 1\}\)"))

at(7)

q(11, "Application of Derivatives",
  p(r"If \(p(x)\) be a polynomial of degree three that has a local maximum value 8 at \(x = 1\) and a local minimum value 4 at \(x = 2\); then \(p(0)\) is equal to"),
  opts("-24", "-12", "6", "12"),
  ["B"],
  p(r"Clearly \(P'(x) = \lambda(x - 1)(x - 2)\) where \(\lambda \gt 0\)",
    r"\(P(x) = \lambda\left[\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right] + C\)",
    r"given \(P(1) = 8 \Rightarrow \lambda\left(\frac{1}{3} - \frac{3}{2} + 2\right) + C = 8 \Rightarrow \frac{5\lambda}{6} + C = 8 \quad \ldots (i)\)",
    r"also \(P(2) = 4 \Rightarrow \lambda\left(\frac{8}{3} - 6 + 4\right) + C = 4 \Rightarrow \frac{2}{3}\lambda + C = 4 \quad \ldots (ii)\)",
    r"By (i) and (ii) \(\Rightarrow C = -12\)",
    r"\(\Rightarrow P(0) = -12\)"))

q(12, "Conic Sections",
  p(r"A line parallel to the straight line \(2x - y = 0\) is tangent to the hyperbola \(\frac{x^2}{4} - \frac{y^2}{2} = 1\) at the point \((x_1, y_1)\). Then \(x_1^2 + 5y_1^2\) is equal to :"),
  opts("10", "5", "8", "6"),
  ["D"],
  p(r"Tangent at \((x_1, y_1)\)",
    r"\(xx_1 - 2yy_1 - 4 = 0\)",
    r"This is parallel to \(2x - y = 0\)",
    r"\(\Rightarrow \frac{x_1}{2y_1} = 2\)",
    r"\(\Rightarrow x_1 = 4y_1 \quad \ldots (1)\)",
    r"Point \((x_1, y_1)\) lie on hyperbola.",
    r"\(\frac{x_1^2}{4} - \frac{y_1^2}{2} - 1 = 0 \quad \ldots (2)\)",
    r"On solving eq. (1) and (2)",
    r"We get \(x_1^2 + 5y_1^2 = 6\)"))

at(8)

q(13, "Sets",
  p("The contrapositive of the statement “If I reach the station in time, then I will catch the train” is:"),
  opts("If I will catch the train, then I reach the station in time.",
       "If I do not reach the station in time, then I will not catch the train.",
       "If I do not reach the station in time, then I will catch the train.",
       "If I will not catch the train, then I do not reach the station in time."),
  ["D"],
  p(r"Contrapositive of \(p \to q\) is \(\sim q \to \sim p\)"))

q(14, "Application of Derivatives",
  p(r"Let \(P(h, k)\) be a point on the curve \(y = x^2 + 7x + 2\), nearest to the line, \(y = 3x - 3\). Then the equation of the normal to the curve at P is :"),
  opts(r"\(x + 3y - 62 = 0\)", r"\(x + 3y + 26 = 0\)", r"\(x - 3y - 11 = 0\)", r"\(x - 3y + 22 = 0\)"),
  ["B"],
  p(img(14, 8, (170, 515, 470, 710), "A parabola opening upwards with a point P(h, k) on it. The line y = 3x - 3 lies below it. A dotted tangent at P is parallel to the line, and a dotted common normal through P is perpendicular to both."),
    r"Tangent at \(p(h, k)\) will be parallel to given line",
    r"\(\left.\frac{dy}{dx}\right|_{(h,k)} = 2h + 7 = 3 \Rightarrow h = -2\)",
    r"Point P lies on curve \(k = (-2)^2 - 7 \times 2 + 2 = -8\)",
    r"Normal at \(P(-2, -8)\), normal slope \(= -\frac{1}{3}\)",
    r"\(x + 3y + 26 = 0\)"))

q(15, "Matrices",
  p(r"Let A be a \(2 \times 2\) real matrix with entries from \(\{0, 1\}\) and \(|A| \ne 0\). Consider the following two statements ;",
    r"(P) If \(A \ne I_2\), \(|A| = -1\)",
    r"(Q) If \(|A| = 1\), then \(\text{tr}(A) = 2\)",
    r"where \(I_2\) denotes \(2 \times 2\) identity matrix and \(\text{tr}(A)\) denotes the sum of the diagonal entries of A. Then :"),
  opts("(P) is true and (Q) are false", "Both (P) and (Q) are true", "Both (P) and (Q) are false", "(P) is false and (Q) is true"),
  ["B"],
  p(r"Let \(A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}\), \(a, b, c, d \in \{0, 1\}\)",
    r"\(|A| = ad - bc \ne 0\)",
    r"\(\Rightarrow ad = 1,\ bc = 0\) or \(ad = 0,\ bc = 1\)",
    r"(P) If \(A \ne I_2 \Rightarrow ad \ne 1 \Rightarrow ad = 0,\ bc = 1 \Rightarrow |A| = -1\). (P) is true.",
    r"(Q) If \(A = I \Rightarrow ad = 1 \Rightarrow ad = 1,\ bc = 0 \Rightarrow \text{tr}(A) = 2\). (Q) is true."))

at(9)

q(16, "Determinants",
  p(r"Let S be the set of all \(\lambda \in R\) for which the system of linear equations",
    r"\(2x - y + 2z = 2\)",
    r"\(x - 2y + \lambda z = -4\)",
    r"\(x + \lambda y + z = 4\)",
    r"has no solution. then the set S"),
  opts("is a singleton", "contains exactly two elements", "contains more than two elements", "is an empty set"),
  ["B"],
  p(r"For no. solution \(\Delta = 0\) and at least one of \(\Delta_1, \Delta_2, \Delta_3\) is non-zero.",
    r"\(\Delta = \begin{vmatrix} 2 & -1 & 2 \\ 1 & -2 & \lambda \\ 1 & \lambda & 1 \end{vmatrix} = -(\lambda - 1)(2\lambda + 1)\)",
    r"\(\Delta_1 = \begin{vmatrix} 2 & -1 & 2 \\ -4 & -2 & \lambda \\ 4 & \lambda & 1 \end{vmatrix} = -2(\lambda^2 + 6\lambda - 4)\)",
    r"\(\Delta = 0 \Rightarrow \lambda = 1, -\frac{1}{2}\)",
    r"Hence, \(S = \left\{1, -\frac{1}{2}\right\}\)"))

q(17, "Application of Derivatives",
  p(r"If the tangent to the curve \(y = x + \sin y\) at a point \((a, b)\) is parallel to the line joining \(\left(0, \frac{3}{2}\right)\) and \(\left(\frac{1}{2}, 2\right)\), then"),
  opts(r"\(|b - a| = 1\)", r"\(b = \frac{\pi}{2} + a\)", r"\(|a + b| = 1\)", r"\(b = a\)"),
  ["A"],
  p(r"\(y = x + \sin y\)",
    r"\(\frac{dy}{dx} = \frac{1}{1 - \cos y} = \frac{2 - \frac{3}{2}}{\frac{1}{2} - 0} = 1\)",
    r"\(\Rightarrow \cos y = 0 \Rightarrow y = (2n + 1)\frac{\pi}{2}\)",
    r"Point lie on curve \(b = a + \sin y\)",
    r"\(b - a = \sin y\)",
    r"\(|b - a| = 1\)"))

q(18, "Continuity and Differentiability",
  p(r"If a function \(f(x)\) defined by",
    r"\(f(x) = \begin{cases} ae^x + be^{-x}, & -1 \le x \lt 1 \\ cx^2, & 1 \le x \le 3 \\ ax^2 + 2cx, & 3 \lt x \le 4 \end{cases}\)",
    r"be continuous for some \(a, b, c \in R\) and \(f'(0) + f'(2) = e\), then the value of a is :"),
  opts(r"\(\frac{1}{e^2 - 3e + 13}\)", r"\(\frac{e}{e^2 - 3e + 13}\)", r"\(\frac{e}{e^2 - 3e - 13}\)", r"\(\frac{e}{e^2 + 3e + 13}\)"),
  ["B"],
  p(r"Continuous at \(x = 1, 3\)",
    r"\(f(1) = f(1^+) \Rightarrow ae + be^{-1} = c \quad \ldots (1)\)",
    r"\(f(3) = f(3^+) \Rightarrow 9c = 9a + 6c \Rightarrow c = 3a \quad \ldots (2)\)",
    r"From (1) and (2)",
    r"\(b = ae(3 - e) \quad \ldots (3)\)",
    r"\(f'(x) = \begin{cases} ae^x - be^{-x}, & -1 \lt x \lt 1 \\ 2cx, & 1 \lt x \lt 3 \\ 2ax + 2c, & 3 \lt x \lt 4 \end{cases}\)",
    r"\(f'(0) = a - b,\ f'(2) = 4c\)",
    r"Given \(f'(0) + f'(2) = e\)",
    r"\(a - b + 4c = e \quad \ldots (4)\)",
    r"by using eq. (1), (2), (3) & (4)",
    r"\(a = \frac{e}{e^2 - 3e + 13}\)"))

at(10)

q(19, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha\) and \(\beta\) be the roots of the equation, \(5x^2 + 6x - 2 = 0\). If \(S_n = \alpha^n + \beta^n,\ n = 1, 2, 3, \ldots\), then :"),
  opts(r"\(6S_6 + 5S_5 = 2S_4\)", r"\(5S_6 + 6S_5 = 2S_4\)", r"\(5S_6 + 6S_5 + 2S_4 = 0\)", r"\(6S_6 + 5S_5 + 2S_4 = 0\)"),
  ["B"],
  p(r"\(5\alpha^2 + 6\alpha = 2\)",
    r"\(5S_6 + 6S_5 = \alpha^4(5\alpha^2 + 6\alpha) + \beta^4(5\beta^2 + 6\beta)\)",
    r"\(= 2(\alpha^4 + \beta^4) = 2S_4\)"))

q(20, "Statistics",
  p(r"Let \(X = \{x \in N : 1 \le x \le 17\}\) and \(Y = \{ax + b : x \in X \text{ and } a, b \in R,\ a \gt 0\}\). If mean and variance of elements of Y are 17 and 216 respectively then \(a + b\) is equal to :"),
  opts("7", "9", "-7", "-27"),
  ["C"],
  p(r"\(E(\bar{x}) = a\bar{x} + b = \frac{a(1 + 2 + 3 + \ldots + 17)}{17} + b = 17\)",
    r"\(\frac{a \cdot (17 \cdot 18)}{17 \cdot 2} + b = 17\)",
    r"\(9a + b = 17 \quad \ldots (i)\)",
    r"\(\sigma_A^2 = \frac{\sum x^2}{n} - \left(\frac{\sum x}{n}\right)^2 = \frac{1^2 + 2^2 + \ldots + 17^2}{17} - \left(\frac{1 + 2 + \ldots + 17}{17}\right)^2\)",
    r"\(= \frac{17 \cdot 18 \cdot 35}{6 \cdot 17} - \left(\frac{17 \cdot 18}{2 \cdot 17}\right)^2\)",
    r"\(= 105 - 81 = 24\)",
    r"\(\therefore \sigma_B^2 = a^2 \sigma_A^2 = a^2 \cdot 24 = 216\)",
    r"\(a^2 = \frac{216}{24} = 9\)",
    r"\(a = 3 \therefore b = 17 - 27\)",
    r"\(b = -10\)",
    r"\(\therefore a + b = -7\)"))

at(11)

q(21, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}\) and \(\vec{c}\) be three unit vectors such that \(|\vec{a} - \vec{b}|^2 + |\vec{a} - \vec{c}|^2 = 8\). Then \(|\vec{a} + 2\vec{b}|^2 + |\vec{a} + 2\vec{c}|^2\) is equal to"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(|\vec{a}| = |\vec{b}| = |\vec{c}| = 1\)",
    r"\(|\vec{a} - \vec{b}|^2 + |\vec{a} - \vec{c}|^2 = 8\)",
    r"\(\Rightarrow \vec{a} \cdot \vec{b} + \vec{a} \cdot \vec{c} = -2\)",
    r"Now \(|\vec{a} + 2\vec{b}|^2 + |\vec{a} + 2\vec{c}|^2 = 2|\vec{a}|^2 + 4|\vec{b}|^2 + 4|\vec{c}|^2 + 4(\vec{a} \cdot \vec{b} + \vec{a} \cdot \vec{c}) = 2\)"))

q(22, "Limits and Derivatives",
  p(r"If \(\lim_{x \to 1} \frac{x + x^2 + x^3 + \ldots + x^n - n}{x - 1} = 820\), \((n \in N)\) then the value of n is equal to \(\ldots\)"),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\(\lim_{x \to 1} \frac{x + x^2 + x^3 + \ldots + x^n - n}{x - 1} = 820\ \left(\frac{0}{0}\right)\)",
    r"\(\lim_{x \to 1} \frac{1 + 2x + 3x^2 + \ldots + nx^{n-1}}{1} = 820\)",
    r"\(\Rightarrow 1 + 2 + 3 + \ldots + n = 820\)",
    r"\(\Rightarrow \frac{n(n + 1)}{2} = 820\)",
    r"\(\Rightarrow n^2 + n = 1640\)",
    r"\(\Rightarrow n^2 + n - 1640 = 0\)",
    r"\(\Rightarrow n = 40,\ n \in N\)"))

at(12)

q(23, "Conic Sections",
  p(r"The number of integral values of k for which the line, \(3x + 4y = k\) intersects the circle, \(x^2 + y^2 - 2x - 4y + 4 = 0\) at two distinct points is \(\ldots\)"),
  [],
  {"value": 9, "tolerance": 0},
  p(r"If line cuts circle then \(p \lt r\)",
    r"Centre of circle \((1, 2)\), \(r = 1\)",
    r"\(\left|\frac{3 + 8 - k}{5}\right| \lt 1 \Rightarrow k \in (6, 16)\)",
    r"\(k = 7, 8, 9, 10, 11, 12, 13, 14, 15\)"))

q(24, "Permutations and Combinations",
  p(r"If the letters of the word 'MOTHER' be permuted and all the words so formed (with or without meaning) be listed as in a dictionary, then the position of the word 'MOTHER' is \(\ldots\)"),
  [],
  {"value": 309, "tolerance": 0},
  p(r"M O T H E R",
    r"3 4 6 2 1 5 \(\Rightarrow 2 \cdot 5! + 2 \cdot 4! + 3 \cdot 3! + 2! + 1 = 240 + 48 + 18 + 2 + 1 = 309\)"))

q(25, "Integrals",
  p(r"The integral \(\int_0^2 \big||x - 1| - x\big|\,dx\) is equal to ;"),
  [],
  {"value": 1.5, "tolerance": 0},
  p(r"\(\int_0^2 \big||x - 1| - x\big|\,dx = \int_0^1 |1 - x - x|\,dx + \int_1^2 |x - 1 - x|\,dx\)",
    r"\(= \int_0^{1/2}(1 - 2x)\,dx + \int_{1/2}^1 (2x - 1)\,dx + \int_1^2 dx\)",
    r"\(= \left[x - x^2\right]_0^{1/2} + \left[x^2 - x\right]_{1/2}^1 + \left[x\right]_1^2\)",
    r"\(= \frac{1}{2} - \frac{1}{4} + (1 - 1) - \left(\frac{1}{4} - \frac{1}{2}\right) + 2 - 1 = \frac{1}{4} + \frac{1}{4} + 1 = \frac{3}{2}\)"))

paper.save()
