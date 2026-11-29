"""29 Jun 2022 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-29-s1-mat")
q, img, at = paper.q, paper.img, paper.at

NTA_ONLY = "NTA answer as quoted by Resonance (Resonance's own answer is not printed)"

at(2)

q(1, "Probability",
  p(r"The probability that a randomly chosen \(2 \times 2\) matrix with all the entries from the set of first 10 primes, is singular, is equal to:"),
  opts(r"\(\frac{133}{10^4}\)", r"\(\frac{18}{10^3}\)", r"\(\frac{19}{10^3}\)", r"\(\frac{271}{10^4}\)"),
  ["C"],
  p(r"Let \(A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}\) where a, b, c, d are prime.",
    r"Total number of matrices A formed \(= 10^4\)",
    "Let S be a matrix from set of matrices A such that S is singular.",
    r"For singular matrix \(|S| = ad - bc = 0 \Rightarrow ad = bc\)",
    r"Case I \(a \ne d\)",
    r"then number of matrices \(= (10 \times 9) \times 2! = 180\)",
    r"Case II \(a = d\)",
    r"then number of matrices \(= 10 \times 1 = 10\)",
    r"So required probability \(= \frac{10 \times 9 \times 2! + 10}{10^4} = \frac{19}{1000} = 0.019\)"))

q(2, "Differential Equations",
  p(r"Let the solution curve of the differential equation \(x\frac{dy}{dx} - y = \sqrt{y^2 + 16x^2}\), \(y(1) = 3\) be \(y = y(x)\). Then \(y(2)\) is equal to :"),
  opts("15", "11", "13", "17"),
  ["A"],
  p(r"\(\frac{dy}{dx} = \frac{y + \sqrt{y^2 + 16x^2}}{x}\)",
    r"Let \(y = vx\)",
    r"\(\frac{dy}{dx} = v + x\frac{dv}{dx}\)",
    r"\(v + x\frac{dv}{dx} = \frac{vx + \sqrt{v^2x^2 + 16x^2}}{x} = v + \sqrt{v^2 + 16}\)",
    r"\(\int \frac{dv}{\sqrt{v^2 + 16}} = \int \frac{dx}{x}\)",
    r"\(\ln\left|v + \sqrt{v^2 + 16}\right| = \ln x + \ln c\)",
    r"\(\frac{y}{x} + \frac{\sqrt{y^2 + 16x^2}}{x} = cx\)",
    r"\(y + \sqrt{y^2 + 16x^2} = cx^2\)",
    r"\(y(1) = 3 \Rightarrow c = 8\)",
    r"at \(x = 2\), \(y + \sqrt{y^2 + 64} = 32\)",
    r"\(y^2 + 64 = (32 - y)^2\)",
    r"\(64(1 + y) = 32 \times 32\)",
    r"\(y = 15\)"))

at(3)

q(3, "Three Dimensional Geometry",
  p(r"If the mirror image of the point \((2, 4, 7)\) in the plane \(3x - y + 4z = 2\) is \((a, b, c)\), then \(2a + b + 2c\) is equal to :"),
  opts("54", "50", "-6", "-42"),
  ["C"],
  p(r"The equation of plane is \(3x - y + 4z = 2\)",
    r"the mirror image of point \((2, 4, 7)\) in given plane is \((a, b, c)\) then",
    r"\(\frac{a - 2}{3} = \frac{b - 4}{-1} = \frac{c - 7}{4} = -\frac{2(6 - 4 + 28 - 2)}{(9 + 1 + 16)}\)",
    r"\(\frac{a - 2}{3} = \frac{b - 4}{-1} = \frac{c - 7}{4} = -\frac{28}{13}\)",
    r"\(\frac{a - 2}{3} = -\frac{28}{13} \Rightarrow a = \frac{-28 \times 3}{13} + 2 = \frac{-58}{13}\)",
    r"\(\frac{b - 4}{-1} = \frac{-28}{13} \Rightarrow b = \frac{28}{13} + 4 = \frac{80}{13}\)",
    r"\(\frac{c - 7}{4} = \frac{-28}{13} \Rightarrow c = \frac{-28 \times 4}{13} + 7 = -\frac{21}{13}\)",
    r"the mirror image of point \((2, 4, 7)\) in given plane is \(\left(-\frac{58}{13}, \frac{80}{13}, -\frac{21}{13}\right)\)",
    r"Hence the value of \((2a + b + 2c) = \frac{-116 + 80 - 42}{13} = -\frac{78}{13} = -6\)"))

at(4)

q(4, "Continuity and Differentiability",
  p(r"Let \(f : \mathbf{R} \to \mathbf{R}\) be a function defined by :",
    r"\(f(x) = \begin{cases} \max_{t \le x}\{t^3 - 3t\} & ; \ x \le 2 \\ x^2 + 2x - 6 & ; \ 2 \lt x \lt 3 \\ [x - 3] + 9 & ; \ 3 \le x \le 5 \\ 2x + 1 & ; \ x \gt 5 \end{cases}\)",
    r"where \([t]\) is the greatest integer less than or equal to t. Let m be the number of points where f is not differentiable and \(I = \int_{-2}^{2} f(x)\,dx\). Then the ordered pair \((m, I)\) is equal to :"),
  opts(r"\(\left(3, \frac{27}{4}\right)\)", r"\(\left(3, \frac{23}{4}\right)\)", r"\(\left(4, \frac{27}{4}\right)\)", r"\(\left(4, \frac{23}{4}\right)\)"),
  ["C"],
  None)

q(5, "Vector Algebra",
  p(r"Let \(\vec{a} = \alpha\hat{i} + 3\hat{j} - \hat{k}\), \(\vec{b} = 3\hat{i} - \beta\hat{j} + 4\hat{k}\) and \(\vec{c} = \hat{i} + 2\hat{j} - 2\hat{k}\) where \(\alpha, \beta \in \mathbf{R}\), be three vectors. If the projection of \(\vec{a}\) on \(\vec{c}\) is \(\frac{10}{3}\) and \(\vec{b} \times \vec{c} = -6\hat{i} + 10\hat{j} + 7\hat{k}\), then the value of \(\alpha + \beta\) is equal to :"),
  opts("3", "4", "5", "6"),
  ["A"],
  None)

q(6, "Application of Integrals",
  p(r"The area enclosed by \(y^2 = 8x\) and \(y = \sqrt{2}\,x\) that lies outside the triangle formed by \(y = \sqrt{2}\,x\), \(x = 1\), \(y = 2\sqrt{2}\), is equal to :"),
  opts(r"\(\frac{16\sqrt{2}}{6}\)", r"\(\frac{11\sqrt{2}}{6}\)", r"\(\frac{13\sqrt{2}}{6}\)", r"\(\frac{5\sqrt{2}}{6}\)"),
  ["C"],
  p(img(6, 5, (318, 140, 620, 410), "Parabola y^2 = 8x and line y = sqrt(2) x meeting at the origin and at A(4, 4 sqrt(2)); the vertical line x = 1 and horizontal line y = 2 sqrt(2) form a triangle BCD with B(1, 2 sqrt(2)), C(1, sqrt(2)) and D(2, 2 sqrt(2)), shaded"),
    r"area of \(\Delta BCD = \frac{1}{2}(\sqrt{2})(1) = \frac{1}{\sqrt{2}}\)",
    r"area between curves \(= \int_0^4 (2\sqrt{2}x^{1/2} - \sqrt{2}x)dx\)",
    r"\(= \left(\frac{2\sqrt{2}x^{3/2}}{\frac{3}{2}} - \frac{x^2}{\sqrt{2}}\right)\Big|_0^4 = \left(\frac{4}{3}\sqrt{2}x^{3/2} - \frac{1}{\sqrt{2}}x^2\right)\Big|_0^4\)",
    r"\(= \frac{32\sqrt{2}}{3} - 8\sqrt{2} = \frac{8\sqrt{2}}{3}\)",
    r"Required area \(= \left(\frac{8\sqrt{2}}{3} - \frac{1}{\sqrt{2}}\right) = \left(\frac{8\sqrt{2}}{3} - \frac{\sqrt{2}}{2}\right) = \frac{13\sqrt{2}}{6}\)"))

at(5)

q(7, "Determinants",
  p(r"If the system of linear equations", r"\(2x + y - z = 7\)", r"\(x - 3y + 2z = 1\)", r"\(x + 4y + \delta z = k\), where \(\delta, k \in \mathbf{R}\)",
    r"has infinitely many solutions, then \(\delta + k\) is equal to :"),
  opts("-3", "3", "6", "9"),
  ["B"],
  None)

q(8, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha\) and \(\beta\) be the roots of the equation \(x^2 + (2i - 1) = 0\). Then, the value of \(|\alpha^8 + \beta^8|\) is equal to :"),
  opts("50", "250", "1250", "1500"),
  ["A"],
  p(r"\(x^2 + (2i - 1) = 0\) has roots \(\alpha, \beta\)",
    r"\(\Rightarrow \alpha^2 = 1 - 2i\) and \(\beta^2 = 1 - 2i\)",
    r"\(\Rightarrow \alpha^2 = \beta^2 = 1 - 2i\)",
    r"\(\Rightarrow \alpha^8 = \beta^8\)",
    r"Hence \(|\alpha^8 + \beta^8| = 2|\alpha^2|^4 = 2\left(\sqrt{1 + 4}\right)^4 = 50\)"))

at(6)

q(9, "Sets",
  p(r"Let \(\Delta \in \{\wedge, \vee, \Rightarrow, \Leftrightarrow\}\) be such that \((p \wedge q)\ \Delta\ ((p \vee q) \Rightarrow q)\) is a tautology. Then \(\Delta\) is equal to :"),
  opts(r"\(\wedge\)", r"\(\vee\)", r"\(\Rightarrow\)", r"\(\Leftrightarrow\)"),
  ["C"],
  p(r"Truth table of \(p \wedge q\) and \((p \vee q) \Rightarrow q\):",
    r"p = T, q = T: \(p \wedge q\) = T, \((p \vee q) \Rightarrow q\) = T",
    r"p = T, q = F: \(p \wedge q\) = F, \((p \vee q) \Rightarrow q\) = F",
    r"p = F, q = T: \(p \wedge q\) = F, \((p \vee q) \Rightarrow q\) = T",
    r"p = F, q = F: \(p \wedge q\) = F, \((p \vee q) \Rightarrow q\) = T"),
  note="The taxonomy has no Mathematical Reasoning chapter, so this question is filed under Sets.")

q(10, "Matrices",
  p(r"Let \(A = [a_{ij}]\) be a square matrix of order 3 such that \(a_{ij} = 2^{j - i}\), for all \(i, j = 1, 2, 3\). Then, the matrix \(A^2 + A^3 + \ldots + A^{10}\) is equal to :"),
  opts(r"\(\left(\frac{3^{10} - 3}{2}\right)A\)", r"\(\left(\frac{3^{10} - 1}{2}\right)A\)", r"\(\left(\frac{3^{10} + 1}{2}\right)A\)", r"\(\left(\frac{3^{10} + 3}{2}\right)A\)"),
  ["A"],
  p(r"\(A = \begin{bmatrix} 1 & 2 & 2^2 \\ 2^{-1} & 1 & 2 \\ 2^{-2} & 2^{-1} & 1 \end{bmatrix} \Rightarrow A^2 = 3A,\ A^3 = 3^2A,\ \ldots\ldots,\ A^{10} = 3^9A\)",
    "Now,",
    r"\(A^2 + A^3 + \ldots + A^{10}\)",
    r"\(= 3A + 3^2A + \ldots\ldots + 3^9A\)",
    r"\(= (3 + 3^2 + 3^3 + \ldots\ldots + 3^9)A\)",
    r"\(= \frac{3(3^9 - 1)}{2}A = \left(\frac{3^{10} - 3}{2}\right)A\)"))

q(11, "Relations and Functions",
  p(r"Let a set \(A = A_1 \cup A_2 \cup \ldots \cup A_k\), where \(A_i \cap A_j = \phi\) for \(i \ne j\), \(1 \le i, j \le k\). Define the relation R from A to A by \(R = \{(x, y) : y \in A_i\) if and only if \(x \in A_i,\ 1 \le i \le k\}\). Then, R is :"),
  opts("reflexive, symmetric but not transitive", "reflexive, transitive but not symmetric", "reflexive but not symmetric and transitive", "an equivalence relation"),
  ["D"],
  None)

at(7)

q(12, "Sequences and Series",
  p(r"Let \(\{a_n\}_{n=0}^{\infty}\) be a sequence such that \(a_0 = a_1 = 0\) and \(a_{n+2} = 2a_{n+1} - a_n + 1\) for all \(n \ge 0\). Then, \(\sum_{n=2}^{\infty} \frac{a_n}{7^n}\) is equal to :"),
  opts(r"\(\frac{6}{343}\)", r"\(\frac{7}{216}\)", r"\(\frac{8}{343}\)", r"\(\frac{49}{216}\)"),
  ["D"],
  None)

q(13, "Straight Lines",
  p(r"The distance between the two points A and A' which lie on \(y = 2\) such that both the line segments AB and A'B (where B is the point \((2, 3)\)) subtend angle \(\frac{\pi}{4}\) at the origin, is equal to :"),
  opts("10", r"\(\frac{48}{5}\)", r"\(\frac{52}{5}\)", "3"),
  ["C"],
  None)

q(14, "Application of Derivatives",
  p(r"A wire of length 22 m is to be cut into two pieces. One of the pieces is to be made into a square and the other into an equilateral triangle. Then, the length of the side of the equilateral triangle, so that the combined area of the square and the equilateral triangle is minimum, is :"),
  opts(r"\(\frac{22}{9 + 4\sqrt{3}}\)", r"\(\frac{66}{9 + 4\sqrt{3}}\)", r"\(\frac{22}{4 + 9\sqrt{3}}\)", r"\(\frac{66}{4 + 9\sqrt{3}}\)"),
  ["B"],
  None)

at(8)

q(15, "Inverse Trigonometric Functions",
  p(r"The domain of the function \(\cos^{-1}\left(\frac{2\sin^{-1}\left(\frac{1}{4x^2 - 1}\right)}{\pi}\right)\) is :"),
  opts(r"\(\mathbf{R} - \left\{-\frac{1}{2}, \frac{1}{2}\right\}\)", r"\((-\infty, -1] \cup [1, \infty) \cup \{0\}\)",
       r"\(\left(-\infty, \frac{-1}{2}\right) \cup \left(\frac{1}{2}, \infty\right) \cup \{0\}\)",
       r"\(\left(-\infty, \frac{-1}{\sqrt{2}}\right] \cup \left[\frac{1}{\sqrt{2}}, \infty\right) \cup \{0\}\)"),
  ["D"],
  p(r"\(-1 \le \frac{2\sin^{-1}\left(\frac{1}{4x^2 - 1}\right)}{\pi} \le 1\)",
    r"\(\Rightarrow -\frac{\pi}{2} \le \sin^{-1}\left(\frac{1}{4x^2 - 1}\right) \le \frac{\pi}{2}\)",
    r"\(\Rightarrow -1 \le \frac{1}{4x^2 - 1} \le 1\)",
    r"\(\Rightarrow 0 \le \frac{x^2}{(2x - 1)(2x + 1)}\) and \(\frac{(\sqrt{2}x - 1)(\sqrt{2}x - 1)}{(2x - 1)(2x + 1)} \ge 0\)",
    img(15, 8, (500, 893, 850, 1012), "Two number lines. First: open circles at -1/2 and 1/2 with a filled point at 0; the regions left of -1/2 and right of 1/2 are shaded. Second: filled points at -1/sqrt(2) and 1/sqrt(2), open circles at -1/2 and 1/2; the regions left of -1/sqrt(2), between -1/2 and 1/2, and right of 1/sqrt(2) are shaded"),
    r"Domain \(\left(-\infty, -\frac{1}{\sqrt{2}}\right] \cup \{0\} \cup \left[\frac{1}{\sqrt{2}}, \infty\right)\)"))

q(16, "Binomial Theorem",
  p(r"If the constant term in the expansion of \(\left(3x^3 - 2x^2 + \frac{5}{x^5}\right)^{10}\) is \(2^k \cdot l\), where l is an odd integer, then the value of k is equal to :"),
  opts("6", "7", "8", "9"),
  ["D"],
  p(r"\(\left(3x^3 - 2x^2 + \frac{5}{x^5}\right)^{10} = x^{-50}(3x^8 - 2x^7 + 5)^{10}\)",
    r"constant term in \(x^{-50}(3x^8 - 2x^7 + 5)^{10}\)",
    r"coefficient of \(x^{50}\) in \((3x^8 - 2x^7 + 5)^{10}\)",
    r"coefficient of \(x^{50}\) in \(\sum \frac{10!}{r_1!\,r_2!\,r_3!}(3)^{r_1}(-2)^{r_2}(5)^{r_3} \cdot x^{8r_1 + 7r_2}\)",
    r"such that \(r_1 + r_2 + r_3 = 10\) and \(8r_1 + 7r_2 = 50\)",
    r"\(\Rightarrow r_1 = 1;\ r_2 = 6\) and \(r_3 = 3\)",
    r"Hence constant term is \(= \frac{10!}{1!\,6!\,3!}(3)(-2)^6(5)^3 = \frac{10!}{6!\,3!}(3)(2)^6(5)^3 = 2^9 \times 5^4 \times 21\)",
    r"Hence \(k = 9\)"))

at(9)

q(17, "Integrals",
  p(r"\(\int_0^5 \cos\left(\pi\left(x - \left[\frac{x}{2}\right]\right)\right)dx\), where \([t]\) denotes greatest integer less than or equal to t, is equal to :"),
  opts("-3", "-2", "2", "0"),
  ["D"],
  p(r"\(\int_0^5 \cos\left(\pi\left(x - \left[\frac{x}{2}\right]\right)\right)dx\)",
    r"\(= \int_0^2 \cos\left(\pi\left(x - \left[\frac{x}{2}\right]\right)\right)dx + \int_2^4 \cos\left(\pi\left(x - \left[\frac{x}{2}\right]\right)\right)dx + \int_4^5 \cos\left(\pi\left(x - \left[\frac{x}{2}\right]\right)\right)dx\)",
    r"\(= \int_0^2 \cos(\pi x - 0)dx + \int_2^4 \cos(\pi x - \pi)dx + \int_4^5 \cos(\pi x - 2\pi)dx\)",
    r"\(= \left[\frac{\sin\pi x}{\pi}\right]_0^2 - \left[\frac{\sin\pi x}{\pi}\right]_2^4 + \left[\frac{\sin\pi x}{\pi}\right]_4^5\)",
    r"\(= 0\)"))

at(10)

q(18, "Conic Sections",
  p(r"Let PQ be a focal chord of the parabola \(y^2 = 4x\) such that it subtends an angle of \(\frac{\pi}{2}\) at the point \((3, 0)\). Let the line segment PQ be also a focal chord of the ellipse \(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\), \(a^2 \gt b^2\). If e is the eccentricity of the ellipse E, then the value of \(\frac{1}{e^2}\) is equal to :"),
  opts(r"\(1 + \sqrt{2}\)", r"\(3 + 2\sqrt{2}\)", r"\(1 + 2\sqrt{3}\)", r"\(4 + 5\sqrt{3}\)"),
  ["B"],
  None)

q(19, "Conic Sections",
  p(r"Let the tangent to the circle \(C_1 : x^2 + y^2 = 2\) at the point \(M(-1, 1)\) intersect the circle \(C_2 : (x - 3)^2 + (y - 2)^2 = 5\), at two distinct points A and B. If the tangents to \(C_2\) at the points A and B intersect at N, then the area of the triangle ANB is equal to :"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{2}{3}\)", r"\(\frac{1}{6}\)", r"\(\frac{5}{3}\)"),
  ["C"],
  p(img(19, 10, (280, 1080, 1030, 1275), "The circle C1: x^2 + y^2 = 2 with centre (0, 0) and the point P(-1, 1) on it; the tangent line at P cuts the circle C2: x^2 + y^2 - 6x - 4y + 8 = 0 with centre (3, 2) at points A and B; the tangents to C2 at A and B meet at N above the line"),
    r"Equation of tangent to circle \(x^2 + y^2 = 2\) at point \(P(-1, 1)\) is",
    r"\(T = 0\)",
    r"\(x(-1) + y(1) = 2\)",
    r"\(-x + y = 2\)",
    r"\(x - y + 2 = 0\) \(\ldots(1)\)",
    r"Let point \(N(h, k)\)",
    r"Equation of chord of contact of circle (2) drawn from point \(N(h, k)\) is",
    r"\(T = 0\)",
    r"\(hx + ky - 3(x + h) - 2(y + k) + 8 = 0\)",
    r"\((h - 3)x + (k - 2)y - 3h - 2k + 8 = 0\) \(\ldots(2)\)",
    r"by comparing (1) and (2)",
    r"\(\frac{h - 3}{1} = \frac{k - 2}{-1} = \frac{3h + 2k - 8}{-2}\)",
    r"\(-h + 3 = k - 2\) and \(-2h + 6 = 3h + 2k - 8\)",
    r"\(h + k = 5\) \(\quad 5h + 2k = 14\)",
    r"So, \(N\left(\frac{4}{3}, \frac{11}{3}\right)\)",
    "Point of intersection of chord AB and circle (2)",
    r"\((x - 3)^2 + x^2 = 5\)",
    r"\(2x^2 - 6x + 4 = 0\)",
    r"\(x^2 - 3x + 2 = 0\)",
    r"\(\Rightarrow x = 1, 2\)",
    r"So, \(A(1, 3)\) and \(B(2, 4)\)",
    r"Now area of \(\Delta ANB = \frac{1}{2}\begin{vmatrix} 1 & 3 & 1 \\ 2 & 4 & 1 \\ \frac{4}{3} & \frac{11}{3} & 1 \end{vmatrix} = \frac{1}{2}\left[1\left(4 - \frac{11}{3}\right) - 3\left(2 - \frac{4}{3}\right) + 1\left(\frac{22}{3} - \frac{16}{3}\right)\right]\)",
    r"\(= \frac{1}{2}\left[\frac{1}{3} - \frac{6}{3} + \frac{6}{3}\right] = \frac{1}{6}\) square unit."))

q(20, "Statistics",
  p(r"Let the mean and the variance of 5 observations \(x_1, x_2, x_3, x_4, x_5\) be \(\frac{24}{5}\) and \(\frac{194}{25}\) respectively. If the mean and variance of the first 4 observation are \(\frac{7}{2}\) and a respectively, then \((4a + x_5)\) is equal to :"),
  opts("13", "15", "17", "18"),
  ["B"],
  p(r"\(\frac{x_1 + x_2 + x_3 + x_4 + x_5}{5} = \frac{24}{5}\)",
    r"\(\Rightarrow x_1 + x_2 + x_3 + x_4 + x_5 = 24\) \(\ldots(1)\)",
    r"and \(\frac{x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2}{5} - \left(\frac{24}{5}\right)^2 = \frac{194}{25}\)",
    r"\(\frac{x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2}{5} = \frac{194}{25} + \frac{576}{25} = \frac{770}{25}\)",
    r"\(x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 = 154\) \(\ldots\ldots(2)\)",
    r"Now \(\frac{x_1 + x_2 + x_3 + x_4}{4} = \frac{7}{2}\)",
    r"\(\Rightarrow x_1 + x_2 + x_3 + x_4 = 14\) \(\ldots\ldots(3)\)",
    r"\(\Rightarrow \frac{x_1^2 + x_2^2 + x_3^2 + x_4^2}{4} - \left(\frac{7}{2}\right)^2 = a\)",
    r"\(\frac{154 - x_5^2}{4} - \frac{49}{4} = a\)",
    r"\(\frac{154}{4} - \frac{49}{4} - \frac{x_5^2}{4} = a\)",
    r"\(4a + x_5^2 = 105\)",
    r"from equation (1) and (3)",
    r"\(x_5 = 10,\ 4a = 5\)",
    r"\(\Rightarrow 4a + x_5 = 5 + 10 = 15\)"))

at(12)

q(21, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S = \{z \in \mathbf{C} : |z - 2| \le 1,\ z(1 + i) + \bar{z}(1 - i) \le 2\}\). Let \(|z - 4i|\) attains minimum and maximum values, respectively, at \(z_1 \in S\) and \(z_2 \in S\). If \(5(|z_1|^2 + |z_2|^2) = \alpha + \beta\sqrt{5}\), where \(\alpha\) and \(\beta\) are integers, then the value of \(\alpha + \beta\) is equal to _______."),
  [],
  {"value": 26, "tolerance": 0},
  None,
  key=NTA_ONLY)

q(22, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation",
    r"\(\frac{dy}{dx} + \frac{\sqrt{2}y}{2\cos^4 x - \cos 2x} = xe^{\tan^{-1}(\sqrt{2}\cot 2x)}\), \(0 \lt x \lt \frac{\pi}{2}\) with \(y\left(\frac{\pi}{4}\right) = \frac{\pi^2}{32}\).",
    r"If \(y\left(\frac{\pi}{3}\right) = \frac{\pi^2}{18}e^{-\tan^{-1}(\alpha)}\), then the value of \(3\alpha^2\) is equal to _______."),
  [],
  {"value": 2, "tolerance": 0},
  None,
  key=NTA_ONLY)

q(23, "Three Dimensional Geometry",
  p(r"Let d be the distance between the foot of perpendiculars of the points \(P(1, 2, -1)\) and \(Q(2, -1, 3)\) on the plane \(-x + y + z = 1\). Then \(d^2\) is equal to _______."),
  [],
  {"value": 26, "tolerance": 0},
  None,
  key=NTA_ONLY)

at(13)

q(24, "Trigonometric Functions",
  p(r"The number of elements in the set \(S = \{\theta \in [-4\pi, 4\pi] : 3\cos^2 2\theta + 6\cos 2\theta - 10\cos^2\theta + 5 = 0\}\) is _______."),
  [],
  {"value": 32, "tolerance": 0},
  None,
  key=NTA_ONLY)

q(25, "Trigonometric Functions",
  p(r"The number of solutions of the equation \(2\theta - \cos^2\theta + \sqrt{2} = 0\) in \(\mathbf{R}\) is equal to _______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(4\theta - (1 + \cos 2\theta) + 2\sqrt{2} = 0\)",
    r"\(1 + \cos 2\theta = 4\theta + 2\sqrt{2}\)",
    img(25, 13, (410, 520, 860, 830), "Graphs of y = 1 + cos 2x, a wave between 0 and 2 through (pi/4, 1), and the steep straight line y = 4x + 2 sqrt(2) with y-intercept 2 sqrt(2) and x-intercept near -0.7; the line meets the curve only once, near the left of the y-axis"),
    "by graph clearly only one solution"))

q(26, "Inverse Trigonometric Functions",
  p(r"\(50\tan\left(3\tan^{-1}\left(\frac{1}{2}\right) + 2\cos^{-1}\left(\frac{1}{\sqrt{5}}\right)\right) + 4\sqrt{2}\tan\left(\frac{1}{2}\tan^{-1}(2\sqrt{2})\right)\) is equal to _______."),
  [],
  {"value": 29, "tolerance": 0},
  None)

q(27, "Relations and Functions",
  p(r"Let \(c, k \in \mathbf{R}\). If \(f(x) = (c + 1)x^2 + (1 - c^2)x + 2k\) and \(f(x + y) = f(x) + f(y) - xy\), for all \(x, y \in \mathbf{R}\), then the value of \(|2(f(1) + f(2) + f(3) + \ldots\ldots + f(20))|\) is equal to _______."),
  [],
  {"value": 3395, "tolerance": 0},
  None)

at(14)

q(28, "Conic Sections",
  p(r"Let \(H : \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\), \(a \gt 0, b \gt 0\), be a hyperbola such that the sum of lengths of the transverse and the conjugate axes is \(4(2\sqrt{2} + \sqrt{14})\). If the eccentricity H is \(\frac{\sqrt{11}}{2}\), then the value of \(a^2 + b^2\) is equal to _______."),
  [],
  {"value": 88, "tolerance": 0},
  p(r"\(e^2 = 1 + \frac{b^2}{a^2} \Rightarrow \frac{11}{4} = 1 + \frac{b^2}{a^2}\)",
    r"\(\Rightarrow 7a^2 = 4b^2\)",
    r"\(\Rightarrow b^2 = \frac{7}{4}a^2\) \(\ldots\ldots\ldots(1)\)",
    r"So hyperbola is \(\frac{x^2}{a^2} - \frac{y^2}{\left(\frac{7}{4}a^2\right)} = 1\)",
    "Sum of lengths of transverse axis and conjugate axis",
    r"\(\Rightarrow 2a + \sqrt{7}\,a = \left(2\sqrt{2} + \sqrt{14}\right)4\)",
    r"\((2 + \sqrt{7})a = 4\sqrt{2}(2 + \sqrt{7})\)",
    r"\(\Rightarrow a = 4\sqrt{2}\)",
    r"and \(b^2 = 56\)",
    r"Hence \(a^2 + b^2 = 32 + 56 = 88\)"))

q(29, "Three Dimensional Geometry",
  p(r"Let \(P_1 : \vec{r} \cdot (2\hat{i} + \hat{j} - 3\hat{k}) = 4\) be a plane. Let \(P_2\) be another plane which passes through the points \((2, -3, 2)\), \((2, -2, -3)\) and \((1, -4, 2)\). If the direction ratios of the line of intersection of \(P_1\) and \(P_2\) be \(16, \alpha, \beta\), then the value of \(\alpha + \beta\) is equal to _______."),
  [],
  {"value": 28, "tolerance": 0},
  None)

q(30, "Permutations and Combinations",
  p(r"Let \(b_1b_2b_3b_4\) be a 4-element permutation with \(b_i \in \{1, 2, 3, \ldots\ldots, 100\}\) for \(1 \le i \le 4\) and \(b_i \ne b_j\) for \(i \ne j\), such that either \(b_1, b_2, b_3\) are consecutive integers or \(b_2, b_3, b_4\) are consecutive integers. Then the number of such permutations \(b_1b_2b_3b_4\) is equal to _______."),
  [],
  {"value": 18915, "tolerance": 0},
  None)

paper.save()
