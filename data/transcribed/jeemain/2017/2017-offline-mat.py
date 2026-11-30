"""2017 (offline) Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-offline-mat")
q, img, at = paper.q, paper.img, paper.at

at(29)

q(61, "Relations and Functions",
  p(r"The function \(f : R \to \left[-\frac{1}{2}, \frac{1}{2}\right]\) defined as \(f(x) = \frac{x}{1 + x^2}\), is"),
  opts(r"injective but not surjective", r"surjective but not injective", r"neither injective nor surjective", r"invertible"),
  ["B"],
  p(img(61, 29, (180, 530, 610, 775), "graph of f(x) = x/(1 + x squared): odd curve through the origin with a minimum of -1/2 at x = -1 and a maximum of 1/2 at x = 1, approaching the x-axis on both sides"),
    r"\(f(x) = \frac{x}{1 + x^2}\) (odd)",
    r"(symmetry about origin)",
    r"\(\frac{dy}{dx} = \frac{(1 + x^2) \cdot 1 - x(0 + 2x)}{(1 + x^2)^2}\)",
    r"\(= \frac{1 - x^2}{(1 + x^2)^2} = 0 \Rightarrow x = 1, -1\)",
    r"Sign of \(\frac{dy}{dx}\): negative for \(x \lt -1\) (minimum at \(x = -1\)), positive between \(-1\) and \(1\), negative for \(x \gt 1\) (maximum at \(x = 1\)).",
    r"Line parallel to x-axis cuts the graph more than one points hence function is many one.",
    r"Range \(= \left[-\frac{1}{2}, \frac{1}{2}\right]\) = codomain hence function is onto"))

q(62, "Complex Numbers and Quadratic Equations",
  p(r"If, for a positive integer n, the quadratic equation, \(x(x + 1) + (x + 1)(x + 2) + \ldots + (x + (n - 1))(x + n) = 10n\) has two consecutive integral solutions, then n is equal to"),
  opts(r"9", r"10", r"11", r"12"),
  ["C"],
  p(r"\(x(x + 1) + (x + 1)(x + 2) + \ldots + (x + (n - 1))(x + n) = 10n\)",
    r"After simplify",
    r"\(nx^2 + (1 + 3 + 5 + 7 + \ldots + (2n - 1))x + (0 \cdot 1 + 1 \cdot 2 + 2 \cdot 3 + \ldots + (n - 1)n) = 10n\)",
    r"\(nx^2 + n^2 x + \frac{n(n^2 - 1)}{3} - 10n = 0\)",
    r"\(x^2 + nx + \frac{n^2 - 1 - 30}{3} = 0\)",
    r"\(x^2 + nx + \frac{n^2 - 31}{3} = 0\)",
    r"Put \(n = 11\) (where \(n \in I^+\))",
    r"\(x^2 + 11x + \frac{121 - 31}{3} = 0\)",
    r"\(x^2 + 11x + 30 = 0\)",
    r"\((x + 6)(x + 5) = 0\)",
    r"i.e. \(x = -5, -6\) (Two consecutive integral solutions)",
    r"So, \(n = 11\)"))

at(30)

q(63, "Determinants",
  p(r"Let \(\omega\) be a complex number such that \(2\omega + 1 = z\) where \(z = \sqrt{-3}\). If \(\begin{vmatrix} 1 & 1 & 1 \\ 1 & -\omega^2 - 1 & \omega^2 \\ 1 & \omega^2 & \omega^7 \end{vmatrix} = 3k\), then k is equal to"),
  opts(r"\(z\)", r"\(-1\)", r"\(1\)", r"\(-z\)"),
  ["D"],
  p(r"Apply operation \(C_1 = C_1 + C_2 + C_3\)",
    r"\(\begin{vmatrix} 3 & 1 & 1 \\ 0 & -(1 + \omega^2) & \omega^2 \\ 0 & \omega^2 & \omega \end{vmatrix} = 3k\)",
    r"\(\begin{vmatrix} 3 & 1 & 1 \\ 0 & \omega & \omega^2 \\ 0 & \omega^2 & \omega \end{vmatrix} = 3k\) (Because \(1 + \omega + \omega^2 = 0\))",
    r"open by \(C_1\)",
    r"\(3(\omega^2 - \omega^4) = 3k\)",
    r"\(3(\omega^2 - \omega) = 3k\)",
    r"\(3(-1 - \omega - \omega) = 3k\)",
    r"\(-3(1 + 2\omega) = 3k\) Given that \(2\omega + 1 = z\)",
    r"\(-3z = 3k\)",
    r"\(k = -z\)"))

at(31)

q(64, "Matrices",
  p(r"If \(A = \begin{bmatrix} 2 & -3 \\ -4 & 1 \end{bmatrix}\), then \(\operatorname{adj}(3A^2 + 12A)\) is equal to"),
  opts(r"\(\begin{bmatrix} 51 & 63 \\ 84 & 72 \end{bmatrix}\)", r"\(\begin{bmatrix} 51 & 84 \\ 63 & 72 \end{bmatrix}\)",
       r"\(\begin{bmatrix} 72 & -63 \\ -84 & 51 \end{bmatrix}\)", r"\(\begin{bmatrix} 72 & -84 \\ -63 & 51 \end{bmatrix}\)"),
  ["A"],
  p(r"\(A = \begin{bmatrix} 2 & -3 \\ -4 & 1 \end{bmatrix}\)",
    r"\(A^2 = \begin{bmatrix} 2 & -3 \\ -4 & 1 \end{bmatrix}\begin{bmatrix} 2 & -3 \\ -4 & 1 \end{bmatrix} = \begin{bmatrix} 16 & -9 \\ -12 & 13 \end{bmatrix}\)",
    r"\(3A^2 + 12A = \begin{bmatrix} 48 & -27 \\ -36 & 39 \end{bmatrix} + \begin{bmatrix} 24 & -36 \\ -48 & 12 \end{bmatrix}\)",
    r"\(= \begin{bmatrix} 72 & -63 \\ -84 & 51 \end{bmatrix}\)",
    r"\(\operatorname{adj}(3A^2 + 12A) = \begin{bmatrix} 51 & 63 \\ 84 & 72 \end{bmatrix}\)"))

q(65, "Determinants",
  p(r"If S is the set of distinct values of 'b' for which the following system of linear equations",
    r"\(x + y + z = 1\)",
    r"\(x + ay + z = 1\)",
    r"\(ax + by + z = 0\)",
    r"has no solution, then S is"),
  opts(r"an infinite set", r"a finite set containing two or more elements", r"a singleton", r"an empty set"),
  ["C"],
  p(r"\(\Delta = 0\) and at the one of \(\Delta_1\) or \(\Delta_2\) or \(\Delta_3 \neq 0\)",
    r"\(\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 1 & a & 1 \\ a & b & 1 \end{vmatrix} = 0\)",
    r"\(1[a - b] - 1[1 - a] + 1[b - a^2] = 0\)",
    r"\(2a - b - 1 + b - a^2 = 0\)",
    r"\(a^2 - 2a + 1 = 0\)",
    r"\(a = 1\)",
    r"\(x + y + z = 1\)",
    r"\(x + y + z = 1\)",
    r"\(x + by + z = 0\)",
    r"only one value of b, S is singleton set"))

at(32)

q(66, "Permutations and Combinations",
  p(r"A man X has 7 friends, 4 of them are ladies and 3 are men. His wife Y also has 7 friends, 3 of them are ladies and 4 are men. Assume X and Y have no common friends. Then the total number of ways in which X and Y together can throw a party inviting 3 ladies and 3 men, so that 3 friends of each of X and Y are in this party, is"),
  opts(r"468", r"469", r"484", r"485"),
  ["D"],
  p(r"X: 7 friends (3M, 4L); Y: 7 friends (4M, 3L)",
    r"Case I : 3L from X side and 3M from Y side",
    r"\({}^4C_3 \times {}^4C_3 = 4 \times 4 = 16\)",
    r"Case II : 3M from X side and 3L from Y side",
    r"\({}^3C_3 \times {}^3C_3 = 1 \times 1 = 1\)",
    r"Case III : 2L and 1M from X side and 2M and 1L from Y side",
    r"\(({}^4C_2 \times {}^3C_1) \times ({}^4C_2 \times {}^3C_1) = (6 \times 3) \times (6 \times 3) = 18 \times 18 = 324\)",
    r"Case IV : 2M and 1L from X side and 1M and 2L from Y side",
    r"\(({}^3C_2 \times {}^4C_1) \times ({}^4C_1 \times {}^3C_2) = (3 \times 4) \times (4 \times 3) = 12 \times 12 = 144\)",
    r"Total number of ways = Case I + Case II + Case III + Case IV",
    r"\(= 16 + 1 + 324 + 144\)",
    r"\(= 485\)"))

q(67, "Binomial Theorem",
  p(r"The value of \(({}^{21}C_1 - {}^{10}C_1) + ({}^{21}C_2 - {}^{10}C_2) + ({}^{21}C_3 - {}^{10}C_3) + ({}^{21}C_4 - {}^{10}C_4) + \ldots + ({}^{21}C_{10} - {}^{10}C_{10})\) is"),
  opts(r"\(2^{21} - 2^{10}\)", r"\(2^{20} - 2^9\)", r"\(2^{20} - 2^{10}\)", r"\(2^{21} - 2^{11}\)"),
  ["C"],
  p(r"\(({}^{21}C_1 + {}^{21}C_2 + \ldots + {}^{21}C_{10}) - ({}^{10}C_1 + {}^{10}C_2 + \ldots + {}^{10}C_{10})\)",
    r"\(= \frac{1}{2}\left[2 \times {}^{21}C_1 + 2 \times {}^{21}C_2 + \ldots + 2 \times {}^{21}C_{10}\right] - (2^{10} - 1)\)",
    r"\(= \frac{1}{2}\left[{}^{21}C_0 + {}^{21}C_1 + {}^{21}C_2 + \ldots + {}^{21}C_{10} + {}^{21}C_{11} + \ldots + {}^{21}C_{20} + {}^{21}C_{21} - ({}^{21}C_0 + {}^{21}C_{21})\right] - (2^{10} - 1)\)",
    r"\(= \frac{1}{2}(2^{21} - 2) - (2^{10} - 1)\)",
    r"\(= 2^{20} - 1 - 2^{10} + 1\)",
    r"\(= 2^{20} - 2^{10}\)"))

at(33)

q(68, "Sequences and Series",
  p(r"For any three positive real numbers a, b and c, \(9(25a^2 + b^2) + 25(c^2 - 3ac) = 15b(3a + c)\). Then"),
  opts(r"b, c and a are in A.P.", r"a, b and c are in A.P.", r"a, b and c are in G.P.", r"b, c and a are in G.P."),
  ["A"],
  p(r"\(225a^2 + 9b^2 + 25c^2 - 75ac - 45ab - 15bc = 0\)",
    r"\(450a^2 + 18b^2 + 50c^2 - 150ac - 90ab - 30bc = 0\)",
    r"\((15a - 3b)^2 + (3b - 5c)^2 + (15a - 5c)^2 = 0\)",
    r"\((15a - 3b)^2 = 0,\ (3b - 5c)^2 = 0,\ (15a - 5c)^2 = 0\)",
    r"\(15a = 3b,\ 3b = 5c\)",
    r"\(15a = 3b = 5c\)",
    r"\(\frac{a}{1} = \frac{b}{5} = \frac{c}{3} = k\) (let)",
    r"\(a = k,\ b = 5k,\ c = 3k\)",
    r"Then a, c and b are in A.P."),
  note="Printed working has 10ab where 90ab is meant in the second line (450a^2 + 18b^2 + 50c^2 - 150ac - 90ab - 30bc = 0); typed as 90ab. Answer unaffected.")

q(69, "Sequences and Series",
  p(r"Let \(a, b, c \in R\). If \(f(x) = ax^2 + bx + c\) is such that \(a + b + c = 3\) and \(f(x + y) = f(x) + f(y) + xy,\ \forall\, x, y \in R\), then \(\displaystyle\sum_{n=1}^{10} f(n)\) is equal to"),
  opts(r"165", r"190", r"255", r"330"),
  ["D"],
  p(r"As \(a + b + c = 3\)",
    r"So, \(f(1) = 3\)",
    r"\(f(x + y) = f(x) + f(y) + xy\)",
    r"Put \(x = 1,\ y = 1\)",
    r"\(f(2) = 2f(1) + 1 = 7\)",
    r"Put \(x = 2,\ y = 1\)",
    r"\(f(3) = f(2) + f(1) + 2 = 12\)",
    r"Put \(x = 2,\ y = 2\)",
    r"\(f(4) = 2f(2) + 4 = 18\)",
    r"So, \(\displaystyle\sum_{n=1}^{10} f(n) = f(1) + f(2) + f(3) + \ldots + f(10)\)",
    r"Let \(S = 3 + 7 + 12 + 18 + \ldots + f(n)\)",
    r"\(S = \quad\ \ 3 + 7 + 12 + \ldots + f(n)\)",
    r"\(0 = 3 + 4 + 5 + 6 + \ldots - f(n)\)",
    r"\(f(n) = 3 + 4 + 5 + 6 + \ldots = \frac{n}{2}[6 + (n - 1)]\)",
    r"\(f(n) = \frac{n(n + 5)}{2}\)",
    r"\(\therefore \displaystyle\sum_{n=1}^{10} f(n) = \frac{1}{2}\sum_{n=1}^{10} n^2 + \frac{5}{2}\sum_{n=1}^{10} n\)",
    r"\(= \frac{1}{2} \times \frac{10 \times 11 \times 21}{6} + \frac{5}{2} \times \frac{10 \times 11}{2}\)",
    r"\(= 330\)"))

at(34)

q(70, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to \frac{\pi}{2}} \frac{\cot x - \cos x}{(\pi - 2x)^3}\) equals :"),
  opts(r"\(\frac{1}{16}\)", r"\(\frac{1}{8}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{24}\)"),
  ["A"],
  p(r"Put \(x = \frac{\pi}{2} + h\)",
    r"\(\displaystyle\lim_{h \to 0} \frac{\cot\left(\frac{\pi}{2} + h\right) - \cos\left(\frac{\pi}{2} + h\right)}{\left(\pi - 2\left(\frac{\pi}{2} + h\right)\right)^3}\)",
    r"\(\displaystyle\lim_{h \to 0} \frac{-\tan h + \sin h}{-8h^3}\)",
    r"\(\displaystyle\lim_{h \to 0} \frac{\tan h - \sin h}{8h^3}\)",
    r"by expansion method",
    r"\(\displaystyle\lim_{h \to 0} \frac{\left(h + \frac{h^3}{3} + \frac{2}{15}h^5 \ldots\right) - \left(h - \frac{h^3}{3!} + \frac{h^5}{5!} \ldots\right)}{8h^3}\)",
    r"\(\displaystyle\lim_{h \to 0} \frac{h^3\left(\frac{1}{3} + \frac{1}{3!}\right) + h^5\left(\frac{2}{15} - \frac{1}{5!}\right) + \ldots}{8h^3}\)",
    r"\(= \frac{\frac{1}{3} + \frac{1}{6} + 0}{8} = \frac{1}{16}\)"))

at(35)

q(71, "Continuity and Differentiability",
  p(r"If for \(x \in \left(0, \frac{1}{4}\right)\), the derivative of \(\tan^{-1}\left(\frac{6x\sqrt{x}}{1 - 9x^3}\right)\) is \(\sqrt{x} \cdot g(x)\), then g(x) equals :"),
  opts(r"\(\frac{3x\sqrt{x}}{1 - 9x^3}\)", r"\(\frac{3x}{1 - 9x^3}\)", r"\(\frac{3}{1 + 9x^3}\)", r"\(\frac{9}{1 + 9x^3}\)"),
  ["D"],
  p(r"\(y = \tan^{-1}\left(\frac{6x\sqrt{x}}{1 - 9x^3}\right)\)",
    r"\(= \tan^{-1}\left(\frac{2 \cdot 3x\sqrt{x}}{1 - (3x\sqrt{x})^2}\right)\)",
    r"\(= 2\tan^{-1}(3x\sqrt{x})\)",
    r"\(\frac{dy}{dx} = \frac{2}{1 + (3x\sqrt{x})^2} \cdot 3\left(x \cdot \frac{1}{2\sqrt{x}} + \sqrt{x} \cdot 1\right)\) (differentiating w.r.t. x)",
    r"\(= \frac{6}{1 + 9x^3}\left(\frac{\sqrt{x}}{2} + \sqrt{x}\right)\)",
    r"\(= \frac{9\sqrt{x}}{1 + 9x^3}\)",
    r"\(= \sqrt{x} \cdot \frac{9}{1 + 9x^3}\)"))

q(72, "Application of Derivatives",
  p(r"The normal to the curve \(y(x - 2)(x - 3) = x + 6\) at the point where the curve intersects the y-axis passes through the point :"),
  opts(r"\(\left(\frac{1}{2}, \frac{1}{2}\right)\)", r"\(\left(\frac{1}{2}, -\frac{1}{3}\right)\)",
       r"\(\left(\frac{1}{2}, \frac{1}{3}\right)\)", r"\(\left(-\frac{1}{2}, -\frac{1}{2}\right)\)"),
  ["A"],
  p(r"\(y(x - 2)(x - 3) = x + 6\)",
    r"at y axis, \(x = 0\)",
    r"\(y(-2)(-3) = 0 + 6\)",
    r"\(y = 1\)",
    r"Now \(y(x^2 - 5x + 6) = x + 6\)",
    r"\(y = \frac{x + 6}{x^2 - 5x + 6}\)",
    r"\(\frac{dy}{dx} = \frac{(x^2 - 5x + 6) \cdot 1 - (x + 6)(2x - 5)}{(x^2 - 5x + 6)^2}\)",
    r"at \(x = 0,\ y = 1\): \(\frac{dy}{dx} = \frac{6 - (6)(-5)}{6^2} = 1\)",
    r"equation of normal",
    r"\(y - 1 = -1(x - 0)\)",
    r"\(x + y = 1\)",
    r"passes \(\left(\frac{1}{2}, \frac{1}{2}\right)\) (by option)"))

at(36)

q(73, "Application of Derivatives",
  p(r"Twenty meters of wire is available for fencing off a flower-bed in the form of a circular sector. Then the maximum area (in sq. m) of the flower-bed, is :"),
  opts(r"10", r"25", r"30", r"12.5"),
  ["B"],
  p(r"Given",
    r"\(r + r + r\theta = 20\)",
    r"\(\theta = \frac{20 - 2r}{r}\)",
    img(73, 36, (180, 655, 350, 820), "circular sector with two straight sides of length r meeting at the top at angle theta, and the arc of length r theta at the bottom"),
    r"Area \(= \frac{1}{2}r^2\theta\)",
    r"\(= \frac{1}{2}r^2 \cdot \left(\frac{20 - 2r}{r}\right)\)",
    r"\(z = \frac{1}{2}(20r - 2r^2)\)",
    r"\(\frac{dz}{dr} = \frac{1}{2}(20 - 4r) = 0 \Rightarrow r = 5\)",
    r"at \(r = 5,\ \theta = 2,\ \frac{d^2z}{dr^2} \lt 0\) (hence maxima)",
    r"maximum area",
    r"\(z = \frac{1}{2}r^2\theta\)",
    r"\(= \frac{1}{2} \times 5^2 \times 2 = 25\,\text{m}^2\)"))

at(37)

q(74, "Integrals",
  p(r"Let \(I_n = \int \tan^n x\,dx,\ (n \gt 1)\). If \(I_4 + I_6 = a\tan^5 x + bx^5 + C\), where C is a constant of integration, then the ordered pair (a, b) is equal to :"),
  opts(r"\(\left(\frac{1}{5}, 0\right)\)", r"\(\left(\frac{1}{5}, -1\right)\)", r"\(\left(-\frac{1}{5}, 0\right)\)", r"\(\left(-\frac{1}{5}, 1\right)\)"),
  ["A"],
  p(r"\(I_n = \int \tan^n x\,dx\)",
    r"\(I_4 + I_6 = \int (\tan^4 x + \tan^6 x)\,dx\)",
    r"\(= \int \tan^4 x(1 + \tan^2 x)\,dx\)",
    r"\(= \int \tan^4 x \cdot \sec^2 x\,dx\) put \(t = \tan x\)",
    r"\(= \int t^4\,dt\)",
    r"\(= \frac{t^5}{5} + C\)",
    r"\(= \frac{\tan^5 x}{5} + C\)",
    r"On comparison, we get",
    r"\(a = \frac{1}{5},\ b = 0\)"))

q(75, "Integrals",
  p(r"The integral \(\displaystyle\int_{\pi/4}^{3\pi/4} \frac{dx}{1 + \cos x}\) is equal to :"),
  opts(r"2", r"4", r"\(-1\)", r"\(-2\)"),
  ["A"],
  p(r"\(I = \displaystyle\int_{\pi/4}^{3\pi/4} \frac{dx}{1 + \cos x}\)",
    r"\(I = \displaystyle\int_{\pi/4}^{3\pi/4} \frac{dx}{1 + \cos(\pi - x)}\) by using \(\displaystyle\int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx\)",
    r"\(2I = \displaystyle\int_{\pi/4}^{3\pi/4}\left(\frac{1}{1 + \cos x} + \frac{1}{1 - \cos x}\right)dx = \int_{\pi/4}^{3\pi/4}\left(\frac{2}{1 - \cos^2 x}\right)dx\)",
    r"\(2I = 2\displaystyle\int_{\pi/4}^{3\pi/4} \operatorname{cosec}^2 x\,dx\)",
    r"\(I = -(\cot x)_{\pi/4}^{3\pi/4}\)",
    r"\(-(-1 - 1) = 2\)"))

at(38)

q(76, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(\{(x, y) : x \ge 0,\ x + y \le 3,\ x^2 \le 4y \text{ and } y \le 1 + \sqrt{x}\}\) is :"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{7}{3}\)", r"\(\frac{5}{2}\)", r"\(\frac{59}{12}\)"),
  ["C"],
  p(img(76, 38, (185, 545, 570, 855), "parabola x squared equals 4y, the line x plus y equals 3 through (0, 3) and (3, 0), and the curve y equals 1 plus root x starting at (0, 1); the region in the first quadrant between the parabola below and the curve and the line above, bounded by the y-axis, is shaded; the curves meet at (1, 2) and the line meets the parabola at (2, 1)"),
    r"Required Area \(= \displaystyle\int_0^1\left(1 + \sqrt{x} - \frac{x^2}{4}\right)dx + \int_1^2\left(3 - x - \frac{x^2}{4}\right)dx\)",
    r"\(= \left[x + \frac{x^{3/2}}{3/2} - \frac{x^3}{12}\right]_0^1 + \left[3x - \frac{x^2}{2} - \frac{x^3}{12}\right]_1^2\)",
    r"\(= \frac{19}{12} + \frac{11}{12} = \frac{5}{2}\)"))

q(77, "Differential Equations",
  p(r"If \((2 + \sin x)\frac{dy}{dx} + (y + 1)\cos x = 0\) and \(y(0) = 1\), then \(y\left(\frac{\pi}{2}\right)\) is equal to :"),
  opts(r"\(-\frac{2}{3}\)", r"\(-\frac{1}{3}\)", r"\(\frac{4}{3}\)", r"\(\frac{1}{3}\)"),
  ["D"],
  p(r"\((2 + \sin x)\frac{dy}{dx} + (y + 1)\cos x = 0\)",
    r"\(\frac{dy}{dx} = \frac{-(y + 1)\cos x}{2 + \sin x}\)",
    r"\(\Rightarrow \displaystyle\int \frac{dy}{y + 1} = -\int\left(\frac{\cos x}{2 + \sin x}\right)dx\)",
    r"\(\Rightarrow \log(y + 1) = -\log(2 + \sin x) + \log c\)",
    r"\(\Rightarrow y + 1 = \frac{c}{2 + \sin x}\) ...(1)",
    r"Given that \(y(0) = 1\)",
    r"\(\therefore 1 + 1 = \frac{c}{2} \Rightarrow c = 4\)",
    r"\(\therefore\) Equation of curve",
    r"\(y + 1 = \frac{4}{2 + \sin x}\)",
    r"at \(x = \frac{\pi}{2}\) \(\Rightarrow y + 1 = \frac{4}{2 + 1}\)",
    r"\(\Rightarrow y = \frac{4}{3} - 1\)",
    r"\(y = \frac{1}{3}\)"))

at(39)

q(78, "Straight Lines",
  p(r"Let k be an integer such that the triangle with vertices \((k, -3k)\), \((5, k)\) and \((-k, 2)\) has area 28 sq. units. Then the orthocentre of this triangle is at the point :"),
  opts(r"\(\left(1, \frac{3}{4}\right)\)", r"\(\left(1, -\frac{3}{4}\right)\)", r"\(\left(2, \frac{1}{2}\right)\)", r"\(\left(2, -\frac{1}{2}\right)\)"),
  ["C"],
  p(r"Area",
    r"\(\frac{1}{2}\begin{vmatrix} k & -3k & 1 \\ 5 & k & 1 \\ -k & 2 & 1 \end{vmatrix} = \pm 28\)",
    r"\(k(k - 2) + 3k(5 + k) + 1(10 + k^2) = \pm 56\)",
    r"\(k^2 - 2k + 15k + 3k^2 + 10 + k^2 = \pm 56\)",
    r"\(5k^2 + 13k + 10 = \pm 56\)",
    r"For \(-56\): \(5k^2 + 13k + 66 = 0\), \(D = 169 - 4 \times 5 \times 66 \lt 0\), no solution.",
    r"For \(+56\): \(5k^2 + 13k - 46 = 0\), \(5k^2 + 23k - 10k - 46 = 0\), \(k(5k + 23) - 2(5k + 23) = 0\), \((5k + 23)(k - 2) = 0\), \(k = 2\) (k is integer)",
    r"Hence co-ordinate \((2, -6)\), \((5, 2)\), \((-2, 2)\)",
    r"Let the orthocentre be \(E(2, \beta)\)",
    r"\(AD \perp BC\)",
    r"\(\frac{\beta - 2}{2 + 2} \times \frac{8}{3} = -1\)",
    r"\(\frac{\beta - 2}{4} = \frac{-3}{8}\)",
    r"\(\beta - 2 = -\frac{3}{2}\)",
    r"\(\beta = 2 - \frac{3}{2} = \frac{1}{2}\)",
    r"\(\left(2, \frac{1}{2}\right)\)",
    img(78, 40, (180, 480, 690, 840), "triangle with vertices A(-2, 2), C(5, 2) and B(2, -6); the vertical line x = 2 from B meets AC at a right angle; the perpendicular AD from A to BC meets BC at D at a right angle; the two altitudes meet at E(2, beta)")))

at(40)

q(79, "Conic Sections",
  p(r"The radius of a circle, having minimum area, which touches the curve \(y = 4 - x^2\) and the lines, \(y = |x|\) is :"),
  opts(r"\(2(\sqrt{2} - 1)\)", r"\(4(\sqrt{2} - 1)\)", r"\(4(\sqrt{2} + 1)\)", r"\(2(\sqrt{2} + 1)\)"),
  ["B"],
  p(img(79, 40, (185, 1055, 610, 1405), "downward parabola y = 4 - x squared with vertex (0, 4) and the lines y = x and y = -x through the origin; a circle of radius r with centre (0, k) touches the parabola at (0, 4) and both lines"),
    r"Circle touches the line",
    r"By graph radius \(= 4 - k\)",
    r"Perpendicular distance from centre = radius",
    r"\(\Rightarrow 4 - k = \left|\frac{0 - k}{\sqrt{2}}\right|\)",
    r"\(\Rightarrow 16 + k^2 - 8k = \frac{k^2}{2}\)",
    r"\(\Rightarrow k^2 - 16k + 32 = 0\)",
    r"\(\Rightarrow k = \frac{16 \pm \sqrt{256 - 4(32)}}{2}\)",
    r"\(\Rightarrow k = \frac{16 \pm \sqrt{128}}{2}\)",
    r"\(\Rightarrow k = \frac{16 \pm 8\sqrt{2}}{2}\)",
    r"\(\Rightarrow k = 8 \pm 4\sqrt{2}\)",
    r"\(\Rightarrow k = 8 - 4\sqrt{2}\) (k should be \(0 \lt k \lt 4\))",
    r"Radius \(= 4 - k\)",
    r"\(= 4 - (8 - 4\sqrt{2})\)",
    r"\(= 4(\sqrt{2} - 1)\)"))

at(41)

q(80, "Conic Sections",
  p(r"The eccentricity of an ellipse whose centre is at the origin is \(\frac{1}{2}\). If one of its directrices is \(x = -4\), then the equation of the normal to it at \(\left(1, \frac{3}{2}\right)\) is :"),
  opts(r"\(4x - 2y = 1\)", r"\(4x + 2y = 7\)", r"\(x + 2y = 4\)", r"\(2y - x = 2\)"),
  ["A"],
  p(r"Let the equation of ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\)",
    r"given that \(e = \frac{1}{2}\)",
    r"and directrix \(x = -a/e\) or \(x = -4\)",
    r"\(\Rightarrow \frac{a}{e} = 4\)",
    r"\(\Rightarrow a = 2\)",
    r"Now, \(b^2 = a^2(1 - e^2)\)",
    r"\(b^2 = 4\left(1 - \frac{1}{4}\right) = 3\)",
    r"Equation of ellipse",
    r"\(\frac{x^2}{4} + \frac{y^2}{3} = 1\)",
    r"diff. w.r.t. x",
    r"\(\frac{2x}{4} + \frac{2y}{3}\frac{dy}{dx} = 0\)",
    r"\(\left(\frac{dy}{dx}\right)_{(1, 3/2)} = -\frac{1}{2}\)",
    r"\(\therefore\) Equation of normal at \(\left(1, \frac{3}{2}\right)\) is",
    r"\(y - y_1 = -\frac{1}{\left(\frac{dy}{dx}\right)}(x - x_1)\)",
    r"\(\Rightarrow y - \frac{3}{2} = 2(x - 1)\)",
    r"\(\Rightarrow 2y - 3 = 4x - 4\)",
    r"\(\Rightarrow 4x - 2y = 1\)"))

at(42)

q(81, "Conic Sections",
  p(r"A hyperbola passes through the point \(P(\sqrt{2}, \sqrt{3})\) and has foci at \((\pm 2, 0)\). Then the tangent to this hyperbola at P also passes through the point :"),
  opts(r"\((2\sqrt{2}, 3\sqrt{3})\)", r"\((\sqrt{3}, \sqrt{2})\)", r"\((-\sqrt{2}, -\sqrt{3})\)", r"\((3\sqrt{2}, 2\sqrt{3})\)"),
  ["A"],
  p(r"Let the equation of hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\)",
    r"given that foci \((\pm ae, 0) = (\pm 2, 0)\)",
    r"\(\Rightarrow ae = 2\)",
    r"Hyperbola passes through \(P(\sqrt{2}, \sqrt{3})\)",
    r"\(\therefore \frac{2}{a^2} - \frac{3}{b^2} = 1\)",
    r"\(\Rightarrow \frac{2}{a^2} - \frac{3}{a^2(e^2 - 1)} = 1\)",
    r"\(\Rightarrow \frac{2}{a^2} - \frac{3}{4 - a^2} = 1\)",
    r"\(\Rightarrow 8 - 2a^2 - 3a^2 = 4a^2 - a^4\)",
    r"\(\Rightarrow a^4 - 9a^2 + 8 = 0\)",
    r"\(\Rightarrow (a^2 - 8)(a^2 - 1) = 0\)",
    r"\(\Rightarrow a^2 = 8\) and \(a^2 = 1\)",
    r"For \(a^2 = 8\): \(b^2 = a^2(e^2 - 1) = 4 - 8 = -4\) (not possible)",
    r"For \(a^2 = 1\): \(b^2 = a^2(e^2 - 1) = 4 - 1 = 3\)",
    r"\(\therefore\) Equation of hyperbola \(\frac{x^2}{1} - \frac{y^2}{3} = 1\)",
    r"tangent at \(P(\sqrt{2}, \sqrt{3})\): \(T = 0\)",
    r"\(\sqrt{2}x - \frac{y}{\sqrt{3}} = 1\)",
    r"By option it passes through \((2\sqrt{2}, 3\sqrt{3})\)"))

at(43)

q(82, "Three Dimensional Geometry",
  p(r"The distance of the point \((1, 3, -7)\) from the plane passing through the point \((1, -1, -1)\), having normal perpendicular to both the lines \(\frac{x - 1}{1} = \frac{y + 2}{-2} = \frac{z - 4}{3}\) and \(\frac{x - 2}{2} = \frac{y + 1}{-1} = \frac{z + 7}{-1}\), is :"),
  opts(r"\(\frac{10}{\sqrt{83}}\)", r"\(\frac{5}{\sqrt{83}}\)", r"\(\frac{10}{\sqrt{74}}\)", r"\(\frac{20}{\sqrt{74}}\)"),
  ["A"],
  p(r"\(\hat{n} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -2 & 3 \\ 2 & -1 & -1 \end{vmatrix} = 5\hat{i} - \hat{j}(-7) + 3\hat{k}\)",
    r"Equation of plane \(5(x - 1) + 7(y + 1) + 3(z + 1) = 0\)",
    r"\(5x + 7y + 3z + 5 = 0\)",
    r"Perpendicular distance of the plane from \((1, 3, -7)\) is \(= \frac{|5 + 21 - 21 + 5|}{\sqrt{25 + 49 + 9}} = \frac{10}{\sqrt{83}}\)"))

at(44)

q(83, "Three Dimensional Geometry",
  p(r"If the image of the point \(P(1, -2, 3)\) in the plane, \(2x + 3y - 4z + 22 = 0\) measured parallel to the line, \(\frac{x}{1} = \frac{y}{4} = \frac{z}{5}\) is Q, then PQ is equal to :"),
  opts(r"\(2\sqrt{42}\)", r"\(\sqrt{42}\)", r"\(6\sqrt{5}\)", r"\(3\sqrt{5}\)"),
  ["A"],
  p(img(83, 44, (180, 335, 560, 575), "the point P(1, -2, 3) above a plane, the given line drawn slanting across the plane, and the dashed line from P through the plane at R(2, 2, 8) to the image point Q below the plane"),
    r"The equation of line PR",
    r"\(\frac{x - 1}{1} = \frac{y + 2}{4} = \frac{z - 3}{5} = k\)",
    r"let \(R(k + 1, 4k - 2, 5k + 3)\)",
    r"it lies on the plane \(2x + 3y - 4z + 22 = 0\)",
    r"\(\therefore 2(k + 1) + 3(4k - 2) - 4(5k + 3) + 22 = 0\)",
    r"\(\Rightarrow -6k + 6 = 0\)",
    r"\(\Rightarrow k = 1\)",
    r"\(\therefore R(2, 2, 8)\)",
    r"Image of P in the plane is (R is the mid-point of PQ)",
    r"\(\therefore Q(3, 6, 13)\)",
    r"\(PQ = \sqrt{4 + 64 + 100} = \sqrt{168} = 2\sqrt{42}\)"))

q(84, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} + \hat{j} - 2\hat{k}\) and \(\vec{b} = \hat{i} + \hat{j}\). Let \(\vec{c}\) be a vector such that \(|\vec{c} - \vec{a}| = 3\), \(|(\vec{a} \times \vec{b}) \times \vec{c}| = 3\) and the angle between \(\vec{c}\) and \(\vec{a} \times \vec{b}\) be \(30^\circ\). Then \(\vec{a} \cdot \vec{c}\) is equal to :"),
  opts(r"2", r"5", r"\(\frac{1}{8}\)", r"\(\frac{25}{8}\)"),
  ["A"],
  p(r"\(\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -2 \\ 1 & 1 & 0 \end{vmatrix}\)",
    r"\(\vec{a} \times \vec{b} = 2\hat{i} - 2\hat{j} + \hat{k}\)",
    r"\(|\vec{a} \times \vec{b}| = 3\)",
    r"given \(|(\vec{a} \times \vec{b}) \times \vec{c}| = 3\)",
    r"\(|\vec{a} \times \vec{b}||\vec{c}|\sin 30^\circ = 3\)",
    r"\(\Rightarrow 3|\vec{c}| \cdot \frac{1}{2} = 3\)",
    r"\(\Rightarrow |\vec{c}| = 2\)",
    r"Now \(|\vec{c} - \vec{a}| = 3\)",
    r"\(|\vec{c}|^2 + |\vec{a}|^2 - 2\vec{a} \cdot \vec{c} = 9\)",
    r"\(\Rightarrow 4 + 9 - 2\vec{a} \cdot \vec{c} = 9\)",
    r"\(\Rightarrow \vec{a} \cdot \vec{c} = 2\)"),
  note="Printed working writes the cross product as \"|a x b| = 2i - 2j + k\" (modulus bars on a vector); typed here without the bars.")

at(45)

q(85, "Probability",
  p(r"A box contains 15 green and 10 yellow balls. If 10 balls are randomly drawn, one-by-one, with replacement, then the variance of the number of green balls drawn is :"),
  opts(r"6", r"4", r"\(\frac{6}{25}\)", r"\(\frac{12}{5}\)"),
  ["D"],
  p(r"Total no. of balls = 25",
    r"(15 green and 10 yellow balls)",
    r"(Variance) \(\sigma^2 = npq\)",
    r"where \(n \to\) No. of Trial",
    r"\(p \to\) Probability of happening of that event",
    r"\(q \to\) Probability of not happening of that event",
    r"\(n = 10,\ p = \frac{15}{25} = \frac{3}{5},\ q = \frac{10}{25} = \frac{2}{5}\)",
    r"So, \(\sigma^2 = 10 \times \frac{3}{5} \times \frac{2}{5}\)",
    r"\(\sigma^2 = \frac{60}{25} = \frac{12}{5}\)"))

at(46)

q(86, "Probability",
  p(r"For three events A, B and C,",
    r"P (Exactly one of A or B occurs) = P(Exactly one of B or C occurs) = P(Exactly one of C or A occurs) \(= \frac{1}{4}\)",
    r"and P(All the three events occur simultaneously) \(= \frac{1}{16}\).",
    r"Then the probability that at least one of the events occurs, is :"),
  opts(r"\(\frac{7}{16}\)", r"\(\frac{7}{64}\)", r"\(\frac{3}{16}\)", r"\(\frac{7}{32}\)"),
  ["A"],
  p(r"P(Exactly one of A or B occurs) \(= P(A) + P(B) - 2P(A \cap B) = \frac{1}{4}\) ... (1)",
    r"P(Exactly one of B or C occurs) \(= P(B) + P(C) - 2P(B \cap C) = \frac{1}{4}\) ... (2)",
    r"P(Exactly one of C or A occurs) \(= P(C) + P(A) - 2P(C \cap A) = \frac{1}{4}\) ... (3)",
    r"Adding (1), (2) and (3)",
    r"\(2[P(A) + P(B) + P(C) - P(A \cap B) - P(B \cap C) - P(C \cap A)] = \frac{3}{4}\)",
    r"\(P(A) + P(B) + P(C) - P(A \cap B) - P(B \cap C) - P(C \cap A) = \frac{3}{8}\)",
    r"P(All the three events occurs simultaneously) \(= P(A \cap B \cap C) = \frac{1}{16}\)",
    r"P(Atleast one of the events occurs) \(= P(A \cup B \cup C) = \frac{3}{8} + \frac{1}{16} = \frac{7}{16}\)"))

q(87, "Probability",
  p(r"If two different numbers are taken from the set \(\{0, 1, 2, 3, \ldots\ldots, 10\}\), then the probability that their sum as well as absolute difference are both multiple of 4, is :"),
  opts(r"\(\frac{12}{55}\)", r"\(\frac{14}{45}\)", r"\(\frac{7}{55}\)", r"\(\frac{6}{55}\)"),
  ["D"],
  p(r"\(n(S) = {}^{11}C_2 = 55\)",
    r"Favorable events: \((0, 4)\), \((0, 8)\), \((2, 6)\), \((2, 10)\), \((4, 8)\), \((6, 10)\)",
    r"So, required probability \(= \frac{\text{Fav. Events}}{\text{Total Events}} = \frac{6}{55}\)"))

at(47)

q(88, "Trigonometric Functions",
  p(r"If \(5(\tan^2 x - \cos^2 x) = 2\cos 2x + 9\), then the value of \(\cos 4x\) is :"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{2}{9}\)", r"\(-\frac{7}{9}\)", r"\(-\frac{3}{5}\)"),
  ["C"],
  p(r"\(5(\tan^2 x - \cos^2 x) = 2\cos 2x + 9\)",
    r"\(\Rightarrow 5\left[\frac{\sin^2 x}{\cos^2 x} - \cos^2 x\right] = 2(2\cos^2 x - 1) + 9\)",
    r"\(\Rightarrow 5[(1 - \cos^2 x) - \cos^4 x] = 4\cos^4 x - 2\cos^2 x + 9\cos^2 x\)",
    r"\(\Rightarrow 9\cos^4 x + 12\cos^2 x - 5 = 0\)",
    r"\(\Rightarrow 9\cos^4 x + 15\cos^2 x - 3\cos^2 x - 5 = 0\)",
    r"\(\Rightarrow 3\cos^2 x(3\cos^2 x + 5) - (3\cos^2 x + 5) = 0\)",
    r"\(\Rightarrow \cos^2 x = \frac{1}{3}\)",
    r"\(\Rightarrow \cos 2x = 2\cos^2 x - 1\)",
    r"\(\Rightarrow \cos 2x = \frac{2}{3} - 1 = \frac{-1}{3}\)",
    r"Now \(\cos 4x = 2\cos^2 2x - 1\)",
    r"\(\cos 4x = 2\left(\frac{1}{9}\right) - 1\)",
    r"\(\cos 4x = \frac{-7}{9}\)"))

q(89, "Trigonometric Functions",
  p(r"Let a vertical tower AB have its end A on the level ground. Let C be the mid-point of AB and P be a point on the ground such that \(AP = 2AB\). If \(\angle BPC = \beta\), then \(\tan\beta\) is equal to :"),
  opts(r"\(\frac{1}{4}\)", r"\(\frac{2}{9}\)", r"\(\frac{4}{9}\)", r"\(\frac{6}{7}\)"),
  ["B"],
  p(img(89, 47, (180, 1025, 390, 1255), "vertical tower AB on level ground with C the mid-point, AC = CB = x, and the point P on the ground with AP = 4x; angle APB = alpha, angle APC = gamma and angle BPC = beta"),
    r"\(\beta = \alpha - \gamma\)",
    r"\(\tan\beta = \frac{\tan\alpha - \tan\gamma}{1 + \tan\alpha \cdot \tan\gamma} = \frac{\frac{1}{2} - \frac{1}{4}}{1 + \frac{1}{8}} = \frac{2}{9}\)"))

at(48)

q(90, "Sets",
  p(r"The following statement \((p \to q) \to [(\sim p \to q) \to q]\) is :"),
  opts(r"equivalent to \(\sim p \to q\)", r"equivalent to \(p \to \sim q\)", r"a fallacy", r"a tautology"),
  ["D"],
  p(r"<table><tr><th>q</th><th>p</th><th>\(\sim p\)</th><th>\((p \to q)\)</th><th>\((\sim p \to q)\)</th><th>\((\sim p \to q) \to q\)</th><th>\((p \to q) \to [(\sim p \to q) \to q]\)</th></tr>"
    r"<tr><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>"
    r"<tr><td>F</td><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td></tr>"
    r"<tr><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>"
    r"<tr><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td></tr></table>",
    r"It is a tautology."))

paper.save()
