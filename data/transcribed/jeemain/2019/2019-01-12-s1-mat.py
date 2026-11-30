"""12 Jan 2019 Shift 1, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-12-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(29)

q(1, "Application of Derivatives",
  p(r"The maximum area (in sq. units) of a rectangle having its base on the x-axis and its other two vertices on the parabola, \(y = 12 - x^2\) such that the rectangle lies inside the parabola, is :"),
  opts(r"36", r"\(20\sqrt{2}\)", r"\(18\sqrt{3}\)", r"32"),
  ["D"],
  p(img(1, 29, (185, 530, 590, 780), "the downward parabola y = 12 - x squared with vertex (0, 12); a rectangle ABCD stands on the x-axis with A(-x1, 0), B(x1, 0), C(x1, 12 - x1 squared) and D on the parabola"),
    r"\(AB = 2x_1\)",
    r"\(BC = 12 - x_1^2\)",
    r"Area \(A = 2x_1(12 - x_1^2)\)",
    r"Area \(A = 24x_1 - 2x_1^3\)",
    r"for max & min \(\dfrac{dA}{dx} = 0 \Rightarrow x_1 = 2\)",
    r"\((\text{Area})_{\max} = 2(2)(12 - 4) = 32\)"))

q(2, "Probability",
  p(r"In a random experiment, a fair die is rolled until two fours are obtained in succession. The probability that the experiment will end in the fifth throw of the die is equal to :"),
  opts(r"\(\frac{200}{6^5}\)", r"\(\frac{225}{6^5}\)", r"\(\frac{150}{6^5}\)", r"\(\frac{175}{6^5}\)"),
  ["D"],
  p(r"\(= \dfrac{1 \times 5 \times 5 + 5 \times 1 \times 5 + 5 \times 5 \times 5}{6^5} = \dfrac{125 + 50}{6^5} = \dfrac{175}{6^5}\)",
    r"OR",
    r"\(= \dfrac{1}{6^2}\left(\dfrac{5^3}{6^3} + \dfrac{{}^{2}C_1\,5^2}{6^3}\right) = \dfrac{175}{6^5}\)"))

at(30)

q(3, "Sets",
  p(r"Let \(S = \{1, 2, 3, \ldots, 100\}\). The number of non-empty subsets A of S such that the product of elements in A is even is :"),
  opts(r"\(2^{50} - 1\)", r"\(2^{50}(2^{50} - 1)\)", r"\(2^{100} - 1\)", r"\(2^{50} + 1\)"),
  ["B"],
  p(r"Total \(= 2^{100}\) (includes the null set)",
    r"Subsets with all elements odd \(= 2^{50}\) (includes the null set)",
    r"Required \(= 2^{100} - 2^{50}\)",
    r"\(= 2^{50}(2^{50} - 1)\)"),
  note="The printed working is garbled in places in the PDF; the working is typed as the intended reading (total subsets 2^100, all-odd subsets 2^50, both including the null set).")

q(4, "Complex Numbers and Quadratic Equations",
  p(r"If \(\dfrac{z - \alpha}{z + \alpha}\) \((\alpha \in \mathbb{R})\) is a purely imaginary number and \(|z| = 2\), then a value of \(\alpha\) is :"),
  opts(r"\(\frac{1}{2}\)", r"\(\sqrt{2}\)", r"2", r"1"),
  ["C"],
  p(r"If \(\dfrac{z - \alpha}{z + \alpha}\) is purely imaginary",
    r"then \(\dfrac{z - \alpha}{z + \alpha} + \overline{\left(\dfrac{z - \alpha}{z + \alpha}\right)} = 0\)",
    r"\(\dfrac{z - \alpha}{z + \alpha} + \dfrac{\bar{z} - \alpha}{\bar{z} + \alpha} = 0\)",
    r"\(z\bar{z} + z\alpha - \bar{z}\alpha - \alpha^2 + z\bar{z} - \alpha z + \alpha\bar{z} - \alpha^2 = 0\)",
    r"\(2|z|^2 - 2\alpha^2 = 0\)",
    r"\(|z|^2 = \alpha^2\)",
    r"\(4 = \alpha^2\)",
    r"\(\alpha = \pm 2\)",
    r"According to option \(\alpha = 2\)"))

q(5, "Integrals",
  p(r"Let f and g be continuous functions on \([0, a]\) such that \(f(x) = f(a - x)\) and \(g(x) + g(a - x) = 4\), then \(\displaystyle\int_0^a f(x)\,g(x)\,dx\) is equal to :"),
  opts(r"\(4\displaystyle\int_0^a f(x)\,dx\)", r"\(-3\displaystyle\int_0^a f(x)\,dx\)", r"\(\displaystyle\int_0^a f(x)\,dx\)", r"\(2\displaystyle\int_0^a f(x)\,dx\)"),
  ["D"],
  p(r"\(I = \displaystyle\int_0^a f(x)g(x)\,dx\) ---------- (1)",
    r"\(I = \displaystyle\int_0^a f(a - x)g(a - x)\,dx\)",
    r"\(I = \displaystyle\int_0^a f(x)\{4 - g(x)\}\,dx\)",
    r"\(I = \displaystyle\int_0^a 4f(x)\,dx - \int_0^a f(x)g(x)\,dx\)",
    r"\(I = 4\displaystyle\int_0^a f(x)\,dx - I\)",
    r"\(\Rightarrow 2I = 4\displaystyle\int_0^a f(x)\,dx\)",
    r"\(I = 2\displaystyle\int_0^a f(x)\,dx\)"))

at(31)

q(6, "Vector Algebra",
  p(r"The sum of the distinct real values of \(\mu\), for which the vectors, \(\mu\hat{i} + \hat{j} + \hat{k},\ \hat{i} + \mu\hat{j} + \hat{k},\ \hat{i} + \hat{j} + \mu\hat{k}\) are co-planar, is :"),
  opts(r"2", r"\(-1\)", r"0", r"1"),
  ["B"],
  p(r"\(\begin{vmatrix} \mu & 1 & 1 \\ 1 & \mu & 1 \\ 1 & 1 & \mu \end{vmatrix} = 0\)",
    r"\(\mu(\mu^2 - 1) - 1(\mu - 1) + 1(1 - \mu) = 0\)",
    r"\(\mu^3 - \mu - \mu + 1 + 1 - \mu = 0\)",
    r"\(\mu^3 - 3\mu + 2 = 0\)",
    r"at \(\mu = 1,\ 1 - 3 + 2 = 0\)",
    r"Dividing \(\mu^3 - 3\mu + 2\) by \((\mu - 1)\) gives the quotient \(\mu^2 + \mu - 2\)",
    r"\((\mu - 1)(\mu^2 + \mu - 2) = 0\)",
    r"\((\mu - 1)(\mu - 1)(\mu + 2) = 0\)",
    r"\(\mu = 1, 1\) \(\mu = -2\)",
    r"Sum of distinct roots \(= 1 + (-2) = -1\)"))

q(7, "Binomial Theorem",
  p(r"A ratio of the \(5^{\text{th}}\) term from the beginning to the \(5^{\text{th}}\) term from the end in the binomial expansion of \(\left(2^{1/3} + \dfrac{1}{2(3)^{1/3}}\right)^{10}\) is :"),
  opts(r"\(1 : 2(6)^{1/3}\)", r"\(1 : 4(16)^{1/3}\)", r"\(2(36)^{1/3} : 1\)", r"\(4(36)^{1/3} : 1\)"),
  ["D"],
  p(r"\(\dfrac{(T_5)_{\text{start}}}{(T_5)_{\text{end}}} = \dfrac{{}^{10}C_4(2^{1/3})^4\left(\dfrac{1}{2 \cdot 3^{1/3}}\right)^4}{{}^{10}C_4(2^{1/3})^4\left(\dfrac{1}{2 \cdot 3^{1/3}}\right)^6}\)",
    r"\(= (2^{1/3})^2 \times (2 \cdot 3^{1/3})^2\)",
    r"\(= 2^{2/3 + 2} \cdot 3^{2/3}\)",
    r"\(= 2^{8/3} \cdot 3^{2/3}\)",
    r"\(= (2^8 \cdot 3^2)^{1/3}\)",
    r"\(= (2^2 \cdot 3^2)^{1/3} \cdot 2^2\)",
    r"\(= (36)^{1/3} \cdot 4 : 1\)"))

at(32)

q(8, "Conic Sections",
  p(r"If the vertices of a hyperbola be at \((-2, 0)\) and \((2, 0)\) and one of its foci be at \((-3, 0)\), then which one of the following points does not lie on this hyperbola ?"),
  opts(r"\(\left(6, 5\sqrt{2}\right)\)", r"\(\left(2\sqrt{6}, 5\right)\)", r"\(\left(-6, 2\sqrt{10}\right)\)", r"\(\left(4, \sqrt{15}\right)\)"),
  ["A"],
  p(img(8, 32, (180, 380, 430, 550), "the two branches of a hyperbola opening left and right, with vertices (-2, 0) and (2, 0) on the x-axis and the y-axis through the centre O"),
    r"\(2a = 4\)",
    r"\(a = 2\)",
    r"\(\pm ae = \pm 3\)",
    r"\(ae = 3\)",
    r"\(2e = 3\)",
    r"\(e = \dfrac{3}{2}\)",
    r"\(b^2 = a^2(e^2 - 1)\)",
    r"\(b^2 = 4\left(\dfrac{9}{4} - 1\right) = 4\left(\dfrac{5}{4}\right)\)",
    r"Eq. of hyperbola",
    r"\(\dfrac{x^2}{4} - \dfrac{y^2}{5} = 1\)",
    r"\(\left(6, 5\sqrt{2}\right)\) does not satisfy the curve."))

q(9, "Statistics",
  p(r"If the sum of the deviations of 50 observations from 30 is 50, then the mean of these observations is :"),
  opts(r"31", r"50", r"51", r"30"),
  ["A"],
  p(r"By the given condition",
    r"\(\displaystyle\sum_{i=1}^{50}(x_i - 30) = 50\)",
    r"\(\displaystyle\sum_{i=1}^{50} x_i = 1500 + 50\)",
    r"\((\bar{x}) = \dfrac{1550}{50} = 31\)"))

at(33)

q(10, "Sequences and Series",
  p(r"Let \(S_k = \dfrac{1 + 2 + 3 + \ldots + k}{k}\). If \(S_1^2 + S_2^2 + \ldots + S_{10}^2 = \dfrac{5}{12}A\), then A is equal to :"),
  opts(r"283", r"156", r"301", r"303"),
  ["D"],
  p(r"\(S_k = \dfrac{k(k + 1)}{2k} = \left(\dfrac{k + 1}{2}\right)\)",
    r"\(s_1^2 + s_2^2 + \ldots + s_{10}^2 = \displaystyle\sum_{k=1}^{10}\dfrac{1}{4}(k + 1)^2\)",
    r"\(= \dfrac{1}{4}\left\{2^2 + 3^2 + \ldots + (11)^2\right\}\)",
    r"\(= \dfrac{1}{4}\left[(1^2 + 2^2 + \ldots + 11^2) - 1^2\right] = \dfrac{505}{4} = \dfrac{5}{12}A\)",
    r"\(\Rightarrow A = 303\)"))

q(11, "Conic Sections",
  p(r"If a variable line, \(3x + 4y - \lambda = 0\) is such that the two circles \(x^2 + y^2 - 2x - 2y + 1 = 0\) and \(x^2 + y^2 - 18x - 2y + 78 = 0\) are on its opposite sides, then the set of all values of \(\lambda\) is the interval :"),
  opts(r"\((23, 31)\)", r"\((2, 17)\)", r"\([13, 23]\)", r"\([12, 21]\)"),
  ["D"],
  p(r"Centres of the circles are on opposite sides of the line",
    r"\((3 + 4 - \lambda)\cdot(27 + 4 - \lambda) \lt 0\)",
    r"\((\lambda - 7)(\lambda - 31) \lt 0\)",
    r"\(\lambda \in (7, 31)\)",
    r"distance from \(S_1\)",
    r"\(\left|\dfrac{3 + 4 - \lambda}{5}\right| \geq 1\)",
    r"\(\lambda \in (-\infty, 2] \cup [12, \infty)\)",
    r"Distance from \(S_2\)",
    r"\(\left|\dfrac{27 + 4 - \lambda}{5}\right| \geq 2\)",
    r"\(\lambda \in (-\infty, 21] \cup [41, \infty)\)",
    r"So, \(\lambda \in [12, 21]\)"))

q(12, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation, \(x\dfrac{dy}{dx} + y = x\log_e x,\ (x > 1)\). If \(2y(2) = \log_e 4 - 1\), then \(y(e)\) is equal to :"),
  opts(r"\(-\frac{e}{2}\)", r"\(-\frac{e^2}{2}\)", r"\(\frac{e^2}{4}\)", r"\(\frac{e}{4}\)"),
  ["D"],
  p(r"\(xy = \displaystyle\int \ln x \cdot x\,dx + C\)",
    r"\(xy = \ln x \cdot \dfrac{x^2}{2} - \displaystyle\int \dfrac{1}{x}\cdot\dfrac{x^2}{2}\,dx + C\)",
    r"\(= \ln x \cdot \dfrac{x^2}{2} - \dfrac{1}{2}\cdot\dfrac{x^2}{2} + C\)",
    r"\(xy = \ln x \cdot \dfrac{x^2}{2} - \dfrac{x^2}{4} + C\)",
    r"at \(x = 2,\quad y = \dfrac{\ln 4 - 1}{2}\)",
    r"\(2\,\dfrac{(\ln 4 - 1)}{2} = \ln 2 \times \dfrac{4}{2} - \dfrac{1}{4} \times 4 + C\)",
    r"\(\ln 4 - 1 = 2\ln 2 - 1 + C\)",
    r"\(\ln 4 - 1 = \ln 4 - 1 + C\)",
    r"\(xy = \ln x \cdot \dfrac{x^2}{2} - \dfrac{x^2}{4}\)",
    r"\(ey = \dfrac{e^2}{2} - \dfrac{e^2}{4}\)",
    r"\(y = \dfrac{e}{2} - \dfrac{e}{4}\)",
    r"\(y = \dfrac{e}{4}\)"))

at(34)

q(13, "Inverse Trigonometric Functions",
  p(r"Considering only the principal values of inverse functions, the set \(A = \left\lbrace x \geq 0 : \tan^{-1}(2x) + \tan^{-1}(3x) = \dfrac{\pi}{4}\right\rbrace\)"),
  opts(r"contains two elements", r"contains more than two elements", r"is an empty set", r"is a singleton"),
  ["D"],
  p(r"\(\tan^{-1}\left(\dfrac{2x + 3x}{1 - 6x^2}\right) = \dfrac{\pi}{4}\)",
    r"\(\dfrac{5x}{1 - 6x^2} = 1\)",
    r"\(5x = 1 - 6x^2\)",
    r"\(6x^2 + 5x - 1 = 0\)",
    r"\(6x^2 + 6x - x - 1 = 0\)",
    r"\(6x(x + 1) - 1(x + 1) = 0\)",
    r"\((x + 1)(6x - 1) = 0\)",
    r"\(x = -1, \dfrac{1}{6}\)",
    r"\(x \geq 0\) hence \(x = \dfrac{1}{6}\)"))

q(14, "Sequences and Series",
  p(r"The product of three consecutive terms of a G.P. is 512. If 4 is added to each of the first and the second of these terms, the three terms now form an A.P. Then the sum of the original three terms of the given G.P. is :"),
  opts(r"36", r"28", r"32", r"24"),
  ["B"],
  p(r"\(\dfrac{a}{r},\ a,\ ar\)",
    r"\(\dfrac{a}{r} \times a \times ar = 512\)",
    r"\(a = 8\)",
    r"\(\dfrac{a}{r} + 4,\ a + 4,\ ar\)",
    r"\(2(a + 4) = \left(\dfrac{a}{r} + 4\right) + ar\)",
    r"\(2(12) = \left(\dfrac{8}{r} + 4 + 8r\right)\)",
    r"\(20 = \dfrac{8}{r} + 8r\)",
    r"\(5 = \dfrac{2}{r} + 2r\)",
    r"\(5 = \dfrac{2 + 2r^2}{r}\)",
    r"\(5r = 2 + 2r^2\)",
    r"\(2r^2 - 5r + 2 = 0\)",
    r"\(2r^2 - 4r - r + 2 = 0\)",
    r"\(2r(r - 2) - (r - 2) = 0\)",
    r"\(r = 2\) \(\quad r = \dfrac{1}{2}\)",
    r"So terms will be 4, 8, 16"))

at(35)

q(15, "Continuity and Differentiability",
  p(r"For \(x > 1\), if \((2x)^{2y} = 4e^{2x - 2y}\), then \((1 + \log_e 2x)^2\dfrac{dy}{dx}\) is equal to :"),
  opts(r"\(\frac{x\log_e 2x - \log_e 2}{x}\)", r"\(\log_e 2x\)", r"\(x\log_e 2x\)", r"\(\frac{x\log_e 2x + \log_e 2}{x}\)"),
  ["A"],
  p(r"\(x > 1\)",
    r"taking log on both sides",
    r"\(2y\ln 2x = \ln 4 + 2x - 2y\)",
    r"\(y = \dfrac{x + \log 2}{1 + \log 2x}\)",
    r"\(y^1 = \dfrac{(1 + \ln 2x) - (x + \ln 2)\dfrac{1}{x}}{(1 + \ln 2x)^2}\)",
    r"\(y^1(1 + \ln 2x)^2 = \left(\dfrac{x\ln 2x - \ln 2}{x}\right)\)"))

q(16, "Three Dimensional Geometry",
  p(r"The perpendicular distance from the origin to the plane containing the two lines, \(\dfrac{x + 2}{3} = \dfrac{y - 2}{5} = \dfrac{z + 5}{7}\) and \(\dfrac{x - 1}{1} = \dfrac{y - 4}{4} = \dfrac{z + 4}{7}\), is :"),
  opts(r"\(6\sqrt{11}\)", r"\(\frac{11}{\sqrt{6}}\)", r"11", r"\(11\sqrt{6}\)"),
  ["B"],
  p(r"normal vector of plane is",
    r"\(\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 5 & 7 \\ 1 & 4 & 7 \end{vmatrix}\)",
    r"\(= \hat{i}(35 - 28) - \hat{j}(21 - 7) + \hat{k}(12 - 5)\)",
    r"\(= 7\hat{i} - 14\hat{j} + 7\hat{k}\)",
    r"\(= 7(\hat{i} - 2\hat{j} + \hat{k})\)",
    r"Now, equation of plane",
    r"\(7(x + 2) - 14(y - 2) + 7(z + 5) = 0\)",
    r"\(x - 2y + z + 11 = 0\)",
    r"\(\dfrac{x - 2y + z}{\sqrt{6}} = \dfrac{-11}{\sqrt{6}}\)",
    r"Perpendicular distance from origin is \(\dfrac{11}{\sqrt{6}}\)"))

at(36)

q(17, "Straight Lines",
  p(r"If the straight line, \(2x - 3y + 17 = 0\) is perpendicular to the line passing through the points \((7, 17)\) and \((15, \beta)\), then \(\beta\) equals :"),
  opts(r"\(\frac{35}{3}\)", r"\(-5\)", r"\(-\frac{35}{3}\)", r"5"),
  ["D"],
  p(r"\(\therefore\ m_1 m_2 = -1\)",
    r"\(\left(\dfrac{17 - \beta}{-8}\right) \times \left(\dfrac{2}{3}\right) = -1\)",
    r"\(\beta = 5\)"))

q(18, "Sets",
  p(r"The Boolean expression \(((p \wedge q) \vee (p \vee \sim q)) \wedge (\sim p \wedge \sim q)\) is equivalent to :"),
  opts(r"\(p \wedge q\)", r"\(p \wedge (\sim q)\)", r"\(p \vee (\sim q)\)", r"\((\sim p) \wedge (\sim q)\)"),
  ["D"],
  p(r"Check by truth table",
    r"<table><tr><td>\(p\)</td><td>\(\sim p\)</td><td>\(q\)</td><td>\(\sim q\)</td><td>\((p \wedge q)\)</td><td>\((p \vee \sim q)\)</td><td>\((\sim p \wedge \sim q)\)</td><td>\([(p \wedge q) \vee (p \vee \sim q)]\)</td><td>\([(p \wedge q) \vee (p \vee \sim q)] \wedge [(\sim p \wedge \sim q)]\)</td></tr>"
    r"<tr><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>F</td></tr>"
    r"<tr><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td></tr>"
    r"<tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td><td>F</td><td>F</td></tr>"
    r"<tr><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td></tr></table>"))

at(37)

q(19, "Application of Integrals",
  p(r"The area (in sq. units) of the region bounded by the parabola, \(y = x^2 + 2\) and the lines, \(y = x + 1,\ x = 0\) and \(x = 3\), is"),
  opts(r"\(\frac{15}{4}\)", r"\(\frac{15}{2}\)", r"\(\frac{21}{2}\)", r"\(\frac{17}{4}\)"),
  ["B"],
  p(r"\((y - 2) = x^2\) & \(y = x + 1\)",
    img(19, 37, (185, 243, 690, 560), "the upward parabola y = x squared + 2 and the straight line y = x + 1 with the region between them, from x = 0 to the dashed vertical line x = 3, shaded", level=225),
    r"\(\displaystyle\int_0^3 ((x^2 + 2) - (x + 1))\,dx\)",
    r"\(= \displaystyle\int_0^3 (x^2 - x + 1)\,dx\)",
    r"\(= \left.\dfrac{x^3}{3} - \dfrac{x^2}{2} + x\right|_0^3\)",
    r"\(= \dfrac{9}{2} + 3\)",
    r"\(= \dfrac{15}{2}\)"))

q(20, "Conic Sections",
  p(r"Let \(C_1\) and \(C_2\) be the centres of the circles \(x^2 + y^2 - 2x - 2y - 2 = 0\) and \(x^2 + y^2 - 6x - 6y + 14 = 0\) respectively. If P and Q are the points of intersection of these circles, then the area (in sq. units) of the quadrilateral \(PC_1QC_2\) is:"),
  opts(r"4", r"6", r"9", r"8"),
  ["A"],
  p(img(20, 37, (185, 1070, 505, 1270), "two intersecting circles with centres C1(1, 1) and C2(3, 3) meeting at P (top) and Q (bottom); the quadrilateral P C1 Q C2 has all four sides marked 2, and m is the midpoint of PQ on C1C2"),
    r"Equation of PQ",
    r"\((x - 1)^2 - (x - 3)^2 + (y - 1)^2 - (y - 3)^2 = 0\)",
    r"\((x - 1 - x + 3)(x - 1 + x - 3) + (y - 1 - y + 3)(y - 1 + y - 3) = 0\)",
    r"\((2)(2x - 4) + (2)(2y - 4) = 0\)",
    r"\(2x - 4 + 2y - 4 = 0\)",
    r"\(x + y - 4 = 0\)",
    r"\(PM = \dfrac{|1 + 1 - 4|}{\sqrt{2}} = \dfrac{(-2)}{\sqrt{2}} = \sqrt{2}\)",
    r"\(PM = \sqrt{4 - 2} = \sqrt{2}\)",
    r"\(PQ = 2\sqrt{2}\)",
    r"Area of \(PC_1QC_2 = 4\)"))

at(38)

q(21, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to \pi/4}\dfrac{\cot^3 x - \tan x}{\cos\left(x + \frac{\pi}{4}\right)}\) is :"),
  opts(r"\(8\sqrt{2}\)", r"4", r"\(4\sqrt{2}\)", r"8"),
  ["D"],
  p(r"\(\displaystyle\lim_{x \to \frac{\pi}{4}}\dfrac{\dfrac{\cos^3 x}{\sin^3 x} - \dfrac{\sin x}{\cos x}}{\cos\left(x + \frac{\pi}{4}\right)} = \lim_{x \to \frac{\pi}{4}}\dfrac{\cos^4 x - \sin^4 x}{\sin^3 x\cos x\cos\left(x + \frac{\pi}{4}\right)}\)",
    r"\(\displaystyle\lim_{x \to \frac{\pi}{4}}\dfrac{(\cos^2 x - \sin^2 x)}{\sin^3 x\cos x\cos\left(x + \frac{\pi}{4}\right)}\)",
    r"\(\displaystyle\lim_{x \to \frac{\pi}{4}}\dfrac{\cos 2x}{\sin^3 x \cdot \cos x \cdot \cos\left(x + \frac{\pi}{4}\right)}\)",
    r"\(\displaystyle\lim_{h \to 0}\dfrac{\cos 2\left(\frac{\pi}{4} + h\right)}{\left(\dfrac{1}{\sqrt{2}}\right)^3 \cdot \dfrac{1}{\sqrt{2}}\cos\left(\frac{\pi}{4} + h + \frac{\pi}{4}\right)}\)",
    r"\(\displaystyle\lim_{h \to 0}\dfrac{\cos\left(\frac{\pi}{2} + 2h\right) \times 2\sqrt{2} \cdot \sqrt{2}}{-\sin h}\)",
    r"\(\displaystyle\lim_{h \to 0}\dfrac{-\sin 2h}{-\sin h \times 2h} \times h \times 2\)",
    r"\(= 8\)"))

q(22, "Three Dimensional Geometry",
  p(r"A tetrahedron has vertices \(P(1, 2, 1),\ Q(2, 1, 3),\ R(-1, 1, 2)\) and \(O(0, 0, 0)\). The angle between the faces OPQ and PQR is :"),
  opts(r"\(\cos^{-1}\left(\frac{17}{31}\right)\)", r"\(\cos^{-1}\left(\frac{9}{35}\right)\)", r"\(\cos^{-1}\left(\frac{19}{35}\right)\)", r"\(\cos^{-1}\left(\frac{7}{31}\right)\)"),
  ["C"],
  p(img(22, 39, (180, 130, 640, 470), "a sketch of the tetrahedron with O(0, 0, 0) at the top, P(1, 2, 1) on the left, R(-1, 1, 2) on the right and Q(2, 1, 3) at the bottom, with the edges drawn"),
    r"\(\overrightarrow{PQ} \times \overrightarrow{PR} = (\hat{i} - \hat{j} + 2\hat{k}) \times (-2\hat{i} - \hat{j} + \hat{k})\)",
    r"\(= \hat{i} - 5\hat{j} - 3\hat{k}\)",
    r"\(\cos\theta = \dfrac{5 + 5 + 9}{\left(\sqrt{25 + 9 + 1}\right)^2} = \dfrac{19}{35}\)"))

at(39)

q(23, "Continuity and Differentiability",
  p(r"Let S be the set of all points in \((-\pi, \pi)\) at which the function, \(f(x) = \min\{\sin x, \cos x\}\) is not differentiable. Then S is a subset of which of the following ?"),
  opts(r"\(\left\{-\frac{\pi}{2}, -\frac{\pi}{4}, \frac{\pi}{4}, \frac{\pi}{2}\right\}\)", r"\(\left\{-\frac{3\pi}{4}, -\frac{\pi}{2}, \frac{\pi}{2}, \frac{3\pi}{4}\right\}\)",
       r"\(\left\{-\frac{\pi}{4}, 0, \frac{\pi}{4}\right\}\)", r"\(\left\{-\frac{3\pi}{4}, -\frac{\pi}{4}, \frac{3\pi}{4}, \frac{\pi}{4}\right\}\)"),
  ["D"],
  p(img(23, 39, (180, 895, 680, 1120), "graphs of sin x and cos x on (-pi, pi) crossing at x = -3pi/4 and x = pi/4, with the lower of the two curves (the graph of min{sin x, cos x}) drawn thick"),
    r"non diff. at \(x = \pi/4\)",
    r"on \(x = -3\pi/4\)"))

q(24, "Integrals",
  p(r"The integral \(\displaystyle\int \cos(\log_e x)\,dx\) is equal to : (where C is a constant of integration)"),
  opts(r"\(\frac{x}{2}\left[\sin(\log_e x) - \cos(\log_e x)\right] + C\)", r"\(x\left[\cos(\log_e x) + \sin(\log_e x)\right] + C\)",
       r"\(\frac{x}{2}\left[\cos(\log_e x) + \sin(\log_e x)\right] + C\)", r"\(x\left[\cos(\log_e x) - \sin(\log_e x)\right] + C\)"),
  ["C"],
  p(r"\(I = x\cos(\ln x) + \displaystyle\int x \cdot \sin(\ln x)\dfrac{dx}{x}\)",
    r"\(I = x\cos(\ln x) + x\sin(\ln x) - \displaystyle\int \cos\ln x\,dx\)",
    r"\(2I = x\cos(\ln x) + x\sin(\ln x)\)",
    r"\(I = \dfrac{x}{2}(\cos(\ln x) + \sin(\ln x)) + c\)"))

at(40)

q(25, "Trigonometric Functions",
  p(r"The maximum value of \(3\cos\theta + 5\sin\left(\theta - \dfrac{\pi}{6}\right)\) for any real value of \(\theta\) is :"),
  opts(r"\(\sqrt{34}\)", r"\(\sqrt{31}\)", r"\(\sqrt{19}\)", r"\(\frac{\sqrt{79}}{2}\)"),
  ["C"],
  p(r"\(f(\theta) = 3\cos\theta + 5\left[\sin\theta\cos\dfrac{\pi}{6} - \cos\theta\sin\dfrac{\pi}{6}\right]\)",
    r"\(f(\theta) = 3\cos\theta + 5\left[\sin\theta \cdot \dfrac{\sqrt{3}}{2} - \cos\theta \times \dfrac{1}{2}\right]\)",
    r"\(f(\theta) = \left(3 - \dfrac{5}{2}\right)\cos\theta + \dfrac{5\sqrt{3}}{2}\sin\theta\)",
    r"\(f(\theta) = \dfrac{1}{2}\cos\theta + \dfrac{5\sqrt{3}}{2}\sin\theta\)",
    r"maximum \(= \sqrt{\dfrac{1}{4} + \dfrac{25 \times 3}{4}} = \sqrt{\dfrac{76}{4}} = \sqrt{19}\)"))

q(26, "Determinants",
  p(r"An ordered pair \((\alpha, \beta)\) for which the system of linear equations",
    r"\((1 + \alpha)x + \beta y + z = 2\)",
    r"\(\alpha x + (1 + \beta)y + z = 3\)",
    r"\(\alpha x + \beta y + 2z = 2\)",
    r"has a unique solution, is :"),
  opts(r"\((-3, 1)\)", r"\((1, -3)\)", r"\((-4, 2)\)", r"\((2, 4)\)"),
  ["D"],
  p(r"An ordered pair \((\alpha, \beta)\)",
    r"\((1 + \alpha)x + \beta y + z = 2\)",
    r"\(\alpha x + (1 + \beta)y + z = 3\)",
    r"\(\alpha x + \beta y + 2z = 2\)",
    r"has unique solution if \(\Delta \neq 0\)",
    r"\(\begin{vmatrix} 1 + \alpha & \beta & 1 \\ \alpha & 1 + \beta & 1 \\ \alpha & \beta & 2 \end{vmatrix} \neq 0\)",
    r"\(\Rightarrow \alpha + \beta \neq -2\)",
    r"option (4) is correct."))

at(41)

q(27, "Matrices",
  p(r"Let \(P = \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 9 & 3 & 1 \end{bmatrix}\) and \(Q = [q_{ij}]\) be two \(3 \times 3\) matrices such that \(Q - P^5 = I_3\). Then \(\dfrac{q_{21} + q_{31}}{q_{32}}\) is equal to :"),
  opts(r"15", r"9", r"135", r"10"),
  ["D"],
  p(r"\(P^2 = \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 9 & 3 & 1 \end{bmatrix} \cdot \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 9 & 3 & 1 \end{bmatrix}\)",
    r"\(P^2 = \begin{bmatrix} 1 & 0 & 0 \\ 6 & 1 & 0 \\ 27 & 3 & 1 \end{bmatrix}\)",
    r"Similarly \(P^5 = \begin{bmatrix} 1 & 0 & 0 \\ 15 & 1 & 0 \\ 135 & 15 & 1 \end{bmatrix}\)",
    r"\(a_{21} = 15,\ a_{31} = 135,\ a_{32} = 15\)",
    r"So, \(\dfrac{15 + 135}{15} = 10\)"))

q(28, "Complex Numbers and Quadratic Equations",
  p(r"If \(\lambda\) be the ratio of the roots of the quadratic equation in x, \(3m^2x^2 + m(m - 4)x + 2 = 0\), then the least value of m for which \(\lambda + \dfrac{1}{\lambda} = 1\), is"),
  opts(r"\(-2 + \sqrt{2}\)", r"\(4 - 3\sqrt{2}\)", r"\(2 - \sqrt{3}\)", r"\(4 - 2\sqrt{3}\)"),
  ["B"],
  p(r"\(3m^2x^2 + m(m - 4)x + 2 = 0\)",
    r"\(\lambda + \dfrac{1}{\lambda} = 1\) (\(\lambda\) is ratio of roots \(= \alpha/\beta\))",
    r"\(\dfrac{\alpha}{\beta} + \dfrac{\beta}{\alpha} = 1\)",
    r"\(\alpha^2 + \beta^2 = \alpha\beta\)",
    r"\((\alpha + \beta)^2 = 3\alpha\beta\)",
    r"\(\left(-\dfrac{m(m - 4)}{3m^2}\right)^2 = \dfrac{3 \times 2}{3m^2}\)",
    r"\(\dfrac{(m - 4)^2}{9m^2} = \dfrac{6}{3m}\)",
    r"\((m - 4)^2 = 18\)",
    r"\(m = 4 \pm \sqrt{8}\)",
    r"\(= 4 \pm 3\sqrt{2}\)"))

at(42)

q(29, "Application of Derivatives",
  p(r"Let \(P(4, -4)\) and \(Q(9, 6)\) be two points on the parabola, \(y^2 = 4x\) and let X be any point on the arc POQ of this parabola, where O is the vertex of this parabola, such that the area of \(\Delta PXQ\) is maximum. Then this maximum area (in sq. units) is :"),
  opts(r"\(\frac{625}{4}\)", r"\(\frac{125}{4}\)", r"\(\frac{75}{2}\)", r"\(\frac{125}{2}\)"),
  ["B"],
  p(r"(Area) \(= \dfrac{1}{2}\begin{vmatrix} 4 & -4 & 1 \\ 9 & 6 & 1 \\ t^2 & 2t & 1 \end{vmatrix}\)",
    r"\(= \dfrac{1}{2}\left[4(6 - 2t) + 4(9 - t^2) + 1(18t - 6t^2)\right]\)",
    r"\(A = \dfrac{1}{2}\left[24 - 8t + 36 - 4t^2 + 18t - 6t^2\right]\)",
    r"\(= \dfrac{1}{2}\left[-10t^2 + 10t + 60\right]\)",
    r"\(= \left[-5t^2 + 5t + 30\right]\)",
    r"for maximum & minimum \(\dfrac{dA}{dt} = -10t + 5 = 0\)",
    r"\(10t = 5\)",
    r"\(t = \dfrac{1}{2}\)",
    r"\(A = \left|\left(-5 \times \dfrac{1}{4} + \dfrac{5}{2} + 30\right)\right|\)",
    r"\(= \left|\left(-\dfrac{5}{4} + \dfrac{5}{2} + 30\right)\right|\)",
    r"\(= \dfrac{5}{4} + 30 = \left(\dfrac{125}{4}\right)\)"))

q(30, "Permutations and Combinations",
  p(r"Consider three boxes, each containing, 10 balls labelled 1, 2, \(\ldots\), 10. Suppose one ball is randomly drawn from each of the boxes. Denote by \(n_i\), the label of the ball drawn from the \(i^{\text{th}}\) box, \((i = 1, 2, 3)\). Then, the number of ways in which the balls can be chosen such that \(n_1 \lt n_2 \lt n_3\) is :"),
  opts(r"164", r"240", r"82", r"120"),
  ["D"],
  p(r"Total case",
    r"\((1 + 2 + \ldots + 8) + (1 + 2 + \ldots + 7) + (1 + 2 + \ldots + 6) + (1 + 2 + \ldots + 5) + (1 + 2 + \ldots + 4) + (1 + 2 + 3) + (1 + 2) + 1\)",
    r"\(= 36 + 28 + 21 + 15 + 10 + 6 + 3 + 1\)",
    r"\(= 120\)"))

paper.save()
