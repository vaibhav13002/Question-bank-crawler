"""8 Apr 2019 Shift 1, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-08-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(21)

q(1, "Integrals",
  p(r"\(\displaystyle\int \frac{\sin\frac{5x}{2}}{\sin\frac{x}{2}}\,dx\) is equal to – (where c is a constant of integration)"),
  opts(r"\(2x + \sin x + 2\sin 2x + c\)", r"\(2x + \sin x + \sin 2x + c\)",
       r"\(x + 2\sin x + 2\sin 2x + c\)", r"\(x + 2\sin x + \sin 2x + c\)"),
  ["D"],
  p(r"\(I = \displaystyle\int \frac{\sin\left(\frac{5x}{2}\right)}{\sin\left(\frac{x}{2}\right)}\,dx\)",
    r"\(I = \displaystyle\int \frac{2\sin\left(\frac{5x}{2}\right)\cos\left(\frac{x}{2}\right)}{\sin x}\,dx\)",
    r"\(I = \displaystyle\int \frac{\sin(3x) + \sin(2x)}{\sin x}\,dx\)",
    r"\(I = \displaystyle\int \frac{(3\sin x - 4\sin^3 x) + 2\sin x\cos x}{(\sin x)}\,dx\)",
    r"\(I = \displaystyle\int (3 - 4\sin^2 x + 2\cos x)\,dx\)",
    r"\(I = \displaystyle\int (3 - 2(1 - \cos 2x) + 2\cos x)\,dx\)",
    r"\(I = \displaystyle\int (3 - 2 + 2\cos 2x + 2\cos x)\,dx\)",
    r"\(I = \displaystyle\int (1 + 2\cos 2x + 2\cos x)\,dx\)",
    r"\(I = x + \sin 2x + 2\sin x + c\)"))

q(2, "Three Dimensional Geometry",
  p(r"The equation of a plane containing the line of intersection of the planes \(2x - y - 4 = 0\) and \(y + 2z - 4 = 0\) and passing through the point \((1, 1, 0)\) is –"),
  opts(r"\(x - 3y - 2z = -2\)", r"\(x - y - z = 0\)", r"\(x + 3y + z = 4\)", r"\(2x - z = 2\)"),
  ["B"],
  p(r"Required equation of plane",
    r"\((2x - y - 4) + \lambda(y + 2z - 4) = 0\)",
    r"Required plane passes through \((1, 1, 0)\)",
    r"\((2 - 1 - 4) + \lambda(1 + 0 - 4) = 0\)",
    r"\(\lambda = -1\)",
    r"\((2x - y - 4) - (y + 2z - 4) = 0\)",
    r"\(2x - 2y - 2z = 0\)",
    r"\(x - y - z = 0\)"))

at(22)

q(3, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation, \((x^2 + 1)^2\dfrac{dy}{dx} + 2x(x^2 + 1)y = 1\) such that \(y(0) = 0\). If \(\sqrt{a}\,y(1) = \dfrac{\pi}{32}\), then the value of ‘a’ is –"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{16}\)", r"\(1\)"),
  ["C"],
  p(r"\((x^2 + 1)^2\dfrac{dy}{dx} + 2x(x^2 + 1)y = 1\)",
    r"\(\dfrac{dy}{dx} + \left(\dfrac{2x}{x^2 + 1}\right)y = \dfrac{1}{(x^2 + 1)^2}\)",
    r"I.F. \(= e^{\int \frac{2x}{1 + x^2}dx} = (1 + x^2)\)",
    r"Solution of diff. eq.",
    r"\(y(1 + x^2) \times \displaystyle\int \frac{1}{(1 + x^2)^2} \times (1 + x^2)\,dx\)",
    r"\(y(1 + x^2) = \tan^{-1}(x) + c\)",
    r"Given that \(y(0) = 0\)",
    r"\(c = 0\)",
    r"\(y(1 + x^2) = \tan^{-1}(x)\)",
    r"Put \(x = 1\)",
    r"\(y \cdot (2) = \dfrac{\pi}{4}\)",
    r"\(y = \dfrac{\pi}{8}\)",
    r"\(\dfrac{1}{4} \cdot y = \dfrac{\pi}{32}\)",
    r"i.e. \(\sqrt{a} = \dfrac{1}{4}\)",
    r"\(a = \dfrac{1}{16}\)"),
  note="The printed solution writes dy/dz in its first line; read as dy/dx.")

q(4, "Relations and Functions",
  p(r"If \(f(x) = \log_e\left(\dfrac{1 - x}{1 + x}\right)\), \(|x| \lt 1\), then \(f\left(\dfrac{2x}{1 + x^2}\right)\) is equal to –"),
  opts(r"\(2f(x)\)", r"\(2f(x^2)\)", r"\((f(x))^2\)", r"\(-2f(x)\)"),
  ["A"],
  p(r"\(f(x) = \log_e\left(\dfrac{1 - x}{1 + x}\right),\ |x| \lt 1\)",
    r"\(f\left(\dfrac{2x}{1 + x^2}\right) = \log_e\left(\dfrac{1 - \frac{2x}{1 + x^2}}{1 + \frac{2x}{1 + x^2}}\right)\)",
    r"\(= \log_e\left(\dfrac{(1 - x)^2}{(1 + x)^2}\right)\)",
    r"\(= 2\log_e\left(\dfrac{1 - x}{1 + x}\right) = 2f(x)\)"))

at(23)

q(5, "Integrals",
  p(r"If \(f(x) = \dfrac{2 - x\cos x}{2 + x\cos x}\) and \(g(x) = \log_e x\), \((x > 0)\) then the value of the integral \(\displaystyle\int_{-\pi/4}^{\pi/4} g(f(x))\,dx\) is –"),
  opts(r"\(\log_e 1\)", r"\(\log_e 3\)", r"\(\log_e e\)", r"\(\log_e 2\)"),
  ["A"],
  p(r"\(f(x) = \dfrac{2 - x\cos x}{2 + x\cos x}\qquad g(x) = \log_e x\)",
    r"\(I = \displaystyle\int_{-\pi/4}^{\pi/4} g(f(x))\,dx\)",
    r"\(I = \displaystyle\int_{-\pi/4}^{\pi/4} \log_e\left(\dfrac{2 - x\cos x}{2 + x\cos x}\right)dx\quad\ldots\)(i)",
    r"Applying",
    r"\(I = \displaystyle\int_{-\pi/4}^{\pi/4} \log_e\left(\dfrac{2 + x\cos x}{2 - x\cos x}\right)dx\quad\ldots\)(ii)",
    r"Equation (i) + (ii)",
    r"\(2I = \displaystyle\int_{-\pi/4}^{\pi/4} \log_e(1)\,dx\)",
    r"\(2I = 0\qquad I = 0\)"))

q(6, "Conic Sections",
  p(r"The sum of the squares of the length of the chords intercepted on the circle, \(x^2 + y^2 = 16\), by the lines, \(x + y = n\), \(n \in N\), where N is the set of all natural numbers, is –"),
  opts(r"\(160\)", r"\(320\)", r"\(210\)", r"\(105\)"),
  ["C"],
  p(r"Equation of circle \(x^2 + y^2 = 16\)",
    r"Equation of chord \(x + y = N\), \(n \in N\)",
    r"Length of chord \(= 2\sqrt{16 - \dfrac{n^2}{2}}\)",
    r"\((\text{Length of chord})^2 = 2(32 - n^2)\)",
    r"Possible value of \(n = 1, 2, 3, 4, 5\)",
    r"Sum of squares of the length of chords",
    r"\(= 2(31) + 2(28) + 2(23) + 2(16) + 2(7)\)",
    r"\(= 210\)"))

at(24)

q(7, "Complex Numbers and Quadratic Equations",
  p(r"The sum of the solutions of the equation \(|\sqrt{x} - 2| + \sqrt{x}(\sqrt{x} - 4) + 2 = 0\), \((x > 0)\) is equal to –"),
  opts(r"\(4\)", r"\(10\)", r"\(9\)", r"\(12\)"),
  ["B"],
  p(r"\(|\sqrt{x} - 2| + \sqrt{x}(\sqrt{x} - 4) + 2 = 0\qquad (x > 0)\)",
    r"let \(\sqrt{x} = t\)",
    r"\(|t - 2| + t(t - 4) + 2 = 0\)",
    r"Case \(t \ge 2\): \(t - 2 + t^2 - 4t + 2 = 0\), \(t^2 - 3t = 0\), \(t = 0\) (Reject), \(t = 3\), \(\sqrt{x} = 3\), \(x = 9\)",
    r"Case \(t \lt 2\): \(2 - t + t^2 - 4t + 2 = 0\), \(t^2 - 5t + 4 = 0\), \(t = 4\) (Reject), \(t = 1\), \(\sqrt{x} = 1\), \(x = 1\)",
    r"Sum of all solution \(= 9 + 1 = 10\)"))

q(8, "Application of Derivatives",
  p(r"The shortest distance between the line \(y = x\) and the curve \(y^2 = x - 2\) is –"),
  opts(r"\(\frac{7}{4\sqrt{2}}\)", r"\(2\)", r"\(\frac{7}{8}\)", r"\(\frac{11}{4\sqrt{2}}\)"),
  ["A"],
  p(r"\(y = x\) line",
    r"\(y^2 = x - 2\) parabola",
    img(8, 24, (460, 690, 740, 985), "the line y = x through the origin and a parallel line touching the parabola y squared = x minus 2 (vertex at (2, 0), opening to the right) at the point P in the first quadrant"),
    r"for point P \(\left(\dfrac{dy}{dx}\right)_P = 1\)",
    r"\(\left(\dfrac{1}{2y}\right)_P = 1\)",
    r"\((y\text{-coordinate}) = \dfrac{1}{2}\)",
    r"\((x\text{-coordinate}) = \dfrac{9}{4}\)",
    r"Point \(P\left(\dfrac{9}{4}, \dfrac{1}{2}\right)\)",
    r"Shortest distance = length of perpendicular from P on line \(x - y = 0\)",
    r"\(= \dfrac{\left|\frac{9}{4} - \frac{1}{2}\right|}{\sqrt{2}} = \dfrac{7}{4\sqrt{2}}\)"))

at(25)

q(9, "Binomial Theorem",
  p(r"The sum of the co-efficients of all even degree terms in x in the expansion of \((x + \sqrt{x^3 - 1})^6 + (x - \sqrt{x^3 - 1})^6\), \((x > 1)\) is equal to –"),
  opts(r"\(24\)", r"\(26\)", r"\(29\)", r"\(32\)"),
  ["A"],
  p(r"\((x + \sqrt{x^3 - 1})^6 + (x - \sqrt{x^3 - 1})^6\)",
    r"\(= 2\left[{}^6C_0\,x^6(x^3 - 1)^0 + {}^6C_2\,x^4(x^3 - 1) + {}^6C_4\,x^2(x^3 - 1)^2 + {}^6C_6\,x^0(x^3 - 1)^3\right]\)",
    r"Sum of coefficient at all even power",
    r"\(= 2\left[{}^6C_0 + {}^6C_2\{-1\} + {}^6C_4\,x^2\{1 + 1\} + {}^6C_6\{-{}^3C_1 - {}^3C_3\}\right]\)",
    r"\(= 2[1 + 15(-1) + 15(2) + (-4)]\)",
    r"\(= 2[1 - 15 + 30 - 4]\)",
    r"\(= 2 \times 12 = 24\)"))

q(10, "Probability",
  p(r"Let A and B be two non-null events such that \(A \subset B\). Then, which of the following statements is always correct ?"),
  opts(r"\(P(A|B) = P(B) - P(A)\)", r"\(P(A|B) \ge P(A)\)", r"\(P(A|B) = 1\)", r"\(P(A|B) \le P(A)\)"),
  ["B"],
  p(r"\(A \subset B\)",
    r"\(P(A/B) = \dfrac{P(A \cap B)}{P(B)} = \dfrac{P(A)}{P(B)}\)",
    r"\(P(B)\) lies between \((0, 1]\)",
    r"So that",
    r"\(P(A/B) \ge P(A)\)"))

q(11, "Sequences and Series",
  p(r"The sum of all natural numbers ‘n’ such that \(100 \lt n \lt 200\) and H.C.F. \((91, n) > 1\) is –"),
  opts(r"\(3221\)", r"\(3303\)", r"\(3203\)", r"\(3121\)"),
  ["D"],
  p(r"H.C.F. \((91, n) > 1\)",
    r"where \(100 \lt n \lt 200\)",
    r"sum of all positive values of ‘n’",
    r"\(= 7[15 + 16 + \ldots + 28] + 13[8 + \ldots + 15] - (13 \times 14)\)",
    r"\(= 7 \times \dfrac{14}{2}[15 + 28] + 13 \times \dfrac{8}{2}[8 + 15] - (13 \times 14)\)",
    r"\(= (49 \times 43) + (52 \times 23) - 182\)",
    r"\(= 2107 + 1196 - 182\)",
    r"\(= 3121\)"))

at(26)

q(12, "Straight Lines",
  p(r"A point on the straight line, \(3x + 5y = 15\) which is equidistant from the coordinate axes will lie only in –"),
  opts(r"\(1^{\text{st}}, 2^{\text{nd}}\) and \(4^{\text{th}}\) quadrants", r"\(1^{\text{st}}\) and \(2^{\text{nd}}\) quadrants",
       r"\(4^{\text{th}}\) quadrants", r"\(1^{\text{st}}\) quadrants"),
  ["B"],
  p(r"\(3x + 5y = 15\) equation of straight line",
    r"Case \(x = y\): \(8x = 15\), \(x = 15/8\), \(y = 15/8\), \(P\left(\dfrac{15}{8}, \dfrac{15}{8}\right)\), I Quadrant",
    r"Case \(x = -y\): \(-2x = 15\), \(x = -15/2\), \(y = 15/2\), \(Q\left(-\dfrac{15}{2}, \dfrac{15}{2}\right)\), II Quadrant"))

q(13, "Conic Sections",
  p(r"Let \(O(0, 0)\) and \(A(0, 1)\) be two fixed points. Then the locus of a point P such that the perimeter of \(\Delta AOP\) is 4, is –"),
  opts(r"\(8x^2 + 9y^2 - 9y = 18\)", r"\(9x^2 + 8y^2 - 8y = 16\)", r"\(9x^2 - 8y^2 + 8y = 16\)", r"\(8x^2 - 8y^2 + 9y = 18\)"),
  ["B"],
  p(img(13, 26, (170, 590, 490, 722), "triangle with vertices O(0, 0) at the top, A(0, 1) at the lower left and P(x, y) at the lower right"),
    r"Given that \(OA + AP + OP = 4\)",
    r"\(1 + \sqrt{x^2 + (y - 1)^2} + \sqrt{x^2 + y^2} = 4\)",
    r"\((\sqrt{x^2 + y^2})^2 = (3 - \sqrt{x^2 + (y - 1)^2})^2\)",
    r"\(x^2 + y^2 = 9 + x^2 + y^2 - 2y + 1 - 6\sqrt{x^2 + (y - 1)^2}\)",
    r"\(3\sqrt{x^2 + (y - 1)^2} = (5 - y)\)",
    r"\(9(x^2 + (y - 1)^2) = (5 - y)^2\)",
    r"\(9x^2 + 8y^2 - 8y = 16\)"))

q(14, "Continuity and Differentiability",
  p(r"If \(2y = \left(\cot^{-1}\left(\dfrac{\sqrt{3}\cos x + \sin x}{\cos x - \sqrt{3}\sin x}\right)\right)^2\), \(x \in \left(0, \dfrac{\pi}{2}\right)\) then \(\dfrac{dy}{dx}\) is equal to –"),
  opts(r"\(x - \frac{\pi}{6}\)", r"\(\frac{\pi}{3} - x\)", r"\(\frac{\pi}{6} - x\)", r"\(2x - \frac{\pi}{3}\)"),
  ["A"],
  p(r"\(2y = \left(\cot^{-1}\left(\dfrac{\sqrt{3}\cos x + \sin x}{\cos x - \sqrt{3}\sin x}\right)\right)^2\qquad x \in \left(0, \dfrac{\pi}{2}\right)\)",
    r"\(2y = \left(\cot^{-1}\left(\dfrac{\sqrt{3} + \tan x}{1 - \sqrt{3}\tan x}\right)\right)^2\)",
    r"\(2y = \left(\dfrac{\pi}{2} - \tan^{-1}\left(\tan\left(\dfrac{\pi}{3} + x\right)\right)\right)^2\)",
    r"Case \(0 \lt x \lt \dfrac{\pi}{6}\): \(\left(\dfrac{\pi}{3} \lt x + \dfrac{\pi}{3} \lt \dfrac{\pi}{2}\right)\), \(2y = \left(\dfrac{\pi}{2} - \dfrac{\pi}{3} - x\right)^2\), \(2y = \left(\dfrac{\pi}{6} - x\right)^2\). Differentiation w.r.t. to x: \(2\cdot\dfrac{dy}{dx} = 2\left(\dfrac{\pi}{6} - x\right)(-1)\), \(\dfrac{dy}{dx} = x - \dfrac{\pi}{6}\)",
    r"Case \(x = \dfrac{\pi}{6}\): \(f\times u\) is undefined (non-diff)",
    r"Case \(\dfrac{\pi}{6} \lt x \lt \dfrac{\pi}{2}\): \(\dfrac{\pi}{2} \lt x + \dfrac{\pi}{3} \lt \dfrac{5\pi}{6}\), \(2y = \left(\dfrac{\pi}{2} - \left(\dfrac{\pi}{3} + x - \pi\right)\right)^2\), \(2y = \left(\dfrac{7\pi}{6} - x\right)^2\). Differentiation w.r.t. to x: \(2\cdot\dfrac{dy}{dx} = 2\left(\dfrac{7\pi}{6} - x\right)(-1)\), \(\dfrac{dy}{dx} = x - \dfrac{7\pi}{6}\)"))

at(27)

q(15, "Permutations and Combinations",
  p(r"All possible numbers are formed using the digits 1, 1, 2, 2, 2, 2, 3, 4, 4 taken all at a time. The number of such numbers in which the odd digits occupy even places is –"),
  opts(r"\(180\)", r"\(175\)", r"\(160\)", r"\(162\)"),
  ["A"],
  p(r"Total number of possible numbers",
    r"\(= \left({}^4C_3 \times \dfrac{3!}{2!}\right)\left(\dfrac{6!}{4!\,2!}\right)\)",
    r"\(= 180\)"))

q(16, "Conic Sections",
  p(r"If the tangents on the ellipse \(4x^2 + y^2 = 8\) at the points \((1, 2)\) and \((a, b)\) are perpendicular to each other, then \(a^2\) is equal to –"),
  opts(r"\(\frac{2}{17}\)", r"\(\frac{64}{17}\)", r"\(\frac{128}{17}\)", r"\(\frac{4}{17}\)"),
  ["A"],
  p(r"Equation of ellipse \(4x^2 + y^2 = 8\)",
    r"\(\dfrac{dy}{dx} = -\dfrac{4x}{y}\)",
    r"tangent at \((1, 2)\) and \((a, b)\) are perpendicular",
    r"\(\left(-\dfrac{4}{2}\right)\left(-\dfrac{4a}{b}\right) = -1\)",
    r"\(b = -8a\quad\ldots\)(i)",
    r"\((a, b)\) lies on ellipse",
    r"\(4a^2 + b^2 = 8\) (from eq. (i))",
    r"\(4a^2 + 64a^2 = 8\)",
    r"\(a^2 = \dfrac{8}{68} = \dfrac{2}{17}\)"),
  note="The printed solution writes the first slope factor as (−y/2); the slope at (1, 2) is −4·1/2, which is what is typed here.")

at(28)

q(17, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 0} \dfrac{\sin^2 x}{\sqrt{2} - \sqrt{1 + \cos x}}\) equals –"),
  opts(r"\(4\)", r"\(2\sqrt{2}\)", r"\(4\sqrt{2}\)", r"\(\sqrt{2}\)"),
  ["C"],
  p(r"\(\displaystyle\lim_{x \to 0} \dfrac{\sin^2 x}{\sqrt{2} - \sqrt{1 + \cos x}}\)",
    r"\(\displaystyle\lim_{x \to 0} \left(\dfrac{\sin^2 x}{\sqrt{2} - \sqrt{1 + \cos x}}\right)\left(\dfrac{\sqrt{2} + \sqrt{1 + \cos x}}{\sqrt{2} + \sqrt{1 + \cos x}}\right)\)",
    r"\(\displaystyle\lim_{x \to 0} \left(\dfrac{\sin^2 x}{1 - \cos x}\right)(\sqrt{2} + \sqrt{1 + \cos x})\)",
    r"\(\displaystyle\lim_{x \to 0} \dfrac{\sin^2 x}{2\sin^2\left(\frac{x}{2}\right)}(\sqrt{2} + \sqrt{1 + \cos x})\)",
    r"\(\displaystyle\lim_{x \to 0} \dfrac{1}{2}\left(\dfrac{\sin x}{x}\right)^2 \times x^2 \times \left(\dfrac{x/2}{\sin x/2}\right)^2 \times \dfrac{1}{\left(\frac{x^2}{4}\right)} \times (\sqrt{2} + \sqrt{1 + \cos x})\)",
    r"\(= \dfrac{1}{2} \times 4 \times 2\sqrt{2} = 4\sqrt{2}\)"))

q(18, "Trigonometric Functions",
  p(r"If \(\cos(\alpha + \beta) = \dfrac{3}{5}\), \(\sin(\alpha - \beta) = \dfrac{5}{13}\) and \(0 \lt \alpha, \beta \lt \dfrac{\pi}{4}\), then \(\tan(2\alpha)\) is equal to –"),
  opts(r"\(\frac{63}{52}\)", r"\(\frac{63}{16}\)", r"\(\frac{33}{52}\)", r"\(\frac{21}{16}\)"),
  ["B"],
  p(r"\(\cos(\alpha + \beta) = \dfrac{3}{5}\qquad \tan(\alpha + \beta) = \dfrac{4}{3}\)",
    r"\(\sin(\alpha - \beta) = \dfrac{5}{13}\qquad \tan(\alpha - \beta) = \dfrac{5}{12}\)",
    r"\(\tan(2\alpha) = \tan((\alpha + \beta) + (\alpha - \beta))\)",
    r"\(= \dfrac{\tan(\alpha + \beta) + \tan(\alpha - \beta)}{1 - \tan(\alpha + \beta)\tan(\alpha - \beta)}\)",
    r"\(= \dfrac{\frac{4}{3} + \frac{5}{12}}{1 - \frac{4}{3} \times \frac{5}{12}} = \dfrac{48 + 15}{36 - 20} = \dfrac{63}{16}\)"))

q(19, "Binomial Theorem",
  p(r"The sum of the series \(2\cdot{}^{20}C_0 + 5\cdot{}^{20}C_1 + 8\cdot{}^{20}C_2 + 11\cdot{}^{20}C_3 + \ldots + 62\cdot{}^{20}C_{20}\) is equal to –"),
  opts(r"\(2^{23}\)", r"\(2^{25}\)", r"\(2^{26}\)", r"\(2^{24}\)"),
  ["B"],
  p(r"\(S = 2\cdot{}^{20}C_0 + 5\cdot{}^{20}C_1 + \ldots\ldots 59\cdot{}^{20}C_{19} + 62\cdot{}^{20}C_{20}\quad\ldots\)(i)",
    r"\(S = 62\cdot{}^{20}C_{20} + 59\cdot{}^{20}C_{19} + \ldots\ldots + 5\cdot{}^{20}C_1 + 2\cdot{}^{20}C_0\quad\ldots\)(ii)",
    r"Add equation (i) & (ii)",
    r"\(2S = 64\left[{}^{20}C_0 + {}^{20}C_1 + {}^{20}C_2 + \ldots\ldots + {}^{20}C_{20}\right]\)",
    r"\(2S = 64 \cdot 2^{20}\)",
    r"\(S = 64 \cdot 2^{19}\)",
    r"\(S = 2^6 \cdot 2^{19} = 2^{25}\)"))

at(29)

q(20, "Three Dimensional Geometry",
  p(r"The length of the perpendicular from the point \((2, -1, 4)\) on the straight line, \(\dfrac{x + 3}{10} = \dfrac{y - 2}{-7} = \dfrac{z}{1}\) is –"),
  opts("greater than 3 but less then 4", "greater than 2 but less than 3", "greater than 4", "less than 2"),
  ["A"],
  p(img(20, 29, (180, 560, 425, 780), "point A(2, -1, 4) with a perpendicular AB, with a right-angle mark at B, dropped to a horizontal line; B has coordinates (10 lambda minus 3, minus 7 lambda plus 2, lambda)"),
    r"Drs of AB \(= (10\lambda - 5, -7\lambda + 3, \lambda - 4)\)",
    r"Drs of given line \(= (10, -7, 1)\)",
    r"\(10(10\lambda - 5) - 7(-7\lambda + 3) + (\lambda - 4) = 0\)",
    r"\(100\lambda - 50 + 49\lambda - 21 + \lambda - 4 = 0\)",
    r"\(150\lambda = 75\)",
    r"\(\lambda = \dfrac{1}{2}\)",
    r"Point \(B\left(2, -\dfrac{3}{2}, \dfrac{1}{2}\right)\)",
    r"Distance length \(AB = \dfrac{5}{\sqrt{2}} = 3.53\)"),
  note="The printed solution writes the third ratio of the line as 3/1 = λ; it is z/1 = λ.")

q(21, "Application of Derivatives",
  p(r"Let \(f : [0, 2] \to R\) be a twice differentiable function such that \(f''(x) > 0\), for all \(x \in (0, 2)\). If \(\phi(x) = f(x) + f(2 - x)\), then \(\phi\) is –"),
  opts(r"increasing on \((0, 2)\)", r"increasing on \((0, 1)\) and decreasing on \((1, 2)\)",
       r"decreasing on \((0, 2)\)", r"decreasing on \((0, 1)\) and increasing on \((1, 2)\)"),
  ["D"],
  p(r"Given that \(f''(x) > 0\qquad x \in (0, 2)\)",
    r"i.e. \(f'(x)\) is increasing function",
    r"\(\phi(x) = f(x) + f(2 - x)\)",
    r"\(\phi'(x) = f'(x) - f'(2 - x)\)",
    r"\(\phi(x)\) is increasing i.e. \(\phi'(x) > 0\): \(f'(x) - f'(2 - x) > 0\), \(f'(x) > f'(2 - x)\), \(x > 2 - x\), \(2x > 2\), \(x > 1\), i.e. \(x \in (1, 2)\)",
    r"\(\phi(x)\) is decreasing i.e. \(\phi'(x) \lt 0\): \(f'(x) - f'(2 - x) \lt 0\), \(f'(x) \lt f'(2 - x)\), \(x \lt 2 - x\), \(x > 1\) [sic], i.e. \(x \in (0, 1)\)"),
  note="In the printed solution the last step of the decreasing case reads x > 1 where x < 1 is meant.")

at(30)

q(22, "Determinants",
  p(r"The greatest value of \(c \in R\) for which the system of linear equations",
    r"\(x - cy - cz = 0\)<br>\(cx - y + cz = 0\)<br>\(cx + cy - z = 0\)",
    r"has a non-trivial solution, is –"),
  opts(r"\(\frac{1}{2}\)", r"\(0\)", r"\(2\)", r"\(-1\)"),
  ["A"],
  p(r"\(\begin{vmatrix} 1 & -c & -c \\ c & -1 & c \\ c & c & -1 \end{vmatrix} = 0\)",
    r"\(1(1 - c^2) + c(-c - c^2) - c(c^2 + c) = 0\)",
    r"\(1 - c^2 - c^2 - c^3 - c^3 - c^2 = 0\)",
    r"\(2c^3 + 3c^2 - 1 = 0\)",
    r"\(c = -1\)",
    r"\(c = \dfrac{1}{2}\)",
    r"Maximum value of \(c = \dfrac{1}{2}\)"))

q(23, "Vector Algebra",
  p(r"The magnitude of the projection of the vector \(2\hat{i} + 3\hat{j} + \hat{k}\) on the vector perpendicular to the plane containing the vectors \(\hat{i} + \hat{j} + \hat{k}\) and \(\hat{i} + 2\hat{j} + 3\hat{k}\), is –"),
  opts(r"\(\frac{\sqrt{3}}{2}\)", r"\(\sqrt{\frac{3}{2}}\)", r"\(3\sqrt{6}\)", r"\(\sqrt{6}\)"),
  ["B"],
  p(r"Vector \(\perp\) to given to vectors is",
    r"\(\vec{a} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 1 \\ 1 & 2 & 3 \end{vmatrix}\)",
    r"\(\vec{a} = \hat{i} - 2\hat{j} + \hat{k}\)",
    r"projection of \(\vec{b}\) in direction of \(\vec{a} = \dfrac{|\vec{a}\cdot\vec{b}|}{|\vec{a}|}\)",
    r"\(= \dfrac{|(\hat{i} - 2\hat{j} + \hat{k})\cdot(2\hat{i} + 3\hat{j} + \hat{k})|}{\sqrt{6}}\)",
    r"\(= \dfrac{|2 - 6 + 1|}{\sqrt{6}} = \dfrac{3}{\sqrt{6}} = \sqrt{\dfrac{3}{2}}\)"))

at(31)

q(24, "Statistics",
  p(r"The mean and variance of seven observations are 8 and 16, respectively. If 5 of the observations are 2, 4, 10, 12, 14, then the product of the remaining two observations is –"),
  opts(r"\(45\)", r"\(48\)", r"\(49\)", r"\(40\)"),
  ["B"],
  p(r"Let unknown observation are \(x_1\) & \(x_2\)",
    r"\(\dfrac{2 + 4 + 10 + 12 + 14 + x_1 + x_2}{7} = 8\)",
    r"\(x_1 + x_2 = 14\quad\ldots\)(i)",
    r"\(\dfrac{1}{7}\Sigma x_i^2 - (\bar{x})^2 = 16\) (given)",
    r"\(\dfrac{1}{7}(2^2 + 4^2 + 10^2 + 12^2 + 14^2 + x_1^2 + x_2^2) - (8)^2 = 16\)",
    r"\(x_1^2 + x_2^2 = 100\)",
    r"\((x_1 + x_2)^2 - 2x_1x_2 = 100\)",
    r"\(2x_1x_2 = 96\)",
    r"\(x_1x_2 = 48\)"))

q(25, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(A = \{(x, y) \in R \times R\,|\,0 \le x \le 3,\ 0 \le y \le 4,\ y \le x^2 + 3x\}\) is –"),
  opts(r"\(8\)", r"\(\frac{53}{6}\)", r"\(\frac{26}{3}\)", r"\(\frac{59}{6}\)"),
  ["D"],
  p(r"\(y \le x^2 + 3x\)",
    r"\(0 \le x \le 3\)",
    img(25, 31, (180, 1140, 600, 1400), "parabola y = x squared + 3x through the origin, cut by the horizontal line y = 4 and the vertical lines x = 1 and x = 3; the region between y = 0 and y = 4, under the parabola and up to x = 3, is shaded, with height 4 and width 2 marked between x = 1 and x = 3, and the point (3, 12) on the parabola"),
    r"Required region",
    r"\(= \displaystyle\int_0^1 [x^2 + 3x]\,dx + [2 \times 4]\)",
    r"\(= \left[\dfrac{x^3}{3} + \dfrac{3}{2}x^2\right]_0^1 + 8\)",
    r"\(= \dfrac{2 + 9 + 48}{6} = \dfrac{59}{6}\)"),
  key="Verified on review (printed key: option 4)",
  note="The question printed y ≤ x^2 + 3, a misprint for y ≤ x^2 + 3x (the solution and figure use it, and x^2 + 3 would give 34/3, no option); restored. The curve meets y = 4 at x = 1, so the area is 1/3 + 3/2 + 2 × 4 = 59/6, option 4.")

at(32)

q(26, "Inverse Trigonometric Functions",
  p(r"If \(\alpha = \cos^{-1}\left(\dfrac{3}{5}\right)\), \(\beta = \tan^{-1}\left(\dfrac{1}{3}\right)\), where \(0 \lt \alpha, \beta \lt \dfrac{\pi}{2}\), then \(\alpha - \beta\) is equal to –"),
  opts(r"\(\tan^{-1}\left(\frac{9}{5\sqrt{10}}\right)\)", r"\(\sin^{-1}\left(\frac{9}{5\sqrt{10}}\right)\)",
       r"\(\tan^{-1}\left(\frac{9}{14}\right)\)", r"\(\cos^{-1}\left(\frac{9}{5\sqrt{10}}\right)\)"),
  ["B"],
  p(r"\(\alpha = \cos^{-1}\left(\dfrac{3}{5}\right) = \tan^{-1}\left(\dfrac{4}{3}\right)\)",
    r"\(\beta = \tan^{-1}\left(\dfrac{1}{3}\right)\)",
    r"\(\alpha - \beta = \tan^{-1}\left(\dfrac{4}{3}\right) - \tan^{-1}\left(\dfrac{1}{3}\right)\)",
    r"\(= \tan^{-1}\left(\dfrac{\frac{4}{3} - \frac{1}{3}}{1 + \frac{4}{3} \times \frac{1}{3}}\right) = \tan^{-1}\left(\dfrac{1}{1 + \frac{4}{9}}\right) = \tan^{-1}\left(\dfrac{9}{13}\right)\)",
    r"\(= \sin^{-1}\left(\dfrac{9}{\sqrt{(13)^2 + 9^2}}\right) = \sin^{-1}\left(\dfrac{9}{\sqrt{250}}\right)\)",
    r"\(= \sin^{-1}\left(\dfrac{9}{5\sqrt{10}}\right)\)"),
  key="Verified on review (printed key: option 2)",
  note="The argument of β = tan^-1 was missing in the source; restored as 1/3, the value the solution uses. Then α - β = tan^-1(4/3) - tan^-1(1/3) = tan^-1(9/13) = sin^-1(9/√250) = sin^-1(9/(5√10)), option 2.")

q(27, "Application of Derivatives",
  p(r"If \(S_1\) and \(S_2\) are respectively the sets of local minimum and local maximum points of the function, \(f(x) = 9x^4 + 12x^3 - 36x^2 + 25\), \(x \in R\), then –"),
  opts(r"\(S_1 = \{-2, 0\};\ S_2 = \{1\}\)", r"\(S_1 = \{-1\};\ S_2 = \{0, 2\}\)",
       r"\(S_1 = \{-2, 1\};\ S_2 = \{0\}\)", r"\(S_1 = \{-2\};\ S_2 = \{0, 1\}\)"),
  ["C"],
  p(r"\(f(x) = 9x^4 + 12x^3 - 36x^2 + 25\)",
    r"\(f'(x) = 36x^3 + 36x^2 - 72x\)",
    r"\(f'(x) = 36x(x^2 + x - 2)\)",
    r"\(f'(x) = 36x(x + 2)(x - 1)\)",
    r"Sign of \(f'(x)\): negative for \(x \lt -2\), positive on \((-2, 0)\), negative on \((0, 1)\), positive for \(x > 1\); so \(-2\) is a minima, \(0\) a maxima and \(1\) a minima.",
    r"\(S_1 = \{-2, 1\}\)",
    r"\(S_2 = \{0\}\)"))

at(33)

q(28, "Matrices",
  p(r"Let \(A = \begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix}\), \((\alpha \in R)\) such that \(A^{32} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}\). Then a value of \(\alpha\) is –"),
  opts(r"\(\frac{\pi}{64}\)", r"\(0\)", r"\(\frac{\pi}{32}\)", r"\(\frac{\pi}{16}\)"),
  ["A"],
  p(r"\(A = \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}\)",
    r"\(A^2 = \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}\begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}\)",
    r"\(A^2 = \begin{bmatrix} \cos 2\alpha & -\sin 2\alpha \\ \sin 2\alpha & \cos 2\alpha \end{bmatrix}\)",
    r"Similarly",
    r"\(A^{32} = \begin{bmatrix} \cos 32\alpha & -\sin 32\alpha \\ \sin 32\alpha & \cos 32\alpha \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\)",
    r"\(32\alpha = \dfrac{\pi}{2}\)",
    r"\(\alpha = \dfrac{\pi}{64}\)"))

q(29, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) and \(\beta\) be the roots of the equation \(x^2 - 2x + 2 = 0\), then the least value of n for which \(\left(\dfrac{\alpha}{\beta}\right)^n = 1\) is –"),
  opts(r"\(3\)", r"\(5\)", r"\(4\)", r"\(2\)"),
  ["C"],
  p(r"\(x^2 - 2x + 2 = 0\)",
    r"\((x - 1)^2 = -1\)",
    r"\(x = 1 + i\) & \(1 - i\)",
    r"Let \(\alpha = 1 + i\), \(\beta = 1 - i\)",
    r"\(\dfrac{\alpha}{\beta} = \dfrac{1 + i}{1 - i} = \dfrac{(1 + i)^2}{2} = \dfrac{1 + i^2 + 2i}{2}\)",
    r"\(\dfrac{\alpha}{\beta} = i\)",
    r"\(\left(\dfrac{\alpha}{\beta}\right)^n = (i)^n = 1\)",
    r"least value of \(n = 4\)"))

q(30, "Sets",
  p(r"The contrapositive of the statement “If you are born in India, then you are a citizen of India”, is –"),
  opts("If you are a citizen of India, then you are born in India", "If you are born in India, then you are not a citizen of India",
       "if you are not a citizen of India, then you are not born in India", "If you are not born in India, then you are not a citizen of India"),
  ["C"],
  p(r"Contrapositive of given statement is. If you are not a citizen of India, then you are not born in India."))

paper.save()
