"""8 Apr 2018 (offline), Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-04-08-mat")
q, img, at = paper.q, paper.img, paper.at

at(41)

q(61, "Sets",
  p(r"Two sets A and B are as under:",
    r"\(A = \{(a, b) \in \mathbf{R} \times \mathbf{R} : |a - 5| \lt 1 \text{ and } |b - 5| \lt 1\}\);",
    r"\(B = \{(a, b) \in \mathbf{R} \times \mathbf{R} : 4(a - 6)^2 + 9(b - 5)^2 \le 36\}\). Then"),
  opts(r"\(B \subset A\)", r"\(A \subset B\)", r"\(A \cap B = \phi\) (an empty set)", r"neither \(A \subset B\) nor \(B \subset A\)"),
  ["B"],
  p(r"From set A",
    r"\(|a - 5| \lt 1\) gives \(-1 \lt a - 5 \lt 1\), so \(4 \lt a \lt 6\); \(|b - 5| \lt 1\) gives \(-1 \lt b - 5 \lt 1\), so \(4 \lt b \lt 6\)",
    r"\(A = \{4 \lt a \lt 6,\ 4 \lt b \lt 6\}\)",
    r"From set B",
    r"\(\frac{(a - 6)^2}{9} + \frac{(b - 5)^2}{4} \le 1\)",
    img(61, 41, (240, 700, 790, 880), "ellipse with centre (6, 5); its vertices are marked (3, 5), (9, 5), (6, 7) and (6, 3), with the horizontal and vertical axes drawn through the centre"),
    r"\(B = \{3 \lt a \lt 9,\ 3 \lt b \lt 7\}\)",
    r"\(A \subset B\)"))

q(62, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S = \{x \in \mathbf{R} : x \ge 0 \text{ and } 2|\sqrt{x} - 3| + \sqrt{x}(\sqrt{x} - 6) + 6 = 0\}\). Then S :"),
  opts(r"is an empty set", r"contains exactly one element", r"contains exactly two elements", r"contains exactly four elements"),
  ["C"],
  p(r"\(2|\sqrt{x} - 3| + \sqrt{x}(\sqrt{x} - 6) + 6 = 0\)",
    r"Let \(\sqrt{x} = t\)",
    r"\(2|t - 3| + t^2 - 6t + 6 = 0\)",
    r"case (i) \(t \lt 3\) ...(1)",
    r"\(-2t + 6 + t^2 - 6t + 6 = 0\)",
    r"\(t^2 - 8t + 12 = 0\)",
    r"\(t = 2, 6\)",
    r"Since \(t \lt 3\), hence \(t = 2\)",
    r"\(\sqrt{x} = 2\), \(x = 4\)",
    r"case (ii) \(t \ge 3\)",
    r"\(2t - 6 + t^2 - 6t + 6 = 0\)",
    r"\(t^2 - 4t = 0\)",
    r"\(t = 4, 0\)",
    r"Since \(t \ge 3\), hence \(t = 4\)",
    r"\(\sqrt{x} = 4\), \(x = 16\)"))

at(42)

q(63, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha, \beta \in \mathbf{C}\) are the distinct roots, of the equation \(x^2 - x + 1 = 0\), then \(\alpha^{101} + \beta^{107}\) is equal to"),
  opts(r"\(-1\)", r"\(0\)", r"\(1\)", r"\(2\)"),
  ["C"],
  p(r"We have, \(x^2 - x + 1 = 0\)",
    r"\(\alpha, \beta = \frac{1 \pm \sqrt{1 - 4}}{2} = \frac{1 \pm i\sqrt{3}}{2}\)",
    r"\(\alpha = \frac{1 + i\sqrt{3}}{2} = -\omega^2\)",
    r"and \(\beta = \frac{1 - i\sqrt{3}}{2} = -\omega\)",
    r"\(\alpha^{101} + \beta^{107} = (-\omega^2)^{101} + (-\omega)^{107}\)",
    r"\(= -\omega^{202} - \omega^{107}\)",
    r"\(= -\omega - \omega^2\)",
    r"\(= -(\omega + \omega^2)\)",
    r"\(= 1\)"))

at(43)

q(64, "Determinants",
  p(r"If \(\begin{vmatrix} x - 4 & 2x & 2x \\ 2x & x - 4 & 2x \\ 2x & 2x & x - 4 \end{vmatrix} = (A + Bx)(x - A)^2\), then the ordered pair \((A, B)\) is equal to :"),
  opts(r"\((-4, -5)\)", r"\((-4, 3)\)", r"\((-4, 5)\)", r"\((4, 5)\)"),
  ["C"],
  p(r"\(\begin{vmatrix} x - 4 & 2x & 2x \\ 2x & x - 4 & 2x \\ 2x & 2x & x - 4 \end{vmatrix} = (A + Bx)(x - A)^2\)",
    r"Put \(x = 0\) both side, we get",
    r"\(\begin{vmatrix} -4 & 0 & 0 \\ 0 & -4 & 0 \\ 0 & 0 & -4 \end{vmatrix} = (A + 0)(0 - A)^2\)",
    r"\(-4^3 = A^3\)",
    r"\(A = -4\)",
    r"Put \(x = 1\) both side, we get",
    r"\(\begin{vmatrix} -3 & 2 & 2 \\ 2 & -3 & 2 \\ 2 & 2 & -3 \end{vmatrix} = (A + B)(1 - A)^2\)",
    r"\(-3(9 - 4) - 2(-6 - 4) + 2(4 + 6) = (-4 + B)(1 + 4)^2\)",
    r"\(-15 + 20 + 20 = (-4 + B) \cdot 5^2\)",
    r"\(25 = (-4 + B) \cdot 25\)",
    r"\(-4 + B = 1\)",
    r"\(B = 5\)"))

q(65, "Determinants",
  p(r"If the system of linear equations",
    r"\(x + ky + 3z = 0\)",
    r"\(3x + ky - 2z = 0\)",
    r"\(2x + 4y - 3z = 0\)",
    r"has a non-zero solution \((x, y, z)\) then \(\frac{xz}{y^2}\) is equal to"),
  opts(r"\(-10\)", r"\(10\)", r"\(-30\)", r"\(30\)"),
  ["B"],
  p(r"Linear equation has non zero solution",
    r"Hence \(\begin{vmatrix} 1 & k & 3 \\ 3 & k & -2 \\ 2 & 4 & -3 \end{vmatrix} = 0\)",
    r"\(1(-3k + 8) - k(-9 + 4) + 3(12 - 2k) = 0\)",
    r"\(-3k + 8 + 9k - 4k + 36 - 6k = 0\)",
    r"\(-4k = -44\)",
    r"\(k = 11\)",
    r"Hence equations are",
    r"\(x + 11y + 3z = 0\) ...(1)",
    r"\(3x + 11y - 2z = 0\) ...(2)",
    r"\(2x + 4y - 3z = 0\) ...(3)",
    r"add (1) and (3)",
    r"\(3x + 15y = 0\)",
    r"\(x = -5y\)",
    r"from (3) \(2x + 4y - 3z = 0\)",
    r"\(\because x = -5y\)",
    r"\(-10y + 4y - 3z = 0\)",
    r"\(-6y - 3z = 0\)",
    r"\(z = -2y\)",
    r"consider \(\frac{xz}{y^2} = \frac{(-5y)(-2y)}{y^2} = 10\)"))

at(44)

q(66, "Permutations and Combinations",
  p(r"From 6 different novels and 3 different dictionaries, 4 novels and 1 dictionary are to be selected and arranged in a row on a shelf so that the dictionary is always in the middle. The number of such arrangements is :"),
  opts(r"at least 1000", r"less than 500", r"at least 500 but less than 750", r"at least 750 but less than 1000"),
  ["A"],
  p(r"\({}^6C_4 \times {}^3C_1 \times 4!\)",
    r"\(= 45 \times 24\)",
    r"\(= 1080\)"))

at(45)

q(67, "Binomial Theorem",
  p(r"The sum of the co-efficients of all odd degree terms in the expansion of \(\left(x + \sqrt{x^3 - 1}\right)^5 + \left(x - \sqrt{x^3 - 1}\right)^5\), \((x \gt 1)\) is"),
  opts(r"\(-1\)", r"\(0\)", r"\(1\)", r"\(2\)"),
  ["D"],
  p(r"\(\left(x + \sqrt{x^3 - 1}\right)^5 + \left(x - \sqrt{x^3 - 1}\right)^5\)",
    r"\(= 2\left[{}^5C_0 (x)^5 + {}^5C_2 (x)^3 \left(\sqrt{x^3 - 1}\right)^2 + {}^5C_4 (x)^1 \left(\sqrt{x^3 - 1}\right)^4\right]\)",
    r"\(= 2[x^5 + 10x^3(x^3 - 1) + 5x(x^3 - 1)^2]\)",
    r"\(= 2[x^5 + 10x^6 - 10x^3 + 5x(x^6 - 2x^3 + 1)]\)",
    r"\(= 2[x^5 + 10x^6 - 10x^3 + 5x^7 - 10x^4 + 5x]\)",
    r"\(= 2[1 - 10 + 5 + 5]\)",
    r"\(= 2\)"))

q(68, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots, a_{49}\) be in A.P. such that \(\displaystyle\sum_{k=0}^{12} a_{4k+1} = 416\) and \(a_9 + a_{43} = 66\).",
    r"If \(a_1^2 + a_2^2 + \ldots + a_{17}^2 = 140\,m\), then m is equal to :"),
  opts(r"\(66\)", r"\(68\)", r"\(34\)", r"\(33\)"),
  ["C"],
  p(r"If \(a_1 + a_5 + a_9 + a_{13} + \ldots + a_{49} = 416\)",
    r"\(6(a_1 + a_{49}) + a_{25} = 416\)",
    r"\(6(a_1 + a_1 + 48d) + (a_1 + 24d) = 416\)",
    r"\(12(a_1 + 24d) + (a_1 + 24d) = 416\)",
    r"\(13(a_1 + 24d) = 416\)",
    r"\(a_1 + 24d = 32\) ...(1)",
    r"and \(a_9 + a_{43} = 66\)",
    r"\(a_1 + 8d + a_1 + 42d = 66\)",
    r"\(2a_1 + 50d = 66\)",
    r"\((a_1 + 25d) = 33\) ...(2)",
    r"By (1) and (2) \(d = 1\), \(a_1 = 8\)",
    r"\((a_1^2 + a_2^2 + \ldots + a_{17}^2) = 140\,m\)",
    r"\(a_1^2 + (a_1 + 1)^2 + (a_1 + 2)^2 + \ldots + (a_1 + 16)^2 = 140\,m\)",
    r"\(17a_1^2 + 2a_1(1 + 2 + 3 + \ldots + 16) + (1^2 + 2^2 + \ldots + 16^2) = 140\,m\)",
    r"\(17 \times 64 + 2 \times 8\left(\frac{16 \times 17}{2}\right) + \frac{16 \times 33 \times 17}{6} = 140\,m\)",
    r"\(1088 + 2176 + 1496 = 140\,m\)",
    r"\(4760 = 140\,m\)",
    r"\(34 = m\)"))

at(46)

q(69, "Sequences and Series",
  p(r"Let A be the sum of the first 20 terms and B be the sum of the first 40 terms of the series",
    r"\(1^2 + 2 \cdot 2^2 + 3^2 + 2 \cdot 4^2 + 5^2 + 2 \cdot 6^2 + \ldots\). If \(B - 2A = 100\lambda\), then \(\lambda\) is equal to :"),
  opts(r"\(232\)", r"\(248\)", r"\(464\)", r"\(496\)"),
  ["B"],
  p(r"Sum of first 20 terms",
    r"\(A = (1^2 + 3^2 + \ldots + 19^2) + 2(2^2 + 4^2 + \ldots + 20^2)\)",
    r"\(A = (1^2 + 2^2 + 3^2 + \ldots + 19^2 + 20^2) + (2^2 + 4^2 + \ldots + 20^2)\)",
    r"\(A = \frac{20 \times 41 \times 21}{6} + 2^2(1^2 + 2^2 + \ldots + 10^2)\)",
    r"\(A = 2870 + 4 \times \frac{10 \times 11 \times 21}{6}\)",
    r"\(A = 2870 + 1540\)",
    r"\(A = 4410\)",
    r"Now, sum of first 40 terms",
    r"\(B = (1^2 + 2^2 + \ldots + 40^2) + (2^2 + 4^2 + \ldots + 40^2)\)",
    r"\(= \frac{40 \times 41 \times 81}{6} + 2^2(1^2 + 2^2 + \ldots + 20^2)\)",
    r"\(= \frac{40 \times 41 \times 81}{6} + 4\left(\frac{20 \times 21 \times 41}{6}\right)\)",
    r"\(= 22140 + 11480\)",
    r"\(= 33620\)",
    r"So, \(B - 2A = 100\lambda\)",
    r"\(33620 - 8820 = 100\lambda\)",
    r"\(24800 = 100\lambda\)",
    r"\(\lambda = 248\)"))

at(47)

q(70, "Limits and Derivatives",
  p(r"For each \(t \in \mathbf{R}\), let \([t]\) be the greatest integer less than or equal to t.",
    r"Then \(\displaystyle\lim_{x \to 0^+} x\left(\left[\frac{1}{x}\right] + \left[\frac{2}{x}\right] + \ldots + \left[\frac{15}{x}\right]\right)\)"),
  opts(r"is equal to 0.", r"is equal to 15.", r"is equal to 120.", r"does not exist (in \(\mathbf{R}\))"),
  ["C"],
  p(r"\(\displaystyle\lim_{x \to 0^+} x\left(\left[\frac{1}{x}\right] + \left[\frac{2}{x}\right] + \ldots + \left[\frac{15}{x}\right]\right)\)",
    r"\(= \displaystyle\lim_{x \to 0^+} x\left\{\left(\frac{1}{x} + \frac{2}{x} + \ldots + \frac{15}{x}\right) - \left(\left\{\frac{1}{x}\right\} + \left\{\frac{2}{x}\right\} + \ldots + \left\{\frac{15}{x}\right\}\right)\right\}\)",
    r"where \(\{\ \}\) denotes fractional part of x",
    r"\(\displaystyle\lim_{x \to 0^+} x\left(\frac{1}{x} + \frac{2}{x} + \ldots + \frac{15}{x} - 0\right)\)",
    r"\(= 1 + 2 + \ldots + 15\)",
    r"\(= \frac{15(15 + 1)}{2}\)",
    r"\(= 15 \times 8\)",
    r"\(= 120\)"))

q(71, "Continuity and Differentiability",
  p(r"Let \(S = \{t \in \mathbf{R} : f(x) = |x - \pi| \cdot (e^{|x|} - 1)\sin|x| \text{ is not differentiable at } t\}\). Then the set S is equal to :"),
  opts(r"\(\phi\) (an empty set)", r"\(\{0\}\)", r"\(\{\pi\}\)", r"\(\{0, \pi\}\)"),
  ["A"],
  p(r"\(S = \{t \in \mathbf{R},\ f(x) = |x - \pi| \cdot (e^{|x|} - 1) \cdot \sin|x|\}\)",
    r"Doubtful points, \(x = 0, \pi\)",
    r"At \(x = \pi\)",
    r"\(f(x) = |x - \pi|(e^x - 1)\sin x = \begin{cases} (x - \pi)(e^x - 1)\sin x & x \gt \pi \\ -(x - \pi)(e^x - 1)\sin x & x \lt \pi \end{cases}\)",
    r"\(f'(\pi + h) = (x - \pi)(e^x - 1)\cos x + (x - \pi)\sin x \cdot e^x + (e^x - 1)\sin x \cdot 1\)",
    r"at \(x = \pi\), \(= 0 + 0 + 0\)",
    r"similarly \(f'(\pi - h) = 0\)",
    r"hence at \(x = \pi\), differentiable",
    r"at \(x = 0\)",
    r"\(f(x) = \begin{cases} -(x - \pi)(e^x - 1)\sin x & x \gt 0 \\ +(x - \pi)(e^{-x} - 1)\sin x & x \lt 0 \end{cases}\)",
    r"\(f'(0 + h) = -\{(x - \pi)(e^x - 1)\cos x + (e^x - 1)\sin x \cdot 1 + (x - \pi)\sin x \cdot e^x\}\)",
    r"at \(x = 0\), \(= -\{(-\pi) \cdot 0 + 0 + 0\}\)",
    r"similarly \(f'(0 - h) = 0\)",
    r"hence differentiable at \(x = 0\) also differentiable every where"))

at(48)

q(72, "Application of Derivatives",
  p(r"If the curves \(y^2 = 6x\), \(9x^2 + by^2 = 16\) intersect each other at right angles, then the value of b is :"),
  opts(r"\(6\)", r"\(\frac{7}{2}\)", r"\(4\)", r"\(\frac{9}{2}\)"),
  ["D"],
  p(r"\(y^2 = 6x\) ...(1)",
    r"and \(9x^2 + by^2 = 16\) ...(2)",
    r"slope of tangent of first curve",
    r"\(2y \cdot \frac{dy}{dx} = 6\)",
    r"\(m_1 = \frac{dy}{dx} = \frac{6}{2y}\) ...(3)",
    r"slope of tangent of second curve",
    r"\(18x + 2by\frac{dy}{dx} = 0\)",
    r"\(m_2 = \frac{dy}{dx} = \frac{-18x}{2by} = \frac{-9x}{by}\) ...(4)",
    r"Since curve intersect at right angle",
    r"\(\therefore m_1 m_2 = -1\)",
    r"\(\Rightarrow \left(\frac{6}{2y}\right)\left(-\frac{9x}{by}\right) = -1\)",
    r"\(\Rightarrow -27x = -by^2\)",
    r"\(\Rightarrow -27x = -b(6x)\) (from (1))",
    r"\(\Rightarrow b = \frac{27}{6} = \frac{9}{2}\)"))

at(49)

q(73, "Application of Derivatives",
  p(r"Let \(f(x) = x^2 + \frac{1}{x^2}\) and \(g(x) = x - \frac{1}{x}\), \(x \in \mathbf{R} - \{-1, 0, 1\}\). If \(h(x) = \frac{f(x)}{g(x)}\), then the local minimum value of \(h(x)\) is"),
  opts(r"\(3\)", r"\(-3\)", r"\(-2\sqrt{2}\)", r"\(2\sqrt{2}\)"),
  ["D"],
  p(r"\(f(x) = x^2 + \frac{1}{x^2}\), \(g(x) = x - \frac{1}{x}\)",
    r"\(h(x) = \frac{x^2 + \frac{1}{x^2}}{x - \frac{1}{x}} = \frac{\left(x - \frac{1}{x}\right)^2 + 2}{x - \frac{1}{x}}\)",
    r"\(h(x) = x - \frac{1}{x} + \frac{2}{x - \frac{1}{x}}\)",
    r"Differentiate both side",
    r"\(h'(x) = 1 + \frac{1}{x^2} - \frac{2}{\left(x - \frac{1}{x}\right)^2}\left(1 + \frac{1}{x^2}\right)\)",
    r"\(= \left(1 + \frac{1}{x^2}\right)\left[\frac{\left(x - \frac{1}{x}\right)^2 - 2}{\left(x - \frac{1}{x}\right)^2}\right]\)",
    r"\(= \frac{\left(1 + \frac{1}{x^2}\right)}{\left(x - \frac{1}{x}\right)^2}\left[\frac{(x^2 - 1)^2 - 2x^2}{x^2}\right]\)",
    r"\(= \frac{(1 + x^2)}{\left(x - \frac{1}{x}\right)^2 x^4}[x^4 + 1 - 4x^2] = 0\)",
    r"\(= (x^2 - 2)^2 - 3 = 0\)",
    r"\(= x^2 = 2 \pm \sqrt{3}\)",
    r"\(= x^2 = \frac{(\sqrt{3} \pm 1)^2}{2}\)",
    r"\(= x = \pm\left(\frac{\sqrt{3} \pm 1}{\sqrt{2}}\right)\)",
    img(73, 50, (180, 105, 700, 190), "sign scheme of the derivative on the number line, with the points -(root 3 + 1)/2, -1, -(root 3 - 1)/2, 0, (root 3 - 1)/2, 1 and (root 3 + 1)/2 marked; the signs of the derivative from left to right are minus, plus, minus, minus, plus (as printed in the source)"),
    r"\(x = \frac{\sqrt{3} + 1}{\sqrt{2}}\)",
    r"\(\frac{1}{x} = \frac{\sqrt{2}}{\sqrt{3} + 1} \cdot \frac{\sqrt{3} - 1}{\sqrt{3} - 1} = \frac{\sqrt{3} - 1}{\sqrt{2}}\)",
    r"\(x - \frac{1}{x} = \frac{2}{\sqrt{2}} = \sqrt{2}\)",
    r"\(\sqrt{2} + \frac{2}{\sqrt{2}} = 2\sqrt{2}\)"))

at(50)

q(74, "Integrals",
  p(r"The integral \(\displaystyle\int \frac{\sin^2 x \cos^2 x}{(\sin^5 x + \cos^3 x \sin^2 x + \sin^3 x \cos^2 x + \cos^5 x)^2}\,dx\) is equal to",
    r"(where C is a constant of integration)"),
  opts(r"\(\frac{1}{3(1 + \tan^3 x)} + C\)", r"\(\frac{-1}{3(1 + \tan^3 x)} + C\)",
       r"\(\frac{1}{1 + \cot^3 x} + C\)", r"\(\frac{-1}{1 + \cot^3 x} + C\)"),
  ["B"],
  p(r"\(\displaystyle\int \frac{\sin^2 x \cos^2 x\,dx}{(\sin^5 x + \cos^3 x \sin^2 x + \sin^3 x \cos^2 x + \cos^5 x)^2}\)",
    r"\(= \displaystyle\int \frac{\sin^2 x \cdot \cos^2 x\,dx}{\{(\sin^2 x(\sin^3 x + \cos^3 x) + \cos^2 x(\sin^3 x + \cos^3 x)\}^2}\)",
    r"\(= \displaystyle\int \frac{\sin^2 x \cdot \cos^2 x\,dx}{\{(\sin^2 x + \cos^2 x)(\sin^3 x + \cos^3 x)\}^2}\)",
    r"\(= \displaystyle\int \frac{\sin^2 x \cos^2 x\,dx}{(\sin^3 x + \cos^3 x)^2}\)",
    r"divide by \(\cos^3 x\) in nominator and denominator we get",
    r"\(= \displaystyle\int \frac{\sec^2 x \cdot \tan^2 x}{(\tan^3 x + 1)^2}\,dx\)",
    r"Let \(1 + \tan^3 x = t\)",
    r"\(3\tan^2 x \sec^2 x\,dx = dt\)",
    r"\(= \frac{1}{3}\displaystyle\int \frac{dt}{t^2} = -\frac{1}{3}\frac{1}{t} + C\)",
    r"\(= -\frac{1}{3(1 + \tan^3 x)} + C\)"))

at(51)

q(75, "Integrals",
  p(r"The value of \(\displaystyle\int_{-\pi/2}^{\pi/2} \frac{\sin^2 x}{1 + 2^x}\,dx\) is :"),
  opts(r"\(\frac{\pi}{8}\)", r"\(\frac{\pi}{2}\)", r"\(4\pi\)", r"\(\frac{\pi}{4}\)"),
  ["D"],
  p(r"\(I = \displaystyle\int_{-\pi/2}^{\pi/2} \frac{\sin^2 x\,dx}{1 + 2^x}\)",
    r"\(I = \displaystyle\int_{-\pi/2}^{\pi/2} \frac{\sin^2(0 - x)}{1 + 2^{0 - x}}\,dx\) \(\left[\text{Use } \displaystyle\int_a^b f(x)\,dx = \displaystyle\int_a^b f(a + b - x)\,dx\right]\)",
    r"\(2I = \displaystyle\int_{-\pi/2}^{\pi/2} \left(\frac{\sin^2 x}{1 + 2^x} + \frac{2^x \cdot \sin^2 x}{2^x + 1}\right)dx\)",
    r"\(2I = \displaystyle\int_{-\pi/2}^{\pi/2} \frac{\sin^2 x}{1 + 2^x}(1 + 2^x)\,dx\)",
    r"\(= \displaystyle\int_{-\pi/2}^{\pi/2} \sin^2 x\,dx\) [by using property \(\displaystyle\int_{-a}^{a} f(x)\,dx = 2\displaystyle\int_0^a f(x)\,dx\), when \(f(x)\) is even]",
    r"\(2I = 2\displaystyle\int_0^{\pi/2} \sin^2 x\,dx\)",
    r"\(= \frac{\pi}{4}\)"))

at(52)

q(76, "Application of Integrals",
  p(r"Let \(g(x) = \cos x^2\), \(f(x) = \sqrt{x}\), and \(\alpha, \beta\ (\alpha \lt \beta)\) be the roots of the quadratic equation \(18x^2 - 9\pi x + \pi^2 = 0\). Then the area (in sq. units) bounded by the curve \(y = (g \circ f)(x)\) and the lines \(x = \alpha\), \(x = \beta\) and \(y = 0\), is:"),
  opts(r"\(\frac{1}{2}(\sqrt{3} - 1)\)", r"\(\frac{1}{2}(\sqrt{3} + 1)\)", r"\(\frac{1}{2}(\sqrt{3} - \sqrt{2})\)", r"\(\frac{1}{2}(\sqrt{2} - 1)\)"),
  ["A"],
  p(r"\(18x^2 - 9\pi x + \pi^2 = 0\)",
    r"\(18x^2 - 3\pi x - 6\pi x + \pi^2 = 0\)",
    r"\(3x(6x - \pi) - \pi(6x - \pi) = 0\)",
    r"\((6x - \pi)(3x - \pi) = 0\)",
    r"\(x = \frac{\pi}{6}, \frac{\pi}{3}\)",
    r"\(\alpha \lt \beta\), so \(\alpha = \frac{\pi}{6}\), \(\beta = \frac{\pi}{3}\)",
    r"Now \(y = g \circ f(x)\)",
    r"\(g(f(x)) = g(\sqrt{x}) = \cos x\)",
    img(76, 52, (180, 910, 470, 1160), "graph of y = cos x for x from 0, falling through zero and dipping below the x-axis; the region under the curve between x = pi/6 and x = pi/3, above the x-axis, is shaded"),
    r"Area \(= \displaystyle\int_{\pi/6}^{\pi/3} \cos x\,dx = (\sin x)_{\pi/6}^{\pi/3}\)",
    r"\(= \frac{\sqrt{3}}{2} - \frac{1}{2}\)"))

at(53)

q(77, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\sin x\dfrac{dy}{dx} + y\cos x = 4x\), \(x \in (0, \pi)\). If \(y\left(\frac{\pi}{2}\right) = 0\), then \(y\left(\frac{\pi}{6}\right)\) is equal to:"),
  opts(r"\(\frac{4}{9\sqrt{3}}\pi^2\)", r"\(\frac{-8}{9\sqrt{3}}\pi^2\)", r"\(-\frac{8}{9}\pi^2\)", r"\(-\frac{4}{9}\pi^2\)"),
  ["C"],
  p(r"\(\sin x\dfrac{dy}{dx} + y \cdot \cos x = 4x\)",
    r"Divide by \(\sin x\)",
    r"\(\Rightarrow \dfrac{dy}{dx} + y \cdot \cot x = \dfrac{4x}{\sin x}\), \(x \ne 0\)",
    r"Now integrating factor",
    r"I.F. \(= e^{\int \cot x\,dx} = e^{\log \sin x} = \sin x\)",
    r"\(\therefore\) solution",
    r"\(y \cdot \sin x = \displaystyle\int \frac{4x}{\sin x} \cdot \sin x\,dx\)",
    r"\(y \cdot \sin x = \displaystyle\int 4x\,dx\)",
    r"\(y \cdot \sin x = 2x^2 + c\) ....(1)",
    r"at \(x = \frac{\pi}{2}\), \(y = 0\)",
    r"\(\therefore c = -\frac{\pi^2}{2}\)",
    r"From (1)",
    r"\(\Rightarrow y \cdot \sin x = 2x^2 - \frac{\pi^2}{2}\)",
    r"at \(x = \frac{\pi}{6}\)",
    r"\(y \cdot \frac{1}{2} = 2 \times \frac{\pi^2}{36} - \frac{\pi^2}{2}\)",
    r"\(y = \frac{\pi^2}{9} - \pi^2\)",
    r"\(= -\frac{8\pi^2}{9}\)"))

at(54)

q(78, "Straight Lines",
  p(r"A straight line through a fixed point \((2, 3)\) intersects the coordinate axes at distinct points P and Q. If O is the origin and the rectangle OPRQ is completed, then the locus of R is:"),
  opts(r"\(3x + 2y = 6\)", r"\(2x + 3y = xy\)", r"\(3x + 2y = xy\)", r"\(3x + 2y = 6xy\)"),
  ["C"],
  p(img(78, 54, (180, 425, 520, 630), "a straight line through the point (2, 3) cutting the y-axis at Q and the x-axis at P; O is the origin and the rectangle OPRQ is completed with R(h, k), shown by dashed lines"),
    r"Let R be \((h, k)\)",
    r"\(\therefore\) equation of line PQ \(\frac{x}{h} + \frac{y}{k} = 1\)",
    r"It passes through \((2, 3)\)",
    r"\(\therefore \frac{2}{h} + \frac{3}{k} = 1\)",
    r"\(\therefore\) locus \(\frac{2}{x} + \frac{3}{y} = 1\)",
    r"\(2y + 3x = xy\)"))

q(79, "Straight Lines",
  p(r"Let the orthocenter and centroid of a triangle be \(A(-3, 5)\) and \(B(3, 3)\) respectively. If C is the circumcentre of this triangle, then the radius of the circle having line segment AC as diameter, is:"),
  opts(r"\(\sqrt{10}\)", r"\(2\sqrt{10}\)", r"\(3\sqrt{\frac{5}{2}}\)", r"\(\frac{3\sqrt{5}}{2}\)"),
  ["C"],
  p(r"orthocentre \(A(-3, 5)\)",
    r"Centroid \(B(3, 3)\)",
    r"The centroid B divides the line from the orthocentre A to the circumcentre \((h, k)\) in the ratio \(2 : 1\).",
    r"By section formula",
    r"\(\frac{2h + (-3)}{3} = 3\), \(2h - 3 = 9\), \(h = 6\)",
    r"\(\frac{2k + 5}{3} = 3\), \(2k + 5 = 9\), \(k = 2\)",
    r"\(C(6, 2)\)",
    r"\(A(-3, 5)\)",
    r"diameter \(AC = \sqrt{9^2 + 3^2} = 3\sqrt{9 + 1} = 3\sqrt{10}\)",
    r"Radius \(= \frac{3\sqrt{10}}{2} = 3\sqrt{\frac{5}{2}}\)"))

at(55)

q(80, "Conic Sections",
  p(r"If the tangent at \((1, 7)\) to the curve \(x^2 = y - 6\) touches the circle \(x^2 + y^2 + 16x + 12y + c = 0\) then the value of c is:"),
  opts(r"\(195\)", r"\(185\)", r"\(85\)", r"\(95\)"),
  ["D"],
  p(r"Curve \(x^2 = y - 6\)",
    r"\(\Rightarrow 2x = \frac{dy}{dx} - 0\)",
    r"\(\Rightarrow \left(\frac{dy}{dx}\right)_{(1, 7)} = 2\)",
    r"Equation of tangent at \((1, 7)\)",
    r"\(y - 7 = 2(x - 1)\)",
    r"\(\Rightarrow 2x - y + 5 = 0\) ....(1)",
    r"Line (1) touches the circle \(x^2 + y^2 + 16x + 12y + c = 0\)",
    r"\(\therefore p = r\)",
    r"\(\left|\frac{2(-8) - (-6) + 5}{\sqrt{4 + 1}}\right| = \sqrt{64 + 36 - c}\)",
    r"\(\Rightarrow \frac{25}{5} = 100 - c\)",
    r"\(\Rightarrow 5 = 100 - c\)",
    r"\(\Rightarrow c = 95\)"))

at(56)

q(81, "Conic Sections",
  p(r"Tangent and normal are drawn at \(P(16, 16)\) on the parabola \(y^2 = 16x\), which intersect the axis of the parabola at A and B, respectively. If C is the centre of the circle through the points P, A and B and \(\angle CPB = \theta\), then a value of \(\tan\theta\) is:"),
  opts(r"\(\frac{1}{2}\)", r"\(2\)", r"\(3\)", r"\(\frac{4}{3}\)"),
  ["B"],
  p(r"\(y^2 = 16x\)",
    r"Slope of tangent \(\frac{dy}{dx} = \frac{16}{2y} = \frac{8}{y}\)",
    r"\(\left(\frac{dy}{dx}\right)_{(16, 16)} = \frac{1}{2}\)",
    r"Equation of tangent",
    r"\(y - 16 = \frac{1}{2}(x - 16)\)",
    r"\(\Rightarrow 2y - 32 = x - 16\)",
    r"\(\Rightarrow x - 2y + 16 = 0\) ....(1)",
    r"Equation of normal",
    r"\(y - 16 = -2(x - 16)\)",
    r"\(2x + y - 48 = 0\) ....(2)",
    r"Tangent and normal intersect the axis of parabola",
    r"\(\therefore A(-16, 0)\), \(B(24, 0)\)",
    img(81, 56, (180, 905, 600, 1230), "circle through P(16, 16), A(-16, 0) and B(24, 0), with A and B on the x-axis; chords AP and PB are drawn, the centre C(4, 0) lies on the x-axis, and the angle theta between the dashed line PC and the chord PB at P is marked"),
    r"(slope of AP)(slope of PB)",
    r"\(\Rightarrow \left(\frac{16 - 0}{16 + 16}\right)\left(\frac{16 - 0}{16 - 24}\right) = -1\)",
    r"\(\therefore\) AB is diameter of circle i.e. centre \(C(4, 0)\)",
    r"\(m_{PC} = \frac{16 - 0}{16 - 4} = \frac{4}{3}\)",
    r"\(m_{PB} = \frac{16 - 0}{16 - 24} = -2\)",
    r"\(\tan\theta = \left|\frac{\frac{4}{3} - (-2)}{1 + \left(\frac{4}{3}\right)(-2)}\right| = 2\)"))

at(57)

q(82, "Conic Sections",
  p(r"Tangents are drawn to the hyperbola \(4x^2 - y^2 = 36\) at the points P and Q. If these tangents intersect at the point \(T(0, 3)\) then the area (in sq. units) of \(\triangle PTQ\) is :"),
  opts(r"\(45\sqrt{5}\)", r"\(54\sqrt{3}\)", r"\(60\sqrt{3}\)", r"\(36\sqrt{5}\)"),
  ["A"],
  p(r"Hyperbola \(\frac{x^2}{9} - \frac{y^2}{36} = 1\)",
    r"PQ is a chord of contact w.r.t \(T(0, 3)\)",
    r"Eq. of PQ: \(T = 0\)",
    r"\(\Rightarrow \frac{x(0)}{9} - \frac{y(3)}{36} = 1\)",
    r"\(y = -12\)",
    r"\(y = -12\) intersect the hyperbola at P & Q",
    img(82, 57, (380, 870, 850, 1210), "the two branches of a hyperbola with the x- and y-axes; tangents from T(0, 3) on the y-axis touch the left branch at P and the right branch at Q, both below the x-axis, and the chord PQ is drawn horizontally"),
    r"\(\therefore P(-\sqrt{45}, -12)\), \(Q(\sqrt{45}, -12)\)",
    r"Area of \(\triangle PTQ = \frac{1}{2}\begin{vmatrix} -\sqrt{45} & -12 & 1 \\ 0 & 3 & 1 \\ \sqrt{45} & -12 & 1 \end{vmatrix} = 45\sqrt{5}\)"))

at(58)

q(83, "Three Dimensional Geometry",
  p(r"If \(L_1\) is the line of intersection of the planes \(2x - 2y + 3z - 2 = 0\), \(x - y + z + 1 = 0\) and \(L_2\) is the line of intersection of the planes \(x + 2y - z - 3 = 0\), \(3x - y + 2z - 1 = 0\), then the distance of the origin from the plane, containing the lines \(L_1\) and \(L_2\), is:"),
  opts(r"\(\frac{1}{4\sqrt{2}}\)", r"\(\frac{1}{3\sqrt{2}}\)", r"\(\frac{1}{2\sqrt{2}}\)", r"\(\frac{1}{\sqrt{2}}\)"),
  ["B"],
  p(r"Eq. of line \(L_1\) is",
    r"\(\frac{x + 5}{1} = \frac{y - 0}{1} = \frac{z - 4}{0}\)",
    r"Eq. of line \(L_2\) is",
    r"\(\frac{x - \frac{5}{7}}{3} = \frac{y - \frac{8}{7}}{-5} = \frac{z - 0}{-7}\)",
    r"Eq. of plane contain line \(L_1\) & \(L_2\) given by",
    r"\(-7(x + 5) + 7(y - 0) - 8(z - 4) = 0\)",
    r"Where \((-7, 7, -8)\) are Dr's of normal of plane obtained by",
    r"\(\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 0 \\ 3 & -5 & -7 \end{vmatrix}\)",
    r"So eq. of plane is \(-7x + 7y - 8z - 3 = 0\)",
    r"Perpendicular distance from origin is \(\frac{1}{3\sqrt{2}}\)"))

q(84, "Three Dimensional Geometry",
  p(r"The length of the projection of the line segment joining the points \((5, -1, 4)\) and \((4, -1, 3)\) on the plane, \(x + y + z = 7\) is:"),
  opts(r"\(\frac{2}{\sqrt{3}}\)", r"\(\frac{2}{3}\)", r"\(\frac{1}{3}\)", r"\(\sqrt{\frac{2}{3}}\)"),
  ["D"],
  p(img(84, 59, (180, 140, 430, 350), "the segment from (5, -1, 4) to (4, -1, 3) making angle theta with the vertical line through (5, -1, 4) normal to the plane drawn below it, with dashed perpendiculars from both end points down to the plane"),
    r"\(1, 0, 1 \to\) dr's of line",
    r"\(\cos\theta = \frac{1 + 0 + 1}{\sqrt{2}\sqrt{3}} = \sqrt{\frac{2}{3}}\)",
    r"\(AB = \sqrt{1 + 1} = \sqrt{2}\)",
    r"Projection \(= AB\sin\theta = \sqrt{2}\sqrt{1 - \frac{2}{3}}\)",
    r"\(= \sqrt{2}\sqrt{\frac{1}{3}} = \sqrt{\frac{2}{3}}\)"))

at(59)

q(85, "Vector Algebra",
  p(r"Let \(\vec{u}\) be a vector coplanar with the vectors \(\vec{a} = 2\hat{i} + 3\hat{j} - \hat{k}\) and \(\vec{b} = \hat{j} + \hat{k}\). If \(\vec{u}\) is perpendicular to \(\vec{a}\) and \(\vec{u} \cdot \vec{b} = 24\), then \(|\vec{u}|^2\) is equal to:"),
  opts(r"\(336\)", r"\(315\)", r"\(256\)", r"\(84\)"),
  ["A"],
  p(r"Let \(\vec{u} = a_1\hat{i} + b_1\hat{j} + c_1\hat{k}\)",
    r"\(\vec{u}\) is coplanar with vectors \(\vec{a}\) & \(\vec{b}\)",
    r"\(\therefore \begin{vmatrix} a_1 & b_1 & c_1 \\ 2 & 3 & -1 \\ 0 & 1 & 1 \end{vmatrix} = 0\)",
    r"\(\Rightarrow a_1(4) - b_1(2) + c_1(2) = 0\)",
    r"\(\Rightarrow 4a_1 - 2b_1 + 2c_1 = 0\) ....(1)",
    r"\(\vec{u}\) is perpendicular to \(\vec{a}\)",
    r"\(\therefore \vec{u} \cdot \vec{a} = 0\)",
    r"\(\Rightarrow 2a_1 + 3b_1 - c_1 = 0\) ....(2)",
    r"and \(\vec{u} \cdot \vec{b} = 24\)",
    r"\(\Rightarrow b_1 + c_1 = 24\) ....(3)",
    r"Solving (1), (2) & (3) we get",
    r"\(a_1 = -4\), \(b_1 = 8\), \(c_1 = 16\)",
    r"\(\vec{u} = -4\hat{i} + 8\hat{j} + 16\hat{k}\)",
    r"\(|\vec{u}|^2 = 16 + 64 + 256\)",
    r"\(|\vec{u}|^2 = 336\)"))

at(60)

q(86, "Probability",
  p(r"A bag contains 4 red and 6 black balls. A ball is drawn at random from the bag, its colour is observed and this ball along with two additional balls of the same colour are returned to the bag. If now a ball is drawn at random from the bag, then the probability that this drawn ball is red, is :"),
  opts(r"\(\frac{3}{10}\)", r"\(\frac{2}{5}\)", r"\(\frac{1}{5}\)", r"\(\frac{3}{4}\)"),
  ["B"],
  p(r"If Red ball is drawn & finally Black ball is drawn \(= \frac{4}{10} \times \frac{6}{12} = \frac{24}{120}\)",
    r"If Black ball is drawn & finally Red ball is drawn \(= \frac{6}{10} \times \frac{4}{12} = \frac{24}{120}\)",
    r"\(P(A) = \frac{24}{120} + \frac{24}{120} = 2 \times \frac{24}{120} = \frac{2}{5}\)"))

q(87, "Statistics",
  p(r"If \(\displaystyle\sum_{i=1}^{9} (x_i - 5) = 9\) and \(\displaystyle\sum_{i=1}^{9} (x_i - 5)^2 = 45\), then the standard deviation of the 9 items \(x_1, x_2, \ldots, x_9\) is :"),
  opts(r"\(9\)", r"\(4\)", r"\(2\)", r"\(3\)"),
  ["C"],
  p(r"\(Var(x) = \frac{1}{n}\sum d_i^2 - \left(\frac{1}{n}\sum d_i\right)^2\) where \(d_i\) = deviation; \(d_i = (x_i - A)\)",
    r"\(= \frac{1}{9}(45) - \left(\frac{1}{9} \times 9\right)^2\)",
    r"\(= 5 - 1\)",
    r"\(Var(x) = 4\)",
    r"Stand. dev. \((\sigma) = 2\)"))

at(61)

q(88, "Trigonometric Functions",
  p(r"If sum of all the solutions of the equation \(8\cos x \cdot \left(\cos\left(\frac{\pi}{6} + x\right) \cdot \cos\left(\frac{\pi}{6} - x\right) - \frac{1}{2}\right) = 1\) in \([0, \pi]\) is \(k\pi\), then \(k\) is equal to :"),
  opts(r"\(\frac{2}{3}\)", r"\(\frac{13}{9}\)", r"\(\frac{8}{9}\)", r"\(\frac{20}{9}\)"),
  ["B"],
  p(r"\(8\cos x\left\{\cos\left(\frac{\pi}{6} + x\right) \cdot \cos\left(\frac{\pi}{6} - x\right) - \frac{1}{2}\right\} = 1\)",
    r"\(\Rightarrow 4\cos x\left\{2\cos\left(\frac{\pi}{6} + x\right)\cos\left(\frac{\pi}{6} - x\right) - 1\right\} = 1\)",
    r"\(\Rightarrow 4\cos x\left\{\cos 2x + \cos\frac{\pi}{3} - 1\right\} = 1\)",
    r"\(\Rightarrow 4\cos x\left\{\cos 2x - \frac{1}{2}\right\} = 1\)",
    r"\(\Rightarrow 4\cos x\left\{2\cos^2 x - 1 - \frac{1}{2}\right\} = 1\)",
    r"\(\Rightarrow 8\cos^3 x - 6\cos x = 1\)",
    r"\(\Rightarrow 2(4\cos^3 x - 3\cos x) = 1\)",
    r"\(\cos 3x = \frac{1}{2}\)",
    r"\(\cos 3x = \cos 60^\circ, \cos 300^\circ, \cos 420^\circ\)",
    r"\(x = 20^\circ, 100^\circ, 140^\circ\)",
    r"\(20^\circ + 100^\circ + 140^\circ = k\pi\).",
    r"\(\Rightarrow 260^\circ = k(180^\circ)\)",
    r"\(\Rightarrow k = \frac{260^\circ}{180^\circ} = \frac{13}{9}\)"))

q(89, "Trigonometric Functions",
  p(r"PQR is a triangular park with \(PQ = PR = 200\ m\). A T.V. tower stands at the mid-point of QR. If the angles of elevation of the top of the tower at P, Q and R are respectively \(45^\circ\), \(30^\circ\) and \(30^\circ\), then the height of the tower (in m) is :"),
  opts(r"\(100\)", r"\(50\)", r"\(100\sqrt{3}\)", r"\(50\sqrt{2}\)"),
  ["A"],
  p(img(89, 62, (250, 100, 560, 380), "isosceles triangle PQR with PQ = PR = 200 m; the perpendicular from P to the mid-point M of QR is drawn dashed and labelled h, with QM = x and MR = k marked"),
    img(89, 62, (180, 380, 780, 620), "two right triangles: on the left PMT with the right angle at M, angle 45 degrees at P and the tower MT of height h; on the right QMT with the right angle at M, angle 30 degrees at Q, QM = x and the tower MT of height h drawn dashed from Q to T"),
    r"\(\therefore PM = h\), \(\tan 30^\circ = \frac{h}{x}\)",
    r"\(x = \sqrt{3}\,h\)",
    r"Now In \(\triangle POM\)",
    r"\((200)^2 = h^2 + 3h^2\)",
    r"\(4h^2 = 4 \times (100)^2\)",
    r"\(h = 100\) meter"))

at(62)

q(90, "Sets",
  p(r"The Boolean expression \(\sim (p \vee q) \vee (\sim p \wedge q)\) is equivalent to :"),
  opts(r"\(\sim p\)", r"\(p\)", r"\(q\)", r"\(\sim q\)"),
  ["A"],
  p(r"By Truth Table",
    '<table><tr><th>\\(p\\)</th><th>\\(q\\)</th><th>\\(p \\vee q\\)</th><th>\\(\\sim (p \\vee q)\\)</th><th>\\(\\sim p\\)</th><th>\\(\\sim p \\wedge q\\)</th><th>\\(\\sim (p \\vee q) \\vee (\\sim p \\wedge q)\\)</th></tr>'
    '<tr><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td></tr>'
    '<tr><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td></tr>'
    '<tr><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td></tr>'
    '<tr><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td></tr></table>'))

paper.save()
