"""3 Sep 2020 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-03-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Matrices",
  p(r"Let A be a \(3 \times 3\) matrix such that \(\text{adj } A = \begin{bmatrix} 2 & -1 & 1 \\ -1 & 0 & 2 \\ 1 & -2 & -1 \end{bmatrix}\) and \(B = \text{adj}(\text{adj } A)\).",
    r"If \(|A| = \lambda\) and \(|(B^{-1})^T| = \mu\), then the ordered pair, \((|\lambda|, \mu)\) is equal to"),
  opts(r"\(\left(3, \frac{1}{81}\right)\)", r"\(\left(9, \frac{1}{9}\right)\)", r"\((3, 81)\)", r"\(\left(9, \frac{1}{81}\right)\)"),
  ["A"],
  p(r"\(|\text{adj } A| = |A|^2 = 9\)",
    r"\(\Rightarrow |A| = \pm 3 = \lambda \Rightarrow |\lambda| = 3\)",
    r"\(\Rightarrow |B| = |\text{adj } A|^2 = 81\)",
    r"\(\Rightarrow |(B^{-1})^T| = |B^{-1}| = |B|^{-1} = \frac{1}{|B|} = \frac{1}{81} = \mu\)"))

q(2, "Differential Equations",
  p(r"If \(x^3\,dy + xy\,dx = x^2\,dy + 2y\,dx\); \(y(2) = e\) and \(x \gt 1\), then \(y(4)\) is equal to :"),
  opts(r"\(\frac{\sqrt{e}}{2}\)", r"\(\frac{1}{2} + \sqrt{e}\)", r"\(\frac{3}{2}\sqrt{e}\)", r"\(\frac{3}{2} + \sqrt{e}\)"),
  ["C"],
  p(r"\(x^3\,dy + xy\,dx = 2y\,dx + x^2\,dy\)",
    r"\(\Rightarrow (x^3 - x^2)\,dy = (2 - x)\,y\,dx\)",
    r"\(\Rightarrow \frac{dy}{y} = \frac{2 - x}{x^2(x - 1)}\,dx\)",
    r"\(\Rightarrow \int \frac{dy}{y} = \int \frac{2 - x}{x^2(x - 1)}\,dx\) .....(i)",
    r"Let \(\frac{2 - x}{x^2(x - 1)} = \frac{A}{x} + \frac{B}{x^2} + \frac{C}{x - 1}\)",
    r"\(\Rightarrow 2 - x = A(x - 1) + B(x - 1) + Cx^2\)",
    r"\(\Rightarrow C = 1,\ B = -2\) and \(A = -1\)",
    r"\(\Rightarrow \int \frac{dy}{y} = \int \left(\frac{-1}{x} - \frac{2}{x^2} + \frac{1}{x - 1}\right)dx\)",
    r"\(\Rightarrow \ell n\,y = -\ell n\,x + \frac{2}{x} + \ell n\,|x - 1| + C\)",
    r"\(\because y(2) = e\)",
    r"\(\Rightarrow 1 = -\ell n\,2 + 1 + 0 + C\)",
    r"\(\Rightarrow C = \ell n\,2\)",
    r"\(\Rightarrow \ell n\,y = -\ell n\,x + \frac{2}{x} + \ell n\,|x - 1| + \ell n\,2\)",
    r"at \(x = 4\)",
    r"\(\Rightarrow \ell n\,y(4) = -\ell n\,4 + \frac{1}{2} + \ell n\,3 + \ell n\,2\)",
    r"\(\Rightarrow \ell n\,y(4) = \ell n\left(\frac{3}{2}\right) + \frac{1}{2} = \ell n\left(\frac{3}{2}e^{1/2}\right)\)",
    r"\(\Rightarrow y(4) = \frac{3}{2}e^{1/2}\)"))

at(4)

q(3, "Sequences and Series",
  p(r"If the sum of the series \(20 + 19\frac{3}{5} + 19\frac{1}{5} + 18\frac{4}{5} + \ldots\) upto \(n^{th}\) term is 488 and the \(n^{th}\) term is negative, then :"),
  opts(r"\(n^{th}\) term is \(-4\frac{2}{5}\)", r"\(n = 41\)", r"\(n^{th}\) term is \(-4\)", r"\(n = 60\)"),
  ["C"],
  p(r"\(488 = \frac{n}{2}\left[2\left(\frac{100}{5}\right) + (n - 1)\left(-\frac{2}{5}\right)\right]\)",
    r"\(488 = \frac{n}{2}(101 - n) \Rightarrow n^2 - 101n + 2440 = 0\)",
    r"\(\Rightarrow n = 61\) or \(40\)",
    r"For \(n = 40 \Rightarrow T_n \gt 0\)",
    r"For \(n = 61 \Rightarrow T_n \lt 0\)",
    r"\(T_n = \frac{100}{5} + (61 - 1)\left(-\frac{2}{5}\right) = -4\)"))

q(4, "Complex Numbers and Quadratic Equations",
  p(r"The set of all real values of \(\lambda\) for which the quadratic equation \((\lambda^2 + 1)x^2 - 4\lambda x + 2 = 0\) always have exactly one root in the interval \((0, 1)\) is :"),
  opts(r"\((-3, -1)\)", r"\((0, 2)\)", r"\((1, 3]\)", r"\((2, 4]\)"),
  ["C"],
  p(r"\(f(0)\,f(1) \le 0\)",
    r"\(\Rightarrow 2(\lambda^2 + 1 - 4\lambda + 2) \le 0 \Rightarrow 2(\lambda^2 - 4\lambda + 3) \le 0\)",
    r"\((\lambda - 1)(\lambda - 3) \le 0\)",
    r"\(\Rightarrow \lambda \in [1, 3]\)",
    r"But at \(\lambda = 1\), both roots are 1 so \(\lambda \ne 1\)"))

q(5, "Relations and Functions",
  p(r"Let \(R_1\) and \(R_2\) be two relations defined as follows :",
    r"\(R_1 = \{(a, b) \in \mathbb{R}^2 : a^2 + b^2 \in \mathbb{Q}\}\) and \(R_2 = \{(a, b) \in \mathbb{R}^2 : a^2 + b^2 \notin \mathbb{Q}\}\),",
    r"where \(\mathbb{Q}\) is the set of all rational numbers, then"),
  opts(r"\(R_1\) is transitive but \(R_2\) is not transitive.", r"\(R_2\) is transitive but \(R_1\) is not transitive.",
       r"Neither \(R_1\) nor \(R_2\) is transitive", r"\(R_1\) and \(R_2\) are both transitive."),
  ["C"],
  p(r"For \(R_1\) let \(a = 1 + \sqrt{2},\ b = 1 - \sqrt{2},\ c = 8^{1/4}\)",
    r"\(aR_1b \Rightarrow a^2 + b^2 = (1 + \sqrt{2})^2 + (1 - \sqrt{2})^2 = 6 \in \mathbb{Q}\)",
    r"\(bR_1c \Rightarrow b^2 + c^2 = (1 - \sqrt{2})^2 + (8^{1/4})^2 = 3 \in \mathbb{Q}\)",
    r"\(aR_1c \Rightarrow a^2 + c^2 = (1 + \sqrt{2})^2 + (8^{1/4})^2 = 3 + 4\sqrt{2} \notin \mathbb{Q}\)",
    r"\(\therefore R_1\) is not transitive.",
    r"For \(R_2\) let \(a = 1 + \sqrt{2},\ b = \sqrt{2},\ c = 1 - \sqrt{2}\)",
    r"\(aR_2b \Rightarrow a^2 + b^2 = (1 + \sqrt{2})^2 + (\sqrt{2})^2 = 5 + 2\sqrt{2} \notin \mathbb{Q}\)",
    r"\(bR_2c \Rightarrow b^2 + c^2 = (\sqrt{2})^2 + (1 - \sqrt{2})^2 = 5 - 2\sqrt{2} \notin \mathbb{Q}\)",
    r"\(aR_2c \Rightarrow a^2 + c^2 = (1 + \sqrt{2})^2 + (1 - \sqrt{2})^2 = 6 \in \mathbb{Q}\)",
    r"\(\therefore R_2\) is not transitive."))

at(5)

q(6, "Three Dimensional Geometry",
  p(r"The Plane which bisects the line joining the points \((4, -2, 3)\) and \((2, 4, -1)\) at right angles also passes through the point :"),
  opts(r"\((0, -1, 1)\)", r"\((4, 0, -1)\)", r"\((4, 0, 1)\)", r"\((0, 1, -1)\)"),
  ["B"],
  p(img(6, 5, (170, 525, 470, 705), "Plane perpendicular to the line joining A(4, -2, 3) and B(2, 4, -1), meeting it at the mid point P"),
    r"Mid point \(P \equiv (3, 1, 1)\)",
    "Normal of plane is along the line AB.",
    r"D.R.'s of normal \(= 4 - 2,\ -2 - 4,\ 3 - (-1) = 2, -6, 4 = 1, -3, 2\)",
    r"Plane \(\rightarrow 1(x - 3) - 3(y - 1) + 2(z - 1) = 0\)",
    r"\(\Rightarrow x - 3y + 2z - 2 = 0\)"))

q(7, "Sets",
  p(r"Let p, q, r be three statements such that the truth value of \((p \wedge q) \rightarrow (\sim q \vee r)\) is F. Then the truth values of p, q, r are respectively :"),
  opts("T, T, F", "T, T, T", "T, F, T", "F, T, F"),
  ["A"],
  p(r"\((p \wedge q)\) should be TRUE and \((\sim q \vee r)\) should be FALSE."))

q(8, "Straight Lines",
  p(r"If a \(\triangle ABC\) has vertices \(A(-1, 7)\), \(B(-7, 1)\) and \(C(5, -5)\), then its orthocentre has coordinates:"),
  opts(r"\((-3, 3)\)", r"\((3, -3)\)", r"\(\left(-\frac{3}{5}, \frac{3}{5}\right)\)", r"\(\left(\frac{3}{5}, -\frac{3}{5}\right)\)"),
  ["A"],
  p(img(8, 6, (240, 120, 680, 430), "Triangle ABC with A(-1, 7) at the top, B(-7, 1) at the lower left and C(5, -5) at the lower right; altitudes AD, BE and CF meet at the orthocentre H"),
    r"\(m_{BC} = \frac{6}{-12} = -\frac{1}{2}\)",
    r"\(\therefore\) Equation of AD is \(y - 7 = 2(x + 1)\)",
    r"\(y = 2x + 9\) ..................(1)",
    r"\(m_{AC} = \frac{12}{-6} = -2\)",
    r"\(\therefore\) Equation of BE is",
    r"\(y - 1 = \frac{1}{2}(x + 7)\)",
    r"\(y = \frac{x}{2} + \frac{9}{2}\) ..................(2)",
    "by (1) and (2)",
    r"\(2x + 9 = \frac{x + 9}{2}\)",
    r"\(\Rightarrow 4x + 18 = x + 9\)",
    r"\(\Rightarrow 3x = 9 \Rightarrow x = -3\)",
    r"\(\therefore y = 3\)"))

q(9, "Application of Derivatives",
  p(r"Suppose \(f(x)\) is a polynomial of degree four, having critical points at \(-1, 0, 1\). If \(T = \{x \in \mathbb{R} \mid f(x) = f(0)\}\), then the sum of squares of all the elements of T is :"),
  opts("4", "6", "2", "8"),
  ["A"],
  p(r"\(f'(x) = k \cdot x(x + 1)(x - 1) = k(x^3 - x)\)",
    r"\(\Rightarrow f(x) = k\left(\frac{x^4}{4} - \frac{x^2}{2}\right) + C\)",
    r"\(\Rightarrow f(0) = C\)",
    r"\(\Rightarrow f(x) = f(0)\)",
    r"\(\Rightarrow k\,\frac{(x^4 - 2x^2)}{4} + C = C\)",
    r"\(\Rightarrow x^2(x^2 - 2) = 0\)",
    r"\(\Rightarrow x = 0, \sqrt{2}, -\sqrt{2}\)",
    r"\(\Rightarrow T = \{0, \sqrt{2}, -\sqrt{2}\}\)"))

at(7)

q(10, "Binomial Theorem",
  p(r"If the term independent of x in the expansion of \(\left(\frac{3}{2}x^2 - \frac{1}{3x}\right)^9\) is k, then 18k is equal to:"),
  opts("11", "5", "9", "7"),
  ["D"],
  p(r"\(T_{r+1} = {}^9C_r\left(\frac{3x^2}{2}\right)^{9-r}\left(-\frac{1}{3x}\right)^r\)",
    r"\(= {}^9C_r\left(\frac{3}{2}\right)^{9-r}\left(-\frac{1}{3}\right)^r x^{18-3r}\)",
    r"for the term independent of x put \(r = 6\)",
    r"\(\Rightarrow T_7 = {}^9C_6\left(\frac{3}{2}\right)^3\left(-\frac{1}{3}\right)^6 = {}^9C_3\left(\frac{1}{6}\right)^3 = \frac{9 \times 8 \times 7}{3 \times 2 \times 1}\left(\frac{1}{6}\right)^3 = \left(\frac{7}{18}\right)\)"))

q(11, "Complex Numbers and Quadratic Equations",
  p(r"If \(z_1, z_2\) are complex numbers such that \(\text{Re}(z_1) = |z_1 - 1|\) and \(\text{Re}(z_2) = |z_2 - 1|\) and \(\arg(z_1 - z_2) = \frac{\pi}{6}\), then \(\text{Im}(z_1 + z_2)\) is equal to :"),
  opts(r"\(2\sqrt{3}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{1}{\sqrt{3}}\)", r"\(\frac{2}{\sqrt{3}}\)"),
  ["A"],
  p(r"\(|z_1 - 1| = \text{Re}(z_1)\). Let \(z_1 = x_1 + iy_1\) and \(z_2 = x_2 + iy_2\)",
    r"\((x_1 - 1)^2 + y_1^2 = x_1^2\)",
    r"\(y_1^2 - 2x_1 + 1 = 0\) .......(1)",
    r"\(|z_2 - 1| = \text{Re}(z_2)\)",
    r"\((x_2 - 1)^2 + y_2^2 = x_2^2\)",
    r"\(y_2^2 - 2x_2 + 1 = 0\) ......(2)",
    r"\(y_1^2 - y_2^2 - 2(x_1 - x_2) = 0\)",
    r"\((y_1 - y_2)(y_1 + y_2) = 2(x_1 - x_2)\)",
    r"\(y_1 + y_2 = 2\left(\frac{x_1 - x_2}{y_1 - y_2}\right)\) .....(3)",
    r"\(\arg(z_1 - z_2) = \frac{\pi}{6}\)",
    r"\(\tan^{-1}\left(\frac{y_1 - y_2}{x_1 - x_2}\right) = \frac{\pi}{6}\)",
    r"\(\frac{y_1 - y_2}{x_1 - x_2} = \frac{1}{\sqrt{3}}\) .....(4)",
    r"\(\therefore y_1 + y_2 = 2\sqrt{3} \Rightarrow \text{Im}(z_1 + z_2) = 2\sqrt{3}\)"))

at(8)

q(12, "Statistics",
  p(r"Let \(x_i\) \((1 \le i \le 10)\) be ten observation of a random variable X. If \(\sum_{i=1}^{10}(x_i - p) = 3\) and \(\sum_{i=1}^{10}(x_i - p)^2 = 9\) where \(0 \ne p \in \mathbb{R}\), then the standard deviation of these observations is:"),
  opts(r"\(\frac{4}{5}\)", r"\(\sqrt{\frac{3}{5}}\)", r"\(\frac{9}{10}\)", r"\(\frac{7}{10}\)"),
  ["C"],
  p(r"S.D. \(= \sqrt{\frac{\sum_{i=1}^{10}(x_i - p)^2}{10} - \left(\frac{\sum_{i=1}^{10}(x_i - p)}{10}\right)^2}\)",
    r"\(= \sqrt{\frac{9}{10} - \left(\frac{3}{10}\right)^2} = \frac{9}{10}\)"))

q(13, "Probability",
  p("The probability that a randomly chosen 5-digit number is made from exactly two digits is:"),
  opts(r"\(\frac{135}{10^4}\)", r"\(\frac{150}{10^4}\)", r"\(\frac{134}{10^4}\)", r"\(\frac{121}{10^4}\)"),
  ["A"],
  p(r"total \(= 9(10^4)\)",
    r"fav. way \(= {}^9C_2\,(2^5 - 2) + {}^9C_1\,(2^4 - 1) = 36(30) + 9(15) = 1080 + 135\)",
    r"Prob \(= \frac{36 \times 30 + 9 \times 15}{9 \times 10^4} = \frac{4 \times 30 + 15}{10^4} = \frac{135}{10^4}\)"))

q(14, "Vector Algebra",
  p(r"Let \(a, b, c \in \mathbb{R}\) be such that \(a^2 + b^2 + c^2 = 1\). If \(a\cos\theta = b\cos\left(\theta + \frac{2\pi}{3}\right) = c\cos\left(\theta + \frac{4\pi}{3}\right)\), where \(\theta = \frac{\pi}{9}\), then the angle between the vectors \(a\hat{i} + b\hat{j} + c\hat{k}\) and \(b\hat{i} + c\hat{j} + a\hat{k}\) is:"),
  opts("0", r"\(\frac{2\pi}{3}\)", r"\(\frac{\pi}{2}\)", r"\(\frac{\pi}{9}\)"),
  ["C"],
  p(r"\(a\cos\theta = b\cos\left(\theta + \frac{2\pi}{3}\right) = c\cos\left(\theta + \frac{4\pi}{3}\right) = k\)",
    r"\(a = \frac{k}{\cos\theta},\ b = \frac{k}{\cos\left(\theta + \frac{2\pi}{3}\right)},\ c = \frac{k}{\cos\left(\theta + \frac{4\pi}{3}\right)}\)",
    r"\(ab + bc + ca = k^2\,\frac{\left[\cos\left(\theta + \frac{4\pi}{3}\right) + \cos\theta + \cos\left(\theta + \frac{2\pi}{3}\right)\right]}{\cos\left(\theta + \frac{4\pi}{3}\right)\cos\theta\cos\left(\theta + \frac{2\pi}{3}\right)}\)",
    r"\(= k^2\left[\frac{\cos\theta + 2\cos(\theta + \pi)\cdot\cos\left(\frac{\pi}{3}\right)}{\cos\theta\cdot\cos\left(\theta + \frac{2\pi}{3}\right)\cdot\cos\left(\theta + \frac{4\pi}{3}\right)}\right]\)",
    r"\(= k^2\left[\frac{\cos\theta - 2\cos\theta\cdot\frac{1}{2}}{\cos\theta\cdot\cos\left(\theta + \frac{2\pi}{3}\right)\cdot\cos\left(\theta + \frac{4\pi}{3}\right)}\right] = 0\)",
    r"\(\cos\phi = \frac{(a\hat{i} + b\hat{j} + c\hat{k})\cdot(b\hat{i} + c\hat{j} + a\hat{k})}{\sqrt{a^2 + b^2 + c^2}\cdot\sqrt{b^2 + c^2 + a^2}} = ab + bc + ca = 0\)",
    r"\(\phi = \frac{\pi}{2}\)"))

at(9)

q(15, "Application of Derivatives",
  p(r"If the surface area of a cube is increasing at a rate of \(3.6\ \text{cm}^2/\text{sec}\), retaining its shape; then the rate of change of its volume (in \(\text{cm}^3/\text{sec}\)), when the length of a side of the cube is 10 cm, is:"),
  opts("20", "10", "18", "9"),
  ["D"],
  p(r"\(S = 6a^2 \Rightarrow \frac{ds}{dt} = 12a\cdot\frac{da}{dt} = 3.6 \Rightarrow 12(10)\frac{da}{dt} = 3.6 \Rightarrow \frac{da}{dt} = 0.03\)",
    r"\(V = a^3 \Rightarrow \frac{dv}{dt} = 3a^2\cdot\frac{da}{dt} = 3(10)^2\cdot\left(\frac{3}{100}\right) = 9\)"))

q(16, "Limits and Derivatives",
  p(r"\(\lim_{x \to a} \frac{(a + 2x)^{1/3} - (3x)^{1/3}}{(3a + x)^{1/3} - (4x)^{1/3}}\) \((a \ne 0)\) is equal to:"),
  opts(r"\(\left(\frac{2}{9}\right)\left(\frac{2}{3}\right)^{1/3}\)", r"\(\left(\frac{2}{3}\right)^{4/3}\)", r"\(\left(\frac{2}{9}\right)^{4/3}\)", r"\(\left(\frac{2}{3}\right)\left(\frac{2}{9}\right)^{1/3}\)"),
  ["D"],
  p(r"\(\lim_{x \to a} \frac{\frac{1}{3}(a + 2x)^{-2/3}\cdot 2 - \frac{1}{3}\cdot(3x)^{-2/3}\cdot 3}{\frac{1}{3}(3a + x)^{-2/3} - \frac{1}{3}(4x)^{-2/3}\cdot 4}\)",
    r"\(= \frac{\frac{1}{3}(3a)^{-2/3}\cdot(2 - 3)}{\frac{1}{3}(4a)^{-2/3}\cdot(1 - 4)} = \frac{3^{-2/3}}{4^{-2/3}}\cdot\frac{1}{3}\)",
    r"\(= \frac{2^{4/3}}{9^{1/3}}\cdot\frac{1}{3} = \frac{2}{3}\left(\frac{2}{9}\right)^{1/3}\)"))

q(17, "Conic Sections",
  p(r"Let \(e_1\) and \(e_2\) be the eccentricities of the ellipse, \(\frac{x^2}{25} + \frac{y^2}{b^2} = 1\) \((b \lt 5)\) and the hyperbola, \(\frac{x^2}{16} - \frac{y^2}{b^2} = 1\) respectively satisfying \(e_1 e_2 = 1\). If \(\alpha\) and \(\beta\) are the distances between the foci of the ellipse and the foci of the hyperbola respectively, then the ordered pair \((\alpha, \beta)\) is equal to:"),
  opts(r"\((8, 10)\)", r"\(\left(\frac{20}{3}, 12\right)\)", r"\((8, 12)\)", r"\(\left(\frac{24}{5}, 10\right)\)"),
  ["A"],
  p(r"\(e_1 = \sqrt{1 - \frac{b^2}{25}}\); \(e_2 = \sqrt{1 + \frac{b^2}{16}}\)",
    r"\(e_1 e_2 = 1\)",
    r"\(\Rightarrow (e_1 e_2)^2 = 1 \Rightarrow \left(1 - \frac{b^2}{25}\right)\left(1 + \frac{b^2}{16}\right) = 1 \Rightarrow 1 + \frac{b^2}{16} - \frac{b^2}{25} - \frac{b^4}{25 \times 16} = 1\)",
    r"\(\Rightarrow \frac{9}{16 \cdot 25}b^2 - \frac{b^4}{25 \cdot 16} = 0 \Rightarrow b^2 = 9\)",
    r"\(e_1 = \sqrt{1 - \frac{9}{25}} = \frac{4}{5}\)",
    r"\(e_2 = \sqrt{1 + \frac{9}{16}} = \frac{5}{4}\)",
    r"\(\alpha = 2(5)(e_1) = 8\)",
    r"\(\beta = 2(4)(e_2) = 10\)",
    r"\((\alpha, \beta) = (8, 10)\)"))

at(10)

q(18, "Integrals",
  p(r"If \(\int \sin^{-1}\left(\sqrt{\frac{x}{1 + x}}\right)dx = A(x)\tan^{-1}(\sqrt{x}) + B(x) + C\), where C is a constant of integration, then the ordered pair \((A(x), B(x))\) can be :"),
  opts(r"\((x - 1, \sqrt{x})\)", r"\((x - 1, -\sqrt{x})\)", r"\((x + 1, \sqrt{x})\)", r"\((x + 1, -\sqrt{x})\)"),
  ["D"],
  p(r"\(I = \int \sin^{-1}\left(\frac{\sqrt{x}}{\sqrt{1 + x}}\right)dx\)",
    r"\(\int \tan^{-1}(\sqrt{x})\,dx = x\tan^{-1}\sqrt{x} - \int \frac{1}{1 + x}\cdot\frac{1}{2\sqrt{x}}\cdot x\,dx + C = x\tan^{-1}\sqrt{x} - \frac{1}{2}\int \frac{t\cdot 2t\,dt}{1 + t^2} + C\) \((x = t^2)\)",
    r"\(= x\tan^{-1}\sqrt{x} - \int \frac{t^2}{1 + t^2}\,dt + C = x\tan^{-1}\sqrt{x} - t + \tan^{-1}t + C = x\tan^{-1}\sqrt{x} - \sqrt{x} + \tan^{-1}\sqrt{x} + C\)",
    r"\(= (x + 1)\tan^{-1}\sqrt{x} - \sqrt{x} + C \Rightarrow A(x) = x + 1 \Rightarrow B(x) = -\sqrt{x}\)"))

q(19, "Integrals",
  p(r"If the value of the integral \(\int_0^{1/2} \frac{x^2}{(1 - x^2)^{3/2}}dx\) is \(\frac{k}{6}\), then k is equal to:"),
  opts(r"\(2\sqrt{3} + \pi\)", r"\(2\sqrt{3} - \pi\)", r"\(3\sqrt{2} + \pi\)", r"\(3\sqrt{2} - \pi\)"),
  ["B"],
  p(r"\(\frac{k}{6} = \int_0^{1/2} \frac{x^2}{(1 - x^2)^{3/2}}dx\) \(\quad x = \sin\theta;\ dx = \cos\theta\,d\theta\)",
    r"\(\Rightarrow \frac{k}{6} = \int_0^{\pi/6} \frac{\sin^2\theta}{(1 - \sin^2\theta)^{3/2}}\cdot\cos\theta\,d\theta \Rightarrow \frac{k}{6} = \int_0^{\pi/6} \frac{\sin^2\theta}{\cos^3\theta}\cdot\cos\theta\,d\theta\)",
    r"\(\Rightarrow \frac{k}{6} = \int_0^{\pi/6} \tan^2\theta\,d\theta = \int_0^{\pi/6} (\sec^2\theta - 1)\,d\theta \Rightarrow \frac{k}{6} = (\tan\theta - \theta)_0^{\pi/6} = \left(\frac{1}{\sqrt{3}} - \frac{\pi}{6}\right) = \frac{2\sqrt{3} - \pi}{6}\)",
    r"\(\Rightarrow k = 2\sqrt{3} - \pi\)"))

at(11)

q(20, "Conic Sections",
  p(r"Let the latus rectum of the parabola \(y^2 = 4x\) be the common chord to the circles \(C_1\) and \(C_2\) each of them having radius \(2\sqrt{5}\). Then, the distance between the centres of the circles \(C_1\) and \(C_2\) is:"),
  opts("12", "8", r"\(8\sqrt{5}\)", r"\(4\sqrt{5}\)"),
  ["B"],
  p(img(20, 11, (170, 275, 545, 545), "Parabola y squared equals 4x with its latus rectum LL' through the focus S(1, 0), and two circles of radius 2 root 5 with centres C1 and C2 on the x-axis passing through L and L'"),
    r"\(C_1C_2 = 2C_1S = 2\sqrt{20 - 4} = 8\)"))

q(21, "Application of Derivatives",
  p(r"If the tangent to the curve, \(y = e^x\) at a point \((c, e^c)\) and the normal to the parabola, \(y^2 = 4x\) at the point \((1, 2)\) intersect at the same point on the x-axis, then the value of c is…."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"For \((1, 2)\) of \(y^2 = 4x \Rightarrow t = 1,\ a = 1\)",
    r"normal \(\Rightarrow tx + y = 2at + at^3\)",
    r"\(\Rightarrow x + y = 3\) intersect x-axis at \((3, 0)\)",
    r"\(y = e^x \Rightarrow \frac{dy}{dx} = e^x\)",
    r"tangent \(\Rightarrow y - e^c = e^c(x - c)\)",
    r"at \((3, 0) \Rightarrow 0 - e^c = e^c(3 - c) \Rightarrow c = 4\)"))

at(12)

q(22, "Three Dimensional Geometry",
  p(r"Let a plane P contain two lines",
    r"\(\vec{r} = \hat{i} + \lambda(\hat{i} + \hat{j}),\ \lambda \in \mathbb{R}\) and",
    r"\(\vec{r} = -\hat{j} + \mu(\hat{j} - \hat{k}),\ \mu \in \mathbb{R}\).",
    r"If \(Q(\alpha, \beta, \gamma)\) is the foot of the perpendicular drawn from the point \(M(1, 0, 1)\) to P, then \(3(\alpha + \beta + \gamma)\) equals……."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Normal of plane \(= \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 0 \\ 0 & 1 & -1 \end{vmatrix}\)",
    r"\(\vec{n} = -\hat{i} + \hat{j} + \hat{k}\)",
    r"D.R.'s \(= -1, 1, 1\)",
    r"Plane \(\Rightarrow -1(x - 1) + 1(y - 0) + 1(z - 0) = 0\)",
    r"\(\Rightarrow x - y - z - 1 = 0\)",
    r"If \((x, y, z)\) is foot of perpendicular of \(M(1, 0, 1)\) on the plane then",
    r"\(\Rightarrow \frac{x - 1}{1} = \frac{y - 0}{-1} = \frac{z - 1}{-1} = \frac{-(1 - 0 - 1 - 1)}{3}\)",
    r"\(x = \frac{4}{3},\ y = -\frac{1}{3},\ z = \frac{2}{3}\)",
    r"\(\alpha + \beta + \gamma = \frac{4}{3} - \frac{1}{3} + \frac{2}{3} = \frac{5}{3}\)"))

q(23, "Sequences and Series",
  p(r"If m arithmetic means (A.Ms) and three geometric means (G.Ms) are inserted between 3 and 243 such that \(4^{th}\) A.M. is equal to \(2^{nd}\) G.M., then m is equal to :"),
  [],
  {"value": 39, "tolerance": 0},
  p(r"\(3, A_1, A_2, A_3, \ldots\ldots A_m, 243\)",
    r"\(d = \frac{243 - 3}{m + 1} = \frac{240}{m + 1}\)",
    r"\(3, G_1, G_2, G_3, 243\)",
    r"\(r = \left(\frac{243}{3}\right)^{\frac{1}{3 + 1}} = (81)^{1/4} = 3\)",
    r"\(G_2 = A_4\)",
    r"\(\Rightarrow 3(3)^2 = 3 + 4\left(\frac{240}{m + 1}\right)\)",
    r"\(\Rightarrow 27 = 3 + \frac{960}{m + 1}\)",
    r"\(\Rightarrow m + 1 = 40\)",
    r"\(\Rightarrow m = 39\)"))

at(13)

q(24, "Permutations and Combinations",
  p("The total number of 3-digit numbers, whose sum of digits is 10, is……."),
  [],
  {"value": 54, "tolerance": 0},
  p(r"Let \(xyz\) be the three digit number",
    r"\(x + y + z = 10,\ x \ge 1,\ y \ge 0,\ z \ge 0\)",
    r"\(x - 1 = t \Rightarrow x = 1 + t\), \(x - 1 \ge 0\), \(t \ge 0\)",
    r"\(t + y + z = 10 - 1\)",
    r"\(t + y + z = 9,\ 0 \le t, y, z \le 9\)",
    r"total number of non negative integral solution \(= {}^{9+3-1}C_{3-1} = {}^{11}C_2 = \frac{11 \cdot 10}{2} = 55\)",
    r"But for \(t = 9,\ x = 10\), so required number of integers \(= 55 - 1 = 54\)."))

q(25, "Determinants",
  p(r"Let S be the set of all integer solutions, \((x, y, z)\), of the system of equations",
    r"\(x - 2y + 5z = 0\)",
    r"\(-2x + 4y + z = 0\)",
    r"\(-7x + 14y + 9z = 0\)",
    r"Such that \(15 \le x^2 + y^2 + z^2 \le 150\). Then, the number of elements in the set S is equal to…."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(x - 2y + 5z = 0\) .......(i)",
    r"\(-2x + 4y + z = 0\) .......(ii)",
    r"\(-7x + 14y + 9z = 0\) .......(iii)",
    r"\(2 \times\) (i) \(+\) (ii) \(\Rightarrow z = 0\)",
    r"\(\Rightarrow x = 2y\)",
    r"\(\Rightarrow 15 \le x^2 + y^2 + z^2 \le 150\)",
    r"\(\Rightarrow 15 \le 4y^2 + y^2 \le 150\)",
    r"\(\Rightarrow 3 \le y^2 \le 30\)",
    r"\(\Rightarrow y = \pm 2, \pm 3, \pm 4, \pm 5\)",
    "⇒ 8 solutions."))

paper.save()
