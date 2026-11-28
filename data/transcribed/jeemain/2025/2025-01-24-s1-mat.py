"""24 Jan 2025 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-24-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"The product of all the rational roots of the equation \((x^2 - 9x + 11)^2 - (x - 4)(x - 5) = 3\), is equal to"),
  opts("14", "21", "28", "7"),
  ["A"],
  p(r"\((x^2 - 9x + 11)^2 - (x^2 - 9x + 23) = 0\)",
    r"Let \(x^2 - 9x + 11 = t\).",
    r"\(t^2 - (t + 12) = 0 \Rightarrow (t - 4)(t + 3) = 0\)",
    r"\(t = 4\)",
    r"\(x^2 - 9x + 11 = 4\)",
    r"\(x^2 - 9x + 7 = 0\)",
    r"\(D = 81 - 28 = 53\)",
    r"D is not a perfect square \(\Rightarrow\) Irrational value of x.",
    r"\(t = -3\)",
    r"\(x^2 - 9x + 11 = -3\)",
    r"\(x^2 - 9x + 14 = 0\)",
    r"\((x - 7)(x - 2) = 0\)",
    r"Product of roots \(= 7 \times 2 = 14\)."))

q(2, "Three Dimensional Geometry",
  p(r"Let the line passing through the points \((-1, 2, 1)\) and parallel to the line \(\frac{x-1}{2} = \frac{y+1}{3} = \frac{z}{4}\) intersect the line \(\frac{x+2}{3} = \frac{y-3}{2} = \frac{z-4}{1}\) at the point P. Then the distance of P from the point Q\((4, -5, 1)\) is"),
  opts("5", r"\(5\sqrt{5}\)", r"\(5\sqrt{6}\)", "10"),
  ["B"],
  p(r"Line is \(\frac{x+1}{2} = \frac{y-2}{3} = \frac{z-1}{4} = \lambda\)",
    r"any point on line is \((-1 + 2\lambda, 2 + 3\lambda, 1 + 4\lambda)\)",
    r"any point on \(\frac{x+2}{3} = \frac{y-3}{2} = \frac{z-4}{1} = \mu\) is \((-2 + 3\mu, 3 + 2\mu, 4 + \mu)\)",
    "at pt. of intersection we have",
    r"\(-1 + 2\lambda = -2 + 3\mu\), \(2 + 3\lambda = 3 + 2\mu\)",
    r"\(2\lambda - 3\mu + 1 = 0\)",
    r"\(3\lambda - 2\mu - 1 = 0\)",
    r"\(\Rightarrow 5\lambda - 5\mu = 0 \Rightarrow \lambda = \mu = 1\)",
    r"\(\therefore\) point of intersection is P\((1, 5, 5)\) Q\((4, -5, 1)\)",
    r"\(PQ = \sqrt{(4-1)^2 + (-5-5)^2 + (1-5)^2} = \sqrt{9 + 100 + 16} = \sqrt{125} = 5\sqrt{5}\)"))

q(3, "Application of Integrals",
  p(r"The area of region \(\left\lbrace (x, y) : x^2 + 4x + 2 \le y \le |x + 2| \right\rbrace\) is equal to"),
  opts("5", "7", r"\(\frac{20}{3}\)", r"\(\frac{24}{5}\)"),
  ["C"],
  p(img(3, 3, (165, 140, 590, 445), "parabola y = x² + 4x + 2 with vertex below (−2, 0) and the lines y = −x − 2 and y = x + 2 meeting it at (−4, 2) and (0, 2); the region between them is shaded"),
    r"Area of shaded region \(= \int_{-4}^{0} \left(2 - (x^2 + 4x + 2)\right)dx - \frac{1}{2} \times 4 \times 2\)",
    r"\(= \int_{-4}^{0} (-x^2 - 4x)\,dx - 4\)",
    r"\(= -\int_{-4}^{0} (x^2 + 4x)\,dx - 4\)",
    r"\(= -\left[\frac{x^3}{3} + 2x^2\right]_{-4}^{0} - 4\)",
    r"\(= -\left[0 - \left(\frac{-64}{3}\right) - 32\right] - 4\)",
    r"\(= 32 - \frac{64}{3} - 4 = 28 - \frac{64}{3} = \frac{84 - 64}{3} = \frac{20}{3}\) sq. units"))

at(3)

q(4, "Application of Derivatives",
  p(r"Consider the region \(R = \left\lbrace (x, y) : x \le y \le 9 - \frac{11}{3}x^2, x \ge 0 \right\rbrace\). The area, of the largest rectangle of sides parallel to the coordinate axes and inscribed in R, is:"),
  opts(r"\(\frac{821}{123}\)", r"\(\frac{567}{121}\)", r"\(\frac{730}{119}\)", r"\(\frac{625}{111}\)"),
  ["B"],
  p(img(4, 4, (170, 140, 580, 435), "downward parabola with vertex 9 on the y-axis and the line y = x; the rectangle has corners (0, α), (α, α) and (α, 9 − 11α²/3)"),
    r"\(x \le y \le 9 - \frac{11}{3}x^2\)",
    r"\(y = x\) & \(y = 9 - \frac{11}{3}x^2\)",
    r"\(x = 9 - \frac{11}{3}x^2\)",
    r"\(A = \alpha \times \left(9 - \frac{11\alpha^2}{3} - \alpha\right)\)",
    r"\(A = 9\alpha - \frac{11\alpha^3}{3} - \alpha^2\)",
    r"\(\frac{dA}{d\alpha} = 9 - 11\alpha^2 - 2\alpha = 0\)",
    r"\(\Rightarrow 11\alpha^2 + 2\alpha - 9 = 0\)",
    r"\(\Rightarrow 11\alpha^2 + 11\alpha - 9\alpha - 9 = 0\)",
    r"\(\Rightarrow (11\alpha - 9)(\alpha + 1) = 0\)",
    r"\(\alpha = \frac{9}{11}\)",
    r"\(\therefore\) Maximum Area \(A = \frac{81}{11} - \frac{11}{3} \cdot \frac{9^3}{121 \cdot 11} - \frac{81}{121} = \frac{81}{11} - \frac{243}{121} - \frac{81}{121} = \frac{567}{121}\)"))

at(4)

q(5, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + 2\hat{j} + 3\hat{k}\), \(\vec{b} = 3\hat{i} + \hat{j} - \hat{k}\) and \(\vec{c}\) be three vectors such that \(\vec{c}\) is coplanar with \(\vec{a}\) and \(\vec{b}\). If the vector \(\vec{c}\) is perpendicular to \(\vec{b}\) and \(\vec{a} \cdot \vec{c} = 5\), then \(|\vec{c}|\) is equal to"),
  opts(r"\(\frac{1}{3\sqrt{2}}\)", r"\(\sqrt{\frac{11}{6}}\)", "18", "16"),
  ["B"],
  p(r"Let \(\vec{c} = \lambda\vec{b} \times (\vec{a} \times \vec{b})\)",
    r"\(= \lambda[(\vec{b} \cdot \vec{b})\vec{a} - (\vec{b} \cdot \vec{a})\vec{b}]\)",
    r"\(= \lambda[11\vec{a} - 2\vec{b}]\)",
    r"\(= \lambda[11\hat{i} + 22\hat{j} + 33\hat{k} - 6\hat{i} - 2\hat{j} + 2\hat{k}]\)",
    r"\(= \lambda[5\hat{i} + 20\hat{j} + 35\hat{k}]\)",
    r"\(\vec{c} = 5\lambda[\hat{i} + 4\hat{j} + 7\hat{k}]\)",
    r"Now, \(\vec{c} \cdot \vec{a} = 5\)",
    r"\(5\lambda[1 + 8 + 21] = 5\)",
    r"\(\lambda = \frac{1}{30}\)",
    r"\(\vec{c} = \frac{1}{6}(\hat{i} + 4\hat{j} + 7\hat{k})\)",
    r"\(|\vec{c}| = \frac{1}{6}\sqrt{1 + 16 + 49}\)",
    r"\(|\vec{c}| = \frac{\sqrt{66}}{6} = \sqrt{\frac{11}{6}}\)"))

at(5)

q(6, "Three Dimensional Geometry",
  p(r"Let in a \(\Delta\) ABC, the length of the side AC be 6, the vertex B be \((1, 2, 3)\) and the vertices A, C lie on the line \(\frac{x-6}{3} = \frac{y-7}{2} = \frac{z-7}{-2}\). Then the area (in sq. units) of \(\Delta\) ABC is :"),
  opts("42", "17", "21", "56"),
  ["C"],
  p(img(6, 5, (688, 915, 928, 1122), "triangle ABC with B(1, 2, 3) at the top and BM perpendicular to AC at M"),
    "Let point on AC be M",
    r"\(M(6 + 3\lambda, 7 + 2\lambda, 7 - 2\lambda)\)",
    r"\(\therefore\) dr's of BM \(= 3\lambda + 5, 2\lambda + 5, 4 - 2\lambda\)",
    r"\(\because\) BM \(\perp\) AC \(\therefore 9\lambda + 15 + 4\lambda + 10 - 8 + 4\lambda = 0\)",
    r"\(\Rightarrow \lambda = -1\)",
    r"\(\therefore M(3, 5, 9)\)",
    r"Now BM \(= \sqrt{(3-1)^2 + (5-2)^2 + (9-3)^2} = 7\)",
    r"\(\Delta ABC = \frac{1}{2} \times BM \times AC = \frac{1}{2} \cdot 7 \cdot 6 = 21\)"))

q(7, "Integrals",
  p(r"If \(I(m, n) = \int_0^1 x^{m-1}(1 - x)^{n-1}dx\), m, n > 0, then \(I(9, 14) + I(10, 13)\) is"),
  opts(r"\(I(9, 1)\)", r"\(I(1, 13)\)", r"\(I(19, 27)\)", r"\(I(9, 13)\)"),
  ["D"],
  p(r"Let \(x = \sin^2\theta \Rightarrow dx = 2\sin\theta\cos\theta\,d\theta\)",
    r"\(\therefore I(m, n) = \int_0^{\pi/2} \sin^{2m-2}\theta\cos^{2n-2}\theta \cdot 2\sin\theta\cos\theta\,d\theta\)",
    r"\(= 2\int_0^{\pi/2} \sin^{2m-1}\theta\cos^{2n-1}\theta\,d\theta\)",
    r"\(\therefore I(9, 14) + I(10, 13) = 2\int_0^{\pi/2} \sin^{17}\theta\cos^{27}\theta\,d\theta + 2\int_0^{\pi/2} \sin^{19}\theta\cos^{25}\theta\,d\theta\)",
    r"\(= 2\int_0^{\pi/2} \sin^{17}\theta\cos^{25}\theta(\cos^2\theta + \sin^2\theta)\,d\theta\)",
    r"\(= 2\int_0^{\pi/2} \sin^{17}\theta\cos^{25}\theta\,d\theta\)",
    r"\(= I(9, 13)\)"))

at(6)

q(8, "Limits and Derivatives",
  p(r"Let \(f : \mathbb{R} - \left\lbrace 0 \right\rbrace \to \mathbb{R}\) be a function such that \(f(x) - 6f\left(\frac{1}{x}\right) = \frac{35}{3x} - \frac{5}{2}\). If the \(\lim_{x \to 0}\left(\frac{1}{\alpha x} + f(x)\right) = \beta\) : \(\alpha, \beta \in \mathbb{R}\), then \(\alpha + 2\beta\) is equal to"),
  opts("4", "5", "6", "3"),
  ["A"],
  p(r"\(f(x) - 6f\left(\frac{1}{x}\right) = \frac{35}{3x} - \frac{5}{2}\) ..........(1)",
    r"Replace \(x \to \frac{1}{x}\)",
    r"\(f\left(\frac{1}{x}\right) - 6f(x) = \frac{35x}{3} - \frac{5}{2}\) ..........(2)",
    "from (1) and (2)",
    r"\(f(x) = -2x - \frac{1}{3x} + \frac{1}{2}\)",
    "Now",
    r"\(\beta = \lim_{x \to 0}\left(\frac{1}{\alpha x} - 2x - \frac{1}{3x} + \frac{1}{2}\right)\)",
    r"\(\Rightarrow \alpha = 3, \beta = \frac{1}{2}\)",
    r"So, \(\alpha + 2\beta = 3 + 1 = 4\)"))

at(7)

q(9, "Conic Sections",
  p(r"Let the product of the focal distances of the point \(\left(\sqrt{3}, \frac{1}{2}\right)\) on the ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\), \((a > b)\), be \(\frac{7}{4}\). Then the absolute difference of the eccentricities of two such ellipse is"),
  opts(r"\(\frac{1 - 2\sqrt{2}}{\sqrt{3}}\)", r"\(\frac{3 - 2\sqrt{2}}{2\sqrt{3}}\)", r"\(\frac{3 - 2\sqrt{2}}{3\sqrt{2}}\)", r"\(\frac{1 - \sqrt{3}}{\sqrt{2}}\)"),
  ["B"],
  p(r"\(PS_1 + PS_2 = 2a\) ...... (i) \(\qquad P\left(\sqrt{3}, \frac{1}{2}\right)\)",
    r"\(PS_1 \cdot PS_2 = \frac{7}{4}\)",
    r"Squaring (i): \(PS_1^2 + PS_2^2 + 2PS_1 \cdot PS_2 = 4a^2\)",
    r"\((ae - \sqrt{3})^2 + \frac{1}{4} + (ae + \sqrt{3})^2 + \frac{1}{4} + 2 \cdot \frac{7}{4} = 4a^2\)",
    r"\(2a^2e^2 + 10 = 4a^2\)",
    r"\(a^2e^2 + 5 = 2a^2\) ...... (ii)",
    r"\(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\) satisfying \(\left(\sqrt{3}, \frac{1}{2}\right)\) in the equation",
    r"\(\frac{3}{a^2} + \frac{1}{4b^2} = 1 \qquad \left\lbrace a^2 - a^2e^2 = b^2 \right\rbrace\)",
    r"\(\frac{3}{a^2} + \frac{1}{4a^2(1 - e^2)} = 1\)",
    r"\(3 + \frac{1}{4(1 - e^2)} = a^2 \qquad \left\lbrace \text{from (ii) } a^2 = \frac{5}{2 - e^2} \right\rbrace\)",
    r"\(3 + \frac{1}{4(1 - e^2)} = \frac{5}{(2 - e^2)}\)",
    r"\(12(1 - e^2)(2 - e^2) + (2 - e^2) = 20(1 - e^2)\)",
    r"Let \(1 - e^2 = t\)",
    r"\(12t(1 + t) + (1 + t) = 20t\)",
    r"\(12t^2 + 12t + t + 1 = 20t\)",
    r"\(12t^2 - 7t + 1 = 0\)",
    r"\((4t - 1)(3t - 1) = 0\)",
    r"\(t = \frac{1}{4}\) or \(t = \frac{1}{3}\)",
    r"\(1 - e^2 = \frac{1}{4}\) or \(1 - e^2 = \frac{1}{3}\)",
    r"\(e^2 = \frac{3}{4}\) or \(e^2 = \frac{2}{3}\)",
    r"\(e_1 = \frac{\sqrt{3}}{2}\) or \(e_2 = \sqrt{\frac{2}{3}}\)",
    r"\(|e_1 - e_2| = \frac{\sqrt{3}}{2} - \frac{\sqrt{2}}{\sqrt{3}} = \frac{3 - 2\sqrt{2}}{2\sqrt{3}}\)"))

at(8)

q(10, "Determinants",
  p("If the system of equations",
    r"\(2x - y + z = 4\)",
    r"\(5x + \lambda y + 3z = 12\)",
    r"\(100x - 47y + \mu z = 212,\)",
    r"has infinitely many solutions, then \(\mu - 2\lambda\) is equal to"),
  opts("56", "57", "59", "55"),
  ["B"],
  p(r"For infinite solution \(D = D_1 = D_2 = D_3 = 0\)",
    r"Now \(D_3 = \begin{vmatrix} 2 & -1 & 4 \\ 5 & \lambda & 12 \\ 100 & -47 & 212 \end{vmatrix} = 0\)",
    r"\(\Rightarrow \lambda = -2\)",
    r"& \(D = \begin{vmatrix} 2 & -1 & 1 \\ 5 & \lambda & 3 \\ 100 & -47 & \mu \end{vmatrix} = \begin{vmatrix} 2 & -1 & 1 \\ 5 & -2 & 3 \\ 100 & -47 & \mu \end{vmatrix} = 0\)",
    r"\(\Rightarrow \mu = 53\)",
    r"\(\therefore \mu - 2\lambda = 57\)"))

q(11, "Statistics",
  p(r"For a statistical data \(x_1, x_2, \ldots, x_{10}\) of 10 values, a student obtained the mean as 5.5 and \(\sum_{i=1}^{10} x_i^2 = 371\). He later found that he had noted two values in the data incorrectly as 4 and 5, instead of the correct values 6 and 8, respectively. The variance of the corrected data is"),
  opts("9", "5", "7", "4"),
  ["C"],
  p(r"\(x_1 + x_2 + \ldots + x_8 + 4 + 5 = 55\) ...........(1)",
    r"\(x_1^2 + x_2^2 + \ldots + x_8^2 + 4^2 + 5^2 = 371\) ..........(2)",
    "For corrected data mean is",
    r"\(\frac{x_1 + x_2 + \ldots + x_8 + 6 + 8}{10} = \frac{55 - 9 + 6 + 8}{10} = 6\)",
    r"\(\sigma^2 + \bar{x}^2 = \frac{1}{n}\sum x_i^2\)",
    r"\(\sigma^2 + 6^2 = \frac{1}{10}(371 - 4^2 - 5^2 + 36 + 64)\)",
    r"\(= \frac{1}{10}(471 - 41) = \frac{430}{10}\)",
    r"\(\sigma^2 = 7\)"))

q(12, "Limits and Derivatives",
  p(r"\(\lim_{x \to 0} \operatorname{cosec} x\left(\sqrt{2\cos^2 x + 3\cos x} - \sqrt{\cos^2 x + \sin x + 4}\right)\) is:"),
  opts("0", r"\(\frac{1}{\sqrt{15}}\)", r"\(\frac{1}{2\sqrt{5}}\)", r"\(-\frac{1}{2\sqrt{5}}\)"),
  ["D"],
  p(r"\(= \lim_{x \to 0} \frac{1}{\sin x} \cdot \frac{(2\cos^2 x + 3\cos x - \cos^2 x - \sin x - 4)}{\sqrt{2\cos^2 x + 3\cos x} + \sqrt{\cos^2 x + \sin x + 4}}\)",
    r"\(= \frac{1}{2\sqrt{5}} \lim_{x \to 0} \frac{(\cos^2 x + 3\cos x - \sin x - 4)}{\sin x} \quad \left(\frac{0}{0}\right)\)",
    "By L' Hospital Rule",
    r"\(= \frac{1}{2\sqrt{5}} \lim_{x \to 0} \frac{2\cos x \cdot (-\sin x) - 3\sin x - \cos x}{\cos x}\)",
    r"\(= -\frac{1}{2\sqrt{5}}\)"))

at(9)

q(13, "Relations and Functions",
  p(r"Let \(f(x) = \frac{2^{x+2} + 16}{2^{2x+1} + 2^{x+4} + 32}\). Then the value of \(8\left(f\left(\frac{1}{15}\right) + f\left(\frac{2}{15}\right) + \ldots + f\left(\frac{59}{15}\right)\right)\) is equal to"),
  opts("102", "118", "108", "92"),
  ["B"],
  p(r"\(f(x) = \frac{4(2^x + 4)}{2(2^{2x}) + 16(2^x) + 32}\)",
    r"\(= \frac{2(2^x + 4)}{(2^x + 4)^2} = \frac{2}{2^x + 4}\)",
    r"Now \(f(x) + f(4 - x) = \frac{2}{2^x + 4} + \frac{2}{2^{4-x} + 4} = \frac{2}{2^x + 4} + \frac{2 \times 2^x}{16 + 4 \times 2^x} = \frac{2}{2^x + 4} + \frac{2^x}{2(4 + 2^x)} = \frac{1}{2}\)",
    r"So \(f\left(\frac{1}{15}\right) + f\left(\frac{59}{15}\right) = \frac{1}{2}\)",
    r"\(f\left(\frac{2}{15}\right) + f\left(\frac{58}{15}\right) = \frac{1}{2}\)",
    r"and \(f\left(\frac{30}{15}\right) = \frac{2}{4 + 4} = \frac{1}{4}\) hence",
    r"\(8\left(f\left(\frac{1}{15}\right) + f\left(\frac{2}{15}\right) + \ldots + f\left(\frac{59}{15}\right)\right) = 8\left(\frac{29}{2} + \frac{1}{4}\right) = 14.75 \times 8 = 118\)"))

q(14, "Probability",
  p("A and B alternately throw a pair of dice. A wins if he throws a sum of 5 before B throw a sum of 8, and B wins if he throws a sum of 8 before A throw a sum of 5. The probability, that A wins if A makes the first throw, is"),
  opts(r"\(\frac{8}{19}\)", r"\(\frac{9}{19}\)", r"\(\frac{9}{17}\)", r"\(\frac{8}{17}\)"),
  ["B"],
  p(r"P (sum 5) \(= \frac{4}{36}\)",
    r"P (sum 8) \(= \frac{5}{36}\)",
    r"P( A wins the game) \(= P(A) + P(\bar{A}\bar{B}A) + P(\bar{A}\bar{B}\bar{A}\bar{B}A) + \ldots \infty\)",
    r"\(= \frac{4}{36} + \left(\frac{32}{36}\right)\left(\frac{31}{36}\right)\left(\frac{4}{36}\right) + \ldots \infty\)",
    r"\(= \frac{\frac{4}{36}}{1 - \left(\frac{32}{36}\right)\left(\frac{31}{36}\right)}\)",
    r"\(= \frac{4}{36} \times \frac{36^2}{(1296 - 992)}\)",
    r"\(= \frac{144}{304} = \frac{36}{76} = \frac{9}{19}\)"))

at(10)

q(15, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solutions of the differential equation \(\left(xy - 5x^2\sqrt{1 + x^2}\right)dx + (1 + x^2)dy = 0\), \(y(0) = 0\). Then \(y(\sqrt{3})\) is equal to"),
  opts(r"\(\sqrt{\frac{15}{2}}\)", r"\(\sqrt{\frac{14}{3}}\)", r"\(\frac{5\sqrt{3}}{2}\)", r"\(2\sqrt{2}\)"),
  ["C"],
  p(r"I.F. \(= e^{\int \frac{x\,dx}{1 + x^2}} = e^{\frac{1}{2}\ln(1 + x^2)} = \sqrt{1 + x^2}\)",
    "Solution of differential equation",
    r"\(y \cdot \sqrt{1 + x^2} = \int \sqrt{1 + x^2} \cdot \frac{5x^2}{\sqrt{1 + x^2}}dx + C\)",
    r"\(y\sqrt{1 + x^2} = \frac{5x^3}{3} + C\)",
    r"when \(x = 0\), \(y = 0\) then \(C = 0\)",
    r"so \(y = \frac{5x^3}{3\sqrt{1 + x^2}}\)",
    r"\(\therefore y(\sqrt{3}) = \frac{5 \cdot 3\sqrt{3}}{3 \cdot 2} = \frac{5\sqrt{3}}{2}\)"))

q(16, "Binomial Theorem",
  p(r"For some \(n \ne 10\), let the coefficients of the 5th, 6th and 7th terms in the binomial expansion of \((1 + x)^{n+4}\) be in A.P. Then the largest coefficient in the expansion of \((1 + x)^{n+4}\) is :"),
  opts("10", "70", "35", "20"),
  ["C"],
  p(r"\({}^{n+4}C_4, {}^{n+4}C_5, {}^{n+4}C_6\) are in A.P.",
    r"\(2\,{}^{n+4}C_5 = {}^{n+4}C_4 + {}^{n+4}C_6\)",
    r"\(\frac{2\,(n+4)!}{(n-1)!\,5!} = \frac{(n+4)!}{n!\,4!} + \frac{(n+4)!}{(n-2)!\,6!}\)",
    r"\(2(6)n = (6)(5) + n(n-1)\)",
    r"\(12n = 30 + n^2 - n\)",
    r"\(n^2 - 13n + 30 = 0\)",
    r"\((n-3)(n-10) = 0\)",
    r"\(n = 3, 10 \qquad \therefore n = 3\ (n \ne 10)\)",
    r"But n = 3 is not possible.",
    r"Now in expansion of \((1+x)^{14}\), greatest binomial coefficient \(= {}^7C_4 = {}^7C_3 = \frac{7 \cdot 6 \cdot 5}{3 \cdot 2 \cdot 1} = 35\)"),
  note="The source's working is muddled at the end: it says n = 3 is not possible and writes (1+x)^14, but then uses ⁷C₄. With n = 3 the expansion is (1+x)^7, whose largest coefficient is ⁷C₃ = ⁷C₄ = 35, so the answer is right.")

at(11)

q(17, "Straight Lines",
  p(r"Let the lines \(3x - 4y - \alpha = 0\), \(8x - 11y - 33 = 0\) and \(2x - 3y + \lambda = 0\) be concurrent. If the image of the point \((1, 2)\) in the line \(2x - 3y + \lambda = 0\) is \(\left(\frac{57}{13}, \frac{-40}{13}\right)\), then \(|\alpha\lambda|\) is equal to"),
  opts("91", "101", "84", "113"),
  ["A"],
  p(r"Mid point of \((1, 2)\) & \(\left(\frac{57}{13}, \frac{-40}{13}\right)\) is \(\left(\frac{70}{26}, \frac{-14}{26}\right)\)",
    r"\(\therefore 2 \times \frac{70}{26} + 3 \times \frac{14}{26} + \lambda = 0\)",
    r"\(\frac{140 + 42}{26} + \lambda = 0\)",
    r"\(\lambda = -7\)",
    r"Line are concurrent \(\begin{vmatrix} 3 & -4 & -\alpha \\ 8 & -11 & -33 \\ 2 & -3 & \lambda \end{vmatrix} = 0\)",
    r"\(\therefore \begin{vmatrix} 3 & -4 & -\alpha \\ 8 & -11 & -33 \\ 2 & -3 & -7 \end{vmatrix} = 0\)",
    r"\(\Rightarrow \begin{vmatrix} 3 & -1 & -\alpha + 12 \\ 8 & -3 & 0 \\ 2 & -1 & 2 \end{vmatrix} = 0\)",
    r"\(\Rightarrow (-\alpha + 12)(-8 + 6) - 0 + (2)(-9 + 8) = 0\)",
    r"\(2\alpha - 24 - 2 = 0\)",
    r"\(2\alpha = 26\)",
    r"\(\alpha = 13\)",
    r"\(\therefore |\lambda\alpha| = |-7 \times 13| = 91\)"))

at(12)

q(18, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) and \(\beta\) are the roots of the equation \(2z^2 - 3z - 2i = 0\), where \(i = \sqrt{-1}\), then \(16\,\mathrm{Re}\left(\frac{\alpha^{19} + \beta^{19} + \alpha^{11} + \beta^{11}}{\alpha^{15} + \beta^{15}}\right) \cdot \mathrm{Im}\left(\frac{\alpha^{19} + \beta^{19} + \alpha^{11} + \beta^{11}}{\alpha^{15} + \beta^{15}}\right)\) is equal to"),
  opts("398", "409", "441", "312"),
  ["C"],
  p(r"\(\alpha\) is a root of \(2z^2 - 3z - 2i = 0\)",
    r"\(\therefore 2\alpha^2 - 3\alpha - 2i = 0\)",
    r"\(\Rightarrow 2\alpha^2 - 2i = 3\alpha\)",
    r"\(\Rightarrow \alpha - \frac{i}{\alpha} = \frac{3}{2}\)",
    r"\(\Rightarrow \alpha^2 - \frac{1}{\alpha^2} - 2i = \frac{9}{4}\)",
    r"\(\Rightarrow \alpha^2 - \frac{1}{\alpha^2} = \frac{9}{4} + 2i\)",
    r"\(\Rightarrow \alpha^4 + \frac{1}{\alpha^4} - 2 = \frac{81}{16} - 4 + 9i\)",
    r"\(\Rightarrow \alpha^4 + \frac{1}{\alpha^4} = \frac{81 - 32}{16} + 9i = \frac{49}{16} + 9i\)",
    r"\(\Rightarrow\) Similarly \(\beta^4 + \frac{1}{\beta^4} = \frac{49}{16} + 9i\)",
    r"Now \(\frac{\alpha^{19} + \beta^{19} + \alpha^{11} + \beta^{11}}{\alpha^{15} + \beta^{15}} = \frac{\alpha^{15}\left(\alpha^4 + \frac{1}{\alpha^4}\right) + \beta^{15}\left(\beta^4 + \frac{1}{\beta^4}\right)}{\alpha^{15} + \beta^{15}}\)",
    r"\(= \frac{\left(\frac{49}{16} + 9i\right)(\alpha^{15} + \beta^{15})}{\alpha^{15} + \beta^{15}} = \frac{49}{16} + 9i\)",
    r"\(\therefore\) Ans. \(= 16 \times \frac{49}{16} \times 9 = 441\)"))

q(19, "Conic Sections",
  p(r"Let circle C be the image of \(x^2 + y^2 - 2x + 4y - 4 = 0\) in the line \(2x - 3y + 5 = 0\) and A be the point on C such that OA is parallel to x-axis and A lies on the right hand side of the centre O of C. If \(B(\alpha, \beta)\), with \(\beta \lt 4\), lies on C such that the length of the arc AB is \(\left(\frac{1}{6}\right)^{th}\) of the perimeter of C, then \(\beta - \sqrt{3}\alpha\) is equal to"),
  opts(r"\(4 - \sqrt{3}\)", "3", r"\(3 + \sqrt{3}\)", "4"),
  ["D"],
  p(img(19, 13, (567, 145, 822, 357), "circle with centre O(−3, 4), A to the right of O on the horizontal through O, B below with angle AOB = 60°, (−3, 0) marked on the x-axis"),
    r"Centre \((1, -2)\), \(r = \sqrt{1 + 4 + 4} = 3\)",
    r"Image of \((1, -2)\) in \(2x - 3y + 5 = 0\) is",
    r"\(\frac{x - 1}{2} = \frac{y + 2}{-3} = \frac{-2(2 + 6 + 5)}{4 + 9}\)",
    r"\(\frac{x - 1}{2} = \frac{y + 2}{-3} = -2\)",
    r"\(x = -3\), \(y = 4\)",
    r"\(\therefore\) Equation of C : \((x + 3)^2 + (y - 4)^2 = 9\)",
    r"\(A(-3 + 3\cos\theta, 4 + 3\sin\theta)\), \(O(-3, 4)\)",
    r"\(m_{OA} = \frac{3\sin\theta}{3\cos\theta} = 0 \Rightarrow \theta = 0\)",
    r"\(A(0, 4)\)",
    r"\(P = 2\pi r = 6\pi\)",
    r"L of A, \(\ell = r\theta \Rightarrow \pi = 3\theta\)",
    r"\(\theta = \pi/3\)",
    r"\(B\left(-3 + \frac{3}{2}, 4 - \frac{3\sqrt{3}}{2}\right)\)",
    r"\(B\left(-\frac{3}{2}, 4 - \frac{3\sqrt{3}}{2}\right)\)",
    r"\(\therefore \beta - \sqrt{3}\alpha = 4 - \frac{3\sqrt{3}}{2} + \frac{3\sqrt{3}}{2} = 4\)"))

at(13)

q(20, "Sequences and Series",
  p(r"Let \(S_n = \frac{1}{2} + \frac{1}{6} + \frac{1}{12} + \frac{1}{20} + \ldots\) upto n terms. If the sum of the first six terms of an A.P. with first term \(-p\) and common difference p is \(\sqrt{2026S_{2025}}\), then the absolute difference between 20th and 15th terms of the A.P. is"),
  opts("20", "25", "90", "45"),
  ["B"],
  p(r"\(T_n\) of \(\frac{1}{2} + \frac{1}{6} + \frac{1}{12} + \ldots\) is \(\frac{1}{n^2 + n} = \frac{1}{n(n+1)}\)",
    r"\(S_{2025} = \sum_{n=1}^{2025}\left(\frac{1}{n} - \frac{1}{n+1}\right)\)",
    r"\(= \left(\frac{1}{1} - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \ldots + \left(\frac{1}{2025} - \frac{1}{2026}\right)\)",
    r"\(= 1 - \frac{1}{2026} = \frac{2025}{2026}\)",
    "Now,",
    r"\(\sqrt{2026 \times \frac{2025}{2026}} = \frac{6}{2}[-2p + (6 - 1)p]\)",
    r"\(45 = 3(3p)\)",
    r"\(p = 5\)",
    "Now,",
    r"\(A_{20} - A_{15} = [-5 + (19)(5)] - [-5 + (14)(5)] = 95 - 70 = 25\)"),
  status="NEEDS_REVIEW",
  note="Resonance prints the answer as option 3 (90), but its own working gives 25 (option 2), and so does a check: S₂₀₂₅ = 2025/2026, 9p = 45, p = 5, a₂₀ − a₁₅ = 5p = 25. Option 2 is used; confirm against NTA's key.")

at(14)

q(21, "Differential Equations",
  p(r"Let f be a differentiable function such that \(2(x + 2)^2 f(x) - 3(x + 2)^2 = 10\int_0^x (t + 2)f(t)\,dt\), \(x \ge 0\). Then f(2) is equal to ______."),
  [], {"value": 19, "tolerance": 0},
  p(r"\(2(x + 2)^2 f(x) - 3(x + 2)^2 = 10\int_0^x (t + 2)f(t)\,dt\)",
    r"\(4(x + 2)f(x) + (x + 2)^2 f'(x) - 6(x + 2) = 10(x + 2)f(x)\)",
    r"\(4f(x) + 2(x + 2)f'(x) - 6 = 10f(x)\)",
    r"\(2(x + 2)\frac{dy}{dx} = 6y + 6\)",
    r"\(\int \frac{dy}{y + 6} = 3\int \frac{dx}{x + 2}\)",
    r"\(\ln(y + 3) = -\ln(x + 2) + \ln c \Rightarrow y + 1 = c(x + 2)^3\)",
    r"\((x + 2)^2 f(x) + 3(x + 2)^2 = \int_0^x (t + 2)f(t)\,dt\)",
    r"put \(x = 0\)",
    r"\(8f(0) - 12 = 0\)",
    r"\(f(0) = -\frac{3}{2}\) ______(2)",
    r"put \(x = 0\) is equation (1)",
    r"\(\frac{3}{2} + 1 = c \cdot 8\)",
    r"\(c = \frac{5}{16}\)",
    r"\(\therefore (y + 1) = \frac{5}{16}(x + 2)^3\)",
    r"then \(x = 2\)",
    r"\(y(2) = \frac{5}{16} \times 64 - 1 = 20 - 1 = 19\)"),
  note="The source's working has several slips (a missing factor 2 in the derivative step, dy/(y+6) and ln(y+3) for dy/(y+1) and ln(y+1), f(0) = −3/2 for +3/2, and a wrongly copied equation). The intended steps give y + 1 = c(x+2)³, f(0) = 3/2, c = 5/16 and f(2) = 19, so the answer is right.")

q(22, "Permutations and Combinations",
  p("The number of 3-digit numbers, that are divisible by 2 and 3, but not divisible by 4 and 9, is"),
  [], {"value": 125, "tolerance": 0},
  p("Required numbers are which are divisible by 6 are 102, 108, 114, …. 996",
    "(Total numbers are 150)",
    "Now",
    "Numbers which are divisible by 36 are 108, 144, …. 972",
    "(Total numbers are 25)",
    "Therefore, the required three digit numbers which are divisible by 6 and not by 36 are 150 − 25 = 125."))

at(15)

q(23, "Sets",
  p(r"Let \(S = \left\lbrace p_1, p_2, \ldots, p_{10} \right\rbrace\) be the of first ten prime number. Let \(A = S \cup P\), where P is the set of all possible products of distinct elements of S. Then the number of all ordered pairs \((x, y)\), \(x \in S\), \(y \in A\) such that x divides y is"),
  [], {"value": 5120, "tolerance": 0},
  p(r"\(S = \left\lbrace 2, 3, 5, 7, 11, 13, 17, 19, 23, 29 \right\rbrace\)",
    r"Number of multiple of 2 in \(A = {}^9C_0 + {}^9C_1 + {}^9C_2 + \ldots + {}^9C_9 = 2^9 = 512\)",
    r"\(\therefore\) Similarly number of multiple of each prime in A = 512",
    r"\(\therefore\) total ordered pair \((x, y) : x \in S, y \in A\)",
    r"\(= 10 \times 512 = 5120\)"))

q(24, "Matrices",
  p(r"Let A be a \(3 \times 3\) matrix such that \(X^TAX = O\) for all nonzero \(3 \times 1\) matrices \(X = \begin{bmatrix} x \\ y \\ z \end{bmatrix}\). If \(A\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 4 \\ -5 \end{bmatrix}\), \(A\begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 4 \\ -8 \end{bmatrix}\), and \(\det(\mathrm{adj}(2(A + I))) = 2^\alpha \cdot 3^\beta \cdot 5^\gamma\), \(\alpha, \beta, \gamma \in \mathbb{N}\), then \(\alpha^2 + \beta^2 + \gamma^2\) is"),
  [], {"value": 44, "tolerance": 0},
  p(r"\(\because x'Ax = 0 \therefore [x, y, z]\begin{bmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \end{bmatrix} = 0\)",
    r"\(\Rightarrow [a_1x + a_2y + a_3z \quad b_1x + b_2y + b_3z \quad c_1x + c_2y + c_3z]\begin{bmatrix} x \\ y \\ z \end{bmatrix} = 0\)",
    r"\(\Rightarrow x(a_1x + a_2y + a_3z) + y(b_1x + b_2y + b_3z) + z(c_1x + c_2y + c_3z) = 0\)",
    r"\(\Rightarrow a_1x^2 + (a_2 + b_1)xy + b_2y^2 + (b_3 + c_2)yz + c_3z^2 + (a_3 + c_1)xz = 0\)",
    r"\(a_1 = b_2 = c_3 = 0\), \(a_2 + b_1 = 0\), \(b_3 + c_2 = 0\), \(a_3 + c_1 = 0\)",
    r"Now \(A\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 4 \\ -5 \end{bmatrix} \Rightarrow a_1 + b_1 + c_1 = 1,\ a_2 + b_2 + c_2 = 4,\ a_3 + b_3 + c_3 = -5\)",
    r"& \(A\begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 4 \\ -8 \end{bmatrix} \Rightarrow a_1 + 2b_1 + c_1 = 0,\ a_2 + 2b_2 + c_2 = 4,\ a_3 + 2b_3 + c_3 = -8\)",
    r"\(\therefore b_1 = -1\), \(b_2 = 0\), \(c_2 = 3\) \(\quad \therefore a_2 = 1\), \(b_3 = -3\), \(c_1 = 2\), \(a_3 = -2\)",
    r"\(\therefore A = \begin{bmatrix} 0 & -1 & 2 \\ 1 & 0 & 3 \\ -2 & -3 & 0 \end{bmatrix} \quad \therefore A + I = \begin{bmatrix} 1 & -1 & 2 \\ 1 & 1 & 3 \\ -2 & -3 & 1 \end{bmatrix}\)",
    r"\(|A + I| = 1 \cdot (1 + 9) + 1(1 + 6) + 2(-3 + 2) = 10 + 7 - 2 = 15\)",
    r"\(|\mathrm{adj}(2(A + I))| = |2^2\,\mathrm{adj}(A + I)|\)",
    r"\(= 4^3 \cdot |A + I|^2\)",
    r"\(= 2^6 \cdot 15^2 = 2^6 \cdot 3^2 \cdot 5^2\)",
    r"\(\therefore \alpha^2 + \beta^2 + \gamma^2 = 36 + 4 + 4 = 44\)"))

at(16)

q(25, "Inverse Trigonometric Functions",
  p(r"If for some \(\alpha, \beta\); \(\alpha \le \beta\), \(\alpha + \beta = 8\) and \(\sec^2(\tan^{-1}\alpha) + \operatorname{cosec}^2(\cot^{-1}\beta) = 36\), then \(\alpha^2 + \beta\) is ______."),
  [], {"value": 14, "tolerance": 0},
  p(r"\(1 + \tan^2(\tan^{-1}\alpha) + 1 + \cot^2(\cot^{-1}\beta) = 36\)",
    r"\(2 + \alpha^2 + \beta^2 = 36\)",
    r"\(\alpha^2 + \beta^2 = 34\)",
    r"\((\alpha + \beta)^2 - 2\alpha\beta = 34\)",
    r"\(8^2 - 2\alpha\beta = 34 \Rightarrow 2\alpha\beta = 30 \Rightarrow \alpha\beta = 15\)",
    r"So, \(\alpha + \beta = 8\) and \(\alpha\beta = 15\)",
    r"\(\alpha = 3, \beta = 5\ (\alpha \le \beta)\)",
    r"\(\therefore \alpha^2 + \beta = 9 + 5 = 14\)"))


paper.save()
