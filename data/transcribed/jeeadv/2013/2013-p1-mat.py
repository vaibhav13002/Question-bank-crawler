"""JEE Advanced 2013 Paper 1, Maths (Q41 - Q60 as printed), from the official paper with answers printed under each question; solutions from Resonance's whole-paper solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-p1-mat")
q, img, at = paper.q, paper.img, paper.at

at(28)

q(41, "Complex Numbers and Quadratic Equations",
  p(r"Let complex numbers \(\alpha\) and \(\frac{1}{\bar{\alpha}}\) lie on circles \((x - x_0)^2 + (y - y_0)^2 = r^2\) and \((x - x_0)^2 + (y - y_0)^2 = 4r^2\), respectively. If \(z_0 = x_0 + iy_0\) satisfies the equation \(2|z_0|^2 = r^2 + 2\), then \(|\alpha| =\)"),
  opts(r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{\sqrt{7}}\)", r"\(\frac{1}{3}\)"),
  ["C"],
  p(r"\(|z - z_0| = r\)",
    r"\(|z - z_0| = 2r\)",
    r"\(|\alpha - z_0| = r\)",
    r"\(\left|\frac{1}{\bar{\alpha}} - z_0\right| = 2r \qquad \alpha\bar{\alpha} = |\alpha|^2\)",
    r"\(\left|\frac{\alpha}{|\alpha|^2} - z_0\right| = 2r\)",
    r"\((\alpha - z_0)(\bar{\alpha} - \bar{z}_0) = r^2 \Rightarrow |\alpha|^2 - z_0\bar{\alpha} - \alpha\bar{z}_0 + |z_0|^2 = r^2\)",
    r"\(\left(\frac{\alpha}{|\alpha|^2} - z_0\right)\left(\frac{\bar{\alpha}}{|\alpha|^2} - \bar{z}_0\right) = 4r^2 \Rightarrow \frac{|\alpha|^2}{|\alpha|^4} - \frac{z_0\bar{\alpha}}{|\alpha|^2} - \frac{\bar{z}_0\alpha}{|\alpha|^2} + |z_0|^2 = 4r^2\)",
    r"\(1 - z_0\bar{\alpha} - \bar{z}_0\alpha + |z_0|^2|\alpha|^2 = 4r^2|\alpha|^2\)",
    r"\(\Rightarrow (|\alpha|^2 - 1) + |z_0|^2(1 - |\alpha|^2) = r^2(1 - 4|\alpha|^2)\)",
    r"\((|\alpha|^2 - 1)\left(1 - \frac{r^2 + 2}{2}\right) = r^2(1 - 4|\alpha|^2)\)",
    r"\((|\alpha|^2 - 1)\left(\frac{-r^2}{2}\right) = r^2(1 - 4|\alpha|^2)\)",
    r"\(|\alpha|^2 - 1 = -2 + 8|\alpha|^2\)",
    r"\(1 = 7|\alpha|^2 \Rightarrow |\alpha| = \frac{1}{\sqrt{7}}\)"))

at(29)

q(42, "Probability",
  p(r"Four persons independently solve a certain problem correctly with probabilities \(\frac{1}{2}, \frac{3}{4}, \frac{1}{4}, \frac{1}{8}\). Then the probability that the problem is solved correctly by at least one of them is"),
  opts(r"\(\frac{235}{256}\)", r"\(\frac{21}{256}\)", r"\(\frac{3}{256}\)", r"\(\frac{253}{256}\)"),
  ["A"],
  p(r"P(problem solved by at least one) = 1 &minus; P(problem is not solved by all)",
    r"\(= 1 - P(\bar{A})P(\bar{B})P(\bar{C})P(\bar{D})\)",
    r"\(= 1 - \left(\frac{1}{2}\right)\left(\frac{1}{4}\right)\left(\frac{3}{4}\right)\left(\frac{7}{8}\right) = 1 - \frac{21}{256} = \frac{235}{256}\)"))

at(30)

q(43, "Integrals",
  p(r"Let \(f: \left[\frac{1}{2}, 1\right] \rightarrow \mathbb{R}\) (the set of all real numbers) be a positive, non-constant and differentiable function such that \(f'(x) \lt 2f(x)\) and \(f\left(\frac{1}{2}\right) = 1\). Then the value of \(\displaystyle\int_{1/2}^{1} f(x)\,dx\) lies in the interval"),
  opts(r"\((2e - 1, 2e)\)", r"\((e - 1, 2e - 1)\)", r"\(\left(\frac{e - 1}{2}, e - 1\right)\)", r"\(\left(0, \frac{e - 1}{2}\right)\)"),
  ["D"],
  p(r"\(f'(x) - 2f(x) \lt 0\)",
    r"\(\frac{d}{dx}\left(e^{-2x}f(x)\right) \lt 0\)",
    r"\(\Rightarrow e^{-2x}f(x)\) is decreasing",
    r"\(\Rightarrow x \gt \frac{1}{2}\)",
    r"\(e^{-2x}f(x) \lt \frac{1}{e}\)",
    r"\(\Rightarrow f(x) \lt e^{2x - 1}\)",
    r"\(\Rightarrow 0 \lt \displaystyle\int_{1/2}^{1} f(x)\,dx \lt \displaystyle\int_{1/2}^{1} e^{2x-1}\,dx \Rightarrow 0 \lt \displaystyle\int_{1/2}^{1} f(x)\,dx \lt \frac{e - 1}{2}\)"))

q(44, "Application of Derivatives",
  p(r"The number of points in \((-\infty, \infty)\), for which \(x^2 - x\sin x - \cos x = 0\), is"),
  opts("6", "4", "2", "0"),
  ["C"],
  p(r"\(x^2 = x\sin x + \cos x\)",
    r"\(f(x) = x^2\)",
    r"\(g(x) = x\sin x + \cos x\)",
    r"\(g'(x) = \sin x + x\cos x - \sin x\)",
    r"\(g'(x) = x\cos x\)",
    img(44, 34, (130, 120, 590, 470), "graphs of y = x squared and y = x sin x + cos x, which meet at two points, one on each side of the y-axis", src="sol"),
    "Only two solutions."))

at(31)

q(45, "Application of Integrals",
  p(r"The area enclosed by the curves \(y = \sin x + \cos x\) and \(y = |\cos x - \sin x|\) over the interval \(\left[0, \frac{\pi}{2}\right]\) is"),
  opts(r"\(4(\sqrt{2} - 1)\)", r"\(2\sqrt{2}(\sqrt{2} - 1)\)", r"\(2(\sqrt{2} + 1)\)", r"\(2\sqrt{2}(\sqrt{2} + 1)\)"),
  ["B"],
  p(r"Given \(y = \sin x + \cos x,\ x \in [0, \pi/2]\)",
    r"\(\frac{dy}{dx} = \cos x - \sin x\)",
    r"\(y = |\cos x - \sin x| = \begin{cases} \cos x - \sin x & x \in [0, \pi/4] \\ \sin x - \cos x & x \in [\pi/4, \pi/2] \end{cases}\)",
    r"required area \(= \displaystyle\int_0^{\pi/4} \left|(\sin x + \cos x) - (\cos x - \sin x)\right|dx + \int_{\pi/4}^{\pi/2} |2\cos x|\,dx\)",
    r"\(= \displaystyle\int_0^{\pi/4} |2\sin x|\,dx + \int_{\pi/4}^{\pi/2} |2\cos x|\,dx\)",
    r"\(= 2\left(-\cos x\right)_0^{\pi/4} + 2\left(\sin x\right)_{\pi/4}^{\pi/2}\)",
    r"\(= 2\left[-\frac{1}{\sqrt{2}} + 1 + 1 - \frac{1}{\sqrt{2}}\right]\)",
    r"\(= 2\left(2 - \frac{2}{\sqrt{2}}\right) = 2(2 - \sqrt{2}) = 4 - 2\sqrt{2} = 2\sqrt{2}(\sqrt{2} - 1)\)",
    img(45, 32, (430, 90, 1010, 280), "the curves y = root 2 sin(x + pi/4) and y = root 2 |cos(x + pi/4)| on 0 to pi/2, with the lens-shaped region between them shaded", src="sol")))

q(46, "Differential Equations",
  p(r"A curve passes through the point \(\left(1, \frac{\pi}{6}\right)\). Let the slope of the curve at each point \((x, y)\) be \(\frac{y}{x} + \sec\left(\frac{y}{x}\right),\ x \gt 0\). Then the equation of the curve is"),
  opts(r"\(\sin\left(\frac{y}{x}\right) = \log x + \frac{1}{2}\)",
       r"\(\operatorname{cosec}\left(\frac{y}{x}\right) = \log x + 2\)",
       r"\(\sec\left(\frac{2y}{x}\right) = \log x + 2\)",
       r"\(\cos\left(\frac{2y}{x}\right) = \log x + \frac{1}{2}\)"),
  ["A"],
  p(r"Given slope at \((x, y)\) is \(\frac{dy}{dx} = \frac{y}{x} + \sec(y/x)\)",
    r"let \(\frac{y}{x} = t \Rightarrow y = xt \Rightarrow \frac{dy}{dx} = t + x\frac{dt}{dx}\)",
    r"\(t + x\frac{dt}{dx} = t + \sec t\)",
    r"\(\int \cos t\,dt = \int \frac{1}{x}\,dx\)",
    r"\(\sin t = \ln x + c\)",
    r"\(\sin(y/x) = \ln x + c\)",
    r"This curve passes through \((1, \pi/6)\)",
    r"\(\sin(\pi/6) = \ln(1) + c \Rightarrow c = 1/2\)",
    r"\(\sin(y/x) = \ln x + 1/2\)"))

at(32)

q(47, "Inverse Trigonometric Functions",
  p(r"The value of \(\cot\left(\displaystyle\sum_{n=1}^{23} \cot^{-1}\left(1 + \sum_{k=1}^{n} 2k\right)\right)\) is"),
  opts(r"\(\frac{23}{25}\)", r"\(\frac{25}{23}\)", r"\(\frac{23}{24}\)", r"\(\frac{24}{23}\)"),
  ["B"],
  p(r"\(\cot\displaystyle\sum_{n=1}^{23} \cot^{-1}(1 + 2 + 4 + 6 + \ldots + 2n)\)",
    r"\(\cot\sum \cot^{-1}(1 + n(n + 1))\)",
    r"\(\cot\sum \tan^{-1}\frac{(n + 1) - n}{1 + n(n + 1)}\)",
    r"\(\cot\displaystyle\sum_{n=1}^{23}\left(\tan^{-1}(n + 1) - \tan^{-1}n\right)\)",
    r"\(\cot(\tan^{-1}24 - \tan^{-1}1)\)",
    r"\(\cot\left(\tan^{-1}\frac{24 - 1}{1 + 24}\right)\)",
    r"\(\cot\left(\cot^{-1}\frac{25}{23}\right) = \frac{25}{23}\)"))

q(48, "Straight Lines",
  p(r"For \(a \gt b \gt c \gt 0\), the distance between \((1, 1)\) and the point of intersection of the lines \(ax + by + c = 0\) and \(bx + ay + c = 0\) is less than \(2\sqrt{2}\). Then"),
  opts(r"\(a + b - c \gt 0\)", r"\(a - b + c \lt 0\)", r"\(a - b + c \gt 0\)", r"\(a + b - c \lt 0\)"),
  ["A", "C"],
  p(r"As \(a \gt b \gt c \gt 0 \Rightarrow a - c \gt 0\) and \(b \gt 0 \Rightarrow a + b - c \gt 0 \Rightarrow\) option (A) is correct",
    r"Further \(a \gt b\) and \(c \gt 0 \Rightarrow a - b \gt 0\) and \(c \gt 0 \Rightarrow a - b + c \gt 0 \Rightarrow\) option (C) is correct",
    "Aliter",
    r"\((a - b)x + (b - a)y = 0 \Rightarrow x = y\)",
    r"\(\Rightarrow\) Point of intersection \(\left(\frac{-c}{a + b}, \frac{-c}{a + b}\right)\)",
    r"Now \(\sqrt{\left(1 + \frac{c}{a + b}\right)^2 + \left(1 + \frac{c}{a + b}\right)^2} \lt 2\sqrt{2}\)",
    r"\(\Rightarrow \sqrt{2}\left(\frac{a + b + c}{a + b}\right) \lt 2\sqrt{2}\)",
    r"\(\Rightarrow a + b - c \gt 0\)"),
  note="The official answer is printed as 'A or C or AC': both (A) and (C) are accepted for this single-correct question. Resonance's answer: A or C or Bonus.")

at(33)

q(49, "Three Dimensional Geometry",
  p(r"Perpendiculars are drawn from points on the line \(\frac{x + 2}{2} = \frac{y + 1}{-1} = \frac{z}{3}\) to the plane \(x + y + z = 3\). The feet of perpendiculars lie on the line"),
  opts(r"\(\frac{x}{5} = \frac{y - 1}{8} = \frac{z - 2}{-13}\)",
       r"\(\frac{x}{2} = \frac{y - 1}{3} = \frac{z - 2}{-5}\)",
       r"\(\frac{x}{4} = \frac{y - 1}{3} = \frac{z - 2}{-7}\)",
       r"\(\frac{x}{2} = \frac{y - 1}{-7} = \frac{z - 2}{5}\)"),
  ["D"],
  p(r"Any point on line \(\frac{x + 2}{2} = \frac{y + 1}{-1} = \frac{z}{3} = \lambda\)",
    r"Let any two points on this line be \(A(-2, -1, 0),\ B(0, -2, 3)\) (put \(\lambda = 0, 1\))",
    r"Let foot of perpendicular from \(A(-2, -1, 0)\) on the plane be \((\alpha, \beta, \gamma)\)",
    r"\(\Rightarrow \frac{\alpha + 2}{1} = \frac{\beta + 1}{1} = \frac{\gamma - 0}{1} = \mu\) (say)",
    r"Also, \(\alpha + \beta + \gamma = 3\)",
    r"\(\Rightarrow \mu - 2 + \mu - 1 + \mu = 3 \Rightarrow \mu = 2\)",
    r"\(\Rightarrow M(0, 1, 2)\)",
    r"Similarly foot of perpendicular from \(B(0, -2, 3)\) on the plane is \(N\left(\frac{2}{3}, \frac{-4}{3}, \frac{11}{3}\right)\)",
    r"So, equation of \(MN\) is \(\frac{x - 0}{2/3} = \frac{y - 1}{-7/3} = \frac{z - 2}{5/3}\)."))

q(50, "Vector Algebra",
  p(r"Let \(\overrightarrow{PR} = 3\hat{i} + \hat{j} - 2\hat{k}\) and \(\overrightarrow{SQ} = \hat{i} - 3\hat{j} - 4\hat{k}\) determine diagonals of a parallelogram \(PQRS\) and \(\overrightarrow{PT} = \hat{i} + 2\hat{j} + 3\hat{k}\) be another vector. Then the volume of the parallelepiped determined by the vectors \(\overrightarrow{PT}\), \(\overrightarrow{PQ}\) and \(\overrightarrow{PS}\) is"),
  opts("5", "20", "10", "30"),
  ["C"],
  p(r"\(\overrightarrow{PR} = \overrightarrow{PQ} + \overrightarrow{PS}\)",
    r"\(\overrightarrow{SQ} = \overrightarrow{PQ} - \overrightarrow{PS}\)",
    r"\(\overrightarrow{PS} = \frac{\overrightarrow{PR} - \overrightarrow{SQ}}{2}\)",
    r"\(\overrightarrow{PQ} = \frac{\overrightarrow{PR} + \overrightarrow{SQ}}{2}\)",
    r"\(V = \left|\left[\overrightarrow{PQ}\ \overrightarrow{PS}\ \overrightarrow{PT}\right]\right|\)",
    r"\(V = \frac{1}{4}\left|\left[\overrightarrow{PR} + \overrightarrow{SQ},\ \overrightarrow{PR} - \overrightarrow{SQ},\ \overrightarrow{PT}\right]\right|\)",
    r"\(V = \frac{1}{2}\left|\left[\overrightarrow{PR},\ \overrightarrow{SQ},\ \overrightarrow{PT}\right]\right|\)",
    r"\(\frac{1}{2}\begin{vmatrix} 3 & 1 & -2 \\ 1 & -3 & -4 \\ 1 & 2 & 3 \end{vmatrix} = \frac{1}{2}(-3 - 7 - 10) = 10\)"))

at(34)

q(51, "Sequences and Series",
  p(r"Let \(S_n = \displaystyle\sum_{k=1}^{4n} (-1)^{\frac{k(k+1)}{2}} k^2\). Then \(S_n\) can take value(s)"),
  opts("1056", "1088", "1120", "1332"),
  ["A", "D"],
  p(r"\(S_n = \displaystyle\sum_{k=1}^{4n} (-1)^{\frac{k(k+1)}{2}} k^2\)",
    r"\(= -1^2 - 2^2 + 3^2 + 4^2 - 5^2 - 6^2 + 7^2 + 8^2 + \ldots\)",
    r"\(= (3^2 - 1) + (4^2 - 2^2) + (7^2 - 5^2) + (8^2 - 6^2) + \ldots\)",
    r"\(= 2[\underbrace{4 + 6 + 12 + 14 + 20 + 22 + \ldots}_{2n\ \text{terms}}]\)",
    r"\(= 2[(4 + 12 + 20 + \ldots) + (6 + 14 + 22 + \ldots)]\) (\(n\) terms each)",
    r"\(= 2\left[\frac{n}{2}(4 \times 2 + (n - 1)8) + \frac{n}{2}(2 \times 6 + (n - 1)8)\right]\)",
    r"\(= 2[n(4 + 4n - 4) + n(6 + 4n - 4)]\)",
    r"\(= 2(4n^2 + (4n + 2)n)\)",
    r"\(= 2(8n^2 + 2n)\)",
    r"\(= 4n(4n + 1)\)",
    r"(A) \(1056 = 32 \times 33\), \(n = 8\)",
    r"(B) \(1088 = 32 \times 34\)",
    r"(C) \(1120 = 32 \times 35\)",
    r"(D) \(1332 = 36 \times 37\), \(n = 9\)"),
  multi=True)

at(35)

q(52, "Matrices",
  p(r"For \(3 \times 3\) matrices \(M\) and \(N\), which of the following statement(s) is (are) <b>NOT</b> correct?"),
  opts(r"\(N^TMN\) is symmetric or skew symmetric, according as \(M\) is symmetric or skew symmetric",
       r"\(MN - NM\) is skew symmetric for all symmetric matrices \(M\) and \(N\)",
       r"\(MN\) is symmetric for all symmetric matrices \(M\) and \(N\)",
       r"\((\operatorname{adj} M)(\operatorname{adj} N) = \operatorname{adj}(MN)\) for all invertible matrices \(M\) and \(N\)"),
  ["C", "D"],
  p(r"(A) \((N^TMN)^T = N^TM^TN\) is symmetric if \(M\) is symmetric and skew-symmetric if \(M\) is skew-symmetric.",
    r"(B) \((MN - NM)^T = (MN)^T - (NM)^T = NM - MN = -(MN - NM)\), skew symmetric",
    r"(C) \((MN)^T = N^TM^T = NM \neq MN\), hence NOT correct",
    r"(D) standard result is \(\operatorname{adj}(MN) = (\operatorname{adj} N)(\operatorname{adj} M) \neq (\operatorname{adj} M)(\operatorname{adj} N)\)"),
  multi=True)

at(36)

q(53, "Application of Derivatives",
  p(r"Let \(f(x) = x\sin\pi x,\ x \gt 0\). Then for all natural numbers \(n\), \(f'(x)\) vanishes at"),
  opts(r"a unique point in the interval \(\left(n, n + \frac{1}{2}\right)\)",
       r"a unique point in the interval \(\left(n + \frac{1}{2}, n + 1\right)\)",
       r"a unique point in the interval \((n, n + 1)\)",
       r"two points in the interval \((n, n + 1)\)"),
  ["B", "C"],
  p(r"\(f(x) = x\sin\pi x,\ x \gt 0\)",
    r"\(f'(x) = \sin\pi x + \pi x\cos\pi x = 0\)",
    r"\(\tan\pi x = -\pi x\)",
    img(53, 39, (210, 520, 1050, 800), "graphs of y = tan(pi x) and the line y = -pi x, which meet once in each interval (n + 1/2, n + 1)", src="sol")),
  multi=True)

at(37)

q(54, "Application of Derivatives",
  p(r"A rectangular sheet of fixed perimeter with sides having their lengths in the ratio 8 : 15 is converted into an open rectangular box by folding after removing squares of equal area from all four corners. If the total area of removed squares is 100, the resulting box has maximum volume. Then the lengths of the sides of the rectangular sheet are"),
  opts("24", "32", "45", "60"),
  ["A", "C"],
  p(img(54, 34, (128, 1122, 418, 1332), "a rectangular sheet with a square of side a removed at each of its four corners", src="sol"),
    r"Let \(\ell = 8x,\ b = 15x\)",
    r"\(\therefore\) Volume \(= (8x - 2a)(15x - 2a)(a) = 4a^3 - 46a^2x + 120ax^2\)",
    r"\(\frac{dV}{da} = 6a^2 - 46ax + 60x^2\)",
    r"\(\left(\frac{dV}{da}\right)_{\text{at } a=5} = 0\)",
    r"\(\therefore x = 3\) and \(\frac{5}{6}\)",
    r"\(\frac{d^2V}{da^2} = 6a - 23x\)",
    r"\(\left(\frac{d^2V}{da^2}\right)_{\text{at } a=5,\ x=3} \lt 0\), so at \(x = 3\) gives maxima",
    r"\(\left(\frac{d^2V}{da^2}\right)_{\text{at } a=5,\ x=5/6} \gt 0\), so at \(x = \frac{5}{6}\) gives minima.",
    r"\(\frac{dV}{da} = 0\) when \(a = 5\) given (\(\because 4a^2 = 100\) given for maximum volume)",
    r"at \(a = 5\), by \(\frac{dV}{da} = 0 \Rightarrow 6x^2 - 23x + 15 = 0\)",
    r"\(x = 3\) or \(5/6\)",
    r"So \(x = 3\) (for max volume): \(8x = 24,\ 15x = 45\)"),
  multi=True)

q(55, "Three Dimensional Geometry",
  p(r"A line \(l\) passing through the origin is perpendicular to the lines",
    r"\(l_1: (3 + t)\hat{i} + (-1 + 2t)\hat{j} + (4 + 2t)\hat{k},\ -\infty \lt t \lt \infty\)",
    r"\(l_2: (3 + 2s)\hat{i} + (3 + 2s)\hat{j} + (2 + s)\hat{k},\ -\infty \lt s \lt \infty\)",
    r"Then, the coordinate(s) of the point(s) on \(l_2\) at a distance of \(\sqrt{17}\) from the point of intersection of \(l\) and \(l_1\) is (are)"),
  opts(r"\(\left(\frac{7}{3}, \frac{7}{3}, \frac{5}{3}\right)\)", r"\((-1, -1, 0)\)", r"\((1, 1, 1)\)", r"\(\left(\frac{7}{9}, \frac{7}{9}, \frac{8}{9}\right)\)"),
  ["B", "D"],
  p(r"Let equation of line \(\ell\) be \(\frac{x - 0}{a} = \frac{y - 0}{b} = \frac{z - 0}{c} = k\)",
    r"This line \(\ell\) is perpendicular to given lines \(\ell_1\) and \(\ell_2\).",
    r"Hence \(a + 2b + 2c = 0\) and \(2a + 2b + c = 0\)",
    r"\(\frac{a}{-2} = \frac{b}{3} = \frac{c}{-2}\)",
    r"Hence equation of \(\ell\) is \(\frac{x}{-2} = \frac{y}{3} = \frac{z}{-2} = k_1,\ k_2\) (for \(\ell_1\), for \(\ell_2\))",
    r"Now \(A(-2k_1, 3k_1, -2k_1)\), \(B(-2k_2, 3k_2, -2k_2)\)",
    r"Point \(A\) satisfies \(\ell_1\):",
    r"\(-2k_1\hat{i} + 3k_1\hat{j} - 2k_1\hat{k} = (3 + t)\hat{i} + (-1 + 2t)\hat{j} + (4 + 2t)\hat{k}\)",
    r"\(3 + t = -2k_1\) .......(1)",
    r"\(-1 + 2t = 3k_1\) .......(2)",
    r"\(4 + 2t = -2k_1\) .......(3)",
    r"(2) &amp; (3) \(-5 = 5k_1 \Rightarrow k_1 = -1 \Rightarrow A(2, -3, 2)\)",
    r"Let any point on \(\ell_2\) be \((3 + 2S, 3 + 2S, 2 + S)\)",
    r"Given \(\sqrt{(1 + 2S)^2 + (6 + 2S)^2 + (S)^2} = \sqrt{17}\)",
    r"\(9S^2 + 28S + 37 = 17\)",
    r"\(9S^2 + 28S + 20 = 0\)",
    r"\(9S^2 + 18S + 10S + 20 = 0\)",
    r"\(9S(S + 2) + 10(S + 2) = 0\)",
    r"\(S = -2, -10/9\)",
    r"Hence \((-1, -1, 0),\ (7/9, 7/9, 8/9)\)"),
  multi=True)

at(38)

q(56, "Binomial Theorem",
  p(r"The coefficients of three consecutive terms of \((1 + x)^{n+5}\) are in the ratio 5 : 10 : 14. Then \(n =\)"),
  [], {"value": 6, "tolerance": 0},
  p(r"\({}^{n+5}C_{r-1} : {}^{n+5}C_r : {}^{n+5}C_{r+1} = 5 : 10 : 14\)",
    r"\(\Rightarrow \frac{{}^{n+5}C_r}{{}^{n+5}C_{r-1}} = \frac{10}{5}\) &amp; \(\frac{{}^{n+5}C_{r+1}}{{}^{n+5}C_r} = \frac{14}{10}\)",
    r"\(\Rightarrow \frac{(n + 5) - r + 1}{r} = 2\) &amp; \(\frac{(n + 5) - (r + 1) + 1}{r + 1} = \frac{7}{5}\)",
    r"\(\Rightarrow \frac{n + 6}{r} = 3\) &amp; \(\frac{n + 6}{r + 1} = \frac{12}{5}\)",
    r"\(\Rightarrow 3r = \frac{12}{5}(r + 1)\)",
    r"\(\Rightarrow r = 4\)",
    r"\(\therefore n + 6 = 12 \Rightarrow n = 6\)"))

q(57, "Sequences and Series",
  p(r"A pack contains \(n\) cards numbered from 1 to \(n\). Two consecutive numbered cards are removed from the pack and the sum of the numbers on the remaining cards is 1224. If the smaller of the numbers on the removed cards is \(k\), then \(k - 20 =\)"),
  [], {"value": 5, "tolerance": 0},
  p(r"Numbers removed are \(k\) and \(k + 1\)",
    r"now \(\frac{n(n + 1)}{2} - k - (k + 1) = 1224\)",
    r"\(\Rightarrow n^2 + n - 4k = 2450\)",
    r"\(\Rightarrow n^2 + n - 2450 = 4k\)",
    r"\(\Rightarrow (n + 50)(n - 49) = 4k\)",
    r"\(\Rightarrow n \gt 49\)",
    "Alternative",
    r"\(\therefore\) To satisfy this equation \(n\) should be of the form of \((4p + 1)\) or \((4p + 2)\); taking \(n = 50\)",
    r"\(\Rightarrow 4k = 100\)",
    r"\(\Rightarrow k = 25\)",
    r"\(\therefore k - 20 = 5\)",
    r"Now if we take \(n = 53\), \(k = 103\), \(n \lt k\), so not possible.",
    r"Hence \(n \geq 53\) will not be possible."))

at(39)

q(58, "Probability",
  p(r"Of the three independent events \(E_1\), \(E_2\) and \(E_3\), the probability that only \(E_1\) occurs is \(\alpha\), only \(E_2\) occurs is \(\beta\) and only \(E_3\) occurs is \(\gamma\). Let the probability \(p\) that none of events \(E_1\), \(E_2\) or \(E_3\) occurs satisfy the equations \((\alpha - 2\beta)p = \alpha\beta\) and \((\beta - 3\gamma)p = 2\beta\gamma\). All the given probabilities are assumed to lie in the interval \((0, 1)\).",
    r"Then \(\dfrac{\text{Probability of occurrence of } E_1}{\text{Probability of occurrence of } E_3} =\)"),
  [], {"value": 6, "tolerance": 0},
  p(r"Let \(x, y, z\) be probability of \(E_1, E_2, E_3\) respectively",
    r"\(\Rightarrow x(1 - y)(1 - z) = \alpha\)",
    r"\(\Rightarrow y(1 - x)(1 - z) = \beta\)",
    r"\(\Rightarrow z(1 - x)(1 - y) = \gamma\)",
    r"\(\Rightarrow (1 - x)(1 - y)(1 - z) = p\)",
    r"Putting in the given relation we get \(x = 2y\) and \(y = 3z\)",
    r"\(\Rightarrow x = 6z \Rightarrow \frac{x}{z} = 6\)"))

at(40)

q(59, "Conic Sections",
  p(r"A vertical line passing through the point \((h, 0)\) intersects the ellipse \(\frac{x^2}{4} + \frac{y^2}{3} = 1\) at the points \(P\) and \(Q\). Let the tangents to the ellipse at \(P\) and \(Q\) meet at the point \(R\). If \(\Delta(h)\) = area of the triangle \(PQR\), \(\Delta_1 = \max_{1/2 \leq h \leq 1} \Delta(h)\) and \(\Delta_2 = \min_{1/2 \leq h \leq 1} \Delta(h)\), then \(\frac{8}{\sqrt{5}}\Delta_1 - 8\Delta_2 =\)"),
  [], {"value": 9, "tolerance": 0},
  p(r"Point of intersection of tangents at \(P\) and \(Q\) is \(R(2\sec\theta, 0)\)",
    r"Area of \(\triangle PQR = \frac{1}{2} \cdot 2\sqrt{3}\sin\theta \cdot (2\sec\theta - 2\cos\theta)\)",
    r"\(\Rightarrow \Delta = 2\sqrt{3} \cdot \frac{\sin^3\theta}{\cos\theta}\); where \(\cos\theta \in \left[\frac{1}{4}, \frac{1}{2}\right]\)",
    img(59, 41, (210, 130, 770, 420), "the ellipse with the vertical line x = h = 2 cos(theta) meeting it at P(2 cos theta, root 3 sin theta) and Q(2 cos theta, minus root 3 sin theta), and the tangents at P and Q meeting at R(2 sec theta, 0)", src="sol"),
    r"Now \(\frac{d\Delta}{d\theta} = \frac{2\sqrt{3}\left|\cos\theta \cdot 3\sin^2\theta\cos\theta - \sin^3\theta(-\sin\theta)\right|}{\cos^2\theta} \gt 0\)",
    r"As \(\theta\) increases, \(\Delta\) increases \(\Rightarrow\) when \(\cos\theta\) decreases, \(\Delta\) increases",
    r"\(\therefore \Delta_{\min}\) occurs at \(\cos\theta = 1/2\). Therefore \(\Delta_2 = 2\sqrt{3} \cdot \frac{(1 - 1/4)^{3/2}}{1/2} = 4\sqrt{3} \cdot \frac{3\sqrt{3}}{8} = \frac{36}{8}\)",
    r"\(\Delta_{\max}\) occurs at \(\cos\theta = 1/4\). Therefore \(\Delta_1 = 2\sqrt{3} \cdot \frac{(1 - 1/16)^{3/2}}{1/4} = 8\sqrt{3} \cdot \frac{15\sqrt{15}}{4 \cdot 4 \cdot 4} = \frac{2\sqrt{3} \cdot 15 \cdot \sqrt{3}\sqrt{5}}{16}\)",
    r"\(\Rightarrow \Delta_1 = \frac{45}{8}\sqrt{5}\)",
    r"Now \(\frac{8}{\sqrt{5}}\Delta_1 - 8\Delta_2 = 45 - 36 = 9\)"))

q(60, "Vector Algebra",
  p(r"Consider the set of eight vectors \(V = \{a\hat{i} + b\hat{j} + c\hat{k} : a, b, c \in \{-1, 1\}\}\). Three non-coplanar vectors can be chosen from \(V\) in \(2^p\) ways. Then \(p\) is"),
  [], {"value": 5, "tolerance": 0},
  p(r"Among the set of eight vectors, four vectors form body diagonals of a cube, the remaining four will be parallel (unlike) vectors.",
    r"Number of ways of selecting three vectors will be \({}^4C_3 \times 2 \times 2 \times 2 = 2^5\)",
    r"Hence \(p = 5\)",
    "Alternative",
    "Eight vectors",
    r"\(\vec{x} \equiv \hat{i} + \hat{j} + \hat{k}\), \(\vec{y} \equiv \hat{i} + \hat{j} - \hat{k}\), \(\vec{z} \equiv \hat{i} - \hat{j} + \hat{k}\), \(\vec{\omega} = \hat{i} - \hat{j} - \hat{k}\)",
    r"\(\vec{x}' = -\hat{i} - \hat{j} - \hat{k}\), \(\vec{y}' = -\hat{i} - \hat{j} + \hat{k}\), \(\vec{z}' = -\hat{i} + \hat{j} - \hat{k}\), \(\vec{\omega}' = -\hat{i} + \hat{j} + \hat{k}\)",
    r"If we take \(\vec{x}, \vec{x}'\) and any one of the remaining six vectors, they will always be coplanar. \(\therefore\) No. of coplanar vectors = 6",
    r"Similarly on taking \(\vec{y}, \vec{y}'\) = 6; \(\vec{z}, \vec{z}'\) = 6; \(\vec{\omega}, \vec{\omega}'\) = 6. \(\therefore\) No. of sets of coplanar vectors = 24",
    r"Ans. \({}^8C_3 - 24 = 32\)"))

paper.save()
