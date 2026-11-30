"""2014 (offline, 6 Apr 2014, Code F) Maths (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-offline-mat")
q, img, at = paper.q, paper.img, paper.at

at(12)

q(31, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x\to 0}\frac{\sin(\pi\cos^2 x)}{x^2}\) is equal to"),
  opts(r"\(\pi\)", r"\(\frac{\pi}{2}\)", r"\(1\)", r"\(-\pi\)"),
  ["A"],
  p(r"\(\displaystyle\lim_{x\to 0}\frac{\sin(\pi\cos^2 x)}{x^2} = \lim_{x\to 0}\frac{\sin(\pi(1-\sin^2 x))}{x^2}\)",
    r"\(= \displaystyle\lim_{x\to 0}\frac{\sin(\pi - \pi\sin^2 x)}{x^2}\)",
    r"\(= \displaystyle\lim_{x\to 0}\frac{\sin(\pi\sin^2 x)}{x^2}\)",
    r"\(= \displaystyle\lim_{x\to 0}\frac{\sin(\pi\sin^2 x)}{\pi\sin^2 x}\times\frac{\pi\sin^2 x}{x^2}\)",
    r"\(= 1\times\pi\times 1 = \pi\)"))

q(32, "Differential Equations",
  p(r"Let the population of rabbits surviving at a time \(t\) be governed by the differential equation \(\frac{dp(t)}{dt} = \frac{1}{2}p(t) - 200\). If \(p(0) = 100\), then \(p(t)\) equals :"),
  opts(r"\(400 - 300e^{-t/2}\)", r"\(400 - 300e^{t/2}\)", r"\(300 - 200e^{-t/2}\)", r"\(600 - 500e^{t/2}\)"),
  ["B"],
  p(r"\(\frac{d}{dt}(p(t)) = \frac{1}{2}(p(t)) - 200\)",
    r"\(2\,dp(t) = (p(t) - 400)\,dt\)",
    r"\(\Rightarrow 2\displaystyle\int\frac{dp(t)}{p(t) - 400} = \int dt\)",
    r"\(2\ln|p(t) - 400| = t + c\) \(\ldots(1)\)",
    r"at \(t = 0\)",
    r"\(\Rightarrow 2\ln|100 - 400| = c\)",
    r"hence from equation (1)",
    r"\(2\ln|p(t) - 400| - 2\ln|-300| = t\)",
    r"\(\Rightarrow t = 2\ln\left|\frac{p(t) - 400}{-300}\right|\)",
    r"\(\Rightarrow \ln\left|\frac{p(t) - 400}{-300}\right| = e^{t/2}\)",
    r"\(\Rightarrow \frac{400 - p(t)}{300} = e^{t/2}\)",
    r"\(\Rightarrow 300e^{t/2} = 400 - p(t)\)",
    r"\(\Rightarrow p(t) = 400 - 300e^{t/2}\)"),
  note="The printed working writes \\(\\ln|\\ldots| = e^{t/2}\\) where it should be \\(\\frac{t}{2}\\) (exponentiating gives \\(e^{t/2}\\)); the answer is unaffected.")

at(13)

q(33, "Sets",
  p(r"The statement \(\sim(p \leftrightarrow \sim q)\) is"),
  opts(r"a fallacy", r"equivalent to \(p \leftrightarrow q\)", r"equivalent to \(\sim p \leftrightarrow q\)", r"a tautology"),
  ["B"],
  p(r"Truth table (columns \(p,\ q,\ \sim q,\ p\leftrightarrow\sim q,\ \sim(p\leftrightarrow\sim q),\ p\leftrightarrow q\)):",
    r"T, T, F, F, T, T",
    r"T, F, T, T, F, F",
    r"F, T, F, T, F, F",
    r"F, F, T, F, T, T",
    r"\(\therefore \sim(p \leftrightarrow \sim q) = p \leftrightarrow q\)"),
  note="The taxonomy has no Mathematical Reasoning chapter; filed under Sets.")

q(34, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha\) and \(\beta\) be the roots of equation \(px^2 + qx + r = 0\), \(p \neq 0\). If \(p, q, r\) are in A.P. and \(\frac{1}{\alpha} + \frac{1}{\beta} = 4\), then the value of \(|\alpha - \beta|\) is"),
  opts(r"\(\frac{2\sqrt{13}}{9}\)", r"\(\frac{\sqrt{61}}{9}\)", r"\(\frac{2\sqrt{17}}{9}\)", r"\(\frac{\sqrt{34}}{9}\)"),
  ["A"],
  p(r"\(\alpha + \beta = -\frac{q}{p}\); \(\alpha\beta = \frac{r}{p}\)",
    r"\(2q = p + r\) \(\ldots(1)\) (given)",
    r"\(\frac{\alpha + \beta}{\alpha\beta} = 4\) (given)",
    r"So, \(\frac{-q}{r} = 4\)",
    r"\(\Rightarrow 2(-4r) = p + r \Rightarrow p = -9r\) (from eq. (1))",
    r"Since \(|\alpha - \beta| = \frac{\sqrt{D}}{|p|} = \frac{\sqrt{q^2 - 4pr}}{|p|} = \frac{\sqrt{16r^2 - 4pr}}{|p|}\)",
    r"\(= \frac{\sqrt{52r^2}}{|p|} = \frac{2|r|\sqrt{13}}{9|r|} = \frac{2\sqrt{13}}{9}\)"))

q(35, "Straight Lines",
  p(r"Let PS be the median of the triangle with vertices \(P(2, 2)\), \(Q(6, -1)\) and \(R(7, 3)\). The equation of the line passing through \((1, -1)\) and parallel to PS is"),
  opts(r"\(2x - 9y - 11 = 0\)", r"\(4x - 7y - 11 = 0\)", r"\(2x + 9y + 7 = 0\)", r"\(4x + 7y + 3 = 0\)"),
  ["C"],
  p(img(35, 13, (680, 1095, 975, 1280), "triangle with P(2, 2) at the top, Q(6, -1) at the lower left and R(7, 3) at the lower right; PS is drawn from P to S, the midpoint of QR, with equal tick marks on QS and SR"),
    r"\(\because\) S is the mid point of QR",
    r"\(\therefore S\left\{\frac{7 + 6}{2}, \frac{-1 + 3}{2}\right\} = \left(\frac{13}{2}, 1\right)\)",
    r"\(M = \) slope of \(PS = \frac{2 - 1}{2 - \frac{13}{2}} = \frac{1}{-9/2} = -\frac{2}{9}\)",
    r"\(=\) slope of the line parallel to PS",
    r"\(\therefore\) Equation of the line which is parallel to line PS and passing through the point \((1, -1)\) is",
    r"\(\Rightarrow y - (-1) = -\frac{2}{9}(x - 1)\)",
    r"\(\Rightarrow 9y + 9 = -2x + 2\)",
    r"\(\Rightarrow 2x + 9y + 7 = 0\)"))

at(14)

q(36, "Application of Integrals",
  p(r"The area of the region described by \(A = \{(x, y) : x^2 + y^2 \le 1 \text{ and } y^2 \le 1 - x\}\) is :"),
  opts(r"\(\frac{\pi}{2} + \frac{2}{3}\)", r"\(\frac{\pi}{2} + \frac{4}{3}\)", r"\(\frac{\pi}{2} - \frac{4}{3}\)", r"\(\frac{\pi}{2} - \frac{2}{3}\)"),
  ["B"],
  p(img(36, 14, (215, 1040, 470, 1245), "unit circle centred at O with the parabola y squared equals 1 minus x passing through A(0, -1), B(1, 0) and C(0, 1); with D on the negative x-axis; the region inside both curves is hatched"),
    r"Area of ABCDA \(=\) area of semi circle \(+ 2\times\) area of OBCO",
    r"\(= \frac{1}{2}\times\pi\times 1 + 2\displaystyle\int_0^1\sqrt{1 - x}\,dx\)",
    r"\(= \frac{\pi}{2} - 2\times\frac{2}{3}\left[(1 - x)^{3/2}\right]_0^1\)",
    r"\(= \frac{\pi}{2} - \frac{4}{3}[0 - (1)]\)",
    r"\(= \frac{\pi}{2} + \frac{4}{3}\)"))

q(37, "Matrices",
  p(r"If \(A\) is an \(3\times 3\) non-singular matrix such that \(AA' = A'A\) and \(B = A^{-1}A'\), then \(BB'\) equals :"),
  opts(r"\((B^{-1})'\)", r"\(I + B\)", r"\(I\)", r"\(B^{-1}\)"),
  ["C"],
  p(r"\(|A| \neq 0\), \(A.A' = A'.A\) (given), \(B = A^{-1}.A'\)",
    r"\(\Rightarrow B' = ((A^{-1}).A')'\)",
    r"\(\Rightarrow B' = (A')'.(A^{-1})'\)",
    r"\(\Rightarrow B' = A.(A^{-1})'\)",
    r"\(\Rightarrow B.B' = (A^{-1}.A')A.(A^{-1})'\)",
    r"\(= A^{-1}.(AA')(A^{-1})'\)",
    r"\(= I.A'(A^{-1})'\)",
    r"\(= A'.(A^{-1})'\)",
    r"\(= (A^{-1}.A)'\)",
    r"\(= I' = I\)"))

at(15)

q(38, "Three Dimensional Geometry",
  p(r"The image of the line \(\frac{x - 1}{3} = \frac{y - 3}{1} = \frac{z - 4}{-5}\) in the plane \(2x - y + z + 3 = 0\) is the line :"),
  opts(r"\(\frac{x - 3}{-3} = \frac{y + 5}{-1} = \frac{z - 2}{5}\)", r"\(\frac{x + 3}{3} = \frac{y - 5}{1} = \frac{z - 2}{-5}\)",
       r"\(\frac{x + 3}{-3} = \frac{y - 5}{-1} = \frac{z + 2}{5}\)", r"\(\frac{x - 3}{3} = \frac{y + 5}{1} = \frac{z - 2}{-5}\)"),
  ["B"],
  p(img(38, 15, (175, 645, 570, 925), "an ellipse representing the plane; the given line through A(1, 3, 4) and B(4, 4, -1) crosses the plane, and its image, a dashed line through B' and A', lies on the other side of the plane"),
    r"Given line is \(\frac{x - 1}{3} = \frac{y - 3}{1} = \frac{z - 4}{-5} = \lambda\)",
    r"by taking \(\lambda = 0\) and 1 we will have the points \(A(1, 3, 4)\) and \(B(4, 4, -1)\) on the line.",
    r"Image of A in the plane mirror \(2x - y + z + 3 = 0\) is",
    r"\(\frac{x - 1}{2} = \frac{y - 3}{-1} = \frac{z - 4}{1} = \frac{-2(2 - 3 + 4 + 3)}{4 + 1 + 1}\)",
    r"hence image of A is \(A'(-3, 5, 2)\)",
    r"similarly image of B is \(B'(0, 6, -3)\)",
    r"So the line joining \(A', B'\) is",
    r"\(\frac{x + 3}{3} = \frac{y - 5}{1} = \frac{z - 2}{-5}\)"))

q(39, "Application of Derivatives",
  p(r"If \(x = -1\) and \(x = 2\) are extreme points of \(f(x) = \alpha\log|x| + \beta x^2 + x\) then :"),
  opts(r"\(\alpha = 2, \beta = \frac{1}{2}\)", r"\(\alpha = -6, \beta = \frac{1}{2}\)", r"\(\alpha = -6, \beta = -\frac{1}{2}\)", r"\(\alpha = 2, \beta = -\frac{1}{2}\)"),
  ["D"],
  p(r"\(f(x) = \alpha\ln|x| + \beta x^2 + x\)",
    r"\(f'(x) = \frac{\alpha}{x} + 2\beta x + 1\)",
    r"at point of extreme \(f'(x) = 0\)",
    r"so \(f'(2) = 0\) \& \(f'(-1) = 0\)",
    r"\(\Rightarrow \frac{\alpha}{2} + 4\beta + 1 = 0\) \& \(-\alpha - 2\beta + 1 = 0\)",
    r"\(\Rightarrow \alpha + 8\beta + 2 = 0\) \& \(\alpha + 2\beta - 1 = 0\)",
    r"\(\Rightarrow \alpha + 8\beta = -2\) \(\ldots(1)\) \& \(\alpha + 2\beta = 1\) \(\ldots(2)\)",
    r"by solving equation (1) \& (2)",
    r"\(\beta = -\frac{1}{2}\) and \(\alpha = 2\)"))

q(40, "Complex Numbers and Quadratic Equations",
  p(r"If \(a \in R\) and the equation",
    r"\(-3(x - [x])^2 + 2(x - [x]) + a^2 = 0\) (where \([x]\) denotes the greatest integer \(\le x\)) has no integral solution, then all possible values of \(a\) lie in the interval :"),
  opts(r"\((-\infty, -2) \cup (2, \infty)\)", r"\((-1, 0) \cup (0, 1)\)", r"\((1, 2)\)", r"\((-2, -1)\)"),
  ["B"],
  p(r"\(-3(x - [x])^2 + 2(x - [x]) + a^2 = 0\)",
    r"\(\Rightarrow 3\{x\}^2 - 2\{x\} - a^2 = 0\)",
    r"let \(\{x\} = t\) \(\forall\ t \in (0, 1)\)",
    r"since \(x\) cannot be integer.",
    r"Let \(f(t) = 3t^2 - 2t - a^2\)",
    r"since equation has at least one solution in \((0, 1)\)",
    r"So, \(f(0)f(1) \lt 0\)",
    r"\(-a^2(1 - a^2) \lt 0\)",
    r"\(a^2(a^2 - 1) \lt 0\)",
    r"\(\Rightarrow -1 \lt a \lt 1\) and \(a \neq 0\)",
    r"\(\Rightarrow a \in (-1, 0) \cup (0, 1)\)"),
  note="The question says the equation has no integral solution, while the working takes the equation to have a solution in (0, 1) (non-integral); the answer key (option 2) agrees with the working.")

at(16)

q(41, "Conic Sections",
  p(r"Let \(C\) be the circle with centre at \((1, 1)\) and radius \(= 1\). If \(T\) is the circle centred at \((0, y)\), passing through origin and touching the circle \(C\) externally, then the radius of \(T\) is equal to"),
  opts(r"\(\frac{1}{4}\)", r"\(\frac{\sqrt{3}}{\sqrt{2}}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{1}{2}\)"),
  ["A"],
  p(img(41, 16, (175, 1065, 545, 1330), "coordinate axes with the circle C of centre C1(1, 1) and radius r1 = 1 touching the x-axis, and a small circle with centre C2(0, y) on the y-axis passing through the origin O(0, 0) and touching the larger circle; the line C1C2 is drawn"),
    r"\(C_2(0, y)\), \(r_2 = y = ?\)",
    r"\(\because\) Both circles touch each other externally then",
    r"\(C_1C_2 = (r_1 + r_2)\)",
    r"\(\Rightarrow \sqrt{(1 - 0)^2 + (1 - y)^2} = y + 1\)",
    r"\(\Rightarrow 1 + 1 + y^2 - 2y = y^2 + 1 + 2y\)",
    r"\(\Rightarrow 4y = 1\)",
    r"\(\Rightarrow y = \frac{1}{4} = r_2\)"))

q(42, "Binomial Theorem",
  p(r"If the coefficients of \(x^3\) and \(x^4\) in the expansion of \((1 + ax + bx^2)(1 - 2x)^{18}\) in powers of \(x\) are both zero, then \((a, b)\) is equal to :"),
  opts(r"\(\left(16, \frac{272}{3}\right)\)", r"\(\left(16, \frac{251}{3}\right)\)", r"\(\left(14, \frac{251}{3}\right)\)", r"\(\left(14, \frac{272}{3}\right)\)"),
  ["A"],
  p(r"\((1 + ax + bx^2)(1 - 2x)^{18}\)",
    r"coefficient of \(x^3\)",
    r"\(= -{}^{18}C_3(2)^3 + a\cdot{}^{18}C_2(2)^2 - b\cdot{}^{18}C_1(2) = 0\)",
    r"\(\Rightarrow -\frac{{}^{18}C_3}{{}^{18}C_2}\cdot 8 + 4a - b\cdot\frac{{}^{18}C_1}{{}^{18}C_2}(2) = 0\)",
    r"\(\Rightarrow -\left(\frac{16}{3}\right)\cdot 4 + 2a - b\cdot\frac{2}{17} = 0\)",
    r"\(\Rightarrow 51a - 3b = 544\) \(\ldots(1)\)",
    r"coefficient of \(x^4\)",
    r"\(= {}^{18}C_4(2)^4 - {}^{18}C_3(2)^3\cdot a + {}^{18}C_2(2)^2 b = 0\)",
    r"\(\Rightarrow \frac{{}^{18}C_4}{{}^{18}C_3}\cdot(2)^2 - (2)a + \frac{{}^{18}C_2}{{}^{18}C_3}\cdot b = 0\)",
    r"\(\Rightarrow 15 - 2a + \frac{3}{16}b = 0\)",
    r"\(\Rightarrow 32a - 3b = 240\) \(\ldots(2)\)",
    r"from equation (1) \& (2)",
    r"\(a = 16\)",
    r"\(b = \frac{272}{3}\)"))

at(17)

q(43, "Complex Numbers and Quadratic Equations",
  p(r"If \(z\) is a complex number such that \(|z| \ge 2\), then the minimum value of \(\left|z + \frac{1}{2}\right|\) :"),
  opts(r"is strictly greater than \(\frac{3}{2}\) but less than \(\frac{5}{2}\)", r"is equal to \(\frac{5}{2}\)", r"lies in the interval \((1, 2)\)", r"is strictly greater than \(\frac{5}{2}\)"),
  ["C"],
  p(r"\(|z| \ge 2\)",
    r"It represents exterior of a circle having radius 2 and centre \((0, 0)\)",
    r"\(\left|z + \frac{1}{2}\right|_{min} = \left|z - \left(-\frac{1}{2}\right)\right|_{min}\) = minimum distance between \(z\) and \(-\frac{1}{2}\) \(= AB = \frac{3}{2}\)",
    img(43, 17, (175, 1220, 425, 1390), "circle of radius 2 centred at the origin O on the real axis, with the region outside it hatched; the real axis is marked at -2, -1/2 and 2, with A at the left edge of the circle and B at -1/2, and AB is drawn thick along the axis"),
    r"lies between \((1, 2)\)"))

q(44, "Integrals",
  p(r"The integral \(\displaystyle\int\left(1 + x - \frac{1}{x}\right)e^{x + \frac{1}{x}}\,dx\) is equal to"),
  opts(r"\(-x\,e^{x + \frac{1}{x}} + c\)", r"\((x - 1)e^{x + \frac{1}{x}} + c\)", r"\(x\,e^{x + \frac{1}{x}} + c\)", r"\((x + 1)e^{x + \frac{1}{x}} + c\)"),
  ["C"],
  p(r"\(\displaystyle\int e^{x + \frac{1}{x}}\left(1 + x - \frac{1}{x}\right)dx\)",
    r"\(= \displaystyle\int e^{x + \frac{1}{x}}dx + \int\left(x - \frac{1}{x}\right)e^{x + \frac{1}{x}}dx\)",
    r"\(= \displaystyle\int e^{x + \frac{1}{x}}\cdot 1\,dx + \int\left(x - \frac{1}{x}\right)e^{x + \frac{1}{x}}dx\)",
    r"\(= xe^{x + \frac{1}{x}} - \displaystyle\int e^{x + \frac{1}{x}}\cdot x\left(1 - \frac{1}{x^2}\right)dx + \int\left(x - \frac{1}{x}\right)e^{x + \frac{1}{x}}dx + c\)",
    r"\(= xe^{x + \frac{1}{x}} - \displaystyle\int e^{x + \frac{1}{x}}\left(x - \frac{1}{x}\right)dx + \int e^{x + \frac{1}{x}}\left(x - \frac{1}{x}\right)dx + c\)",
    r"\(= xe^{x + \frac{1}{x}} + c\)"))

q(45, "Conic Sections",
  p(r"The slope of the line touching both the parabolas \(y^2 = 4x\) and \(x^2 = -32y\) is"),
  opts(r"\(\frac{2}{3}\)", r"\(\frac{1}{2}\)", r"\(\frac{3}{2}\)", r"\(\frac{1}{8}\)"),
  ["B"],
  p(r"Equation of tangent to the parabola \(y^2 = 4x\) is",
    r"\(y = mx + \frac{1}{m}\) \(\ldots\) (i)",
    r"Equation of tangent to the parabola \(x^2 = -32y\) is",
    r"\(y = mx + 8m^2\) \(\ldots\)(ii)",
    r"Comparing (i) \& (ii)",
    r"\(8m^2 = \frac{1}{m} \Rightarrow m^3 = \frac{1}{8} \Rightarrow m = \frac{1}{2}\)"))

at(18)

q(46, "Trigonometric Functions",
  p(r"Let \(f_k(x) = \frac{1}{k}(\sin^k x + \cos^k x)\) where \(x \in R\) and \(k \ge 1\). Then \(f_4(x) - f_6(x)\) equals :"),
  opts(r"\(\frac{1}{12}\)", r"\(\frac{1}{6}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{4}\)"),
  ["A"],
  p(r"\(f_4(x) - f_6(x)\)",
    r"\(= \frac{1}{4}(\sin^4 x + \cos^4 x) - \frac{1}{6}(\sin^6 x + \cos^6 x)\)",
    r"\(= \frac{1}{4}[(\sin^2 x + \cos^2 x)^2 - 2\sin^2 x\cos^2 x] - \frac{1}{6}[(\sin^2 x + \cos^2 x)^3 - 3\sin^2 x\cos^2 x(\sin^2 x + \cos^2 x)]\)",
    r"\(= \frac{1}{4}[1 - 2\sin^2 x\cos^2 x] - \frac{1}{6}[1 - 3\sin^2 x\cos^2 x]\)",
    r"\(= \frac{1}{4} - \frac{1}{6} = \frac{1}{12}\)"))

q(47, "Trigonometric Functions",
  p(r"A bird is sitting on the top of a vertical pole 20 m high and its elevation from a point O on the ground is \(45^\circ\). It flies off horizontally straight away from the point O. After one second, the elevation of the bird from O is reduced to \(30^\circ\). Then the speed (in m/s) of the bird is :"),
  opts(r"\(20(\sqrt{3} - 1)\)", r"\(40(\sqrt{2} - 1)\)", r"\(40(\sqrt{3} - \sqrt{2})\)", r"\(20\sqrt{2}\)"),
  ["A"],
  p(img(47, 19, (185, 260, 505, 475), "right triangle with O and the foot B of the pole 20 m apart on the ground, the bird at A on top of the pole (20 m high, OA = 20 root 2, angle 45 degrees at O); the bird flies horizontally a distance x to P, with Q below P on the ground and the angle POQ equal to 30 degrees"),
    r"\(\tan 30^\circ = \frac{20}{20 + x}\)",
    r"\(\frac{1}{\sqrt{3}} = \frac{20}{20 + x}\)",
    r"\(x = 20(\sqrt{3} - 1)\)",
    r"Velocity \(= \frac{x}{1}\) m/sec \(= 20(\sqrt{3} - 1)\) m/sec"))

at(19)

q(48, "Vector Algebra",
  p(r"If \(\left[\vec{a}\times\vec{b}\quad \vec{b}\times\vec{c}\quad \vec{c}\times\vec{a}\right] = \lambda\left[\vec{a}\ \vec{b}\ \vec{c}\right]^2\) then \(\lambda\) is equal to :"),
  opts(r"\(1\)", r"\(2\)", r"\(3\)", r"\(0\)"),
  ["A"],
  p(r"\(\left[\vec{a}\times\vec{b}\quad \vec{b}\times\vec{c}\quad \vec{c}\times\vec{a}\right]\)",
    r"Let \(\vec{a}\times\vec{b} = \vec{p}\), \(\vec{b}\times\vec{c} = \vec{q}\), \(\vec{c}\times\vec{a} = \vec{r}\)",
    r"\(\Rightarrow [\vec{p}\ \vec{q}\ \vec{r}] = \vec{p}\cdot(\vec{q}\times\vec{r})\)",
    r"\(= \vec{p}\cdot\{\vec{q}\times(\vec{c}\times\vec{a})\}\)",
    r"\(= \vec{p}\cdot\{\vec{c}(\vec{q}\cdot\vec{a}) - \vec{a}(\vec{q}\cdot\vec{c})\}\)",
    r"\(= (\vec{p}\cdot\vec{c})(\vec{q}\cdot\vec{a}) - (\vec{p}\cdot\vec{a})(\vec{q}\cdot\vec{c})\)",
    r"\(= \{(\vec{a}\times\vec{b})\cdot\vec{c}\}\{(\vec{b}\times\vec{c})\cdot\vec{a}\} - \{(\vec{a}\times\vec{b})\cdot\vec{a}\}\{(\vec{b}\times\vec{c})\cdot\vec{c}\}\)",
    r"\(= [\vec{a}\ \vec{b}\ \vec{c}]^2 \Rightarrow \lambda = 1\) \(\{\text{as } [\vec{a}\ \vec{b}\ \vec{a}] = 0\}\)"))

q(49, "Probability",
  p(r"Let \(A\) and \(B\) be two events such that \(P(\overline{A\cup B}) = \frac{1}{6}\), \(P(A\cap B) = \frac{1}{4}\) and \(P(\overline{A}) = \frac{1}{4}\), where \(\overline{A}\) stands for the complement of the event \(A\). Then the events \(A\) and \(B\) are :"),
  opts(r"independent and equally likely", r"mutually exclusive and independent", r"equally likely but not independent", r"independent but not equally likely"),
  ["D"],
  p(r"From given information",
    r"\(P(A\cup B) = \frac{5}{6}\)",
    r"\(P(A\cap B) = \frac{1}{4}\)",
    r"\(P(A) = \frac{3}{4}\)",
    r"Since \(P(A\cup B) = P(A) + P(B) - P(A\cap B)\)",
    r"\(\frac{5}{6} = \frac{3}{4} + P(B) - \frac{1}{4}\)",
    r"\(P(B) = \frac{5}{6} + \frac{1}{4} - \frac{3}{4} = \frac{10 + 3 - 9}{12} = \frac{4}{12} = \frac{1}{3}\)",
    r"\(P(A\cap B) = \frac{1}{4}\)",
    r"\(P(A).P(B) = \frac{3}{4}\cdot\frac{1}{3} = \frac{1}{4}\)",
    r"\(\Rightarrow P(A\cap B) = P(A)\times P(B)\)",
    r"\(P(A) \neq P(B)\)",
    r"\(\therefore\) Independent but not equally likely."))

at(20)

q(50, "Conic Sections",
  p(r"The locus of the foot of perpendicular drawn from the centre of the ellipse \(x^2 + 3y^2 = 6\) on any tangent to it is :"),
  opts(r"\((x^2 + y^2)^2 = 6x^2 - 2y^2\)", r"\((x^2 - y^2)^2 = 6x^2 + 2y^2\)", r"\((x^2 - y^2)^2 = 6x^2 - 2y^2\)", r"\((x^2 + y^2)^2 = 6x^2 + 2y^2\)"),
  ["D"],
  p(r"\(\frac{x^2}{6} + \frac{y^2}{2} = 1\) \(\ldots(1)\)",
    r"Point M is the foot of the perpendicular which is drawn from the centre of the ellipse on any tangent.",
    img(50, 20, (685, 175, 1010, 380), "ellipse centred at C(0, 0) with a tangent line touching it at P and meeting the y-axis at B and the x-axis at A; M(h, k) is the foot of the perpendicular from C to the tangent"),
    r"\(\because m_1 = \) slope of line \(CM = \frac{k}{h}\)",
    r"\(m_2 = \) slope of line \(PM = \frac{-1}{m_1} = \frac{-h}{k}\)",
    r"Equation of line PM is",
    r"\(y - k = \frac{-h}{k}(x - h)\)",
    r"\(y = \left(\frac{-h}{k}\right)x + \frac{h^2}{k} + k\) \(\ldots(2)\)",
    r"Now, line (2) touches the ellipse (1), then \(c^2 = a^2m_2^2 + b^2\)",
    r"\(\left(\frac{h^2 + k^2}{k}\right)^2 = 6\left(\frac{-h}{k}\right)^2 + 2\)",
    r"\(\because a^2 = 6, b^2 = 2\)",
    r"\(\therefore\) Locus of point M is \((x^2 + y^2)^2 = 6x^2 + 2y^2\)"))

q(51, "Continuity and Differentiability",
  p(r"If \(f\) and \(g\) are differentiable functions in \([0, 1]\) satisfying \(f(0) = 2 = g(1)\), \(g(0) = 0\) and \(f(1) = 6\), then for some \(c \in\ ]0, 1[\) :"),
  opts(r"\(f'(c) = 2g'(c)\)", r"\(2f'(c) = g'(c)\)", r"\(2f'(c) = 3g'(c)\)", r"\(f'(c) = g'(c)\)"),
  ["A"],
  p(r"Let \(f'(x) = k\,g'(x)\) \(\ldots(1)\)",
    r"Integrate it \(f(x) = k\,g(x) + c\) \(\ldots(2)\)",
    r"at \(x = 0\), \(f(0) = 2\) and \(g(0) = 0\)",
    r"from (2) \(f(0) = k\,g(0) + c\)",
    r"\(2 = 0 + c \Rightarrow c = 2\)",
    r"from (2) \(f(x) = k\,g(x) + 2\)",
    r"at \(x = 1\), \(f(1) = k\,g(1) + 2\)",
    r"\(6 = k\cdot 2 + 2 \Rightarrow 2k = 4\), \(k = 2\)",
    r"Now from equation (1), \(f'(x) = 2g'(x)\)",
    r"Correct answer is (1)",
    r"Note : This question can be solved by the application of LMVT.",
    r"Consider the function \(\phi(x) = f(x) - 2g(x)\), for \(x \in [0, 1]\)",
    r"since \(f\) and \(g\) are differentiable functions in \([0, 1]\), hence \(\phi(x)\) is also differentiable.",
    r"According to LMVT",
    r"\(\phi'(c) = \frac{\phi(1) - \phi(0)}{1 - 0}\)",
    r"\(f'(c) - 2g'(c) = \frac{(f(1) - 2g(1)) - (f(0) - 2g(0))}{1 - 0}\)",
    r"\(f'(c) - 2g'(c) = \frac{(6 - 2\times 2) - (2 - 0)}{1 - 0}\)",
    r"\(f'(c) - 2g'(c) = 0\)",
    r"\(f'(c) = 2g'(c)\)"))

at(21)

q(52, "Sequences and Series",
  p(r"Three positive numbers form an increasing G.P. If the middle term in this G.P. is doubled, the new numbers are in A.P. Then the common ratio of the G.P. is :"),
  opts(r"\(2 + \sqrt{3}\)", r"\(\sqrt{2} + \sqrt{3}\)", r"\(3 + \sqrt{2}\)", r"\(2 - \sqrt{3}\)"),
  ["A"],
  p(r"Let the three numbers are \(a, ar, ar^2\) are in G.P. where \(a > 0\) and \(r > 1\)",
    r"(\(\because\) no.'s are positive and in increasing G.P.)",
    r"Now \(a, 2ar, ar^2\) are in A.P. (given)",
    r"So \(4ar = a + ar^2\)",
    r"\(\Rightarrow r^2 - 4r + 1 = 0\)",
    r"\(\Rightarrow r = \frac{4 \pm \sqrt{12}}{2}\)",
    r"\(\Rightarrow r = 2 \pm \sqrt{3}\)",
    r"Since \(r > 1\)",
    r"So \(r = 2 + \sqrt{3}\)"))

q(53, "Continuity and Differentiability",
  p(r"If \(g\) is the inverse of a function \(f\) and \(f'(x) = \frac{1}{1 + x^5}\), then \(g'(x)\) is equal to :"),
  opts(r"\(1 + \{g(x)\}^5\)", r"\(1 + x^5\)", r"\(5x^4\)", r"\(\frac{1}{1 + \{g(x)\}^5}\)"),
  ["A"],
  p(r"\(g(x) = f^{-1}(x)\)",
    r"\(f\{g(x)\} = x\)",
    r"\(f'\{g(x)\}\,g'(x) = 1\)",
    r"\(g'(x) = \frac{1}{f'\{g(x)\}}\)",
    r"as \(f'(x) = \frac{1}{1 + x^5}\)",
    r"So \(g'(x) = 1 + \{g(x)\}^5\)"))

at(22)

q(54, "Straight Lines",
  p(r"Let \(a, b, c\) and \(d\) be non-zero numbers. If the point of intersection of the lines \(4ax + 2ay + c = 0\) and \(5bx + 2by + d = 0\) lies in the fourth quadrant and is equidistant from the two axes then :"),
  opts(r"\(3bc + 2ad = 0\)", r"\(2bc - 3ad = 0\)", r"\(2bc + 3ad = 0\)", r"\(3bc - 2ad = 0\)"),
  ["D"],
  p(r"\(4ax + 2ay + c = 0\)",
    r"\(5bx + 2by + d = 0\)",
    r"Point of intersection of these lines is",
    r"\((x, y) \equiv \left(\frac{2(ad - bc)}{-2ab}, \frac{5bc - 4ad}{-2ab}\right)\)",
    r"Since point lies in \(4^{th}\) quadrant and also equidistant from both the axes. So \(x = -y\)",
    r"\(\frac{ad - bc}{-ab} = \frac{5bc - 4ad}{2ab}\)",
    r"\(\Rightarrow 2ad - 2bc = -5bc + 4ad\)",
    r"\(\Rightarrow 3bc - 2ad = 0\)"))

q(55, "Determinants",
  p(r"If \(\alpha, \beta \neq 0\), and \(f(n) = \alpha^n + \beta^n\) and",
    r"\(\begin{vmatrix} 3 & 1 + f(1) & 1 + f(2) \\ 1 + f(1) & 1 + f(2) & 1 + f(3) \\ 1 + f(2) & 1 + f(3) & 1 + f(4) \end{vmatrix} = K(1 - \alpha)^2(1 - \beta)^2(\alpha - \beta)^2\), then \(K\) is equal to -"),
  opts(r"\(-1\)", r"\(\alpha\beta\)", r"\(\frac{1}{\alpha\beta}\)", r"\(1\)"),
  ["D"],
  p(r"\(f(n) = \alpha^n + \beta^n\)",
    r"\(\begin{vmatrix} 3 & 1 + \alpha + \beta & 1 + \alpha^2 + \beta^2 \\ 1 + \alpha + \beta & 1 + \alpha^2 + \beta^2 & 1 + \alpha^3 + \beta^3 \\ 1 + \alpha^2 + \beta^2 & 1 + \alpha^3 + \beta^3 & 1 + \alpha^4 + \beta^4 \end{vmatrix} = K(1 - \alpha)^2(1 - \beta)^2(\alpha - \beta)^2\)",
    r"\(\begin{vmatrix} 1 & 1 & 1 \\ 1 & \alpha & \beta \\ 1 & \alpha^2 & \beta^2 \end{vmatrix}\cdot\begin{vmatrix} 1 & 1 & 1 \\ 1 & \alpha & \alpha^2 \\ 1 & \beta & \beta^2 \end{vmatrix} = K(1 - \alpha)^2(1 - \beta)^2(\alpha - \beta)^2\)",
    r"\(\begin{vmatrix} 0 & 0 & 1 \\ 1 - \alpha & \alpha - \beta & \beta \\ 1 - \alpha^2 & \alpha^2 - \beta^2 & \beta^2 \end{vmatrix}^2 = K(1 - \alpha)^2(1 - \beta)^2(\alpha - \beta)^2\)",
    r"\((1 - \alpha)^2(\alpha - \beta)^2\begin{vmatrix} 1 & 1 \\ 1 + \alpha & \alpha + \beta \end{vmatrix}^2 = K(1 - \alpha)^2(1 - \beta)^2(\alpha - \beta)^2\)",
    r"\((\beta - 1)^2 = K(1 - \beta)^2 \Rightarrow K = 1\)"))

q(56, "Integrals",
  p(r"The integral",
    r"\(\displaystyle\int_0^\pi\sqrt{1 + 4\sin^2\frac{x}{2} - 4\sin\frac{x}{2}}\,dx\) equals :"),
  opts(r"\(4\sqrt{3} - 4 - \frac{\pi}{3}\)", r"\(\pi - 4\)", r"\(\frac{2\pi}{3} - 4 - 4\sqrt{3}\)", r"\(4\sqrt{3} - 4\)"),
  ["A"],
  p(r"\(I = \displaystyle\int_0^\pi\sqrt{1 + 4\sin^2\frac{x}{2} - 4\sin\frac{x}{2}}\,dx\)",
    r"\(= \displaystyle\int_0^\pi\sqrt{\left(2\sin\frac{x}{2} - 1\right)^2}\,dx = \int_0^\pi\left|2\sin\frac{x}{2} - 1\right|dx\)",
    r"Let \(\frac{x}{2} = t\)",
    r"\(\therefore dx = 2\,dt\)",
    r"So \(I = 2\displaystyle\int_0^{\pi/2}|2\sin t - 1|\,dt\)",
    r"\(= 2\left[\displaystyle\int_0^{\pi/6}(1 - 2\sin t)\,dt + \int_{\pi/6}^{\pi/2}(2\sin t - 1)\,dt\right]\)",
    r"\(= 2\left[(t + 2\cos t)_0^{\pi/6} + (-2\cos t - t)_{\pi/6}^{\pi/2}\right]\)",
    r"\(= 2\left[\frac{\pi}{6} + \sqrt{3} - 0 - 2 + 0 - \frac{\pi}{2} + \sqrt{3} + \frac{\pi}{6}\right]\)",
    r"\(= 2\left[2\sqrt{3} - 2 - \frac{\pi}{6}\right]\)",
    r"\(= 4\sqrt{3} - 4 - \frac{\pi}{3}\)"))

q(57, "Sequences and Series",
  p(r"If \((10)^9 + 2(11)^1(10)^8 + 3(11)^2(10)^7 + \ldots + 10(11)^9 = k(10)^9\), then \(k\) is equal to :"),
  opts(r"\(110\)", r"\(\frac{121}{10}\)", r"\(\frac{441}{100}\)", r"\(100\)"),
  ["D"],
  p(r"\(S = 10^9 + 2(11)(10)^8 + 3(11)^2(10)^7 + \ldots + 10(11)^9\)",
    r"\(\frac{11}{10}S = (11)(10)^8 + 2(11)^2(10)^7 + \ldots + 9(11)^9 + (11)^{10}\)",
    r"Subtracting,",
    r"\(-\frac{S}{10} = \left[10^9 + (11)(10)^8 + (11)^2(10)^7 + \ldots + (11)^9\right] - (11)^{10}\)",
    r"G.P. (10 terms)",
    r"\(-\frac{S}{10} = \frac{10^9\left[1 - \left(\frac{11}{10}\right)^{10}\right]}{1 - \frac{11}{10}} - (11)^{10}\)",
    r"\(-\frac{S}{10} = \left[-(10)^{10} + (11)^{10}\right] - (11)^{10}\)",
    r"\(S = 10^{11} = k\cdot 10^9\)",
    r"\(\Rightarrow k = 100\)"))

at(23)

q(58, "Three Dimensional Geometry",
  p(r"The angle between the lines whose direction cosines satisfy the equations \(\ell + m + n = 0\) and \(\ell^2 = m^2 + n^2\) is -"),
  opts(r"\(\frac{\pi}{2}\)", r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{6}\)"),
  ["B"],
  p(r"Given",
    r"\(\ell + m + n = 0\) \(\ldots(1)\)",
    r"\(\ell^2 = m^2 + n^2\) \(\ldots(2)\)",
    r"Using (1) in (2), we get \((m + n)^2 = m^2 + n^2\)",
    r"\(2mn = 0 \Rightarrow mn = 0\)",
    r"If \(m = 0\), \(\ell + n = 0 \Rightarrow \ell = -n\); DR's be \(\langle 1, 0, -1\rangle\)",
    r"Again if \(n = 0\), \(\ell + m = 0 \Rightarrow \ell = -m\); DR's be \(\langle 1, -1, 0\rangle\)",
    r"Required angle, \(\cos\theta = \frac{1}{2}\)",
    r"\(\theta = \frac{\pi}{3}\)"))

q(59, "Statistics",
  p(r"The variance of first 50 even natural numbers is:"),
  opts(r"\(\frac{437}{4}\)", r"\(\frac{833}{4}\)", r"\(833\)", r"\(437\)"),
  ["C"],
  p(r"\(\bar{x} = \frac{2 + 4 + 6 + \ldots + 100}{50} = \frac{2\times 50\times 51}{2\times 50} = 51\)",
    r"\(\sigma^2 = \frac{1}{n}\sum x_i^2 - (\bar{x})^2\)",
    r"\(\sigma^2 = \frac{1}{50}(2^2 + 4^2 + 6^2 + \ldots + 100^2) - (51)^2\)",
    r"\(\sigma^2 = \frac{1}{50}\times 4(1^2 + 2^2 + \ldots + 50^2) - (51)^2\)",
    r"\(\sigma^2 = \frac{1}{50}\times 4\times\frac{50\times 51\times 101}{6} - (51)^2\)",
    r"\(\sigma^2 = 17\times 202 - 2601\)",
    r"\(= 833\)"))

at(24)

q(60, "Sets",
  p(r"If \(X = \{4^n - 3n - 1 : n \in N\}\) and \(Y = \{9(n - 1) : n \in N\}\), where \(N\) is the set of natural numbers, then \(X \cup Y\) is equal to :"),
  opts(r"\(Y\)", r"\(N\)", r"\(Y - X\)", r"\(X\)"),
  ["A"],
  p(r"\(X = \{4^n - 3n - 1 : n \in N\}\)",
    r"\(X = \{(1 + 3)^n - 3n - 1 : n \in N\}\)",
    r"\(X = \{(1 + 3n + {}^nC_2(3)^2 + {}^nC_3(3)^3 + \ldots) - 3n - 1 : n \in N\}\)",
    r"\(X = \{9.k : k \text{ is some natural no.}\}\)",
    r"\(X\) is set of multiple of 9 (but not all)",
    r"\(Y = \{9(n - 1) : n \in N\}\)",
    r"\(Y = \{0, 9, 18, \ldots\}\)",
    r"\(Y\) is set of whole no. multiple of 9",
    r"\(\Rightarrow X\cup Y = Y\) (\(\because X\) is subset of \(Y\))"))

paper.save()
