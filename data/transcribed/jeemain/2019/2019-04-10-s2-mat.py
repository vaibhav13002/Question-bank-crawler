"""10 Apr 2019 Shift 2, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-10-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(23)

q(1, "Limits and Derivatives",
  p(r"If \(\displaystyle\lim_{x \to 1} \frac{x^2 - ax + b}{x - 1} = 5\), then \(a + b\) is equal to :"),
  opts("1", "-4", "-7", "5"),
  ["C"],
  p(r"\(\displaystyle\lim_{x \to 1} \frac{x^2 - ax + b}{x - 1} = 5\)",
    r"\((1)^2 - a(1) + b = 0\)",
    r"\(1 - a + b = 0\)",
    r"\(a - b = 1 \quad \ldots(1)\)",
    r"Now, L'hospital rule",
    r"\(2x - a = 5\)",
    r"\(2 - a = 5\) (\(\because x = 1\))",
    r"\(a = -3 \quad \ldots(2)\)",
    r"Put in (1)",
    r"\(\therefore b = -4\)",
    r"\(a + b = -7\)"))

q(2, "Conic Sections",
  p(r"The locus of the centres of the circles, which touch the circle, \(x^2 + y^2 = 1\) externally, also touch the y-axis and lie in the first quadrant, is"),
  opts(r"\(x = \sqrt{1 + 2y},\ y \ge 0\)", r"\(y = \sqrt{1 + 2x},\ x \ge 0\)",
       r"\(y = \sqrt{1 + 4x},\ x \ge 0\)", r"\(x = \sqrt{1 + 4y},\ y \ge 0\)"),
  ["B"],
  p(img(2, 23, (180, 1110, 505, 1415), "unit circle centred at the origin (0, 0) and a dashed circle with centre (h, k) in the first quadrant touching the y-axis and touching the unit circle externally; the distance from the centre to the y-axis is |h| and the distance from the origin to the centre is 1 + |h|"),
    r"\(\sqrt{h^2 + k^2} = 1 + |h|\)",
    r"\(h^2 + k^2 = 1 + h^2 + 2|h|\)",
    r"\(k^2 = 1 + 2|h|\)",
    r"\(y^2 = 1 + 2x\)"))

at(24)

q(3, "Complex Numbers and Quadratic Equations",
  p(r"The number of real roots of the equation \(5 + |2^x - 1| = 2^x(2^x - 2)\) is"),
  opts("2", "1", "3", "4"),
  ["B"],
  p(r"Case \(2^x \ge 1\):",
    r"\(5 + 2^x - 1 = 2^x(2^x - 2)\)",
    r"Let \(2^x = t\)",
    r"\(5 + t - 1 = t(t - 2)\)",
    r"\(t = 4, -1\) (rejected)",
    r"\(2^x = 4\)",
    r"\(x = 2\)",
    r"only 1 solution",
    r"Case \(2^x \lt 1\):",
    r"\(5 + 1 - 2^x = 2^x(2^x - 2)\)",
    r"\(2^x = t\)",
    r"\(5 + 1 - t = t(t - 2)\)",
    r"\(0 = t^2 - t - 6\)",
    r"\(0 = (t - 3)(t - 2)\)",
    r"\(t = 3, -2\)",
    r"\(2^x = 3,\ 2^x = -2\) (rejected)"))

q(4, "Application of Derivatives",
  p(r"A spherical iron ball of radius 10 cm is coated with a layer of ice of uniform thickness that melts at a rate of \(50\ \text{cm}^3/\text{min}\). When the thickness of the ice is 5 cm, then the rate at which the thickness (in cm/min) of the ice decreases, is :"),
  opts(r"\(\frac{5}{6\pi}\)", r"\(\frac{1}{9\pi}\)", r"\(\frac{1}{36\pi}\)", r"\(\frac{1}{18\pi}\)"),
  ["D"],
  p(img(4, 24, (175, 845, 355, 1020), "iron ball of radius 10 shown as the inner circle, surrounded by a concentric outer circle; the gap between them is the ice layer of thickness h, marked with arrows"),
    r"\(V = \frac{4}{3}\pi\left((10 + h)^3 - 10^3\right)\)",
    r"\(\frac{dV}{dt} = 4\pi(10 + h)^2 \frac{dh}{dt}\)",
    r"\(-50 = 4\pi(10 + 5)^2 \frac{dh}{dt}\)",
    r"\(\Rightarrow \frac{dh}{dt} = \frac{-1}{18\pi}\ \frac{\text{cm}}{\text{min}}\)"))

q(5, "Sequences and Series",
  p(r"The sum \(1 + \frac{1^3 + 2^3}{1 + 2} + \frac{1^3 + 2^3 + 3^3}{1 + 2 + 3} + \ldots + \frac{1^3 + 2^3 + 3^3 + \ldots + 15^3}{1 + 2 + 3 + \ldots + 15} - \frac{1}{2}(1 + 2 + 3 + \ldots + 15)\) is equal to :"),
  opts("620", "1240", "1860", "660"),
  ["A"],
  p(r"Sum \(= \displaystyle\sum_{n=1}^{15} \frac{1^3 + 2^3 + \ldots + n^3}{1 + 2 + \ldots + n} - \frac{1}{2}\cdot\frac{15 \times 16}{2}\)",
    r"\(= \displaystyle\sum_{n=1}^{15} \frac{n(n + 1)}{2} - 60\)",
    r"\(= \frac{1}{2}\displaystyle\sum_{n=1}^{15} n^2 + \frac{1}{2}\sum_{n=1}^{15} n - 60\)",
    r"\(= \frac{1}{2} \times \frac{15 \times 16 \times 31}{6} + \frac{1}{2} \times \frac{15 \times 16}{2} - 60\)",
    r"\(= 620\)"))

at(25)

q(6, "Three Dimensional Geometry",
  p(r"If the plane \(2x - y + 2z + 3 = 0\) has the distances \(\frac{1}{3}\) and \(\frac{2}{3}\) units from the planes \(4x - 2y + 4z + \lambda = 0\) and \(2x - y + 2z + \mu = 0\), respectively, then the maximum value of \(\lambda + \mu\) is equal to :"),
  opts("13", "9", "5", "15"),
  ["A"],
  p(r"Distance formula",
    r"(i) \(\frac{|\lambda - 6|}{\sqrt{16 + 4 + 16}} = \left|\frac{\lambda - 6}{6}\right| = \frac{1}{3}\)",
    r"\(|\lambda - 6| = 2\)",
    r"\(\lambda = 8, 4\)",
    r"(ii) \(\frac{|\mu - 3|}{\sqrt{4 + 4 + 1}} = \frac{2}{3}\)",
    r"\(|\mu - 3| = 2\)",
    r"\(\mu = 5, 1\)",
    r"\(\therefore (\mu + \lambda)_{\max} = 13\)"))

q(7, "Continuity and Differentiability",
  p(r"Let \(f(x) = \log_e(\sin x),\ (0 \lt x \lt \pi)\) and \(g(x) = \sin^{-1}(e^{-x}),\ (x \ge 0)\). If \(\alpha\) is a positive real number such that \(a = (f\circ g)'(\alpha)\) and \(b = (f\circ g)(\alpha)\), then :"),
  opts(r"\(a\alpha^2 + b\alpha - a = -2\alpha^2\)", r"\(a\alpha^2 + b\alpha + a = 0\)",
       r"\(a\alpha^2 - b\alpha - a = 0\)", r"\(a\alpha^2 + b\alpha - a = 1\)"),
  ["A", "B", "C", "D"],
  p(r"\(f(g(x)) = -x \Rightarrow (f(g(x)))' = -1\)",
    r"\(f(g(\alpha)) = -\alpha = b \Rightarrow (f(g(\alpha)))' = -1 = a\)",
    r"\(\therefore b = -\alpha\)",
    r"\(a = -1\)",
    r"Now check from options",
    r"\(a\alpha^2 + b\alpha - a = 1 - 2\alpha^2\), \(a\alpha^2 + b\alpha + a = -2\alpha^2 - 1\) and \(a\alpha^2 - b\alpha - a = 1\), so none of the options holds for \(\alpha \gt 0\)"),
  status="BONUS",
  key="Bonus on review (Career Point key: option 4)",
  note="With a = -1 and b = -alpha, a alpha^2 + b alpha - a = 1 - 2 alpha^2, a alpha^2 + b alpha + a = -2 alpha^2 - 1 and a alpha^2 - b alpha - a = 1, so none of the four printed options holds for a positive alpha (option 4 needs alpha = 0). The true relation a alpha^2 - b alpha - a = 1 is not among the options as printed; a line saying so was added to the solution.")

q(8, "Trigonometric Functions",
  p(r"The angles A, B and C of a triangle ABC are in A.P. and \(a : b = 1 : \sqrt{3}\). If \(c = 4\) cm, then the area (in sq. cm) of this triangle is :"),
  opts(r"\(2\sqrt{3}\)", r"\(4\sqrt{3}\)", r"\(\frac{4}{\sqrt{3}}\)", r"\(\frac{2}{\sqrt{3}}\)"),
  ["A"],
  p(r"\(\because 2B = A + C\)",
    r"\(\&\ A + B + C = \pi\)",
    r"\(3B = \pi\)",
    r"\(B = \frac{\pi}{3}\)",
    r"\(\therefore A + C = \frac{2\pi}{3}\)",
    r"\(\frac{a}{b} = \frac{1}{\sqrt{3}}\)",
    r"\(\frac{2R\sin A}{2R\sin B} = \frac{1}{\sqrt{3}}\)",
    r"\(\sin A = \frac{1}{2}\)",
    r"\(\therefore A = 30^\circ\)",
    r"\(\therefore a = 2,\ b = 2\sqrt{3},\ c = 4\)",
    r"\(\Delta = \frac{1}{2} \times 2\sqrt{3} \times 2 = 2\sqrt{3}\)"))

at(26)

q(9, "Probability",
  p(r"Minimum number of times a fair coin must be tossed so that the probability of getting at least one head is more than 99% is :"),
  opts("6", "7", "8", "5"),
  ["B"],
  p(r"\(1 - \left(\frac{1}{2}\right)^n > \frac{99}{100}\)",
    r"\(\left(\frac{1}{2}\right)^n \lt \frac{1}{100}\)",
    r"\(\Rightarrow n = 7\)"))

q(10, "Determinants",
  p(r"Let \(\lambda\) be a real number for which the system of linear equations \(x + y + z = 6,\ 4x + \lambda y - \lambda z = \lambda - 2,\ 3x + 2y - 4z = -5\) has infinitely many solutions. Then \(\lambda\) is a root of the quadratic equation:"),
  opts(r"\(\lambda^2 + \lambda - 6 = 0\)", r"\(\lambda^2 - \lambda - 6 = 0\)",
       r"\(\lambda^2 - 3\lambda - 4 = 0\)", r"\(\lambda^2 + 3\lambda - 4 = 0\)"),
  ["B"],
  p(r"\(\Delta = 0\)",
    r"\(\begin{vmatrix} 1 & 1 & 1 \\ 4 & \lambda & -\lambda \\ 3 & 2 & -4 \end{vmatrix} = 0\)",
    r"On solving we get \(\lambda = 3\)"))

q(11, "Complex Numbers and Quadratic Equations",
  p(r"If z and w are two complex numbers such that \(|zw| = 1\) and \(\arg(z) - \arg(w) = \frac{\pi}{2}\), then:"),
  opts(r"\(z\bar{w} = \frac{1 - i}{\sqrt{2}}\)", r"\(\bar{z}w = i\)", r"\(\bar{z}w = -i\)", r"\(z\bar{w} = \frac{-1 + i}{\sqrt{2}}\)"),
  ["C"],
  p(r"\(|zw| = 1\)",
    r"\(|z||w| = 1\)",
    r"Let \(w = \frac{1}{r}e^{i\theta}\)",
    r"then \(z = re^{i\left(\theta + \frac{\pi}{2}\right)}\)",
    r"\(\bar{z}w = e^{-i\left(\theta + \frac{\pi}{2}\right)} \cdot e^{i\theta} = e^{-i(\pi/2)} = -i\)",
    r"\(\&\ z\bar{w} = e^{i\left(\theta + \frac{\pi}{2}\right)} \cdot e^{-i\theta} = e^{i\pi/2} = i\)"))

at(27)

q(12, "Binomial Theorem",
  p(r"The smallest natural number n, such that the coefficient of x in the expansion of \(\left(x^2 + \frac{1}{x^3}\right)^n\) is \({}^nC_{23}\), is:"),
  opts("23", "58", "38", "35"),
  ["C"],
  p(r"General term",
    r"\(T_{r+1} = {}^nC_r\, x^{2n - 2r} \cdot x^{-3r}\)",
    r"\(\because 2n - 5r = 1 \Rightarrow 2n = 5r + 1\)",
    r"\(\therefore r = \frac{2n - 1}{5}\)",
    r"\(\therefore\) Coeff. of \(x = {}^nC_{\left(\frac{2n - 1}{5}\right)} = {}^nC_{23}\)",
    r"\(\therefore \frac{2n - 1}{5} = 23\) or \(n - \left(\frac{2n - 1}{5}\right) = 23\)",
    r"\(2n - 1 = 115\), \(n = 38\)",
    r"\(n = 58\)",
    r"\(\therefore\) smallest \(n = 38\)"))

q(13, "Determinants",
  p(r"The sum of the real roots of the equation \(\begin{vmatrix} x & -6 & -1 \\ 2 & -3x & x - 3 \\ -3 & 2x & x + 2 \end{vmatrix} = 0\), is equal to :"),
  opts("-4", "0", "1", "6"),
  ["B"],
  p(r"Expand",
    r"\(x(-3x \times (x + 2) - 2x(x - 3)) + (-6)(2(x + 2) + 3(x - 3)) + (-1)(4x + 3(-3x))\)",
    r"\(\Rightarrow -5x^3 + 30x - 30 + 5x = 0\)",
    r"\(x^3 - 7x + 6 = 0\)",
    r"Sum of roots \(= 0\)"))

q(14, "Conic Sections",
  p(r"If \(5x + 9 = 0\) is the directrix of the hyperbola \(16x^2 - 9y^2 = 144\), then its corresponding focus is :"),
  opts(r"\(\left(\frac{5}{3}, 0\right)\)", r"\((5, 0)\)", r"\((-5, 0)\)", r"\(\left(-\frac{5}{3}, 0\right)\)"),
  ["C"],
  p(r"\(\frac{x^2}{9} - \frac{y^2}{16} = 1\)",
    r"\(a = 3\)",
    r"\(b = 4\)",
    r"\(e^2 = 1 + \frac{b^2}{a^2}\)",
    r"\(e^2 = 1 + \frac{16}{9}\)",
    r"\(e = \frac{5}{3}\)",
    r"\(\therefore\) focus is \((-ae, 0) = (-5, 0)\)"))

at(28)

q(15, "Application of Integrals",
  p(r"The area (in sq.units) of the region bounded by the curves \(y = 2^x\) and \(y = |x + 1|\), in the first quadrant is :"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{3}{2} - \frac{1}{\log_e 2}\)", r"\(\frac{3}{2}\)", r"\(\log_e 2 + \frac{3}{2}\)"),
  ["B"],
  p(r"\(y = 2^x\); \(y = |x + 1|\)",
    img(15, 28, (190, 625, 600, 930), "graphs of y = |x + 1| (a V-shape with vertex at (-1, 0)) and the dashed exponential curve y = 2^x, which meet at (0, 1) and (1, 2); the thin region between them for x from 0 to 1 is shaded"),
    r"Required Area \(= \displaystyle\int_0^1 ((x + 1) - 2^x)\,dx\)",
    r"\(= \left(\frac{x^2}{2} + x - \frac{2^x}{\log_e 2}\right)_0^1\)",
    r"\(= \frac{3}{2} - \frac{1}{\log_e 2}\)"))

q(16, "Conic Sections",
  p(r"If the line \(ax + y = c\), touches both the curves \(x^2 + y^2 = 1\) and \(y^2 = 4\sqrt{2}x\), then \(|c|\) is equal to :"),
  opts(r"\(\frac{1}{\sqrt{2}}\)", "2", r"\(\sqrt{2}\)", r"\(\frac{1}{2}\)"),
  ["C"],
  p(r"Tangent to the curve \(y^2 = 4\sqrt{2}x\) is \(y = mx + \frac{\sqrt{2}}{m}\)",
    r"It is tangent to the circle \(x^2 + y^2 = 1\)",
    r"\(\therefore \left|\frac{\sqrt{2}/m}{\sqrt{1 + m^2}}\right| = 1 \Rightarrow m = \pm 1\)",
    r"\(\therefore\) tangent are \(y = x + \sqrt{2}\ \&\ y = -x - \sqrt{2}\)",
    r"Compare with \(y = -ax + c\)",
    r"\(\Rightarrow a = \pm 1\ \&\ c = \pm\sqrt{2}\)"))

at(29)

q(17, "Integrals",
  p(r"The integral \(\displaystyle\int_{\pi/6}^{\pi/3} \sec^{2/3}x\ \text{cosec}^{4/3}x\,dx\) is equal to :"),
  opts(r"\(3^{\frac{5}{3}} - 3^{\frac{1}{3}}\)", r"\(3^{\frac{5}{6}} - 3^{\frac{2}{3}}\)",
       r"\(3^{\frac{4}{3}} - 3^{\frac{1}{3}}\)", r"\(3^{\frac{7}{6}} - 3^{\frac{5}{6}}\)"),
  ["D"],
  p(r"\(\displaystyle\int_{\pi/6}^{\pi/3} \sec^{2/3}x\ \text{cosec}^{4/3}x\,dx\)",
    r"\(= \displaystyle\int \frac{\sec^2 x}{\tan^{4/3}x}dx\)",
    r"Let \(\tan x = t,\ \sec^2 x\,dx = dt\)",
    r"\(= \displaystyle\int \frac{dt}{t^{4/3}}\)",
    r"\(I = -3\left(t^{-1/3}\right)\)",
    r"\(= \left(-3(\tan x)^{-\frac{1}{3}}\right)_{\pi/6}^{\pi/3}\)",
    r"\(= 3\left(3^{\frac{1}{3}} - \frac{1}{3^{\frac{1}{6}}}\right)\)",
    r"\(= 3^{7/6} - 3^{5/6}\)"))

q(18, "Permutations and Combinations",
  p(r"Suppose that 20 pillars of the same height have been erected along the boundary of a circular stadium. If the top of each pillar has been connected by beams with the top of all its non-adjacent pillars, then the total number of beams is :"),
  opts("180", "170", "190", "210"),
  ["B"],
  p(r"\(\frac{{}^{20}C_1 \times {}^{17}C_1}{2} = 170\)"))

q(19, "Sequences and Series",
  p(r"Let a, b and c be in G.P. with common ratio r, where \(a \ne 0\) and \(0 \lt r \le \frac{1}{2}\). If 3a, 7b and 15c are the first three terms of an A.P., then the \(4^{\text{th}}\) term of this A.P. is :"),
  opts("a", r"\(\frac{7}{3}a\)", r"\(\frac{2}{3}a\)", "5a"),
  ["A"],
  p(r"\(a = a\)",
    r"\(b = ar\)",
    r"\(c = ar^2\)",
    r"3a, 7b, 15c \(\longrightarrow\) A.P.",
    r"\(14b = 3a + 15c\)",
    r"\(14(ar) = 3a + 15(ar^2)\)",
    r"\(15r^2 - 14r + 3 = 0\)",
    r"\(\Rightarrow r = \frac{1}{3}, \frac{3}{5}\) (rejected)",
    r"Common difference \(= 7b - 3a = 7ar - 3a = \frac{7a}{3} - 3a = -\frac{2}{3}a\)",
    r"\(4^{\text{th}}\) term is \(\Rightarrow 15c - \frac{2}{3}a = \frac{15}{9}a - \frac{2}{3}a = a\)"))

at(30)

q(20, "Integrals",
  p(r"If \(\displaystyle\int x^5 e^{-x^2}dx = g(x)e^{-x^2} + c\), where c is a constant of integration, then \(g(-1)\) is equal to :"),
  opts("-1", r"\(-\frac{5}{2}\)", "1", r"\(-\frac{1}{2}\)"),
  ["B"],
  p(r"Let \(x^2 = t\)",
    r"\(\Rightarrow \frac{1}{2}\displaystyle\int t^2 e^{-t}dt\)",
    r"\(= \frac{1}{2}\left[-t^2 e^{-t} + \displaystyle\int 2te^{-t}dt\right]\)",
    r"\(= \frac{-t^2 e^{-t}}{2} - te^{-t} - e^{-t}\)",
    r"\(= \left(-\frac{x^4}{2} - x^2 - 1\right)e^{-x^2} + c\)",
    r"\(g(x) = -\frac{x^4}{2} - x^2 - 1\)",
    r"\(g(-1) = -\frac{1}{2} - 1 - 1 = -\frac{5}{2}\)"))

q(21, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation, \(\frac{dy}{dx} + y\tan x = 2x + x^2\tan x,\ x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\), such that \(y(0) = 1\). Then :"),
  opts(r"\(y\left(\frac{\pi}{4}\right) - y\left(-\frac{\pi}{4}\right) = \sqrt{2}\)",
       r"\(y'\left(\frac{\pi}{4}\right) - y'\left(-\frac{\pi}{4}\right) = \pi - \sqrt{2}\)",
       r"\(y\left(\frac{\pi}{4}\right) + y\left(-\frac{\pi}{4}\right) = \frac{\pi^2}{2} + 2\)",
       r"\(y'\left(\frac{\pi}{4}\right) + y'\left(-\frac{\pi}{4}\right) = -\sqrt{2}\)"),
  ["B"],
  p(r"\(\frac{dy}{dx} + y(\tan x) = 2x + x^2\tan x\)",
    r"I.F. \(= e^{\int \tan x\,dx} = e^{\ln\sec x} = \sec x\)",
    r"\(y\sec x = \displaystyle\int(2x + x^2\tan x)\sec x\,dx\)",
    r"\(y\sec x = x^2\sec x + \lambda\)",
    r"\(\Rightarrow y = x^2 + \lambda\cos x\)",
    r"\(y(0) = 0 + \lambda = 1 \Rightarrow \lambda = 1\)",
    r"\(y = x^2 + \cos x\)",
    r"\(y' = 2x - \sin x\)",
    r"\(y'\left(\frac{\pi}{4}\right) = \frac{\pi}{2} - \frac{1}{\sqrt{2}}\)",
    r"\(y'\left(-\frac{\pi}{4}\right) = -\frac{\pi}{2} + \frac{1}{\sqrt{2}}\)"))

at(31)

q(22, "Application of Derivatives",
  p(r"The tangent and normal to the ellipse \(3x^2 + 5y^2 = 32\) at the point P(2, 2) meet the x-axis at Q and R, respectively. Then the area (in sq. units) of the triangle PQR is :"),
  opts(r"\(\frac{14}{3}\)", r"\(\frac{16}{3}\)", r"\(\frac{68}{15}\)", r"\(\frac{34}{15}\)"),
  ["C"],
  p(r"\(3x^2 + 5y^2 = 32\)",
    r"\(6x + 10yy' = 0\)",
    r"\(y' = \frac{-3x}{5y}\)",
    r"\(y'_{(2,2)} = -\frac{3}{5}\)",
    r"Tangent \((y - 2) = -\frac{3}{5}(x - 2) \Rightarrow Q\left(\frac{16}{3}, 0\right)\)",
    r"Normal \((y - 2) = \frac{5}{3}(x - 2) \Rightarrow R\left(\frac{4}{5}, 0\right)\)",
    r"Area \(= \frac{1}{2}(QR) \times 2 = QR = \frac{68}{15}\)"))

q(23, "Application of Derivatives",
  p(r"If the tangent to the curve \(y = \frac{x}{x^2 - 3},\ x \in \mathbb{R},\ (x \ne \pm\sqrt{3})\), at a point \((\alpha, \beta) \ne (0, 0)\) on it is parallel to the line \(2x + 6y - 11 = 0\), then :"),
  opts(r"\(|6\alpha + 2\beta| = 9\)", r"\(|2\alpha + 6\beta| = 11\)", r"\(|2\alpha + 6\beta| = 19\)", r"\(|6\alpha + 2\beta| = 19\)"),
  ["D"],
  p(r"\(\left.\frac{dy}{dx}\right|_{(\alpha,\beta)} = \frac{-\alpha^2 - 3}{(\alpha^2 - 3)^2}\)",
    r"Given",
    r"\(\frac{-\alpha^2 - 3}{(\alpha^2 - 3)^2} = -\frac{1}{3}\)",
    r"\(\Rightarrow \alpha = 0, \pm 3\ (\alpha \ne 0)\)"))

at(32)

q(24, "Straight Lines",
  p(r"Lines are drawn parallel to the line \(4x - 3y + 2 = 0\), at a distance \(\frac{3}{5}\) from the origin. Then which one of the following points lies on any of these lines ?"),
  opts(r"\(\left(\frac{1}{4}, -\frac{1}{3}\right)\)", r"\(\left(-\frac{1}{4}, \frac{2}{3}\right)\)",
       r"\(\left(\frac{1}{4}, \frac{1}{3}\right)\)", r"\(\left(-\frac{1}{4}, -\frac{2}{3}\right)\)"),
  ["B"],
  p(r"Line parallel to \(4x - 3y + 2 = 0\) is given as \(4x - 3y + \lambda = 0\)",
    r"distance from origin is \(\left|\frac{\lambda}{5}\right| = \frac{3}{5}\)",
    r"\(\lambda = \pm 3\)",
    r"\(\therefore\) required lines are \(4x - 3y + 3 = 0\ \&\ 4x - 3y - 3 = 0\)",
    r"Now check options"))

q(25, "Sets",
  p(r"The negation of the Boolean expression \(\sim s \vee (\sim r \wedge s)\) is equivalent to :"),
  opts(r"\(\sim s \wedge \sim r\)", r"\(r\)", r"\(s \wedge r\)", r"\(s \vee r\)"),
  ["C"],
  p(r"\(\sim(\sim s \vee (\sim r \wedge s))\)",
    r"\(s \wedge (r \vee \sim s)\)",
    r"\((s \wedge r) \vee (s \wedge \sim s)\)",
    r"\((s \wedge r) \wedge (s)\)",
    r"\((s \wedge r)\)"))

q(26, "Statistics",
  p(r"If both the mean and the standard deviation of 50 observations \(x_1, x_2, \ldots, x_{50}\) are equal to 16, then the mean of \((x_1 - 4)^2, (x_2 - 4)^2, \ldots, (x_{50} - 4)^2\) is :"),
  opts("400", "480", "380", "525"),
  ["A"],
  p(r"Mean \((\mu) = \frac{\sum x_i}{50} = 16\)",
    r"\(\therefore \sum x_i = 16 \times 50\)",
    r"S.D. \((\sigma) = \sqrt{\frac{\sum x_i^2}{50} - (\mu)^2} = 16\)",
    r"\(\Rightarrow \frac{\sum x_i^2}{50} = 256 \times 2\)",
    r"Required mean \(= \frac{\sum(x_i - 4)^2}{50}\)",
    r"\(= \frac{\sum x_i^2 + 16 \times 50 - 8\sum x_i}{50}\)",
    r"\(= 256 \times 2 + 16 - 8 \times 16\)",
    r"\(= 400\)"))

at(33)

q(27, "Application of Derivatives",
  p(r"Let \(a_1, a_2, a_3, \ldots\) be an A.P. with \(a_6 = 2\). Then the common difference of this A.P., which maximises the product \(a_1 a_4 a_5\), is :"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{6}{5}\)", r"\(\frac{8}{5}\)", r"\(\frac{2}{3}\)"),
  ["C"],
  p(r"first term \(= a\)",
    r"Common difference \(= d\)",
    r"\(\therefore a + 5d = 2\)",
    r"\(a_1 \cdot a_4 \cdot a_5 = a(a + 3d)(a + 4d)\)",
    r"\(f(d) = (2 - 5d)(2 - 2d)(2 - d)\)",
    r"\(f'(d) = 0 \Rightarrow d = \frac{2}{3}, \frac{8}{5}\)",
    r"\(f''(d) \lt 0\) at \(d = \frac{8}{5}\)",
    r"\(\Rightarrow d = \frac{8}{5}\)"))

q(28, "Vector Algebra",
  p(r"The distance of the point having position vector \(-\hat{i} + 2\hat{j} + 6\hat{k}\) from the straight line passing through the point \((2, 3, -4)\) and parallel to the vector, \(6\hat{i} + 3\hat{j} - 4\hat{k}\) is :"),
  opts("6", "7", r"\(2\sqrt{13}\)", r"\(4\sqrt{3}\)"),
  ["B"],
  p(img(28, 33, (180, 980, 600, 1230), "point P(-1, 2, 6) above a horizontal line through A(2, 3, -4) with direction vector n = 6i + 3j - 4k; a dashed perpendicular drops from P to the foot D on the line, and AP is joined"),
    r"\(AD = \left|\frac{\overrightarrow{AP}\cdot\vec{n}}{|\vec{n}|}\right| = \sqrt{61}\)",
    r"\(PD = \sqrt{AP^2 - AD^2}\)",
    r"\(= \sqrt{110 - 61}\)",
    r"\(= 7\)"))

at(34)

q(29, "Inverse Trigonometric Functions",
  p(r"If \(\cos^{-1}x - \cos^{-1}\frac{y}{2} = \alpha\), where \(-1 \le x \le 1,\ -2 \le y \le 2,\ x \le \frac{y}{2}\), then for all x, y, \(4x^2 - 4xy\cos\alpha + y^2\) is equal to :"),
  opts(r"\(4\sin^2\alpha\)", r"\(2\sin^2\alpha\)", r"\(4\sin^2\alpha - 2x^2y^2\)", r"\(4\cos^2\alpha + 2x^2y^2\)"),
  ["A"],
  p(r"\(\cos^{-1}x - \cos^{-1}\frac{y}{2} = \alpha\)",
    r"\(\cos\left(\cos^{-1}x - \cos^{-1}\left(\frac{y}{2}\right)\right) = \cos\alpha\)",
    r"\(x\frac{y}{2} + \sqrt{1 - x^2}\sqrt{1 - \frac{y^2}{4}} = \cos\alpha\)",
    r"\(\left(\cos\alpha - \frac{xy}{2}\right) = \sqrt{1 - x^2}\sqrt{1 - \frac{y^2}{4}}\)",
    r"Squaring both sides",
    r"\(x^2 + \frac{y^2}{4} - xy\cos\alpha = 1 - \cos^2\alpha = \sin^2\alpha\)"))

q(30, "Three Dimensional Geometry",
  p(r"A perpendicular is drawn from a point on the line \(\frac{x - 1}{2} = \frac{y + 1}{-1} = \frac{z}{1}\) to the plane \(x + y + z = 3\) such that the foot of the perpendicular Q also lies on the plane \(x - y + z = 3\). Then the co-ordinates of Q are :"),
  opts("(4, 0, -1)", "(2, 0, 1)", "(1, 0, 2)", "(-1, 0, 4)"),
  ["B"],
  p(r"\(\frac{x - 1}{2} = \frac{y + 1}{-1} = \frac{z}{1} = \lambda\)",
    r"Let a point P on the line is \((2\lambda + 1, -\lambda - 1, \lambda)\)",
    r"Foot of \(\perp^r\) Q is given by",
    r"\(\frac{x - 2\lambda - 1}{1} = \frac{y + \lambda + 1}{1} = \frac{z - \lambda}{1} = -\frac{(2\lambda - 3)}{3}\)",
    r"\(\because\) Q lies on \(x + y + z = 3\) \(\&\) \(x - y + z = 3\)",
    r"\(\Rightarrow x + z = 3\ \&\ y = 0\)",
    r"\(\therefore y = 0 \Rightarrow \lambda + 1 = \frac{-2\lambda + 3}{3} \Rightarrow \lambda = 0\)",
    r"\(\therefore\) Q is \((2, 0, 1)\)"))

paper.save()
