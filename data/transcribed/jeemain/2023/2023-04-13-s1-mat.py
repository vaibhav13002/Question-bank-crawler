"""13 Apr 2023 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-13-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Differential Equations",
  p(r"Let \(y = y_1(x)\) and \(y = y_2(x)\) be the solution curves of the differential equation \(\frac{dy}{dx} = y + 7\) with initial conditions \(y_1(0) = 0\) and \(y_2(0) = 1\) respectively. Then the curves \(y = y_1(x)\) and \(y = y_2(x)\) intersect at"),
  opts("one point", "no point", "infinite number of points", "two points"),
  ["B"],
  p(r"\(\frac{dy}{y + 7} = dx\)",
    r"\(\ell n(y + 7) = x + c\)",
    r"\(\Rightarrow y + 7 = e^{x+c}\)",
    r"\(\Rightarrow y = \lambda e^x - 7\)",
    r"Let \(y_1(x) = \lambda_1 e^x - 7\) &amp; \(y_2(x) = \lambda_2 e^x - 7\)",
    r"As \(y_1(0) = 0 \Rightarrow \lambda = 7\) &amp; \(y_2(0) = 1 \Rightarrow \lambda_2 = 8\)",
    r"\(\Rightarrow y_1(x) = 7e^x - 7\) &amp; \(y_2(x) = 8e^x - 7\)",
    "Hence point of intersection of both curves, by solving",
    r"\(7e^x - 7 = 8e^x - 7\)",
    r"\(\Rightarrow e^x = 0\) &nbsp; \(\Rightarrow\) No solution"))

q(2, "Conic Sections",
  p(r"Let the tangent and normal at the point \((3\sqrt{3}, 1)\) on the ellipse \(\frac{x^2}{36} + \frac{y^2}{4} = 1\) meet the y-axis at the points A and B respectively. Let the circle C be drawn taking AB as a diameter and the line \(x = 2\sqrt{5}\) intersect C at the points P and Q. If the tangents at the points P and Q on the circle intersect at the point \((\alpha, \beta)\), then \(\alpha^2 - \beta^2\) is equal to"),
  opts("60", r"\(\frac{304}{5}\)", r"\(\frac{314}{5}\)", "61"),
  ["B"],
  p(r"\(\frac{x^2}{36} + \frac{y^2}{4} = 1\)",
    r"equation of tangent at point \((3\sqrt{3}, 1)\) is",
    r"\(\frac{x \cdot 3\sqrt{3}}{36} + \frac{y \cdot 1}{4} = 1\)",
    "Point of intersection with y-axis is A (0, 4)",
    r"Equation of normal at point \((3\sqrt{3}, 1)\) is",
    r"\(\frac{x \cdot 36}{3\sqrt{3}} - \frac{y \cdot 4}{1} = 36 - 4 = 32\)",
    "point of intersection with y-axis is B (0, -8)",
    "So, A(0, 4) and B(0, -8) are end points of diameter of circle C. Equation of circle C is",
    r"\((x - 0)(x - 0) + (y - 4)(y + 8) = 0\)",
    r"\(\Rightarrow x^2 + y^2 + 4y - 32 = 0\)",
    img(2, 3, (245, 268, 625, 535), "Circle with the horizontal line x = 2 root 5 cutting it at P on the left and Q on the right; tangents drawn at P and Q slope down and meet at the point (alpha, beta) below the circle"),
    r"Equation of chord of contact of circle C with respect to point \((\alpha, \beta)\) is",
    r"\(\alpha x + \beta y + 2(y + \beta) - 32 = 0\)",
    r"\(\Rightarrow \alpha x + (\beta + 2)y + 2\beta - 32 = 0\)",
    r"it is same as \(x = 2\sqrt{5}\)",
    r"So \(\beta + 2 = 0\) &amp; \(\frac{32 - 2\beta}{\alpha} = 2\sqrt{5} \Rightarrow \alpha = \frac{18}{\sqrt{5}}\)",
    r"So, \((\alpha^2 - \beta^2) = \left(\frac{324}{5} - 4\right) = \frac{304}{5}\)"))

at(3)

q(3, "Sets",
  p(r"The negation of the statement \(((A \wedge (B \vee C)) \Rightarrow (A \vee B)) \Rightarrow A\) is"),
  opts("a fallacy", r"equivalent to \(B \vee \sim C\)", r"equivalent to \(\sim C\)", r"equivalent to \(\sim A\)"),
  ["D"],
  p("Given statement",
    r"\(p : ((A \wedge (B \vee C)) \Rightarrow (A \vee B)) \Rightarrow A\)",
    r"\(\equiv (\sim(A \wedge (B \vee C)) \vee (A \vee B)) \Rightarrow A\)",
    r"\(\equiv ((A \wedge (B \vee C)) \wedge \sim(A \vee B)) \vee A\)",
    r"\(\equiv (f \vee A)\)",
    r"\(\equiv A\)",
    r"Now \(\sim p \equiv \sim A\)"))

at(4)

q(4, "Determinants",
  p("For the system of linear equations",
    r"\(2x + 4y + 2az = b\)",
    r"\(x + 2y + 3z = 4\)",
    r"\(2x - 5y + 2z = 8\)",
    "Which of following is NOT correct?"),
  opts(r"It has unique solution if \(a = b = 6\)",
       r"It has infinitely many solutions if \(a = 3,\ b = 8\)",
       r"It has unique solution if \(a = b = 8\)",
       r"It has infinitely many solutions if \(a = 3,\ b = 6\)"),
  ["D"],
  p(r"\(D = \begin{vmatrix} 2 & 4 & 2a \\ 1 & 2 & 3 \\ 2 & -5 & 2 \end{vmatrix}\)",
    r"\(= 2(4 + 15) - 4(2 - 6) + 2a(-5 - 4)\)",
    r"\(= 38 + 16 - 18a = 54 - 18a = 18(3 - a)\)",
    r"\(D_1 = \begin{vmatrix} b & 4 & 2a \\ 4 & 2 & 3 \\ 8 & -5 & 2 \end{vmatrix}\)",
    r"\(= b(4 + 15) - 4(8 - 24) + 2a(-20 - 16)\)",
    r"\(= 19b + 64 - 72a\)",
    r"\(= 19b - 72a + 64\)",
    r"\(D_2 = \begin{vmatrix} 2 & b & 2a \\ 1 & 4 & 3 \\ 2 & 8 & 2 \end{vmatrix}\)",
    r"\(= 2(8 - 24) - b(2 - 6) + 2a(8 - 8)\)",
    r"\(= -32 + 4b = 4(b - 8)\)",
    r"\(D_3 = \begin{vmatrix} 2 & 4 & b \\ 1 & 2 & 4 \\ 2 & -5 & 8 \end{vmatrix}\)",
    r"\(= 2(16 + 20) - 4(8 - 8) + b(-5 - 4)\)",
    r"\(= 72 - 9b = 9(8 - b)\)",
    r"Now when \(a \ne 3,\ b \in R\) system have unique solution.",
    r"when \(a = 3,\ b \ne 8\), system have no solution",
    r"when \(a = 3,\ b = 8\), system have infinitely many solutions."))

q(5, "Three Dimensional Geometry",
  p(r"The distance of the point \((-1, 2, 3)\) from the plane \(\vec{r} \cdot (\hat{i} - 2\hat{j} + 3\hat{k}) = 10\) parallel to the line of the shortest distance between the lines \(\vec{r} = (\hat{i} - \hat{j}) + \lambda(2\hat{i} + \hat{k})\) and \(\vec{r} = (2\hat{i} - \hat{j}) + \mu(\hat{i} - \hat{j} + \hat{k})\) is"),
  opts(r"\(3\sqrt{6}\)", r"\(3\sqrt{5}\)", r"\(2\sqrt{5}\)", r"\(2\sqrt{6}\)"),
  ["D"],
  p(r"Let DR's of line of shortest distance between given lines \(L_1\) and \(L_2\) are \(a, b, c\)",
    r"then \(a\hat{i} + b\hat{j} + c\hat{k} = t\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 0 & 1 \\ 1 & -1 & 1 \end{vmatrix} = t(\hat{i} - \hat{j} - 2\hat{k})\)",
    r"Now equation of line passes through A \((-1, 2, 3)\) and DR's are \((1, -1, -2)\)",
    r"\(\vec{r} = (-\hat{i} + 2\hat{j} + 3\hat{k}) + \lambda(\hat{i} - \hat{j} - 2\hat{k})\)",
    r"\(\vec{r} = (\lambda - 1)\hat{i} + (2 - \lambda)\hat{j} + (3 - 2\lambda)\hat{k}\) ............. (1)",
    r"point of intersection of line (1) and plane \(\vec{r} \cdot (\hat{i} - 2\hat{j} + 3\hat{k}) = 10\) ............. (2)",
    r"\((\lambda - 1) - 2(2 - \lambda) + 3(3 - 2\lambda) = 10\)",
    r"\(\Rightarrow 4 - 3\lambda = 10\)",
    r"\(\Rightarrow \lambda = -2\)",
    r"So, B \((-3, 4, 7)\)",
    r"Distance \(AB = \sqrt{4 + 4 + 16} = \sqrt{24} = 2\sqrt{6}\)"))

at(5)

q(6, "Integrals",
  p("Among",
    r"(S1): \(\lim_{n \to \infty} \frac{1}{n^2}(2 + 4 + 6 + \ldots\ldots + 2n) = 1\)",
    r"(S2): \(\lim_{n \to \infty} \frac{1}{n^{16}}(1^{15} + 2^{15} + 3^{15} + \ldots\ldots + n^{15}) = \frac{1}{16}\)"),
  opts("Both (S1) and (S2) are false", "Only (S2) is true", "Both (S1) and (S2) are true", "Only (S1) is true"),
  ["C"],
  p(r"S-1 &nbsp; \(\lim_{n \to \infty} \frac{1}{n^2}(2 + 4 + 6 + \ldots\ldots + 2n)\)",
    r"\(\lim_{n \to \infty} \frac{n(n + 1)}{n^2} = \lim_{n \to \infty}\left(1 + \frac{1}{n}\right) = 1\)",
    "So Statement-1 is true",
    r"S-2 &nbsp; \(\lim_{n \to \infty} \frac{1}{n}\left(\frac{1^{15} + 2^{15} + \ldots\ldots + n^{15}}{n^{15}}\right)\)",
    r"\(= \lim_{n \to \infty} \sum_{r=1}^{n}\left(\frac{r}{n}\right)^{15} \cdot \frac{1}{n}\)",
    r"\(= \int_0^1 x^{15}\,dx = \left.\frac{x^{16}}{16}\right|_0^1 = \frac{1}{16}\)",
    "So Statement-2 is also true"))

at(6)

q(7, "Probability",
  p(r"A coin is biased so that the head is 3 times as likely to occur as tail. This coin is tossed until a head or three tails occur. If X denotes the number of tosses of the coin, then the mean of X is"),
  opts(r"\(\frac{81}{64}\)", r"\(\frac{15}{16}\)", r"\(\frac{37}{16}\)", r"\(\frac{21}{16}\)"),
  ["D"],
  p(r"Clearly \(P(H) = \frac{3}{4}\), \(P(T) = \frac{1}{4}\)",
    "Since coin is tossed until a head or three tails occur. So process will be end in the maximum 3 thrown so probability distribution is",
    r"<table><tr><td>\(x_i\)</td><td>1</td><td>2</td><td>3</td></tr>"
    r"<tr><td>\(p_i\)</td><td>\(\frac{3}{4}\)</td><td>\(\frac{1}{4} \cdot \frac{3}{4}\)</td><td>\(\frac{1}{4} \cdot \frac{1}{4} \cdot \frac{3}{4} + \frac{1}{4} \cdot \frac{1}{4} \cdot \frac{1}{4}\)</td></tr></table>",
    r"Hence mean \(= \sum p_i x_i = 1\left(\frac{3}{4}\right) + 2\left(\frac{3}{16}\right) + 3\left(\frac{1}{16}\right) = \frac{12 + 6 + 3}{16} = \frac{21}{16}\)"))

q(8, "Matrices",
  p(r"Let \(B = \begin{bmatrix} 1 & 3 & \alpha \\ 1 & 2 & 3 \\ \alpha & \alpha & 4 \end{bmatrix}\), \(\alpha \gt 2\) be the adjoint of a matrix A and \(|A| = 2\). Then \(\begin{bmatrix} \alpha & -2\alpha & \alpha \end{bmatrix} B \begin{bmatrix} \alpha \\ -2\alpha \\ \alpha \end{bmatrix}\) is equal to"),
  opts("16", "0", "-16", "32"),
  ["C"],
  p(r"\(|B| = |\text{adj}\,A| = |A|^{3-1} = |A|^2 = 4\)",
    r"\(1(8 - 3\alpha) - 3(4 - 3\alpha) + \alpha(\alpha - 2\alpha) = 4\)",
    r"\(\Rightarrow 8 - 3\alpha - 12 + 9\alpha - \alpha^2 = 4\)",
    r"\(\Rightarrow \alpha^2 - 6\alpha + 8 = 0\)",
    r"\(\Rightarrow \alpha = 2, 4\)",
    r"\(\Rightarrow \alpha = 4\) &nbsp; (\(\because \alpha \gt 2\))",
    "Now",
    r"\(\begin{bmatrix} 4 & -8 & 4 \end{bmatrix}\begin{bmatrix} 1 & 3 & 4 \\ 1 & 2 & 3 \\ 4 & 4 & 4 \end{bmatrix}\begin{bmatrix} 4 \\ -8 \\ 4 \end{bmatrix}\)",
    r"\(= 16\begin{bmatrix} 1 & -2 & 1 \end{bmatrix}\begin{bmatrix} 1 & 3 & 4 \\ 1 & 2 & 3 \\ 4 & 4 & 4 \end{bmatrix}\begin{bmatrix} 1 \\ -2 \\ 1 \end{bmatrix}\)",
    r"\(= 16\begin{bmatrix} 1 - 2 + 4 & 3 - 4 + 4 & 4 - 6 + 4 \end{bmatrix}\begin{bmatrix} 1 \\ -2 \\ 1 \end{bmatrix}\)",
    r"\(= 16[3 - 6 + 2]\)",
    r"\(= 16[-1] = [-16]\)"))

at(7)

q(9, "Relations and Functions",
  p(r"The set of all \(\alpha \in R\) for which the equation \(x|x - 1| + |x + 2| + \alpha = 0\) has exactly one real root, is"),
  opts(r"\((-\infty, \infty)\)", r"\((-6, -3)\)", r"\((-6, \infty)\)", r"\((-\infty, -3)\)"),
  ["A"],
  p(r"\(x|x - 1| + |x + 2| + \alpha = 0\)",
    r"\(x|x - 1| + |x + 2| = -\alpha\)",
    r"\(y = x|x - 1| + |x + 2| = \begin{cases} -x^2 - 2 & x \lt -2 \\ -x^2 + 2x + 2 & -2 \le x \lt 1 \\ x^2 + 2 & x \ge 1 \end{cases}\)",
    img(9, 7, (165, 410, 395, 635), "Graph of y = x|x - 1| + |x + 2|: a curve rising steadily from far below the x-axis on the left (value -6 at x = -2) through (0, 2) and (1, 3) and on upward to the right, with the points -2, -1, 1, 2 marked on the x-axis and -6, -3, -1, 2 marked on the y-axis"),
    r"so by graph, for exactly one real root \(\alpha\) can be \((-\infty, \infty)\)"))

q(10, "Integrals",
  p(r"\(\int_0^\infty \frac{6}{e^{3x} + 6e^{2x} + 11e^x + 6}\,dx =\)"),
  opts(r"\(\log_e\left(\frac{256}{81}\right)\)", r"\(\log_e\left(\frac{64}{27}\right)\)", r"\(\log_e\left(\frac{512}{81}\right)\)", r"\(\log_e\left(\frac{32}{27}\right)\)"),
  ["D"],
  p(r"Let \(e^x = t \Rightarrow e^x dx = dt\)",
    r"\(I = \int_1^\infty \frac{6}{t(t + 1)(t + 2)(t + 3)}\,dt\)",
    r"\(\Rightarrow I = 6\int_1^\infty \left\lbrace \frac{A}{t} + \frac{B}{t + 1} + \frac{C}{t + 2} + \frac{D}{t + 3}\right\rbrace dt\)",
    r"\(\Rightarrow I = 6\int_1^\infty \left(\frac{1}{6t} + \frac{1}{(-2)(t + 1)} + \frac{1}{2(t + 2)} - \frac{1}{6(t + 3)}\right)dt\)",
    r"\(\Rightarrow I = \left[\ell nt - 3\ell n(t + 1) + 3\ell n(t + 2) - \ell n(t + 3)\right]_1^\infty\)",
    r"\(\Rightarrow I = \left[\ell n\frac{t(t + 2)^3}{(t + 1)^3(t + 3)}\right]_1^\infty\)",
    r"\(\Rightarrow I = 0 - \ell n\frac{3^3}{2^3 \cdot 4} = \ell n\frac{32}{27}\)"))

at(8)

q(11, "Relations and Functions",
  p(r"For \(x \in R\), two real valued functions \(f(x)\) and \(g(x)\) are such that, \(g(x) = \sqrt{x} + 1\) and \(fog(x) = x + 3 - \sqrt{x}\). Then \(f(0)\) is equal to"),
  opts("1", "0", "5", "-3"),
  ["A", "B", "C", "D"],
  p(r"\(f(g(x)) = x - \sqrt{x} + 3\)",
    r"\(f(\sqrt{x} + 1) = x - \sqrt{x} + 3\) ............. (1)",
    r"Let \(\sqrt{x} + 1 = t,\ x \in R\), so \(t \ge 1\)",
    r"\(x = (t - 1)^2\)",
    r"So \(f(t) = (t - 1)^2 - \sqrt{(t - 1)^2} + 3\)",
    r"\(f(t) = (t - 1)^2 - (t - 1) + 3\) ............. (2)",
    r"\(f(0) = 1 + 1 + 3 = 5\)",
    r"But here \(t \ge 1\), So \(f(0)\) is not defined."),
  status='BONUS',
  key='Bonus on review (NTA key: option 3, Resonance: Bonus)',
  note="g(x) = sqrt(x) + 1 only takes values >= 1, so fog fixes f only on [1, infinity) and f(0) is not determined: writing f(t) = (t - 1)^2 - |t - 1| + 3 gives f(0) = 3, writing (t - 1)^2 - (t - 1) + 3 gives 5 (NTA's key). The question is flawed, as Resonance says.")

q(12, "Application of Integrals",
  p(r"The area of the region enclosed by the curve \(f(x) = \max\{\sin x, \cos x\},\ -\pi \le x \le \pi\) and the x-axis is"),
  opts(r"\(2(\sqrt{2} + 1)\)", r"\(4(\sqrt{2})\)", "4", r"\(2\sqrt{2}(\sqrt{2} + 1)\)"),
  ["C"],
  p(img(12, 8, (170, 842, 450, 1040), "Graphs of y = sin x and y = cos x on [-pi, pi]; the region between the x-axis and the upper of the two curves is shaded, with the shaded areas marked Delta 1 (near pi/4 to pi) and Delta 2 (near -pi to -3 pi/4), and the points -pi, -3 pi/4, -pi/2, pi/4, pi/2, pi marked on the x-axis; below the figure it is noted that Delta 1 = Delta 2"),
    r"\(\int_0^{\pi/2} \sin x\,dx = 1\)",
    r"Required area \(= 2 + 1 + 1 + \Delta_1 - \Delta_2 = 4\)"))

q(13, "Conic Sections",
  p(r"Let PQ be a focal chord of the parabola \(y^2 = 36x\) of length 100, making an acute angle with the positive x-axis. Let the ordinate of P be positive and M be the point on the line segment PQ such that PM : MQ = 3 : 1. Then which of the following points does NOT lie on the line passing through M and perpendicular to the line PQ?"),
  opts(r"\((3, 33)\)", r"\((6, 29)\)", r"\((-3, 43)\)", r"\((-6, 45)\)"),
  ["C"],
  p(img(13, 9, (112, 185, 432, 382), "Parabola y squared = 36x opening to the right with focus S(9, 0); a focal chord passes through S from P(t1 = 3) in the upper half to Q(t2 = -1/3) in the lower half, with the point M on the chord between S and Q"),
    r"Length of focal chord \(PQ = 9\left(t_1 + \frac{1}{t_1}\right)^2 = 100\)",
    r"\(t_1 + \frac{1}{t_1} = \pm\frac{10}{3}\)",
    r"\(t_1 = 3\) or \(\frac{1}{3}\)",
    r"\(P(81, 54)\) &nbsp; \(\xrightarrow{\ \ 3\ \ }\) &nbsp; M &nbsp; \(\xleftarrow{\ \ 1\ \ }\) &nbsp; \(Q(1, -6)\)",
    r"\(M = (21, 9)\)",
    "Equation of line passing through M and perpendicular to line PQ is",
    r"\(y - 9 = -\frac{80}{60}(x - 21)\) &nbsp; \(\Rightarrow 4x + 3y = 111\)",
    r"point \((-3, 43)\) does not satisfy this line"))

at(9)

q(14, "Binomial Theorem",
  p(r"Fractional part of the number \(\frac{4^{2022}}{15}\) is equal to"),
  opts(r"\(\frac{4}{15}\)", r"\(\frac{1}{15}\)", r"\(\frac{14}{15}\)", r"\(\frac{8}{15}\)"),
  ["B"],
  p(r"\(\frac{4^{2022}}{15} = \frac{16^{1011}}{15} = \frac{(15 + 1)^{1011}}{15} = \left(\frac{15\lambda + 1}{15}\right)\)",
    r"Hence fractional part is \(\frac{1}{15}\)"))

q(15, "Three Dimensional Geometry",
  p(r"Let the equation of plane passing through the line of intersection of the planes \(x + 2y + az = 2\) and \(x - y + z = 3\) be \(5x - 11y + bz = 6a - 1\). For \(c \in Z\), if the distance of this plane from the point \((a, -c, c)\) is \(\frac{2}{\sqrt{a}}\) then \(\frac{a + b}{c}\) is equal to"),
  opts("4", "-4", "2", "-2"),
  ["B"],
  p("Equation of plane passing through line of intersection of the planes 1 and 2 is",
    r"\(x + 2y + az - 2 + \lambda(x - y + z - 3) = 0\)",
    r"\((1 + \lambda)x + (2 - \lambda)y + (a + \lambda)z - (2 + 3\lambda) = 0\) ............. (1)",
    r"\(5x - 11y + bz - (6a - 1) = 0\) ............. (2)",
    "comparing (1) and (2)",
    r"\(\frac{1 + \lambda}{5} = \frac{2 - \lambda}{-11} = \frac{a + \lambda}{b} = \frac{2 + 3\lambda}{6a - 1}\)",
    r"\(-11 - 11\lambda = 10 - 5\lambda\)",
    r"\(6\lambda = -21\)",
    r"\(\lambda = -\frac{7}{2}\)",
    r"\(\frac{1 - \frac{7}{2}}{5} = \frac{a - \frac{7}{2}}{b} = \frac{2 - \frac{21}{2}}{6a - 1}\)",
    r"\(-\frac{1}{2} = \frac{2a - 7}{2b} = \frac{-17}{2(6a - 1)}\)",
    r"\(\therefore a = 3,\ b = 1\)",
    r"equation of plane is \(5x - 11y + z - 17 = 0\)",
    r"Distance of point \((3, -c, c)\) from above plane is",
    r"\(\left|\frac{15 + 11c + c - 17}{\sqrt{25 + 121 + 1}}\right| = \frac{2}{\sqrt{3}}\)",
    r"\(\left|\frac{12c - 2}{\sqrt{147}}\right| = \frac{2}{\sqrt{3}}\)",
    r"\((6c - 1)^2 = \frac{147}{3}\)",
    r"\((6c - 1)^2 = 49\)",
    r"\(6c - 1 = \pm 7\)",
    r"\(c = \frac{4}{3}, -1\) &nbsp; (\(\because c \in Z\))",
    r"So \(c = -1\)",
    r"Now \(\frac{a + b}{c} = \frac{3 + 1}{-1} = -4\)"))

at(10)

q(16, "Relations and Functions",
  p(r"For the differentiable function \(f : R - \{0\} \to R\), let \(3f(x) + 2f\left(\frac{1}{x}\right) = \frac{1}{x} - 10\) then \(\left|f(3) + f'\left(\frac{1}{4}\right)\right|\) is equal to"),
  opts("13", "7", r"\(\frac{29}{5}\)", r"\(\frac{33}{5}\)"),
  ["A"],
  p(r"\(3f(x) + 2f\left(\frac{1}{x}\right) = \frac{1}{x} - 10\)",
    r"Replace x by \(\frac{1}{x}\)",
    r"\(3f\left(\frac{1}{x}\right) + 2f(x) = x - 10\)",
    r"Now &nbsp; \(9f(x) + 6f\left(\frac{1}{x}\right) = \frac{3}{x} - 30\)",
    r"\(4f(x) + 6f\left(\frac{1}{x}\right) = 2x - 20\)",
    r"\(5f(x) = \frac{3}{x} - 2x - 10\)",
    r"\(f(x) = \frac{3}{5x} - \frac{2x}{5} - 2\)",
    r"\(f'(x) = -\frac{3}{5x^2} - \frac{2}{5}\)",
    r"\(f(3) = \frac{1}{5} - \frac{6}{5} - 2 = -3\)",
    r"\(f'\left(\frac{1}{4}\right) = \frac{-48}{5} - \frac{2}{5} = -10\)",
    r"\(\left|f(3) + f'\left(\frac{1}{4}\right)\right| = 13\)"))

at(11)

q(17, "Sequences and Series",
  p(r"Let \(s_1, s_2, s_3, \ldots\ldots, s_{10}\) respectively be the sum to 12 terms of 10 A.P.s whose first terms are 1, 2, 3, \(\ldots\ldots\), 10 and the common differences are 1, 3, 5, \(\ldots\ldots\), 19 respectively. Then \(\sum_{i=1}^{10} s_i\) is equal to"),
  opts("7360", "7380", "7260", "7220"),
  ["C"],
  p(r"\(1 \le r \le 10\)",
    r"\(S_r = \frac{12}{2}\left[2r + (12 - 1)(2r - 1)\right] = 6(2r + 22r - 11)\)",
    r"\(= 6(24r - 11)\)",
    r"\(\sum_{r=1}^{10} S_r = 6\sum_{r=1}^{10}(24r - 11) = 6 \times \frac{10}{2}\left[24 - 11 + 240 - 11\right]\)",
    r"\(= 30[242] = 7260\)"))

q(18, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + 4\hat{j} + 2\hat{k}\), \(\vec{b} = 3\hat{i} - 2\hat{j} + 7\hat{k}\) and \(\vec{c} = 2\hat{i} - \hat{j} + 4\hat{k}\). If a vector \(\vec{d}\) satisfies \(\vec{d} \times \vec{b} = \vec{c} \times \vec{b}\) and \(\vec{d} \cdot \vec{a} = 24\) then \(|\vec{d}|^2\) is equal to"),
  opts("323", "423", "313", "413"),
  ["D"],
  p(r"\(\vec{d} \times \vec{b} - \vec{c} \times \vec{b} = \vec{0} \Rightarrow (\vec{d} - \vec{c}) \times \vec{b} = \vec{0}\)",
    r"So \(\vec{d} - \vec{c} = \lambda\vec{b} \Rightarrow \vec{d} = \vec{c} + \lambda\vec{b}\)",
    r"\(\Rightarrow \vec{a} \cdot \vec{d} = \vec{a} \cdot \vec{c} + \lambda\vec{a} \cdot \vec{b}\)",
    r"\(\Rightarrow 24 = (2 - 4 + 8) + \lambda(3 - 8 + 14)\)",
    r"\(\Rightarrow 24 = 6 + 9\lambda \Rightarrow 9\lambda = 18 \Rightarrow \lambda = 2\)",
    r"So \(\vec{d} = \vec{c} + 2\vec{b}\)",
    r"\(\Rightarrow \vec{d} = (2\hat{i} - 4\hat{j} + 4\hat{k}) + 6\hat{i} - 4\hat{j} + 14\hat{k}\)",
    r"\(\Rightarrow \vec{d} = 8\hat{i} - 5\hat{j} + 18\hat{k}\)",
    r"So \(|\vec{d}|^2 = 64 + 25 + 324 = 413\)"),
  note="The printed working writes c as 2i - 4j + 4k in one line; c = 2i - j + 4k, and the sum d = 8i - 5j + 18k that follows is correct.")

at(12)

q(19, "Matrices",
  p(r"The number of symmetric matrices of order 3, with all the entries from the set \(\{0, 1, 2, 3, 4, 5, 6, 7, 8, 9\}\), is"),
  opts(r"\(6^{10}\)", r"\(10^9\)", r"\(10^6\)", r"\(9^{10}\)"),
  ["C"],
  p(r"\(A = \begin{bmatrix} a & \alpha & \beta \\ \alpha & b & \gamma \\ \beta & \gamma & c \end{bmatrix}\)",
    r"\(a, b, c, \alpha, \beta, \gamma\) each has 10 options",
    r"So number of symmetric matrices \(= 10 \times 10 \times 10 \times 10 \times 10 \times 10 = 10^6\)"))

q(20, "Application of Derivatives",
  p(r"\(\max_{0 \le x \le \pi}\left\lbrace x - 2\sin x\cos x + \frac{1}{3}\sin 3x\right\rbrace  =\)"),
  opts(r"\(\pi\)", r"\(\frac{5\pi + 2 + 3\sqrt{3}}{6}\)", r"\(\frac{\pi + 2 - 3\sqrt{3}}{6}\)", "0"),
  ["B"],
  p(r"\(f(x) = x - 2\sin x\cos x + \frac{1}{3}\sin 3x\)",
    r"\(f'(x) = 1 - 2\cos 2x + \cos 3x\)",
    r"\(f''(x) = 4\sin 2x - 3\sin 3x\)",
    r"\(f'(x) = 0\)",
    r"\(1 - 2\cos 2x + \cos 3x = 0\)",
    r"\(1 - 2(2\cos^2 x - 1) + 4\cos^3 x - 3\cos x = 0\)",
    r"\(4\cos^3 x - 4\cos^2 x - 3\cos x + 3 = 0\)",
    r"\(4\cos^2 x(\cos x - 1) - 3(\cos x - 1) = 0\)",
    r"\((2\cos x + \sqrt{3})(2\cos x - \sqrt{3})(\cos x - 1) = 0\)",
    r"\(\cos x = -\frac{\sqrt{3}}{2},\ \frac{\sqrt{3}}{2},\ 1\)",
    r"\(x = \frac{5\pi}{6}, \frac{\pi}{6}, 0\)",
    r"\(f''\left(\frac{5\pi}{6}\right) = 4\sin\frac{5\pi}{3} - 3\sin\frac{5\pi}{2} = -2\sqrt{3} - 3 \lt 0\)",
    r"\(f''\left(\frac{\pi}{6}\right) = 4\sin\frac{\pi}{3} - 3\sin\frac{\pi}{2} = 2\sqrt{3} - 3 \gt 0\)",
    r"\(f''(0) = 0\)",
    r"So \(x = \frac{5\pi}{6}\) is a local maxima point",
    r"Maximum value of \(f(x)\) is \(f\left(\frac{5\pi}{6}\right) = \frac{5\pi}{6} + \frac{\sqrt{3}}{2} + \frac{1}{3} = \frac{5\pi + 2 + 3\sqrt{3}}{6}\)"),
  note="The printed working writes the factorisation steps with cos^3 x in two places where cos^2 x is meant (4cos^3 x - 4cos^2 x - 3cos x + 3 = 0, then 4cos^2 x (cos x - 1) - 3 (cos x - 1) = 0); these are typed in corrected form.")

at(13)

q(21, "Integrals",
  p(r"Let for \(x \in R\), \(S_0(x) = x\), \(S_k(x) = C_k x + k\int_0^x S_{k-1}(t)\,dt\), where \(C_0 = 1\), \(C_k = 1 - \int_0^1 S_{k-1}(x)\,dx\), \(k = 1, 2, 3, \ldots\ldots\) then \(S_2(3) + 6C_3\) is equal to ________."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(C_0 = 1\)",
    r"\(C_1 = 1 - \int_0^1 S_0(x)\,dx = 1 - \int_0^1 x\,dx = 1 - \frac{1}{2} = \frac{1}{2}\)",
    r"\(S_1(x) = C_1 x + \int_0^x t\,dt\)",
    r"\(= \frac{1}{2}x + \frac{x^2}{2} = \frac{x + x^2}{2}\)",
    r"\(C_2 = 1 - \int_0^1\left(\frac{x + x^2}{2}\right)dx = 1 - \frac{1}{2}\left(\frac{1}{2} + \frac{1}{3}\right) = 1 - \frac{5}{12} = \frac{7}{12}\)",
    r"\(S_2(x) = C_2 x + 2\int_0^x\left(\frac{t + t^2}{2}\right)dt = \frac{7}{12}x + \left(\frac{x^2}{2} + \frac{x^3}{3}\right) = \frac{7x + 6x^2 + 4x^3}{12}\)",
    r"\(S_2(3) = \frac{21 + 54 + 108}{12} = \frac{183}{12} = \frac{61}{4}\)",
    r"\(C_3 = 1 - \int_0^1\left(\frac{7x + 6x^2 + 4x^3}{12}\right)dx\)",
    r"\(= 1 - \frac{1}{12}\left[\frac{7}{2} + \frac{6}{3} + \frac{4}{4}\right]\)",
    r"\(= 1 - \frac{1}{12}\left(\frac{7}{2} + 3\right) = \frac{24 - 7 - 6}{24} = \frac{11}{24}\)",
    r"Now \(S_2(3) + 6C_3 = \frac{61}{4} + \frac{11}{4} = \frac{72}{4} = 18\)"))

at(14)

q(22, "Conic Sections",
  p(r"Let \(m_1\) and \(m_2\) be the slopes of the tangents drawn from the point \(P(4, 1)\) to the hyperbola \(H : \frac{y^2}{25} - \frac{x^2}{16} = 1\). If Q is the point from which the tangents drawn to H have slopes \(|m_1|\) and \(|m_2|\) and they make positive intercepts \(\alpha\) and \(\beta\) on the x-axis, then \(\frac{(PQ)^2}{\alpha\beta}\) is equal to ________."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"Let equation of tangent to the hyperbola \(\frac{y^2}{25} - \frac{x^2}{16} = 1\) is",
    r"\(y = mx \pm \sqrt{25 - 16m^2}\) ............. (1)",
    r"It passes through \(P(4, 1)\), so",
    r"\(1 = 4m \pm \sqrt{25 - 16m^2}\)",
    r"\(\Rightarrow (1 - 4m)^2 = 25 - 16m^2\)",
    r"\(\Rightarrow 32m^2 - 8m - 24 = 0\)",
    r"\(\Rightarrow 4m^2 - m - 3 = 0\)",
    r"\(\Rightarrow m = 1, -\frac{3}{4}\)",
    r"Now equation of tangents with slope 1 and \(\frac{3}{4}\) with positive intercepts on x-axis, are",
    r"\(y = x - \sqrt{25 - 16}\)",
    r"\(\Rightarrow y = x - 3\) ............. (2)",
    r"\(y = \frac{3}{4}x - \sqrt{25 - 9}\)",
    r"\(\Rightarrow 4y = 3x - 16\) ............. (3)",
    r"solving (2) and (3), \(Q(-4, -7)\)",
    r"\(PQ^2 = (4 + 4)^2 + (1 + 7)^2 = 64 + 64 = 128\)",
    r"now \(\alpha = 3\) and \(\beta = \frac{16}{3}\)",
    r"So \(\frac{PQ^2}{\alpha\beta} = \frac{128}{3 \times \frac{16}{3}} = 8\)"))

q(23, "Sequences and Series",
  p(r"The sum to 20 terms of the series \(2 \cdot 2^2 - 3^2 + 2 \cdot 4^2 - 5^2 + 2 \cdot 6^2 - \ldots\ldots\) is equal to ________."),
  [],
  {"value": 1310, "tolerance": 0},
  p(r"\(2 \cdot 2^2 - 3^2 + 2 \cdot 4^2 - 5^2 + 2 \cdot 6^2 - 7^2 + \cdots\cdots + 2 \cdot (20)^2 - (21)^2\)",
    r"\(3(2^2 + 4^2 + 6^2 + \cdots\cdots + (20)^2) - (2^2 + 3^2 + 4^2 + \cdots\cdots + (21)^2)\)",
    r"\(12(1^2 + 2^2 + 3^2 + \cdots\cdots + (10)^2) - (2^2 + 3^2 + 4^2 + \cdots\cdots + 21^2)\)",
    r"\(= 12\left(\frac{10 \times 11 \times 21}{6}\right) - \left(\frac{21 \times 22 \times 43}{6} - 1\right) = 2(2310) - (7 \times 11 \times 43 - 1) = 4620 - 3310 = 1310\)"))

at(15)

q(24, "Inverse Trigonometric Functions",
  p(r"If \(S = \left\lbrace x \in R : \sin^{-1}\left(\frac{x + 1}{\sqrt{x^2 + 2x + 2}}\right) - \sin^{-1}\left(\frac{x}{\sqrt{x^2 + 1}}\right) = \frac{\pi}{4}\right\rbrace \), then \(\sum_{x \in S}\left(\sin\left((x^2 + x + 5)\frac{\pi}{2}\right) - \cos\left((x^2 + x + 5)\pi\right)\right)\) is equal to ________."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\sin^{-1}\left(\frac{x + 1}{\sqrt{x^2 + 2x + 2}}\right) - \sin^{-1}\left(\frac{x}{\sqrt{x^2 + 1}}\right) = \frac{\pi}{4}\)",
    r"\(\tan^{-1}(x + 1) - \tan^{-1}x = \frac{\pi}{4} \Rightarrow \tan^{-1}\left(\frac{(x + 1) - x}{1 + (x + 1)x}\right) = \frac{\pi}{4}\)",
    r"\(\tan^{-1}\left(\frac{1}{1 + x^2 + x}\right) = \frac{\pi}{4} \Rightarrow \frac{1}{1 + x^2 + x} = 1\)",
    r"\(x^2 + x + 1 = 1 \Rightarrow x^2 + x = 0\)",
    r"\(\Rightarrow x = 0, -1 \Rightarrow S = \{0, -1\}\)",
    r"Now \(\sum_{x \in S}\left(\sin\left((x^2 + x + 5)\frac{\pi}{2}\right) - \cos\left((x^2 + x + 5)\pi\right)\right)\)",
    r"\(= \left(\sin\frac{5\pi}{2} - \cos 5\pi\right) + \left(\sin\frac{5\pi}{2} - \cos 5\pi\right) = (1 + 1) + (1 + 1) = 4\)"))

q(25, "Vector Algebra",
  p(r"Let \(\vec{a} = 3\hat{i} + \hat{j} - \hat{k}\) and \(\vec{c} = 2\hat{i} - 3\hat{j} + 3\hat{k}\). If \(\vec{b}\) is a vector such that \(\vec{a} = \vec{b} \times \vec{c}\) and \(|\vec{b}|^2 = 50\), then \(\left|72 - |\vec{b} + \vec{c}|^2\right|\) is equal to ________."),
  [],
  {"value": 66, "tolerance": 0},
  p(r"\(\vec{a} = \vec{b} \times \vec{c}\)",
    r"\(\Rightarrow |\vec{a}|^2 = |\vec{b} \times \vec{c}|^2\)",
    r"\(\Rightarrow |\vec{a}|^2 = |\vec{b}|^2|\vec{c}|^2\sin^2\theta\)",
    r"\(\Rightarrow 11 = (50)(22)\sin^2\theta\)",
    r"\(\Rightarrow \sin^2\theta = \frac{1}{100} \Rightarrow \cos^2\theta = 1 - \frac{1}{100} = \frac{99}{100}\)",
    r"Now \(\left|72 - |\vec{b} + \vec{c}|^2\right| = \left|72 - \left(50 + 22 + 2\sqrt{50}\sqrt{22}\cos\theta\right)\right|\)",
    r"\(= \left|72 - 72 - 2\sqrt{50}\sqrt{22} \cdot \frac{\sqrt{99}}{10}\right|\)",
    r"\(= \left|\frac{-2 \times 5\sqrt{2} \times 3 \times 11\sqrt{2}}{10}\right|\)",
    r"\(= 66\)"))

at(16)

q(26, "Permutations and Combinations",
  p(r"The number of seven digit positive integers formed using the digits 1, 2, 3 and 4 only and sum of the digits equal to 12 is ________."),
  [],
  {"value": 413, "tolerance": 0},
  p(r"\(x_1 + x_2 + x_3 + x_4 + x_5 + x_6 + x_7 = 12\) where \(x_i \in \{1, 2, 3, 4\}\)",
    r"Number of solution \(=\) coefficient of \(x^{12}\) in \((x^1 + x^2 + x^3 + x^4)^7\)",
    r"\(=\) coefficient of \(x^5\) in \((1 + x + x^2 + x^3)^7\)",
    r"\(=\) coefficient of \(x^5\) in \(\frac{(1 - x^4)^7}{(1 - x)^7}\)",
    r"\(=\) coefficient of \(x^5\) in \((1 - 7x^4)(1 - x)^{-7}\)",
    r"\(=\) coefficient of \(x^5\) in \((1 - 7x^4)\sum_{r=0}^{\infty}{}^{7+r-1}C_r\,x^r\)",
    r"\(= {}^{11}C_5 - 7 \times {}^7C_1\)",
    r"\(= 462 - 49 = 413\)",
    r"Alternate : &nbsp; \(x_1 + x_2 + x_3 + x_4 + x_5 + x_6 + x_7 = 12\)",
    "<table>"
    "<tr><td>Case-I</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>3</td><td>4</td></tr>"
    "<tr><td>Case-II</td><td>1</td><td>1</td><td>1</td><td>1</td><td>2</td><td>2</td><td>4</td></tr>"
    "<tr><td>Case-III</td><td>1</td><td>1</td><td>2</td><td>2</td><td>2</td><td>2</td><td>2</td></tr>"
    "<tr><td>Case-IV</td><td>1</td><td>1</td><td>1</td><td>2</td><td>2</td><td>2</td><td>3</td></tr>"
    "<tr><td>Case-V</td><td>1</td><td>1</td><td>1</td><td>1</td><td>2</td><td>3</td><td>3</td></tr>"
    "</table>",
    r"\(\frac{7!}{5!} + \frac{7!}{4!\,2!} + \frac{7!}{2!\,5!} + \frac{7!}{3!\,3!} + \frac{7!}{4!\,2!}\)",
    r"\(= 42 + 105 \times 2 + \frac{7 \times 6}{2} + \frac{7 \times 6 \times 5 \times 4}{3 \times 2}\)",
    r"\(= 42 + 210 + 21 + 140\)",
    r"\(= 413\)"))

q(27, "Three Dimensional Geometry",
  p(r"Let the image of the point \(\left(\frac{5}{3}, \frac{5}{3}, \frac{8}{3}\right)\) in the plane \(x - 2y + z - 2 = 0\) be P. If the distance of the point \(Q(6, -2, \alpha)\), \(\alpha \gt 0\), from P is 13, then \(\alpha\) is equal to ________."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"Image of \(\left(\frac{5}{3}, \frac{5}{3}, \frac{8}{3}\right)\) in plane \(x - 2y + z - 2 = 0\)",
    r"\(\frac{x - \frac{5}{3}}{1} = \frac{y - \frac{5}{3}}{-2} = \frac{z - \frac{8}{3}}{1} = -2\left(\frac{\frac{5}{3} - \frac{10}{3} + \frac{8}{3} - 2}{1 + 4 + 1}\right)\)",
    r"\(\frac{x - \frac{5}{3}}{1} = \frac{y - \frac{5}{3}}{-2} = \frac{z - \frac{8}{3}}{1} = \frac{1}{3}\)",
    r"\(\therefore P(2, 1, 3)\)",
    r"\(PQ = \sqrt{16 + 9 + (\alpha - 3)^2} = 13\)",
    r"\(\Rightarrow 25 + (\alpha - 3)^2 = 169\)",
    r"\(\Rightarrow (\alpha - 3)^2 = 144\)",
    r"\(\Rightarrow \alpha - 3 = \pm 12\)",
    r"\(\Rightarrow \alpha = 15, -9\) &nbsp; (\(\alpha \gt 0\))",
    r"\(\Rightarrow \alpha = 15\)"))

at(17)

q(28, "Complex Numbers and Quadratic Equations",
  p(r"Let \(w = z\bar{z} + k_1 z + k_2 iz + \lambda(1 + i)\), \(k_1, k_2 \in R\). Let \(\text{Re}(w) = 0\) be the circle C of radius 1 in the first quadrant touching the line \(y = 1\) and the y-axis. If the curve \(\text{Im}(w) = 0\) intersects C at A and B, then \(30(AB)^2\) is equal to ________."),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\(w = x^2 + y^2 + k_1(x + iy) + k_2(ix - y) + \lambda(1 + i)\)",
    r"\(\text{Re}(w) = 0\)",
    r"\(x^2 + y^2 + k_1 x - k_2 y + \lambda = 0\) ............. (i)",
    img(28, 17, (190, 562, 535, 850), "A circle of radius 1 centred at (1, 2) in the first quadrant, touching the y-axis and the horizontal line y = 1; a slanted straight line through (-1, 0) and (0, 2) cuts the circle at A (near the y-axis) and B (upper right)"),
    r"Circle \(C : (x - 1)^2 + (y - 2)^2 = 1\)",
    r"\(x^2 + y^2 - 2x - 4y + 4 = 0\) ............. (ii)",
    r"compare (i) &amp; (ii), \(k_1 = -2,\ k_2 = 4\) and \(\lambda = 4\)",
    r"also \(\text{Im}(w) = 0\)",
    r"\(\Rightarrow k_1 y + k_2 x + \lambda = 0\)",
    r"\(\Rightarrow 4x - 2y + 4 = 0\)",
    r"\(\Rightarrow 2x - y + 2 = 0\) ............. (iii)",
    r"length of chord \(AB = 2\sqrt{r^2 - p^2}\)",
    r"\(\Rightarrow AB = 2\sqrt{1 - \left(\frac{2 - 2 + 2}{\sqrt{4 + 1}}\right)^2}\)",
    r"\(\Rightarrow AB = 2\sqrt{1 - \frac{4}{5}}\)",
    r"\(\Rightarrow AB^2 = \frac{4}{5}\)",
    r"\(\Rightarrow 30AB^2 = 24\)"))

at(18)

q(29, "Statistics",
  p("Let the mean of the data",
    "<table><tr><td>x</td><td>1</td><td>3</td><td>5</td><td>7</td><td>9</td></tr>"
    r"<tr><td>Frequency (f)</td><td>4</td><td>24</td><td>28</td><td>\(\alpha\)</td><td>8</td></tr></table>",
    r"be 5. If m and \(\sigma^2\) are respectively the mean deviation about the mean and the variance of the data, then \(\frac{3\alpha}{m + \sigma^2}\) is equal to ________."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\frac{4 + 72 + 28 \times 5 + 7\alpha + 72}{56 + 8 + \alpha} = 5 \Rightarrow \alpha = 16\)",
    r"\(\sum f_i = 80\)",
    r"M.D. \(= \frac{\sum f_i|x_i - 5|}{\sum f_i} = \frac{4 \times 4 + 24 \times 2 + 0 + 16 \times 2 + 8 \times 4}{80} = \frac{16}{10}\)",
    r"\(\sigma^2 = \frac{\sum f_i(x_i - 5)^2}{\sum f_i} = \frac{4 \times 16 + 24 \times 4 + 0 + 16 \times 4 + 8 \times 16}{80} = \frac{44}{10}\)",
    r"\(\frac{3\alpha}{m + \sigma^2} = \frac{3 \times 16}{\frac{16}{10} + \frac{44}{10}} = \frac{3 \times 16 \times 10}{60} = 8\)"))

q(30, "Binomial Theorem",
  p(r"Let \(\alpha\) be the constant term in the binomial expansion of \(\left(\sqrt{x} - \frac{6}{x^{3/2}}\right)^n\), \(n \le 15\). If the sum of the coefficients of the remaining terms in the expansion is 649 and the coefficient of \(x^{-n}\) is \(\lambda\alpha\), then \(\lambda\) is equal to ________."),
  [],
  {"value": 36, "tolerance": 0},
  p(r"General term \(= T_{r+1} = {}^nC_r(\sqrt{x})^{n-r}\left(-\frac{6}{x^{3/2}}\right)^r = {}^nC_r(-6)^r \cdot x^{\frac{n}{2} - \frac{r}{2} - \frac{3r}{2}} = {}^nC_r(-6)^r \cdot x^{\frac{n}{2} - 2r}\)",
    r"For constant term \(\frac{n}{2} - 2r = 0\)",
    r"\(r = \frac{n}{4}\)",
    r"Now \({}^nC_{n/4}(-6)^{n/4} = \alpha\) ............. (1)",
    "Sum of coefficients of remaining terms in the expansion = 649",
    r"\(\left(1 - \frac{6}{1}\right)^n - \alpha = 649\)",
    r"\((-5)^n - \alpha = 649\)",
    r"\(\alpha = (-5)^n - 649\) ............. (2)",
    r"\({}^nC_{n/4}(-6)^{n/4} = (-5)^n - 649\)",
    "here n will be multiple of 4",
    r"Let \(n = 4 \Rightarrow {}^nC_1(-6)^1 = (-5)^4 - 649\) which is true",
    "So value of n is 4",
    r"for coefficient of \(x^{-4}\), &nbsp; \(\frac{4}{2} - 2r = -4 \Rightarrow 2r = 6 \Rightarrow r = 3\)",
    r"coefficient of \(x^{-4} = {}^4C_3(-6)^3 = 4(-216) = \lambda\alpha \Rightarrow \lambda = -\frac{864}{\alpha}\)",
    r"and \(\alpha = (-5)^4 - 649 = 625 - 649 = -24\)",
    r"\(\therefore \lambda = \frac{864}{24} = 36\)"))

paper.save()
