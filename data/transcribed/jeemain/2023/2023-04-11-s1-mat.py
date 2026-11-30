"""11 Apr 2023 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-11-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Three Dimensional Geometry",
  p(r"If equation of the plane that contains the point \((-2, 3, 5)\) and is perpendicular to each of the planes \(2x + 4y + 5z = 8\) and \(3x - 2y + 3z = 5\) is \(\alpha x + \beta y + \gamma z + 97 = 0\) then \(\alpha + \beta + \gamma =\)"),
  opts("15", "16", "17", "18"),
  ["A"],
  p(r"Let plane be \(a(x + 2) + b(y - 3) + c(z - 5) = 0\)",
    "So",
    r"\(2a + 4b + 5c = 0\)",
    r"\(3a - 2b + 3c = 0\)",
    r"\(\Rightarrow \frac{a}{22} = \frac{b}{9} = \frac{c}{-16}\)",
    r"So dr's \(22, 9, -16\)",
    r"\(\Rightarrow 22x + 9y - 16z + 97 = 0\)",
    r"So \(\alpha + \beta + \gamma = 22 + 9 - 16 = 15\)"))

q(2, "Three Dimensional Geometry",
  p(r"Let \((\alpha, \beta, \gamma)\) be the image of the point \(P(2, 3, 5)\) in the plane \(2x + y - 3z = 6\). Then \(\alpha + \beta + \gamma\) is equal to"),
  opts("10", "12", "9", "5"),
  ["A"],
  p(img(2, 2, (240, 600, 740, 910), "Plane drawn as a parallelogram with its normal 2i + j - 3k pointing up; point P(2, 3, 5) above the plane and its image Q(alpha, beta, gamma) below it on the same perpendicular line; the foot of the perpendicular, the midpoint ((alpha+2)/2, (beta+3)/2, (gamma+5)/2), is marked on the plane"),
    r"\(\alpha + 2 + \frac{\beta + 3}{2} - \frac{3}{2}(\gamma + 5) = 6\)",
    r"\(2\alpha + \beta - 3\gamma + 2 + \frac{3}{2} - \frac{15}{2} = 6\)",
    r"\(2\alpha + \beta - 3\gamma = 10\) ............. (1)",
    r"\(\frac{\alpha - 2}{2} = \frac{\beta - 3}{1} = \frac{\gamma - 5}{-3} = \lambda\) ............. (2)",
    "from equation (1) & (2)",
    r"\(2(2\lambda + 2) + (\lambda + 3) - 3(-3\lambda + 5) = 10\)",
    r"\(15\lambda = 18 \Rightarrow \lambda = \frac{6}{5}\)",
    r"\(\alpha + \beta + \gamma = 2\lambda + 2 + \lambda + 3 - 3\lambda + 5 = 10\)"),
  note="The printed working has arithmetic slips: equation (1) should read 2 alpha + beta - 3 gamma = 20 (so lambda = 2, not 6/5). The sum alpha + beta + gamma = 10 does not depend on lambda, so the answer is unaffected.")

at(3)

q(3, "Differential Equations",
  p(r"Let \(y = y(x)\) be a solution curve of the differential equation.",
    r"\((1 - x^2y^2)dx = y\,dx + x\,dy\).",
    r"If the line \(x = 1\) intersects the curve \(y = y(x)\) at \(y = 2\) and the line \(x = 2\) intersects the curve \(y = y(x)\) at \(y = \alpha\), then a value of \(\alpha\) is"),
  opts(r"\(\frac{1 - 3e^2}{2(3e^2 + 1)}\)", r"\(\frac{3e^2}{2(3e^2 - 1)}\)", r"\(\frac{3e^2}{2(3e^2 + 1)}\)", r"\(\frac{1 + 3e^2}{2(3e^2 - 1)}\)"),
  ["D"],
  p(r"\(dx = \frac{d(xy)}{1 - (xy)^2} \Rightarrow 2dx = \frac{d(xy)}{1 - xy} + \frac{d(xy)}{1 + xy}\)",
    r"\(2x + c = \ell n\left|\frac{1 + xy}{1 - xy}\right| \Rightarrow \left|\frac{xy + 1}{xy - 1}\right| = e^c \cdot e^{2x}\)",
    r"\(\because y(1) = 2\)",
    r"\(\Rightarrow 3 = e^c \cdot e^2\)",
    r"\(\Rightarrow e^c = \frac{3}{e^2}\)",
    r"So at \(x = 2\)",
    r"\(\Rightarrow \left|\frac{2\alpha + 1}{2\alpha - 1}\right| = 3e^2\)",
    r"Case : 1 for +ve sign",
    r"\(\Rightarrow \frac{2\alpha + 1}{2\alpha - 1} = \frac{3e^2}{1}\)",
    r"\(\Rightarrow \frac{4\alpha}{2} = \frac{3e^2 + 1}{3e^2 - 1}\)",
    r"\(\Rightarrow \alpha = \frac{1}{2}\left(\frac{3e^2 + 1}{3e^2 - 1}\right)\)",
    "Case: 2 for (-ve) sign not required"),
  note="The printed working writes e^c = (3/e^2) e^{2x}; it should read e^c = 3/e^2 (the e^{2x} factor is already on the other side), and the next line uses e^c = 3/e^2 correctly.")

q(4, "Matrices",
  p(r"Let A be a \(2 \times 2\) matrix with real entries such that \(A' = \alpha A + I\) where \(\alpha \in R - \{-1, 1\}\). If \(\det(A^2 - A) = 4\), then the sum of all possible values of \(\alpha\) is"),
  opts(r"\(\frac{3}{2}\)", "0", r"\(\frac{5}{2}\)", "2"),
  ["C"],
  p(r"\((A^T)^T = (\alpha A + I)^T = \alpha A^T + I^T\)",
    r"\(A = \alpha(\alpha A + I) + I\)",
    r"\(\Rightarrow (1 - \alpha^2)A = (\alpha + 1)I\)",
    r"\(\because \alpha \ne 1, -1\)",
    r"\(\Rightarrow A = \left(\frac{1}{1 - \alpha}\right)I\)",
    r"\(\Rightarrow |A| = \frac{1}{(1 - \alpha)^2}\)",
    r"\(\therefore |A^2 - A| = 4\)",
    r"\(\Rightarrow |A|\,|A - I| = 4\)",
    r"\(\Rightarrow |A|\,|A^T - I| = 4\)",
    r"\(\Rightarrow |A|\,|\alpha A| = 4\)",
    r"\(\Rightarrow \frac{\alpha}{(1 - \alpha)^2} = \pm 2\)",
    r"Case 1: when \(\frac{\alpha}{(1 - \alpha)^2} = 2\)",
    r"\(\Rightarrow 2\alpha^2 - 5\alpha + 2 = 0\)",
    r"\(\alpha_1 + \alpha_2 = 5/2\) (\(\because \alpha \in R\))",
    r"Case 2: when \(\frac{\alpha}{(1 - \alpha)^2} = -2\)",
    r"\(\Rightarrow 2\alpha^2 - 3\alpha + 2 = 0\)",
    r"\(D \lt 0\)",
    r"\(\Rightarrow \alpha\) is imaginary",
    "So required sum = 5/2"),
  note="The printed working writes |A| = 1/(1 - alpha); for a 2 x 2 matrix A = kI the determinant is k^2, i.e. 1/(1 - alpha)^2, which is what the following steps use.")

at(4)

q(5, "Application of Derivatives",
  p(r"Let \(f : [2, 4] \to R\) be a differentiable function such that \((x\log_e x)f'(x) + (\log x)f(x) + f(x) \ge 1,\ x \in [2, 4]\) with \(f(2) = \frac{1}{2}\) and \(f(4) = \frac{1}{4}\).",
    "Consider the following two statements:",
    r"(A) : \(f(x) \le 1\), for all \(x \in [2, 4]\)",
    r"(B) : \(f(x) \ge \frac{1}{8}\), for all \(x \in [2, 4]\)",
    "Then,"),
  opts("Neither statement (A) nor statement (B) is true",
       "Both the statements (A) and (B) are true",
       "Only statement (B) is true",
       "Only statement (A) is true"),
  ["B"],
  p(r"\(\frac{d}{dx}(x\ell nx \cdot f(x) - x) \ge 0,\ \forall x \in [2, 4]\)",
    r"let \(g(x) = x\ell nx\,f(x) - x,\ \forall x \in [2, 4]\)",
    r"\(\Rightarrow g'(x) \ge 0,\ \forall x \in [2, 4]\)",
    r"\(\Rightarrow g(x)\) is increasing function in \([2, 4]\)",
    r"\(\Rightarrow g(2) \le g(x) \le g(4)\)",
    r"\(\Rightarrow 2\ell n2 \cdot \frac{1}{2} - 2 \le x\ell nx\,f(x) - x \le 4\ell n4 \cdot \frac{1}{4} - 4\)",
    r"\(\Rightarrow \ell n2 - 2 + x \le x\ell nx \cdot f(x) \le 2(\ell n2 - 2) + x\)",
    r"\(\Rightarrow \frac{\ell n2 - 2}{x\ell nx} + \frac{1}{\ell nx} \le f(x) \le \frac{2(\ell n2 - 2)}{x\ell nx} + \frac{1}{\ell nx}\)",
    "Since numerator is constant",
    r"\(\Rightarrow \frac{\ell n2 - 2}{4\ell n4} + \frac{1}{\ell n4} \le f(x) \le \frac{2(\ell n2 - 2)}{2\ell n2} + \frac{1}{\ell n2}\)",
    r"\(\Rightarrow \frac{1}{8} + \frac{1}{4\ell n2} \le f(x) \le 1 - \frac{1}{\ell n2}\)",
    r"\(\Rightarrow \frac{1}{8} \lt f(x) \lt 1,\ \forall x \in [2, 4]\)"))

at(5)

q(6, "Vector Algebra",
  p(r"for any vector \(\vec{a} = a_1\hat{i} + a_2\hat{j} + a_3\hat{k}\), with \(10|a_i| \lt 1,\ i = 1, 2, 3\), consider the following statements:",
    r"(A) : \(\max\{|a_1|, |a_2|, |a_3|\} \le |\vec{a}|\)",
    r"(B) : \(|\vec{a}| \le 3\max\{|a_1|, |a_2|, |a_3|\}\)"),
  opts("Neither (A) nor (B) is true", "Only (A) is true", "Both (A) and (B) are true", "Only (B) is true"),
  ["C"],
  p(r"\(\vec{a} = a_1\hat{i} + a_2\hat{j} + a_3\hat{k},\ |a_i| \lt \frac{1}{10},\ i = 1, 2, 3\)",
    r"\(\because |\vec{a}| = \sqrt{a_1^2 + a_2^2 + a_3^2} \Rightarrow |\vec{a}| = \sqrt{|a_1|^2 + |a_2|^2 + |a_3|^2} \ge \max(|a_1|, |a_2|, |a_3|)\)",
    r"Similarly \(|\vec{a}| = \sqrt{a_1^2 + a_2^2 + a_3^2} \lt \sqrt{\frac{1}{100} + \frac{1}{100} + \frac{1}{100}}\)",
    r"\(|\vec{a}| \lt \frac{\sqrt{3}}{10} \lt \frac{3}{10}\)",
    r"\(\Rightarrow |\vec{a}| \lt 3\max(|a_1|, |a_2|, |a_3|) \Rightarrow\) A and B both are correct"))

q(7, "Integrals",
  p(r"The value of the integral \(\int_{-\log_e 2}^{\log_e 2} e^x\left(\log_e\left(e^x + \sqrt{1 + e^{2x}}\right)\right)dx\) is equal to"),
  opts(r"\(\log_e\left(\frac{2(2 + \sqrt{5})}{\sqrt{1 + \sqrt{5}}}\right) - \frac{\sqrt{5}}{2}\)",
       r"\(\log_e\left(\frac{\sqrt{2}(3 - \sqrt{5})^2}{\sqrt{1 + \sqrt{5}}}\right) + \frac{\sqrt{5}}{2}\)",
       r"\(\log_e\left(\frac{\sqrt{2}(2 + \sqrt{5})^2}{\sqrt{1 + \sqrt{5}}}\right) - \frac{\sqrt{5}}{2}\)",
       r"\(\log_e\left(\frac{(2 + \sqrt{5})^2}{\sqrt{1 + \sqrt{5}}}\right) + \frac{\sqrt{5}}{2}\)"),
  ["C"],
  p(r"\(I = \int_{-\ell n2}^{\ell n2} e^x\left(\ell n\left(e^x + \sqrt{1 + e^{2x}}\right)\right)dx \Rightarrow I = \left[e^x\ell\left(e^x + \sqrt{1 + e^{2x}}\right)\right]_{-\ell n2}^{\ell n2} - \int_{-\ell n2}^{\ell n2} \frac{e^{2x}}{\sqrt{1 + e^{2x}}}dx\)",
    r"\(= \left(2\ell n(2 + \sqrt{5}) - \frac{1}{2}\ell n\left(\frac{1}{2} + \frac{\sqrt{5}}{2}\right)\right) - \left[\sqrt{1 + e^{2x}}\right]_{-\ell n2}^{\ell n2} = \ell n\left(\frac{(2 + \sqrt{5})^2}{\sqrt{\sqrt{5} + 1}} \cdot \sqrt{2}\right) - \left(\sqrt{5} - \frac{\sqrt{5}}{2}\right)\)",
    r"\(\ell n\left(\frac{\sqrt{2}(2 + \sqrt{5})^2}{\sqrt{\sqrt{5} + 1}}\right) - \frac{\sqrt{5}}{2}\)"),
  note="The printed working writes the integrand after integration by parts as e^x * e^{2x}/sqrt(1 + e^{2x}); the extra factor e^x is a slip, since the next step integrates e^{2x}/sqrt(1 + e^{2x}) to sqrt(1 + e^{2x}). The answer is unaffected.")

at(6)

q(8, "Probability",
  p(r"Let \(S = \{M = [a_{ij}],\ a_{ij} \in \{0, 1, 2\},\ 1 \le i, j \le 2\}\) be a sample space and \(A = \{M \in S : M \text{ is invertible}\}\) be an event. Then \(P(A)\) is equal to"),
  opts(r"\(\frac{47}{81}\)", r"\(\frac{50}{81}\)", r"\(\frac{16}{27}\)", r"\(\frac{49}{81}\)"),
  ["B"],
  p(r"\(n(S) = 3 \times 3 \times 3 \times 3 = 81\)",
    r"\(M = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}\)   \(|M| = a_{11}a_{22} - a_{12}a_{21}\)",
    r"If \(|M| = 0 \Rightarrow a_{11}a_{22} = a_{12}a_{21}\)",
    "Case - I &nbsp; 1 = 1 &nbsp; One way",
    "Case - II &nbsp; 4 = 4 &nbsp; One way",
    "Case - III &nbsp; 2 = 2 &nbsp; 4 way",
    "Case - IV &nbsp; 0 = 0 &nbsp; 25 way",
    r"Number of ways for \(|M| = 0\) all 31 ways",
    r"Required probability \(= 1 - \frac{31}{81} = \frac{50}{81}\)"))

q(9, "Conic Sections",
  p(r"Consider ellipse \(E_k : kx^2 + k^2y^2 = 1,\ k = 1, 2, \ldots, 20\). Let \(C_k\) be the circle which touches the four chords joining the end points (one on minor axis and another on major axis) of the ellipse \(E_k\). If \(r_k\) is the radius of the circle \(C_k\), then the value of \(\sum_{k=1}^{20} \frac{1}{r_k^2}\) is"),
  opts("3320", "3210", "3080", "2870"),
  ["C"],
  p(r"\(E_k : \frac{x^2}{\frac{1}{k}} + \frac{y^2}{\frac{1}{k^2}} = 1\)",
    r"\(a = \frac{1}{\sqrt{k}},\ b = \frac{1}{k}\)",
    r"\(\sqrt{k}x + ky = 1\)",
    r"clearly circle be \(x^2 + y^2 = r_k^2\)",
    r"\(\Rightarrow \left|\frac{0 + 0 - 1}{\sqrt{k + k^2}}\right| = r_k \Rightarrow r_k = \frac{1}{\sqrt{k^2 + k}}\)",
    r"So \(\sum_{k=1}^{20}(k^2 + k) = \frac{20 \cdot 21 \cdot 41}{6} + \frac{20 \cdot 21}{2} = 2870 + 210 = 3080\)"))

q(10, "Complex Numbers and Quadratic Equations",
  p(r"The number of integral solutions x of \(\log_{\left(x + \frac{7}{2}\right)}\left(\frac{x - 7}{2x - 3}\right)^2 \ge 0\) is"),
  opts("7", "8", "5", "6"),
  ["D"],
  p(r"Case 1: When \(x + \frac{7}{2} \gt 1\)",
    r"\(\Rightarrow x \gt -\frac{5}{2}\)",
    r"\(\Rightarrow \left(\frac{x - 7}{2x - 3}\right)^2 \ge 1\)",
    r"\(\Rightarrow \frac{(x - 7)^2 - (2x - 3)^2}{(2x - 3)^2} \ge 0\)",
    r"\(\Rightarrow \frac{(3x - 10)(x + 4)}{(2x - 3)^2} \le 0\)",
    r"\(\Rightarrow x \in \left[-4, \frac{10}{3}\right] - \left\{\frac{3}{2}\right\}\)",
    r"So \(x \in \left(-\frac{5}{2}, \frac{10}{3}\right] - \left\{\frac{3}{2}\right\}\)",
    img(10, 7, (170, 590, 450, 682), "Sign line with points -4, 3/2 and 10/3: plus to the left of -4, minus between -4 and 3/2, minus between 3/2 and 10/3, plus to the right of 10/3"),
    r"Case - 2 When \(0 \lt x + \frac{7}{2} \lt 1\)",
    r"\(\Rightarrow -\frac{7}{2} \lt x \lt -\frac{5}{2}\)",
    r"\(\Rightarrow \left(\frac{x - 7}{2x - 3}\right)^2 \le 1\) and \(x \ne 7, \frac{3}{2}\)",
    r"\(\Rightarrow \frac{(3x - 10)(x + 4)}{(2x - 3)^2} \ge 0\) and \(x \ne 7, \frac{3}{2}\)",
    r"\(\Rightarrow x \le -4 \cup x \ge \frac{10}{3}\) and \(x \ne 7, \frac{3}{2}\)",
    r"\(\Rightarrow x \in \phi\)",
    r"So \(x \in \left(-\frac{5}{2}, \frac{10}{3}\right) - \left\{\frac{3}{2}\right\}\)",
    "hence number of integral values of x is 6"))

at(7)

q(11, "Sets",
  p(r"An organization awarded 48 medals in event 'A', 25 in event 'B' and 18 in event 'C'. If these medals went to total 60 men and only five men got medals in all the three events, then, how many received medals in exactly two of three events?"),
  opts("15", "10", "9", "21"),
  ["D"],
  p(img(11, 8, (200, 160, 570, 360), "Venn diagram of three overlapping circles inside a rectangle: only-A region 43 - x - z, only-B region 20 - x - y, only-C region 13 - y - z, A and B only x, B and C only y, A and C only z, and 5 in the centre common to all three"),
    r"\((20 - x - y) + (43 - x - z) + (13 - y - z) + x + y + z + 5 = 60\)",
    r"\(21 = x + y + z\)"))

at(8)

q(12, "Permutations and Combinations",
  p(r"The number of triplets \((x, y, z)\), where \(x, y, z\) are distinct non negative integers satisfying \(x + y + z = 15\), is"),
  opts("114", "80", "136", "92"),
  ["A"],
  p(r"Let \(x \lt y \lt z\)",
    r"\(x = t_1\)",
    r"\(y = x + 1 + t_2 = t_1 + t_1 + 1\)",
    r"\(z = y + 1 + t_3 = 2 + t_1 + t_2 + t_3\)",
    r"\(\Rightarrow t_1 + (1 + t_1 + t_2) + (2 + t_1 + t_2 + t_3) = 15\)",
    r"\(\Rightarrow 3t_1 + 2t_2 + t_3 = 12\)",
    r"When &nbsp; \(t_1 = 0 \Rightarrow 2t_2 + t_3 = 12\) &nbsp; \(\Rightarrow\) No. of Solution = 7",
    r"\(t_1 = 1 \Rightarrow 2t_2 + t_3 = 9\) &nbsp; \(\Rightarrow\) No. of Solution = 5",
    r"\(t_1 = 2 \Rightarrow 2t_2 + t_3 = 6\) &nbsp; \(\Rightarrow\) No. of Solution = 4",
    r"\(t_1 = 3 \Rightarrow 2t_2 + t_3 = 3\) &nbsp; \(\Rightarrow\) No. of Solution = 2",
    r"\(t_1 = 4 \Rightarrow 2t_2 + t_3 = 0\) &nbsp; \(\Rightarrow\) No. of Solution = 1",
    "Total = 19",
    r"But we know that \(x \ne y \ne z\)",
    r"hence total number of such solutions \(= 19 \cdot (3!) = 114\)"))

q(13, "Sequences and Series",
  p(r"Let \(x_1, x_2, \ldots, x_{100}\) be in an arithmetic progression, with \(x_1 = 2\) and their mean equal to 200. If \(y_i = i(x_i - i),\ 1 \le i \le 100\), then the mean of \(y_1, y_2, \ldots, y_{100}\) is"),
  opts("10049.50", "10101.50", "10051.50", "10100"),
  ["A"],
  p(r"\(2 + (2 + d) + \ldots\ldots + (2 + 99d) = 20000\)",
    r"\(\Rightarrow 200 + \frac{99}{2} \times 100d = 20000\)",
    r"\(\Rightarrow 99d = 396\)",
    r"\(d = 4\)",
    r"\(y_1 + y_2 + \ldots + y_{100} = \sum_{i=1}^{100} i(2 + (i - 1)4 - i) = \sum_{i=1}^{100}(3i^2 - 2i) = \frac{3 \cdot 100 \cdot 101 \cdot 201}{6} - 100 \cdot 101\)",
    r"\(= 10100\left(\frac{201}{2} - 1\right) = (10100) \cdot \left(\frac{199}{2}\right)\)",
    r"So mean \(= \frac{(10100)(99.5)}{100} = 10049.5\)"))

at(9)

q(14, "Application of Integrals",
  p(r"Area of the region \(\{(x, y) : x^2 + (y - 2)^2 \le 4,\ x^2 \ge 2y\}\) is"),
  opts(r"\(\pi - \frac{8}{3}\)", r"\(2\pi - \frac{16}{3}\)", r"\(2\pi + \frac{16}{3}\)", r"\(\pi + \frac{8}{3}\)"),
  ["B"],
  p(r"on solving \(x^2 + (y - 2)^2 = 4\) and \(x^2 = 2y\)",
    r"We get \(y = 0, 2\)",
    r"So points are \((0, 0), (2, 2), (-2, 2)\)",
    img(14, 9, (170, 360, 420, 570), "Circle of radius 2 centred at (0, 2) and the upward parabola x squared = 2y through the origin; they meet at (-2, 2) and (2, 2); the region inside the circle and below the parabola near the origin is shaded"),
    r"So area shaded region \(= 2\left[\frac{1}{4}\pi(4) - \int_0^2 \sqrt{2}\sqrt{y}\,dy\right]\)",
    r"\(= 2\left(\pi - \sqrt{2}\left(\frac{y^{3/2}}{3/2}\right)_0^2\right)\)",
    r"\(= 2\left(\pi - \frac{2\sqrt{2}}{3} \cdot 2\sqrt{2}\right)\)",
    r"\(= 2\left(\pi - \frac{8}{3}\right)\)"))

q(15, "Complex Numbers and Quadratic Equations",
  p(r"Let \(w_1\) be the point obtained by the rotation of \(z_1 = 5 + 4i\) about the origin through a right angle in the anticlockwise direction, and \(w_2\) be the point obtained by the rotation of \(z_2 = 3 + 5i\) about the origin through a right angle in the clockwise direction. Then the principal argument of \(w_1 - w_2\) is equal to"),
  opts(r"\(-\pi + \tan^{-1}\frac{33}{5}\)", r"\(-\pi + \tan^{-1}\frac{8}{9}\)", r"\(\pi - \tan^{-1}\frac{8}{9}\)", r"\(\pi - \tan^{-1}\frac{33}{5}\)"),
  ["C"],
  p(r"\(w_1 = z_1\,e^{i\frac{\pi}{2}}\) , \(w_2 = z_2\,e^{-i\frac{\pi}{2}}\)",
    r"\(= -4 + 5i\) , \(= 5 - 3i\)",
    r"\(w_1 - w_2 = -9 + 8i\)",
    r"\(\Rightarrow\) principal arg \((w_1 - w_2) = \pi - \tan^{-1}\frac{8}{9}\)"),
  key="Verified on review (key blank in the source)",
  note="The source leaves both keys blank. w1 = i(5 + 4i) = -4 + 5i and w2 = -i(3 + 5i) = 5 - 3i, so w1 - w2 = -9 + 8i, which lies in the second quadrant; its principal argument is pi - tan^-1(8/9), option 3.")

at(10)

q(16, "Straight Lines",
  p(r"Let R be a rectangle given by the lines \(x = 0,\ x = 2,\ y = 0\) and \(y = 5\). Let \(A(\alpha, 0)\) and \(B(0, \beta),\ \alpha \in [0, 2]\) and \(\beta \in [0, 5]\), be such that the line segment AB divides the area of the rectangle R in the ratio 4 : 1. Then, the mid-point of AB lies on a"),
  opts("circle", "parabola", "straight line", "hyperbola"),
  ["D"],
  p(img(16, 10, (172, 283, 400, 458), "Sketch of the rectangle bounded by x = 0, x = 2, y = 0 and y = 5 with the segment AB cutting off a corner triangle; B(0, beta) is on the y-axis and P(alpha/2, beta/2) is marked as the mid-point of AB"),
    r"\(\therefore \frac{1}{2}(\alpha)(\beta) = 2\)",
    r"\(\alpha\beta = 4\)",
    r"\(\Rightarrow \frac{\alpha}{2} \cdot \frac{\beta}{2} = 1 \Rightarrow xy = 1\)",
    "So P lies on a rectangular hyperbola"))

q(17, "Continuity and Differentiability",
  p(r"Let \(f(x) = [x^2 - x] + |-x + [x]|\), where \(x \in R\) and \([t]\) denotes the greatest integer less than or equal to t, Then f is"),
  opts(r"continuous at \(x = 0\), but not continuous at \(x = 1\)",
       r"continuous at \(x = 0\) and \(x = 1\)",
       r"continuous at \(x = 1\), but not continuous at \(x = 0\)",
       r"not continuous at \(x = 0\) and \(x = 1\)"),
  ["C"],
  p(img(17, 10, (170, 840, 585, 1000), "Graph of y = x squared - x: an upward parabola through (0, 0) and (1, 0) with its minimum at (1/2, -1/4); the dashed line y = 1 is drawn above the x-axis", level=215),
    r"\(f(x) = [x^2 - x] + |x - [x]|\)",
    r"\(= [x^2 - x] + |\{x\}|\)",
    "So",
    r"\(f(x) = [x^2 - x] + \{x\}\)",
    r"for \(x = 0\)",
    r"\(f(0) = 0\)",
    r"\(f(0^+) = -1 + 0 = -1\)",
    r"\(\Rightarrow f(x)\) is discontinuous at \(x = 0\)",
    r"For \(x = 1\)",
    r"\(f(1) = 0\)",
    r"\(f(1^-) = -1 + 1 = 0\)",
    r"\(f(1^+) = 0 + 0 = 0\)",
    r"\(\Rightarrow f(x)\) is continuous at \(x = 1\)"))

at(11)

q(18, "Trigonometric Functions",
  p(r"The number of elements in the set \(S = \{\theta \in [0, 2\pi] : 3\cos^4\theta - 5\cos^2\theta - 2\sin^6\theta + 2 = 0\}\) is"),
  opts("10", "12", "9", "8"),
  ["C"],
  p(r"\(3\cos^4\theta - 5\cos^2\theta - 2\sin^6\theta + 2 = 0\)",
    r"\(\Rightarrow 3\cos^4\theta - 5\cos^2\theta + 2(1 - (\sin^2\theta)^3) = 0\)",
    r"\(\Rightarrow 3\cos^4\theta - 5\cos^2\theta + 2((1 - \sin^2\theta)^3 + 3\sin^2\theta\cos^2\theta) = 0\)",
    r"\(\Rightarrow 2\cos^6\theta + 3\cos^4\theta - 5\cos^2\theta + 6(1 - \cos^2\theta)\cos^2\theta = 0\)",
    r"\(\Rightarrow 2\cos^6\theta - 3\cos^4\theta + \cos^2\theta = 0\)",
    r"\(\Rightarrow \cos^2\theta(2\cos^4\theta - 3\cos^2\theta + 1) = 0\)",
    r"\(\Rightarrow \cos^2\theta = 0\) or \(2\cos^4\theta - 3\cos^2\theta + 1 = 0\)",
    r"\(\cos^2\theta(2\cos^2\theta - 1) - 1(2\cos^2\theta - 1) = 0\)",
    r"\(\Rightarrow \cos\theta = 0\) or \(\cos\theta = \pm\frac{1}{\sqrt{2}}\) or \(\cos\theta = \pm 1\)",
    r"\(\because \theta \in [0, 2\pi]\)",
    "so total number of elements = 9"),
  note="The printed working has 2cos^4 + 3cos^2 + 1 = 0 where 2cos^4 - 3cos^2 + 1 = 0 is meant (the next line factorises the latter); the count of 9 is correct.")

q(19, "Statistics",
  p(r"Let sets A and B have 5 elements each. Let the mean of the elements in sets A and B be 5 and 8 respectively and the variance of the elements in sets A and B be 12 and 20 respectively. A new set C of 10 elements is formed by subtracting 3 from each element of A and adding 2 to each element of B. Then the sum of the mean and variance of the elements of C is ______."),
  opts("36", "32", "40", "38"),
  ["D"],
  p("A",
    r"mean \((x_1, x_2, \ldots\ldots x_5) = 5\)",
    r"\(\Rightarrow (x_1 - 3, x_2 - 3, \ldots\ldots x_5 - 3) = 2\)",
    r"var.\((x_1, x_2, \ldots\ldots x_5) = 12\)",
    r"var.\((x_1 - 3, x_2 - 3, \ldots\ldots x_5 - 3) = 12\)",
    r"\(\frac{\sum(x_i - 3)^2}{5} - 4 = 12\)",
    "B",
    r"mean \((y_1, y_2, \ldots\ldots y_5) = 8\)",
    r"\(\Rightarrow\) mean \((y_1 + 2, y_2 + 2, \ldots\ldots y_5 + 2) = 10\)",
    r"var.\((y_1, y_2, \ldots\ldots y_5) = 20\)",
    r"var.\((y_1 + 2, y_2 + 2, \ldots\ldots y_5 + 2) = 20\)",
    r"\(\frac{\sum(y_i + 2)^2}{5} - 100 = 20\)",
    r"Combined mean \(= \frac{\sum_{i=1}^5(x_i - 3) + \sum_{i=1}^5(y_i + 2)}{10} = \frac{10 + 50}{10} = 6\)",
    r"Combined variance \(= \frac{\sum(x_i - 3)^2 + \sum(y_i + 2)^2}{10} - 6^2\)",
    r"\(= \frac{80 + 120 \times 5}{10} - 36 = 68 - 36 = 32\)",
    r"So combined mean + Combined variance \(= 6 + 32 = 38\)"))

at(12)

q(20, "Vector Algebra",
  p(r"Let \(\vec{a}\) be a non-zero vector parallel to the line of intersection of the two planes described by \(\hat{i} + \hat{j},\ \hat{i} + \hat{k}\) and \(\hat{i} - \hat{j},\ \hat{j} - \hat{k}\). If \(\theta\) is the angle between the vector \(\vec{a}\) and the vector \(\vec{b} = 2\hat{i} - 2\hat{j} + \hat{k}\) and \(\vec{a} \cdot \vec{b} = 6\), then the ordered pair \((\theta, |\vec{a} \times \vec{b}|)\) is equal to"),
  opts(r"\(\left(\frac{\pi}{4}, 6\right)\)", r"\(\left(\frac{\pi}{3}, 6\right)\)", r"\(\left(\frac{\pi}{3}, 3\sqrt{6}\right)\)", r"\(\left(\frac{\pi}{4}, 3\sqrt{6}\right)\)"),
  ["A"],
  p(r"\(\vec{a} = \lambda\left((\vec{n}_1 \times \vec{n}_2) \times (\vec{n}_3 \times \vec{n}_4)\right)\)",
    r"\(= \lambda\left([\vec{n}_1\vec{n}_2\vec{n}_4]\vec{n}_3 - [\vec{n}_1\vec{n}_2\vec{n}_3]\vec{n}_4\right)\)",
    r"\(= \left(\begin{vmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & -1 \end{vmatrix}(\hat{i} - \hat{j}) - \begin{vmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & -1 & 1 \end{vmatrix}(\hat{j} - \hat{k})\right)\lambda\)",
    r"\((0 - 2(\hat{j} - \hat{k}))\lambda\)",
    r"So \(\vec{a} = 2\lambda(-\hat{j} + \hat{k})\)",
    r"\(\because \vec{a} \cdot \vec{b} = 6\)",
    r"\(\Rightarrow 2\lambda(2 + 1) = 6\)",
    r"\(\lambda = 1\)",
    r"\(\Rightarrow \vec{a} = -2\hat{j} + 2\hat{k}\)",
    r"\(\Rightarrow \cos\theta = \left|\frac{6}{(3)(2\sqrt{2})}\right| = \frac{1}{\sqrt{2}} \Rightarrow \theta = \frac{\pi}{4}\)",
    r"\(|\vec{a} \times \vec{b}|^2 = |\vec{a}|^2|\vec{b}|^2 - (\vec{a} \cdot \vec{b})^2\)",
    r"\(= (9)(8) - 36\)",
    r"\(= 36\)",
    r"\(|\vec{a} \times \vec{b}| = 6\)"))

q(21, "Permutations and Combinations",
  p(r"In an examination, 5 students have been allotted their seats as per their roll numbers. The number of ways, in which none of the students sits on the allotted seat, is"),
  [],
  {"value": 44, "tolerance": 0},
  p(r"Clearly Derangement of 5 persons \(= 5!\left(1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \frac{1}{4!} - \frac{1}{5!}\right)\)",
    r"\(= 5!\left(\frac{1}{2!} - \frac{1}{3!} + \frac{1}{4!} - \frac{1}{5!}\right)\)",
    r"\(= 60 - 20 + 5 - 1 = 40 + 4 = 44\)"),
  note="The source prints no options for this question; it is a numerical-answer question, answer 44.")

at(13)

q(22, "Three Dimensional Geometry",
  p(r"Let a line \(\ell\) pass through the origin and be perpendicular to the lines",
    r"\(l_1 : \vec{r} = (\hat{i} - 11\hat{j} - 7\hat{k}) + \lambda(\hat{i} + 2\hat{j} + 3\hat{k}),\ \lambda \in R\) and",
    r"\(l_2 : \vec{r} = (-\hat{i} + \hat{k}) + \mu(2\hat{i} + 2\hat{j} + \hat{k}),\ \mu \in R\).",
    r"If P is the point of intersection of \(\ell\) and \(l_1\), and \(Q(\alpha, \beta, \gamma)\) is the foot of perpendicular from P on \(l_2\), then \(9(\alpha + \beta + \gamma)\) is equal to ______."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Since \(\ell \perp \ell_1\) and \(\ell \perp \ell_2\)",
    r"Let dr's of \(\ell\) be \(a, b, c\)",
    r"\(\Rightarrow a + 2b + 3c = 0\)",
    r"\(2a + 2b + c = 0\)",
    r"\(\Rightarrow \frac{a}{-4} = \frac{b}{5} = \frac{c}{-2}\)",
    r"hence dr's of \(\ell\) can be \(4, -5, 2\)",
    r"So any point P on \(\ell\) can be taken as \((4\alpha, -5\alpha, 2\alpha)\)",
    r"\(\Rightarrow 4\alpha = \lambda + 1\) and \(2\lambda - 11 = -5\alpha,\ 3\lambda - 7 = 2\alpha\)",
    r"\(\Rightarrow 2(3\lambda - 7) = \lambda + 1\)",
    r"\(\Rightarrow 5\lambda = 15 \Rightarrow \lambda = 3\)",
    r"so \(P(4, -5, 2)\)",
    r"dr's of PQ : \(2\mu - 5, 2\mu + 5, \mu - 1\)",
    r"\(\because PQ \perp \ell_2\)",
    r"\(= 2(2\mu - 5) + 2(2\mu + 5) + \mu - 1 = 0\)",
    r"\(\Rightarrow 9\mu = 1 \Rightarrow \mu = \frac{1}{9}\)",
    r"\(\Rightarrow Q\left(\frac{-7}{9}, \frac{2}{9}, \frac{10}{9}\right)\)",
    r"hence \(9(\alpha + \beta + \gamma) = 5\)"))

q(23, "Complex Numbers and Quadratic Equations",
  p(r"If a and b are the roots of the equation \(x^2 - 7x - 1 = 0\), then the value of \(\frac{a^{21} + b^{21} + a^{17} + b^{17}}{a^{19} + b^{19}}\) is equal to ________."),
  [],
  {"value": 51, "tolerance": 0},
  p(r"\(a^2 - 7a - 1 = 0\)",
    r"\(\Rightarrow a^{21} = 7a^{20} + a^{19}\)",
    r"\(b^{21} = 7b^{20} + b^{19}\)",
    r"So \(a^{21} + b^{21} = 7(a^{20} + b^{20}) + a^{19} + b^{19}\) ________ (1)",
    r"also \(a^{20} + b^{20} = 7(a^{19} + b^{19}) + a^{18} + b^{18}\) ________ (2)",
    r"\(a^{19} + b^{19} = 7(a^{18} + b^{18}) + a^{17} + b^{17}\) ________ (3)",
    "(1) + 7 (2)",
    r"\(a^{21} + b^{21} = (a^{19} + b^{19}) + 49(a^{19} + b^{19}) + 7(a^{18} + b^{18})\)",
    r"\(= 50(a^{19} + b^{19}) + (a^{19} + b^{19}) - (a^{17} + b^{17})\)",
    r"\(\frac{a^{21} + b^{21} + a^{17} + b^{17}}{a^{19} + b^{19}} = 51\)"))

at(14)

q(24, "Matrices",
  p(r"Let \(A = \begin{bmatrix} 0 & 1 & 2 \\ a & 0 & 3 \\ 1 & c & 0 \end{bmatrix}\), where \(a, c \in R\). If \(A^3 = A\) and the positive value of a belongs to the interval \((n - 1, n]\), where \(n \in N\), then n is equal to ________."),
  [],
  {"value": 2, "tolerance": 0},
  p("characteristic equation of matrix A is",
    r"\(|A - xI| = 0\), where x is scalar",
    r"\(\Rightarrow \begin{vmatrix} -x & 1 & 2 \\ a & -x & 3 \\ 1 & c & -x \end{vmatrix} = 0\)",
    r"\(\Rightarrow x^3 - (3c + a + 2)x + 2ac + 3 = 0\)",
    "By C. H. T",
    r"\(A^3 - (3c + a + 2)A + (2ac + 3)I = 0\)",
    r"\(\because A^3 = A\)",
    r"\(\Rightarrow (3c + a + 1)A = (2ac + 3)I\)",
    "This is possible only when",
    r"\(3c + a + 1 = 0\) and \(2ac + 3 = 0\)",
    r"\(\Rightarrow 3\left(\frac{-3}{2a}\right) + a + 1 = 0\)",
    r"\(\Rightarrow 2a^2 + 2a - 9 = 0\)",
    r"\(\Rightarrow a = \frac{\sqrt{19} - 1}{2}\) (\(\because a \gt 0\))",
    r"So \(a \in (1, 2]\)",
    r"\(\Rightarrow n = 2\)"),
  note="The printed working writes a = (sqrt(119) - 1)/2; solving 2a^2 + 2a - 9 = 0 gives (sqrt(19) - 1)/2, which is what is typed here. Either way a lies in (1, 2], so n = 2.")

q(25, "Integrals",
  p(r"For \(m, n \gt 0\), let \(\alpha(m, n) = \int_0^2 t^m(1 + 3t)^n\,dt\). If \(11\alpha(10, 6) + 18\alpha(11, 5) = p(14)^6\), then p is equal to ______."),
  [],
  {"value": 32, "tolerance": 0},
  p(r"\(\alpha(m, n) = \left[\frac{(1 + 3t)^n \times t^{m+1}}{m + 1}\right]_0^2 - \frac{3n}{m + 1}\int_0^2 t^{m+1}(1 + 3t)^{n-1}dt\)",
    r"\(\Rightarrow \alpha(m, n) + \frac{3n}{m + 1}\alpha(m + 1, n - 1) = \frac{2^{m+1}\,7^n}{m + 1}\)",
    r"put \(m = 10,\ n = 6\)",
    r"\(\Rightarrow 11\alpha(10, 6) + 18\alpha(11, 5) = 2^{11} \cdot 7^6\)",
    r"\(= 32(14)^6\)",
    r"So \(p = 32\)"))

at(15)

q(26, "Sequences and Series",
  p(r"Let \(S = 109 + \frac{108}{5} + \frac{107}{5^2} + \ldots\ldots + \frac{2}{5^{107}} + \frac{1}{5^{108}}\). Then the value of \((16S - (25)^{-54})\) is equal to ______."),
  [],
  {"value": 2175, "tolerance": 0},
  p(r"\(S = 109 + \frac{108}{5} + \frac{107}{5^2} + \ldots\ldots + \frac{1}{5^{108}}\)",
    r"\(\frac{1}{5}S = \frac{109}{5} + \frac{108}{5^2} + \frac{107}{5^3} + \ldots\ldots + \frac{2}{5^{108}} + \frac{1}{5^{109}}\)",
    "Subtracting",
    r"\(\frac{4}{5}S = 109 - \frac{1}{5} - \frac{1}{5^2} - \ldots\ldots - \frac{1}{5^{108}} - \frac{1}{5^{109}}\)",
    r"\(\frac{4}{5}S = 109 - \left[\frac{\frac{1}{5}\left(1 - \left(\frac{1}{5}\right)^{109}\right)}{\left(1 - \frac{1}{5}\right)}\right]\)",
    r"\(S = \frac{5}{4}\left[109 - \frac{1}{4}\left(1 - \left(\frac{1}{5}\right)^{109}\right)\right]\)",
    r"\(16S = 20 \times 109 - 5 + 5^{-108}\)",
    r"\(16S - (25)^{-54} = 2180 - 5\)",
    r"\(= 2175\)"))

q(27, "Sets",
  p(r"The number of ordered triplets of the truth values of p, q and r such that the truth value of the statement \((p \vee q) \wedge (p \vee r) \Rightarrow (q \vee r)\) is True, is equal to _____."),
  [],
  {"value": 7, "tolerance": 0},
  p("<table><tr><td>p</td><td>q</td><td>r</td><td>\\(q \\wedge r\\)</td><td>\\(s_1 : p \\vee (q \\wedge r)\\)</td><td>\\(s_2 : (q \\vee r)\\)</td><td>\\(s_1 \\rightarrow s_2\\)</td></tr>"
    "<tr><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>"
    "<tr><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td></tr>"
    "<tr><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td></tr>"
    "<tr><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td><td>F</td><td>F</td></tr>"
    "<tr><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>"
    "<tr><td>F</td><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td></tr>"
    "<tr><td>F</td><td>F</td><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td></tr>"
    "<tr><td>F</td><td>F</td><td>F</td><td>F</td><td>F</td><td>F</td><td>T</td></tr></table>",
    "Alt.",
    r"\(\equiv p \vee (q \wedge r) \Rightarrow (q \vee r)\)",
    r"\(P \rightarrow Q\) is false only when P is T and Q is F",
    r"So in \(p \vee (q \wedge r) \Rightarrow (q \vee r)\)",
    r"Clearly truth value of q and r must be \"F\" and P must be \"T\"",
    r"so remaining \((2^3 - 1)\) give truth value T"))

at(16)

q(28, "Binomial Theorem",
  p(r"The mean of the coefficients of \(x, x^2, \ldots, x^7\) in the binomial expansion of \((2 + x)^9\) is ________."),
  [],
  {"value": 2736, "tolerance": 0},
  p(r"\(T_{r+1} = {}^9C_r \cdot 2^{9-r} \cdot x^r\)",
    r"Sum of coefficients \(= {}^9C_1 \cdot 2^8 + {}^9C_2\,2^7 + \ldots\ldots\ldots + {}^9C_7\,2^2\)",
    r"\(= (2 + 1)^9 - \left\{{}^9C_0 \cdot 2^9 + {}^9C_8 \cdot 2^1 + {}^9C_9 \cdot 2^0\right\}\)",
    r"\(= 3^9 - (2^9 + 18 + 1)\)",
    r"\(= 3^9 - 2^9 - 19\)",
    r"So mean \(= \frac{3^9 - 2^9 - 19}{7} = 2736\)"))

q(29, "Binomial Theorem",
  p(r"The number of integral terms in the expansion of \(\left(3^{\frac{1}{2}} + 5^{\frac{1}{4}}\right)^{680}\) is equal to"),
  [],
  {"value": 171, "tolerance": 0},
  p(r"\(T_{r+1} = {}^{680}C_r\,3^{\frac{680 - r}{2}} \cdot 5^{\frac{r}{4}}\)",
    r"for rational terms \(\frac{680 - r}{2}\) and \(\frac{r}{4}\) must be integer where \(r \in W,\ 0 \le r \le 680\)",
    r"\(\Rightarrow r = 0, 4, 8, \ldots\ldots, 680\)",
    "so number of rational terms = 171"))

q(30, "Conic Sections",
  p(r"Let \(H_n : \frac{x^2}{1 + n} - \frac{y^2}{3 + n} = 1,\ n \in N\). Let k be the smallest even value of n such that the eccentricity of \(H_k\) is a rational number. If \(\ell\) is the length of the latus rectum of \(H_k\), then \(21\ell\) is equal to _____."),
  [],
  {"value": 306, "tolerance": 0},
  p(r"\(e = \sqrt{1 + \frac{3 + n}{n + 1}}\)",
    r"\(\Rightarrow e = \sqrt{\frac{2n + 4}{n + 1}}\)",
    r"\(\sqrt{2 + \frac{2}{n + 1}}\)",
    r"\(\Rightarrow n\) smallest \(= 48\), for which \(e \in Q\)",
    r"Hence \(21\ell = \frac{21 \times 2 \times 51}{7} = 306\)"))

paper.save()
