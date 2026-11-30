"""10 Apr 2019 Shift 1, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-10-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(25)

q(1, "Straight Lines",
  p(r"The region represented by \(|x - y| \leq 2\) and \(|x + y| \leq 2\) is bounded by a :"),
  opts(r"rhombus of area \(8\sqrt{2}\) sq. units", r"square of side length \(2\sqrt{2}\) units",
       "square of area 16 sq. units", "rhombus of side length 2 units"),
  ["B"],
  p(r"shown figure is square with side length \(2\sqrt{2}\).",
    img(1, 25, (185, 625, 475, 895), "the square with vertices (0, 2), (2, 0), (0, -2) and (-2, 0) drawn on the x and y axes")))

q(2, "Trigonometric Functions",
  p(r"All the pairs \((x, y)\) that satisfy the inequality \(2^{\sqrt{\sin^2 x - 2\sin x + 5}} \cdot \dfrac{1}{4^{\sin^2 y}} \leq 1\) also satisfy the equation"),
  opts(r"\(\sin x = |\sin y|\)", r"\(\sin x = 2\sin y\)", r"\(2\sin x = \sin y\)", r"\(2|\sin x| = 3\sin y\)"),
  ["A"],
  p(r"\(2^{\sqrt{\sin^2 x - 2\sin x + 5}} \cdot 4^{-\sin^2 y} \leq 1\)",
    r"\(\Rightarrow 2^{\sqrt{(\sin x - 1)^2 + 4}} \leq 4^{\sin^2 y}\)",
    r"\(\underbrace{\sqrt{\underbrace{(\sin x - 1)^2}_{\geq 0} + 4}}_{\geq 2} \leq \underbrace{2\sin^2 y}_{\leq 2}\)",
    r"this is possible only if \(\sin x = 1\) and \(|\sin y| = 1\)"))

at(26)

q(3, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) and \(\beta\) are the roots of the quadratic equation, \(x^2 + x\sin\theta - 2\sin\theta = 0\), \(\theta \in \left(0, \dfrac{\pi}{2}\right)\), then \(\dfrac{\alpha^{12} + \beta^{12}}{\left(\alpha^{-12} + \beta^{-12}\right)\cdot(\alpha - \beta)^{24}}\) is equal to :"),
  opts(r"\(\dfrac{2^{12}}{(\sin\theta - 8)^6}\)", r"\(\dfrac{2^6}{(\sin\theta + 8)^{12}}\)",
       r"\(\dfrac{2^{12}}{(\sin\theta + 8)^{12}}\)", r"\(\dfrac{2^{12}}{(\sin\theta - 4)^{12}}\)"),
  ["C"],
  p(r"\(x^2 + x\sin\theta - 2\sin\theta = 0\) has roots \(\alpha, \beta\)",
    r"\(\alpha + \beta = -\sin\theta\)",
    r"\(\alpha\beta = -2\sin\theta\)",
    r"Now, \(\dfrac{\alpha^{12} + \beta^{12}}{\left(\dfrac{1}{\alpha^{12}} + \dfrac{1}{\beta^{12}}\right)\cdot(\alpha - \beta)^{24}} = \dfrac{(\alpha\beta)^{12}}{(\alpha - \beta)^{24}}\)",
    r"\(= \dfrac{(\alpha\beta)^{12}}{\left((\alpha + \beta)^2 - 4\alpha\beta\right)^{12}}\)",
    r"\(= \left(\dfrac{\alpha\beta}{(\alpha + \beta)^2 - 4\alpha\beta}\right)^{12}\)",
    r"\(= \left(\dfrac{-2\sin\theta}{\sin^2\theta + 8\sin\theta}\right)^{12}\)",
    r"\(= \dfrac{2^{12}}{(\sin\theta + 8)^{12}}\)"))

q(4, "Complex Numbers and Quadratic Equations",
  p(r"If \(a > 0\) and \(z = \dfrac{(1 + i)^2}{a - i}\), has magnitude \(\sqrt{\dfrac{2}{5}}\), then \(\bar{z}\) is equal to :"),
  opts(r"\(-\dfrac{1}{5} + \dfrac{3}{5}i\)", r"\(-\dfrac{1}{5} - \dfrac{3}{5}i\)", r"\(\dfrac{1}{5} - \dfrac{3}{5}i\)", r"\(-\dfrac{3}{5} - \dfrac{1}{5}i\)"),
  ["B"],
  p(r"\(z = \dfrac{(1 + i)^2}{a - i} = \dfrac{2i(a + i)}{a^2 + 1}\)",
    r"\(|z| = \dfrac{2}{\sqrt{a^2 + 1}} = \sqrt{\dfrac{2}{5}} \Rightarrow a = 3\)",
    r"\(\therefore\ \bar{z} = \dfrac{-2i(3 - i)}{10}\)",
    r"\(\Rightarrow \dfrac{-1 - 3i}{5}\)"))

at(27)

q(5, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution of the differential equation \(\dfrac{dy}{dx} = (\tan x - y)\sec^2 x\), \(x \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)\), such that \(y(0) = 0\), then \(y\left(-\dfrac{\pi}{4}\right)\) is equal to :"),
  opts(r"\(\dfrac{1}{2} - e\)", r"\(e - 2\)", r"\(2 + \dfrac{1}{e}\)", r"\(\dfrac{1}{e} - 2\)"),
  ["B"],
  p(r"\(\dfrac{dy}{dx} = (\tan x - y)\sec^2 x\)",
    r"\(\dfrac{dy}{dx} + y\sec^2 x = \tan x\sec^2 x\)",
    r"Let \(\tan x = t \Rightarrow \sec^2 x = \dfrac{dt}{dx}\)",
    r"\(\therefore\ \dfrac{dy}{dt} = (t - y)\)",
    r"\(\dfrac{dy}{dt} + y = t\) (Linear differential equation)",
    r"After solving we get",
    r"\(ye^t = e^t(t - 1) + c\)",
    r"\(\Rightarrow y = (\tan x - 1) + ce^{-\tan x}\)",
    r"\(y(0) = 0 \Rightarrow c = 1\)",
    r"\(y = \tan x - 1 + e^{-\tan x}\)",
    r"So, \(y\left(-\dfrac{\pi}{4}\right) = e - 2\)"))

q(6, "Three Dimensional Geometry",
  p(r"If the length of the perpendicular from the point \((\beta, 0, \beta)\) \((\beta \neq 0)\) to the line, \(\dfrac{x}{1} = \dfrac{y - 1}{0} = \dfrac{z + 1}{-1}\) is \(\sqrt{\dfrac{3}{2}}\), then \(\beta\) is equal to :"),
  opts("2", "1", "-2", "-1"),
  ["D"],
  p(img(6, 27, (460, 940, 750, 1170), "point B(beta, 0, beta) above a horizontal line, with the perpendicular BC dropped to the line at C(lambda, 1, minus lambda minus 1), right angle marked at C, and the point A(0, 1, -1) further along the line"),
    r"\(\dfrac{x}{1} = \dfrac{y - 1}{0} = \dfrac{z + 1}{-1} = \lambda\)",
    r"A point on this line is \(A(0, 1, -1)\)",
    r"\(\overrightarrow{AC} \cdot \overrightarrow{BC} = 0\)",
    r"we get \(\lambda = -\dfrac{1}{2}\)",
    r"\(\therefore\ C \equiv \left(-\dfrac{1}{2}, 1, -\dfrac{1}{2}\right)\)",
    r"\(|\overrightarrow{BC}| = \sqrt{\dfrac{2}{3}}\)",
    r"\(\sqrt{\left(\beta + \dfrac{1}{2}\right)^2 + (1)^2 + \left(\beta + \dfrac{1}{2}\right)^2} = \sqrt{\dfrac{2}{3}}\)",
    r"\(\therefore\ \beta = 0, -1\)",
    r"\(\beta = -1\ (\beta \neq 0)\)"))

at(28)

q(7, "Determinants",
  p(r"If \(\Delta_1 = \begin{vmatrix} x & \sin\theta & \cos\theta \\ -\sin\theta & -x & 1 \\ \cos\theta & 1 & x \end{vmatrix}\) and \(\Delta_2 = \begin{vmatrix} x & \sin 2\theta & \cos 2\theta \\ -\sin 2\theta & -x & 1 \\ \cos 2\theta & 1 & x \end{vmatrix}\), \(x \neq 0\) ; then for all \(\theta \in \left(0, \dfrac{\pi}{2}\right)\) :"),
  opts(r"\(\Delta_1 - \Delta_2 = x(\cos 2\theta - \cos 4\theta)\)", r"\(\Delta_1 + \Delta_2 = -2x^3\)",
       r"\(\Delta_1 + \Delta_2 = -2(x^3 + x - 1)\)", r"\(\Delta_1 - \Delta_2 = -2x^3\)"),
  ["B"],
  p(r"\(\Delta_1 = \begin{vmatrix} x & \sin\theta & \cos\theta \\ -\sin\theta & -x & 1 \\ \cos\theta & 1 & x \end{vmatrix}\)",
    r"\(= x(-x^2 - 1) - \sin\theta(-x\sin\theta - \cos\theta) + \cos\theta(-\sin\theta + x\cos\theta)\)",
    r"\(\Rightarrow -x^3\)",
    r"\(\Delta_2 = \begin{vmatrix} x & \sin 2\theta & \cos 2\theta \\ -\sin 2\theta & -x & 1 \\ \cos 2\theta & 1 & x \end{vmatrix}\)",
    r"\(\Rightarrow -x^3\)",
    r"\(\Delta_1 + \Delta_2 = -2x^3\)"))

q(8, "Probability",
  p(r"Assume that each born child is equally likely to be a boy or a girl. If two families have two children each, then the conditional probability that all children are girls given that at least two are girls is :"),
  opts(r"\(\dfrac{1}{10}\)", r"\(\dfrac{1}{17}\)", r"\(\dfrac{1}{11}\)", r"\(\dfrac{1}{12}\)"),
  ["C"],
  p(r"\(P(\text{Boy}) = P(\text{girl}) = \dfrac{1}{2}\)",
    r"Required probability \(= \dfrac{\text{all four girls}}{\text{At least two girls}}\)",
    r"\(= \dfrac{\left(\dfrac{1}{2}\right)^4}{\left(\dfrac{1}{2}\right)^4 + {}^4C_3\left(\dfrac{1}{2}\right)^4 + {}^4C_2\left(\dfrac{1}{2}\right)^4}\)",
    r"\(= \dfrac{1}{11}\)"))

q(9, "Sets",
  p(r"Which one of the following Boolean expressions is a tautology ?"),
  opts(r"\((p \vee q) \wedge (\sim p \vee \sim q)\)", r"\((p \vee q) \vee (p \vee \sim q)\)",
       r"\((p \wedge q) \vee (p \wedge \sim q)\)", r"\((p \vee q) \wedge (p \vee \sim q)\)"),
  ["B"],
  p(r"from options",
    r"\((p \vee q) \wedge (\sim p \vee \sim q) \equiv (p \vee q) \wedge \sim(p \wedge q) \rightarrow\) Not a tautology",
    r"\((p \vee q) \vee (p \vee \sim q) \equiv p \vee (q \vee \sim q) \rightarrow\) tautology",
    r"\((p \wedge q) \vee (p \wedge \sim q) \equiv p \wedge (q \vee \sim q) \rightarrow\) Not a tautology",
    r"\((p \vee q) \wedge (p \vee \sim q) \equiv p \vee (q \wedge \sim q) \rightarrow\) Not a tautology"))

at(29)

q(10, "Relations and Functions",
  p(r"Let \(f(x) = x^2\), \(x \in R\). For any \(A \subseteq R\), define \(g(A) = \{x \in R : f(x) \in A\}\). If \(S = [0, 4]\), then which one of the following statements is not true ?"),
  opts(r"\(g(f(S)) \neq S\)", r"\(f(g(S)) = S\)", r"\(f(g(S)) \neq f(S)\)", r"\(g(f(S)) = g(S)\)"),
  ["D"],
  p(r"\(g(S) = [-2, 2]\)",
    r"\(f(g(S)) = [0, 4] = S\)",
    r"\(f(S) = [0, 16] \Rightarrow f(g(S)) \neq f(S)\)",
    r"\(g(f(S)) = [-4, 4] \neq g(S)\)",
    r"therefore, \(g(f(S)) \neq S\)"))

q(11, "Limits and Derivatives",
  p(r"If \(\displaystyle\lim_{x \to 1} \dfrac{x^4 - 1}{x - 1} = \lim_{x \to k} \dfrac{x^3 - k^3}{x^2 - k^2}\), then k is :"),
  opts(r"\(\dfrac{3}{2}\)", r"\(\dfrac{8}{3}\)", r"\(\dfrac{4}{3}\)", r"\(\dfrac{3}{8}\)"),
  ["B"],
  p(r"\(\displaystyle\lim_{x \to 1} \dfrac{x^4 - 1}{x - 1} = \lim_{x \to 1} (x + 1)(x^2 + 1)\) .....(i)",
    r"\(\displaystyle\lim_{x \to k} \dfrac{x^3 - k^3}{x^2 - k^2} = \dfrac{k^2 + k^2 + k^2}{2k}\) ....(ii)",
    r"(i) = (ii)",
    r"\(\Rightarrow k = \dfrac{8}{3}\)"))

q(12, "Conic Sections",
  p(r"If a directrix of a hyperbola centred at the origin and passing through the point \((4, -2\sqrt{3})\) is \(5x = 4\sqrt{5}\) and its eccentricity is e, then :"),
  opts(r"\(4e^4 - 24e^2 + 27 = 0\)", r"\(4e^4 - 24e^2 + 35 = 0\)", r"\(4e^4 - 12e^2 - 27 = 0\)", r"\(4e^4 + 8e^2 - 35 = 0\)"),
  ["B"],
  p(r"Let hyperbola be \(\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1\) and passes through \((4, -2\sqrt{3})\) therefore",
    r"\(\dfrac{16}{a^2} - \dfrac{12}{b^2} = 1\) .....(i) \(\because\ b^2 = a^2(e^2 - 1)\)",
    r"\(x = \dfrac{4\sqrt{5}}{5} = \dfrac{a}{e}\)",
    r"\(\Rightarrow a^2 = \dfrac{16}{5}e^2\) ....(ii)",
    r"on solving (i) and (ii)",
    r"\(\Rightarrow 4e^4 - 24e^2 + 35 = 0\)"))

at(30)

q(13, "Continuity and Differentiability",
  p(r"If \(f(x) = \begin{cases} \dfrac{\sin(p + 1)x + \sin x}{x}, & x \lt 0 \\ q, & x = 0 \\ \dfrac{\sqrt{x + x^2} - \sqrt{x}}{x^{3/2}}, & x \gt 0 \end{cases}\) is continuous at \(x = 0\), then the ordered pair \((p, q)\) is equal to :"),
  opts(r"\(\left(-\dfrac{3}{2}, -\dfrac{1}{2}\right)\)", r"\(\left(-\dfrac{1}{2}, \dfrac{3}{2}\right)\)",
       r"\(\left(-\dfrac{3}{2}, \dfrac{1}{2}\right)\)", r"\(\left(\dfrac{5}{2}, \dfrac{1}{2}\right)\)"),
  ["C"],
  p(r"RHL \(= \displaystyle\lim_{x \to 0^+} \dfrac{\sqrt{x + x^2} - \sqrt{x}}{x^{3/2}}\)",
    r"\(= \displaystyle\lim_{x \to 0^+} \dfrac{\sqrt{1 + x} - 1}{x} = \dfrac{1}{2}\)",
    r"LHL \(= \displaystyle\lim_{x \to 0^-} \dfrac{\sin(p + 1)x + \sin x}{x}\)",
    r"\(= (p + 1) + 1\)",
    r"\(= p + 2\)",
    r"for function to be continuous",
    r"LHL = RHL = f(0)",
    r"\(\Rightarrow (p, q) = \left(-\dfrac{3}{2}, \dfrac{1}{2}\right)\)"))

q(14, "Binomial Theorem",
  p(r"If the coefficients of \(x^2\) and \(x^3\) are both zero, in the expansion of the expression \((1 + ax + bx^2)(1 - 3x)^{15}\) in powers of x, then the ordered pair \((a, b)\) is equal to :"),
  opts("(28, 861)", "(28, 315)", "(-21, 714)", "(-54, 315)"),
  ["B"],
  p(r"coefficient of \(x^2 = {}^{15}C_2 \times 9 - 3a\,({}^{15}C_1) + b = 0\)",
    r"\(\Rightarrow {}^{15}C_2 \times 9 - 45a + b = 0\) ...(i)",
    r"coefficient of \(x^3 = -27 \times {}^{15}C_3 + 9a \times {}^{15}C_2 - 3b \times {}^{15}C_1 = 0\)",
    r"\(\Rightarrow -273 + 21a - b = 0\) ...(ii)",
    r"(i) + (ii)",
    r"\(-24a + 672 = 0 \Rightarrow a = 28\)",
    r"\(b = 315\)"))

q(15, "Conic Sections",
  p(r"If the circles \(x^2 + y^2 + 5Kx + 2y + K = 0\) and \(2(x^2 + y^2) + 2Kx + 3y - 1 = 0\), \((K \in R)\), intersect at the points P and Q, then the line \(4x + 5y - K = 0\) passes through P and Q, for :"),
  opts("exactly two values of K", "no value of K.", "exactly one value of K", "infinitely many values of K"),
  ["B"],
  p(r"equation of common chord",
    r"\(4kx + \dfrac{1}{2}y + k + \dfrac{1}{2} = 0\) ...(i)",
    r"and given line \(4x + 5y - k = 0\) ...(ii)",
    r"on comparing (i) and (ii) we get",
    r"\(k = \dfrac{1}{10} = \dfrac{k + 1/2}{-k}\)",
    r"\(\Rightarrow\) No real value of k exist"))

at(31)

q(16, "Sequences and Series",
  p(r"The sum \(\dfrac{3 \times 1^3}{1^2} + \dfrac{5 \times (1^3 + 2^3)}{1^2 + 2^2} + \dfrac{7 \times (1^3 + 2^3 + 3^3)}{1^2 + 2^2 + 3^2} + \ldots\) upto \(10^{\text{th}}\) term is :"),
  opts("660", "680", "600", "620"),
  ["A"],
  p(r"\(T_n = \dfrac{(3 + (n - 1) \times 2)(1^3 + 2^3 + \ldots + n^3)}{(1^2 + 2^2 + \ldots + n^2)}\)",
    r"\(= \dfrac{3}{2}n(n + 1)\)",
    r"\(S_n = \sum T_n\)",
    r"\(= \sum \dfrac{3}{2}n(n + 1)\)",
    r"on solving \(S_n = \dfrac{n(n + 1)(n + 2)}{2} \Rightarrow S_{10} = 660\)"))

q(17, "Continuity and Differentiability",
  p(r"Let \(f : R \to R\) be differentiable at \(c \in R\) and \(f(c) = 0\). If \(g(x) = |f(x)|\), then at \(x = c\), g is :"),
  opts(r"differentiable if \(f'(c) = 0\)", r"differentiable if \(f'(c) \neq 0\)", "not differentiable", r"not differentiable if \(f'(c) = 0\)"),
  ["A"],
  p(r"\(g'(c) = \displaystyle\lim_{h \to 0} \dfrac{|f(c + h)| - |f(c)|}{h}\)",
    r"\(= \displaystyle\lim_{h \to 0} \dfrac{|f(c + h)|}{h}\) \(\quad(\because\ f(c) = 0)\)",
    r"\(= \displaystyle\lim_{h \to 0} \left|\dfrac{f(c + h) - f(c)}{h}\right| \cdot \dfrac{|h|}{h}\)",
    r"\(= \displaystyle\lim_{h \to 0} |f'(c)|\,\dfrac{|h|}{h} = 0\) if \(f'(c) = 0\)",
    r"i.e. \(g(x)\) is differentiable at \(x = c\) if \(f'(c) = 0\)"))

q(18, "Three Dimensional Geometry",
  p(r"If \(Q(0, -1, -3)\) is the image of the point P in the plane \(3x - y + 4z = 2\) and R is the point \((3, -1, -2)\), then the area (in sq. units) of \(\Delta PQR\) is :"),
  opts(r"\(\dfrac{\sqrt{65}}{2}\)", r"\(2\sqrt{13}\)", r"\(\dfrac{\sqrt{91}}{2}\)", r"\(\dfrac{\sqrt{91}}{4}\)"),
  ["C"],
  p(img(18, 32, (485, 195, 745, 515), "a plane drawn as a tilted rectangle, with the segment PQ crossing it at M at right angles, and the triangle PQR with R on one side; dashed lines RM and RP"),
    r"\(MQ = \dfrac{|1 - 12 - 2|}{\sqrt{9 + 1 + 16}} = \dfrac{13}{\sqrt{26}}\)",
    r"\(= \sqrt{\dfrac{13}{2}}\)",
    r"\(PM = \sqrt{26}\)",
    r"\(RQ = \sqrt{9 + 1} = \sqrt{10}\)",
    r"\(RM = \sqrt{10 - \dfrac{13}{2}} = \sqrt{\dfrac{7}{2}}\)",
    r"\(\text{Ar}(\Delta PQR) = \dfrac{1}{2} \times \sqrt{26} \times \sqrt{\dfrac{7}{2}} = \dfrac{\sqrt{91}}{2}\)"))

at(32)

q(19, "Integrals",
  p(r"If \(\displaystyle\int \dfrac{dx}{(x^2 - 2x + 10)^2} = A\left(\tan^{-1}\left(\dfrac{x - 1}{3}\right) + \dfrac{f(x)}{x^2 - 2x + 10}\right) + C\) where C is a constant of integration then :"),
  opts(r"\(A = \dfrac{1}{54}\) and \(f(x) = 9(x - 1)^2\)", r"\(A = \dfrac{1}{54}\) and \(f(x) = 3(x - 1)\)",
       r"\(A = \dfrac{1}{81}\) and \(f(x) = 3(x - 1)\)", r"\(A = \dfrac{1}{27}\) and \(f(x) = 9(x - 1)\)"),
  ["B"],
  p(r"\(\displaystyle\int \dfrac{dx}{(x^2 - 2x + 10)^2} = \int \dfrac{dx}{\left((x - 1)^2 + 9\right)^2}\)",
    r"Let \(x - 1 = 3\tan\theta\)",
    r"\(dx = 3\sec^2\theta\,d\theta\)",
    r"\(\therefore\ \dfrac{1}{27}\displaystyle\int \cos^2\theta\,d\theta = \dfrac{1}{54}\int (1 + \cos 2\theta)\,d\theta = \dfrac{1}{54}\left(\theta + \dfrac{\sin 2\theta}{2}\right)\)",
    r"\(= \dfrac{1}{54}\left(\tan^{-1}\left(\dfrac{x - 1}{3}\right) + \dfrac{3(x - 1)}{x^2 - 2x + 10}\right) + C\)"))

at(33)

q(20, "Conic Sections",
  p(r"The line \(x = y\) touches a circle at the point (1, 1). If the circle also passes through the point \((1, -3)\), then its radius is :"),
  opts("3", "2", r"\(2\sqrt{2}\)", r"\(3\sqrt{2}\)"),
  ["C"],
  p(img(20, 33, (525, 230, 700, 400), "a circle touched from above-left by the straight line x equals y at the point (1, 1)"),
    r"Equation of circle is given as",
    r"\(S + \lambda L = 0\)",
    r"\((x - 1)^2 + (y - 1)^2 + \lambda(x - y) = 0\)",
    r"passes through \((1, -3)\)",
    r"\(16 + \lambda \times 4 = 0 \Rightarrow \lambda = -4\)",
    r"\(\therefore\ (x - 1)^2 + (y - 1)^2 - 4(x - y) = 0\)",
    r"\(r = 2\sqrt{2}\)"))

q(21, "Integrals",
  p(r"The value of \(\displaystyle\int_0^{2\pi} [\sin 2x(1 + \cos 3x)]\,dx\), where \([t]\) denotes the greatest integer function is :"),
  opts(r"\(2\pi\)", r"\(\pi\)", r"\(-2\pi\)", r"\(-\pi\)"),
  ["D"],
  p(r"\(I = \displaystyle\int_0^{2\pi} [\sin 2x(1 + \cos 3x)]\,dx\)",
    r"\(2I = \displaystyle\int_0^{2\pi} \left([\sin 2x(1 + \cos 3x)] + [-\sin 2x - \sin 2x\cos 3x]\right)dx\)",
    r"\(2I = \displaystyle\int_0^{2\pi} -dx\)",
    r"\(2I = 2\displaystyle\int_0^{\pi} -dx\)",
    r"\(I = \displaystyle\int_0^{\pi} -dx \Rightarrow -\pi\)"))

q(22, "Vector Algebra",
  p(r"Let \(A(3, 0, -1)\), \(B(2, 10, 6)\) and \(C(1, 2, 1)\) be the vertices of a triangle and M be the midpoint of AC. If G divides BM in the ratio, 2 : 1, then \(\cos(\angle GOA)\) (O being the origin) is equal to :"),
  opts(r"\(\dfrac{1}{\sqrt{15}}\)", r"\(\dfrac{1}{6\sqrt{10}}\)", r"\(\dfrac{1}{\sqrt{30}}\)", r"\(\dfrac{1}{2\sqrt{15}}\)"),
  ["A"],
  p(r"G will be centroid of \(\Delta ABC\)",
    r"\(G \equiv (2, 4, 2)\)",
    r"\(\overrightarrow{OG} = 2\hat{i} + 4\hat{j} + 2\hat{k}\)",
    r"\(\overrightarrow{OA} = 3\hat{i} - \hat{k}\)",
    r"\(\cos(\angle GOA) = \dfrac{\overrightarrow{OG} \cdot \overrightarrow{OA}}{|\overrightarrow{OG}||\overrightarrow{OA}|} = \dfrac{1}{\sqrt{15}}\)"))

at(34)

q(23, "Determinants",
  p(r"If the system of linear equations",
    r"\(x + y + z = 5\)",
    r"\(x + 2y + 2z = 6\)",
    r"\(x + 3y + \lambda z = \mu\), \((\lambda, \mu \in R)\), has infinitely many solutions, then the value of \(\lambda + \mu\) is :"),
  opts("10", "9", "12", "7"),
  ["A"],
  p(r"\(x + 3y + \lambda z - \mu = a(x + y + z - 5) + b(x + 2y + 2z - 6)\)",
    r"comparing coefficients we get",
    r"\(a + b = 1\) and \(a + 2b = 3\)",
    r"\((a, b) \equiv (-1, 2)\)",
    r"So, \(x + 3y + \lambda z - \mu = x + 3y + 3z - \lambda\)",
    r"\(\Rightarrow \mu = 7,\ \lambda = 3\)"))

q(24, "Permutations and Combinations",
  p(r"The number of 6 digit numbers that can be formed using the digits 0, 1, 2, 5, 7 and 9 which are divisible by 11 and no digit is repeated is :"),
  opts("36", "60", "72", "48"),
  ["B"],
  p(r"Let the six digit number be abcdef for this number to be divisible by 11, \(|(a + c + e) - (b + d + f)|\) must be multiple of 11",
    r"\(\therefore\) possibility is \(a + c + e = b + d + f = 12\)",
    r"<b>Case : 1</b> \(\{a, c, e\} = \{7, 5, 0\}\) and \(\{b, d, f\} = \{9, 2, 1\}\)",
    r"So, number of numbers \(= 2 \times 2! \times 3! = 24\)",
    r"<b>Case : 2</b> \(\{a, c, e\} = \{9, 2, 1\}\) and \(\{b, d, f\} = \{7, 5, 0\}\)",
    r"So, number of numbers \(= 3! \times 3! = 36\)",
    r"total \(\Rightarrow 24 + 36 = 60\)"))

q(25, "Statistics",
  p(r"If for some \(x \in R\), the frequency distribution of the marks obtained by 20 students in a test is :",
    r"<table><tr><td>Marks</td><td>2</td><td>3</td><td>5</td><td>7</td></tr><tr><td>Frequency</td><td>\((x + 1)^2\)</td><td>\(2x - 5\)</td><td>\(x^2 - 3x\)</td><td>\(x\)</td></tr></table>",
    r"then the mean of the marks is"),
  opts("3.0", "2.8", "2.5", "3.2"),
  ["B"],
  p(r"Mean \(\bar{x} = \dfrac{\sum x_i f_i}{\sum f_i}\)",
    r"\(\because\ \sum f_i = (x + 1)^2 + (2x - 5) + (x^2 - 3x) + x = 20\)",
    r"\(\Rightarrow x = 3, -4\) (rejected)",
    r"\(\therefore\ \bar{x} = \dfrac{\sum x_i f_i}{\sum f_i} = 2.8\)"))

at(35)

q(26, "Trigonometric Functions",
  p(r"ABC is a triangular park with \(AB = AC = 100\) metres. A vertical tower is situated at the mid-point of BC. If the angles of elevation of the top of the tower at A and B are \(\cot^{-1}(3\sqrt{2})\) and \(\operatorname{cosec}^{-1}(2\sqrt{2})\) respectively, then the height of the tower (in metres) is :"),
  opts(r"\(\dfrac{100}{3\sqrt{3}}\)", "25", "20", r"\(10\sqrt{5}\)"),
  ["C"],
  p(img(26, 35, (440, 295, 780, 600), "right-angled triangle ABC with the right angle at A, AB = AC = 100; P is the mid-point of BC with AP = x; a vertical tower PQ of height h stands at P; dashed lines QA and QB, angle alpha at A in triangle QAP and angle beta at B in triangle QBP"),
    r"\(\operatorname{cosec}\beta = 2\sqrt{2}\)",
    r"\(\cot\alpha = 3\sqrt{2}\)",
    r"\(\dfrac{x}{h} = 3\sqrt{2}\) ...(i)",
    r"So \(\dfrac{h}{\sqrt{10^4 - x^2}} = \dfrac{1}{\sqrt{7}}\) .....(ii)",
    r"from (i) and (ii)",
    r"\(h = 20\)"))

q(27, "Sequences and Series",
  p(r"If \(a_1, a_2, a_3, \ldots, a_n\) are in A.P. and \(a_1 + a_4 + a_7 + \ldots + a_{16} = 114\), then \(a_1 + a_6 + a_{11} + a_{16}\) is equal to :"),
  opts("38", "98", "76", "64"),
  ["C"],
  p(r"\(a_1 + a_4 + a_7 + a_{10} + a_{13} + a_{16} = 114\)",
    r"\(\Rightarrow \dfrac{6}{2}(a_1 + a_{16}) = 114\)",
    r"\(a_1 + a_{16} = 38\)",
    r"So, \(a_1 + a_6 + a_{11} + a_{16} = \dfrac{4}{2}(a_1 + a_{16})\)",
    r"\(= 2 \times 38 \Rightarrow 76\)"))

q(28, "Application of Derivatives",
  p(r"Let \(f(x) = e^x - x\) and \(g(x) = x^2 - x,\ \forall x \in R\). Then the set of all \(x \in R\), where the function \(h(x) = (f \circ g)(x)\) is increasing, is :"),
  opts(r"\([0, \infty)\)", r"\(\left[-1, \dfrac{-1}{2}\right] \cup \left[\dfrac{1}{2}, \infty\right)\)",
       r"\(\left[\dfrac{-1}{2}, 0\right] \cup [1, \infty)\)", r"\(\left[0, \dfrac{1}{2}\right] \cup [1, \infty)\)"),
  ["D"],
  p(r"\(h(x) = f(g(x))\)",
    r"\(h'(x) = f'(g(x))\,g'(x)\) and \(f'(x) = e^x - 1\)",
    r"\(h'(x) = (e^{g(x)} - 1)\,g'(x)\)",
    r"\(h'(x) = (e^{x^2 - x} - 1)(2x - 1) \geq 0\)",
    r"<b>Case : 1</b> \(e^{x^2 - x} \leq 1\) and \(2x - 1 \leq 0\)",
    r"\(\Rightarrow x \in \left[0, \dfrac{1}{2}\right]\) ....(i)",
    r"<b>Case : 2</b> \(e^{x^2 - x} \geq 1\) and \(2x - 1 \geq 0\)",
    r"\(\Rightarrow x \in [1, \infty)\) ....(ii)",
    r"from (i) and (ii)",
    r"\(x \in \left[0, \dfrac{1}{2}\right] \cup [1, \infty)\)"))

at(36)

q(29, "Integrals",
  p(r"\(\displaystyle\lim_{n \to \infty}\left(\dfrac{(n + 1)^{1/3}}{n^{4/3}} + \dfrac{(n + 2)^{1/3}}{n^{4/3}} + \ldots + \dfrac{(2n)^{1/3}}{n^{4/3}}\right)\) is equal to :"),
  opts(r"\(\dfrac{4}{3}(2)^{3/4}\)", r"\(\dfrac{3}{4}(2)^{4/3} - \dfrac{3}{4}\)", r"\(\dfrac{4}{3}(2)^{4/3}\)", r"\(\dfrac{3}{4}(2)^{4/3} - \dfrac{4}{3}\)"),
  ["B"],
  p(r"\(\displaystyle\lim_{n \to \infty} \sum_{r=1}^{n} \dfrac{1}{n}\left(\dfrac{n + r}{n}\right)^{1/3}\)",
    r"\(= \displaystyle\int_0^1 (1 + x)^{1/3}\,dx = \dfrac{3}{4}\left(2^{4/3} - 1\right)\)"))

q(30, "Conic Sections",
  p(r"If the line \(x - 2y = 12\) is tangent to the ellipse \(\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1\) at the point \(\left(3, \dfrac{-9}{2}\right)\), then the length of the latus rectum of the ellipse is :"),
  opts(r"\(8\sqrt{3}\)", r"\(12\sqrt{2}\)", "5", "9"),
  ["D"],
  p(r"Tangent at \(\left(3, -\dfrac{9}{2}\right)\)",
    r"\(\dfrac{3x}{a^2} - \dfrac{9y}{2b^2} = 1\)",
    r"comparing with \(x - 2y = 12\)",
    r"\(\dfrac{3}{a^2} = \dfrac{9}{4b^2} = \dfrac{1}{12}\)",
    r"\(\Rightarrow a = 6\) and \(b = 3\sqrt{3}\)",
    r"length of latus rectum \(= \dfrac{2b^2}{a} = 9\)"))

paper.save()
