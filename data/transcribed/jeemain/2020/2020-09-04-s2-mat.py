"""4 Sep 2020 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-04-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Differential Equations",
  p(r"Let \(f : (0, \infty) \to (0, \infty)\) be a differentiable function such that \(f(1) = e\) and \(\lim_{t \to x}\frac{t^2 f^2(x) - x^2 f^2(t)}{t - x} = 0\). If \(f(x) = 1\), then \(x\) is equal to :"),
  opts(r"\(\frac{1}{e}\)", r"\(2e\)", r"\(\frac{1}{2e}\)", r"\(e\)"),
  ["A"],
  p(r"\(\lim_{t \to x}\frac{t^2 f^2(x) - x^2 f^2(t)}{t - x} = 0\)",
    "using L'Hospital",
    r"\(\lim_{t \to x}\frac{2t f^2(x) - x^2\, 2f(t) f'(t)}{1} = 0\)",
    r"\(x^2\, 2f(x) f'(x) - 2x f^2(x) = 0\)",
    r"\(2x f(x)[x f'(x) - f(x)] = 0\)",
    r"\(f(x) \ne 0\) so \(x f'(x) = f(x)\)",
    r"\(x\frac{dy}{dx} = y\)",
    r"\(\frac{1}{y}dy = \frac{1}{x}dx\)",
    r"Integration \(\ell n\, y = \ell n\, x + \ell n\, c\)",
    r"\(y = cx \Rightarrow f(x) = cx\)",
    r"Now \(f(1) = c = e\)",
    r"so \(f(x) = ex\)",
    r"now \(f(x) = 1\)",
    r"\(ex = 1 \Rightarrow x = \frac{1}{e}\)"))

q(2, "Sets",
  p(r"Contrapositive of the statement :",
    "'If a function f is differentiable at a, then it is also continuous at a', is :"),
  opts("If a function f is not continuous at a, then it is not differentiable at a.",
       "If a function f is continuous at a, then it is differentiable at a.",
       "If a function f is not continuous at a. then it is differentiable at a.",
       "If a function f is continuous at a, then it is not differentiable at a."),
  ["A"],
  p(r"Contrapositive of \(p \Rightarrow q\) is \(\sim q \Rightarrow \sim p\)"))

at(4)

q(3, "Differential Equations",
  p(r"The solution of the differential equation \(\frac{dy}{dx} - \frac{y + 3x}{\log_e(y + 3x)} + 3 = 0\) is",
    "(where C is a constant of integration)"),
  opts(r"\(x - 2\log_e(y + 3x) = C\)",
       r"\(x - \log_e(y + 3x) = C\)",
       r"\(y + 3x - \frac{1}{2}(\log_e x)^2 = C\)",
       r"\(y - \frac{1}{2}(\log_e(y + 3x))^2 = C\)"),
  ["D"],
  p(r"\(\frac{dy}{dx} - \frac{y + 3x}{\ln(y + 3x)} + 3 = 0\)",
    r"\(\frac{dy}{dx} + 3 = \frac{y + 3x}{\ln(y + 3x)}\)",
    r"\(\frac{d}{dx}(y + 3x) = \frac{y + 3x}{\ln(y + 3x)}\)",
    r"\(\int\frac{\ell n(y + 3x)}{(y + 3x)}d(y + 3x) = \int dx\)",
    r"Let \(\ln(y + 3x) = t\)",
    r"\(\frac{1}{(y + 3x)}d(y + 3x) = dt\)",
    r"\(\int t\,dt = \int dx\)",
    r"\(\frac{t^2}{2} = x + c\)",
    r"\(\frac{(\ell n(y + 3x))^2}{2} = x + c\)"),
  note="The printed option (4) has y where the working gives x (the working leads to x - (1/2)(log_e(y + 3x))^2 = C), and option (3) has log_e x; the answer key is option (4).")

q(4, "Binomial Theorem",
  p(r"If for some positive integer \(n\), the coefficients of three consecutive terms in the binomial expansion of \((1 + x)^{n+5}\) are in the ratio \(5 : 10 : 14\), then the largest coefficient in the expansion is :"),
  opts("330", "252", "792", "462"),
  ["D"],
  p(r"Let three consecutive terms be \(T_r,\ T_{r+1},\ T_{r+2}\)",
    r"Hence \(\frac{T_r}{T_{r+1}} = \frac{5}{10}\) and \(\frac{T_{r+1}}{T_{r+2}} = \frac{10}{14}\)",
    r"\(\frac{T_{r+1}}{T_r} = 2\) and \(\frac{{}^{n+5}C_r}{{}^{n+5}C_{r+1}} = \frac{5}{7}\)",
    r"\(\frac{{}^{n+5}C_r}{{}^{n+5}C_{r-1}} = 2\) and \(\frac{{}^{n+5}C_{r+1}}{{}^{n+5}C_r} = \frac{7}{5}\)",
    r"\(\frac{(n + 5) - r + 1}{r} = 2\) and \(\frac{(n + 5) - (r + 1) + 1}{r + 1} = \frac{7}{5}\)",
    r"\(n - r + 6 = 2r\) and \(\frac{n - r + 5}{r + 1} = \frac{7}{5}\)",
    r"\(n - 3r + 6 = 0\) ....... (i)",
    r"\(5n - 5r + 25 = 7r + 7\)",
    r"\(5n - 12r + 18 = 0\) .... (ii)",
    "Multiply equation (i) by 5",
    r"\(5n - 15r + 30 = 0\)",
    r"\(5n - 12r + 18 = 0\)",
    r"Subtracting, \(-3r + 12 = 0 \Rightarrow r = 4,\ n = 6\)",
    r"hence greatest coefficient will be of middle term \(= {}^{n+5}C_5 = {}^{11}C_5 = 462\)"))

at(5)

q(5, "Conic Sections",
  p(r"The circle passing through the intersection of the circles, \(x^2 + y^2 - 6x = 0\) and \(x^2 + y^2 - 4y = 0\), having its centre on the line, \(2x - 3y + 12 = 0\), also passes through the point :"),
  opts(r"\((1, -3)\)", r"\((-1, 3)\)", r"\((-3, 6)\)", r"\((-3, 1)\)"),
  ["C"],
  p(r"By family of circle, passing through intersection of given circle will be member of",
    r"\(S_1 + \lambda S_2 = 0\) family \((\lambda \ne 1)\)",
    r"\((x^2 + y^2 - 6x) + \lambda(x^2 + y^2 - 4y) = 0\)",
    r"\((\lambda + 1)x^2 + (\lambda + 1)y^2 - 6x - 4\lambda y = 0\)",
    r"\(x^2 + y^2 - \frac{6}{\lambda + 1}x - \frac{4\lambda}{\lambda + 1}y = 0\)",
    r"Centre \(\left(\frac{3}{\lambda + 1}, \frac{2\lambda}{\lambda + 1}\right)\)",
    r"centre lies on \(2x - 3y + 12 = 0\)",
    r"\(2\left(\frac{3}{\lambda + 1}\right) - 3\left(\frac{2\lambda}{\lambda + 1}\right) + 12 = 0\)",
    r"\(6\lambda + 18 = 0\)",
    r"\(\lambda = -3\)",
    r"Circle \(x^2 + y^2 + 3x - 6y = 0\)"))

q(6, "Probability",
  p("In a game two players A and B take turns in throwing a pair of fair dice starting with player A and total of scores on the two dice, in each throw is noted. A wins the game if he throws a total of 6 before B throws a total of 7 and B wins the game if he throws a total of 7 before A throws a total of six. The game stops as soon as either of the players wins. The probability of A winning the game is :"),
  opts(r"\(\frac{30}{61}\)", r"\(\frac{5}{6}\)", r"\(\frac{5}{31}\)", r"\(\frac{31}{61}\)"),
  ["A"],
  p(r"sum \(6 \to (1, 5), (5, 1), (3, 3), (2, 4), (4, 2)\)",
    r"sum \(4 \to (1, 6), (6, 1), (5, 2), (2, 5), (3, 4), (4, 3)\)",
    r"\(P(A\text{ wins}) = P(A) + P(\bar{A})\cdot P(\bar{B})\cdot P(A) + P(\bar{A})P(\bar{B})\cdot P(\bar{A})\cdot P(\bar{B})\cdot P(A) + \ldots\)",
    r"this is infinite G.P. with common ratio \(P(\bar{A}) \times P(\bar{B})\)",
    r"Probability A wins \(= \frac{P(A)}{1 - P(\bar{A})P(\bar{B})}\)",
    r"\(= \frac{\frac{5}{36}}{1 - \frac{31}{36}\cdot\frac{30}{36}} = \frac{30}{61}\)"))

at(6)

q(7, "Trigonometric Functions",
  p(r"The angle of elevation of a cloud C from a point P, 200 m above a still lake is \(30^\circ\). If the angle of depression of the image of C in the lake from the point P is \(60^\circ\), then PC (in m) is equal to"),
  opts("100", r"\(400\sqrt{3}\)", r"\(200\sqrt{3}\)", "400"),
  ["D"],
  p(img(7, 6, (170, 295, 560, 670),
        r"Diagram: point P is 200 m above the lake surface (Q is the point of the lake directly below P). Cloud C is at height x above the horizontal line PE through P, with E on the vertical through C, PE = y. The angle of elevation of C from P is 30 degrees. The image D of C in the lake is at depth x + 200 below the lake surface, and the angle of depression of D from P is 60 degrees."),
    r"\(\tan 30^\circ = \frac{x}{y} = \frac{1}{\sqrt{3}} \Rightarrow y = \sqrt{3}x\) and \(\tan 60^\circ = \frac{x + 400}{y}\)",
    r"\(x + 400 = 3x\)",
    r"\(2x = 400,\ x = 200\)",
    r"\(\sin 30^\circ = \frac{200}{PC} \Rightarrow PC = 400\)"))

q(8, "Continuity and Differentiability",
  p(r"The function \(f(x) = \begin{cases}\frac{\pi}{4} + \tan^{-1}x, & |x| \le 1 \\ \frac{1}{2}(|x| - 1), & |x| \gt 1\end{cases}\) is :"),
  opts(r"continuous on \(R - \{-1\}\) and differentiable on \(R - \{-1, 1\}\).",
       r"both continuous and differentiable on \(R - \{-1\}\).",
       r"both continuous and differentiable on \(R - \{1\}\)",
       r"continuous on \(R - \{1\}\) and differentiable on \(R - \{-1, 1\}\)."),
  ["D"],
  p(r"\(f(x) = \begin{cases}\frac{\pi}{4} + \tan^{-1}x, & |x| \le 1 \\ \frac{1}{2}(|x| - 1), & |x| \gt 1\end{cases}\)",
    "Graph of f(x) is",
    img(8, 7, (170, 285, 530, 545),
        r"Graph of f(x): for x less than -1 a falling straight line reaches the x-axis at the point (-1, 0), drawn as a solid dot. From there an S-shaped curve rises through the y-axis at pi/4 to a solid dot at x = 1 at height pi/2. Beyond x = 1 a rising straight line starts from an open circle at (1, 0)."),
    r"\(f(x)\) is continuous on \(R - \{1\}\)",
    r"\(f(x)\) is differentiable on \(R - \{-1, 1\}\)"))

at(7)

q(9, "Determinants",
  p(r"Suppose the vectors \(x_1, x_2\) and \(x_3\) are the solutions of the system of linear equations, \(Ax = b\) when the vector \(b\) on the right side is equal to \(b_1, b_2\) and \(b_3\) respectively. If",
    r"\(x_1 = \begin{bmatrix}1\\1\\1\end{bmatrix},\ x_2 = \begin{bmatrix}0\\2\\1\end{bmatrix},\ x_3 = \begin{bmatrix}0\\0\\1\end{bmatrix},\ b_1 = \begin{bmatrix}1\\0\\0\end{bmatrix},\ b_2 = \begin{bmatrix}0\\2\\0\end{bmatrix}\) and \(b_3 = \begin{bmatrix}0\\0\\2\end{bmatrix}\), then the determinant of A is equal to :"),
  opts(r"\(\frac{3}{2}\)", "4", r"\(\frac{1}{2}\)", "2"),
  ["D"],
  p(r"Let \(A = \begin{bmatrix}\alpha_1 & \alpha_2 & \alpha_3\\ \beta_1 & \beta_2 & \beta_3\\ \gamma_1 & \gamma_2 & \gamma_3\end{bmatrix}\)",
    r"\(Ax_1 = b_1 \Rightarrow \begin{bmatrix}\alpha_1 & \alpha_2 & \alpha_3\\ \beta_1 & \beta_2 & \beta_3\\ \gamma_1 & \gamma_2 & \gamma_3\end{bmatrix}\begin{bmatrix}1\\1\\1\end{bmatrix} = \begin{bmatrix}1\\0\\0\end{bmatrix}\)",
    r"\(\alpha_1 + \alpha_2 + \alpha_3 = 1\)",
    r"\(\beta_1 + \beta_2 + \beta_3 = 0\)",
    r"\(\gamma_1 + \gamma_2 + \gamma_3 = 0\)",
    r"similar \(2\alpha_2 + \alpha_3 = 0\) and \(\alpha_3 = 0\)",
    r"\(2\beta_2 + \beta_3 = 2\) and \(\beta_3 = 0\)",
    r"\(2\gamma_2 + \gamma_3 = 0\) and \(\gamma_3 = 2\)",
    r"\(\therefore\ \alpha_2 = 0,\ \beta_2 = 1,\ \gamma_2 = -1\),",
    r"\(\alpha_1 = 1,\ \beta_1 = -1,\ \gamma_1 = -1\)",
    r"\(A = \begin{vmatrix}1 & 0 & 0\\ -1 & 1 & 0\\ -1 & -1 & 2\end{vmatrix}\ \therefore\ |A| = 2\)"))

at(8)

q(10, "Sequences and Series",
  p(r"Let \(a_1, a_2, \ldots a_n\) be a given A.P. whose common difference is an integer and \(S_n = a_1 + a_2 + \ldots + a_n\). If \(a_1 = 1,\ a_n = 300\) and \(15 \le n \le 50\), then the ordered pair \((S_{n-4}, a_{n-4})\) is equal to :"),
  opts("(2490, 248)", "(2490, 249)", "(2480, 249)", "(2480, 248)"),
  ["A"],
  p(r"\(a_n = a_1 + (n - 1)d \Rightarrow 300 = 1 + (n - 1)d\)",
    r"\(\Rightarrow d = \frac{299}{(n - 1)} = \frac{13 \times 23}{(n - 1)} = \text{integer}\)",
    r"so \(n - 1 = \pm 13, \pm 23, \pm 299, \pm 1\)",
    r"\(\Rightarrow n = 14, -12, 24, -22, 300, -298, 2, 0\)",
    r"But \(n \in [15, 50] \Rightarrow n = 24 \Rightarrow d = 13\)",
    r"Hence \(S_{n-4} = S_{20} = \frac{20}{2}[2(1) + (20 - 1)(13)] = 10[2 + 247] = 2490\)",
    r"\(a_{n-4} = a_{20} = a_1 + 19d = 1 + 19 \times 13 = 1 + 247 = 248\)"))

q(11, "Sets",
  p(r"Let \(\bigcup_{i=1}^{50} X_i = \bigcup_{i=1}^{n} Y_i = T\), where each \(X_i\) contains 10 elements and each \(Y_i\) contains 5 elements. If each element of the set T is an element of exactly 20 of sets \(X_i\)'s and exactly 6 of sets \(Y_i\)'s then n is equal to :"),
  opts("45", "15", "30", "50"),
  ["C"],
  p(r"\(\bigcup_{i=1}^{50} X_i = \bigcup_{i=1}^{n} Y_i = Z\)",
    r"\(\therefore\ \frac{10 \times 50}{20} = \frac{5n}{6} \Rightarrow n = 30\)"))

q(12, "Application of Derivatives",
  p(r"The area (in sq. units) of the largest rectangle ABCD whose vertices A and B lie on the x-axis and vertices C and D lie on the parabola, \(y = x^2 - 1\) below the x-axis, is :"),
  opts(r"\(\frac{1}{3\sqrt{3}}\)", r"\(\frac{4}{3}\)", r"\(\frac{4}{3\sqrt{3}}\)", r"\(\frac{2}{3\sqrt{3}}\)"),
  ["C"],
  p(img(12, 8, (175, 950, 445, 1180),
        "Diagram: an upward-opening parabola with its vertex below the x-axis and the y-axis through it. A rectangle has its top side AB on the x-axis (B on the left, A on the right) and its bottom corners C (left) and D (right) on the parabola."),
    r"\(A(\alpha, 0),\ B(-\alpha, 0)\)",
    r"\(\Rightarrow D(\alpha, \alpha^2 - 1)\)",
    r"Area (ABCD) \(= (AB)(AD)\)",
    r"\(\Rightarrow S = (2\alpha)(1 - \alpha^2) = 2\alpha - 2\alpha^3\)",
    r"\(\frac{ds}{d\alpha} = 2 - 6\alpha^2 = 0 \Rightarrow \alpha^2 = \frac{1}{3} \Rightarrow \alpha = \frac{1}{\sqrt{3}}\)",
    r"Area \(= 2\alpha - 2\alpha^3 = \frac{2}{\sqrt{3}} - \frac{2}{3\sqrt{3}} = \frac{4}{3\sqrt{3}}\)"))

at(9)

q(13, "Conic Sections",
  p(r"Let \(x = 4\) be a directrix to an ellipse whose centre is at the origin and its eccentricity is \(\frac{1}{2}\). If \(P(1, \beta),\ \beta \gt 0\) is a point on this ellipse, then the equation of the normal to it at P is"),
  opts(r"\(7x - 4y = 1\)", r"\(4x - 2y = 1\)", r"\(8x - 2y = 5\)", r"\(4x - 3y = 2\)"),
  ["B"],
  p(r"\(\frac{a}{e} = 4 \Rightarrow a = 4e \Rightarrow a = 2\)",
    r"\(b^2 = a^2(1 - e^2) = 3\)",
    r"\((1, \beta)\) lies on \(\frac{x^2}{4} + \frac{y^2}{3} = 1 \Rightarrow \frac{1}{4} + \frac{\beta^2}{3} = 1 \Rightarrow \beta^2 = \frac{9}{4} \Rightarrow \beta = \frac{3}{2}\ (\because \beta \gt 0)\)",
    r"Normal at \((1, \beta) \Rightarrow \frac{a^2 x}{1} - \frac{b^2 y}{\beta} = a^2 - b^2 \Rightarrow 4x - \frac{3y}{\beta} = 1\)",
    r"so equation of normal is \(4x - 2y = 1\)"))

q(14, "Three Dimensional Geometry",
  p(r"The distance of the point \((1, -2, 3)\) from the plane \(x - y + z = 5\) measured parallel to the line \(\frac{x}{2} = \frac{y}{3} = \frac{z}{-6}\) is :"),
  opts(r"\(\frac{1}{7}\)", "7", "1", r"\(\frac{7}{5}\)"),
  ["C"],
  p(img(14, 9, (170, 745, 570, 1020),
        "Diagram: a horizontal line representing the plane, with a slanted line for x/2 = y/3 = z/(-6) crossing it. The point P(1, -2, 3) lies above the plane; a line from P parallel to the given line meets the plane at Q."),
    r"Equation PQ",
    r"\(\frac{x - 1}{2} = \frac{y + 2}{3} = \frac{z - 3}{-6} = \lambda\)",
    r"Let \(Q \equiv (2\lambda + 1,\ 3\lambda - 2,\ -6\lambda + 3)\)",
    r"Q lies on \(x - y + z = 5\)",
    r"\(\Rightarrow (2\lambda + 1) - (3\lambda - 2) + (-6\lambda + 3) = 5 \Rightarrow \lambda = \frac{1}{7} \Rightarrow Q \equiv \left(\frac{9}{7}, -\frac{11}{7}, \frac{15}{7}\right)\)",
    r"\(PQ = \sqrt{\left(1 - \frac{9}{7}\right)^2 + \left(-2 + \frac{11}{7}\right)^2 + \left(3 - \frac{15}{7}\right)^2} = 1\)"))

at(10)

q(15, "Straight Lines",
  p(r"If the perpendicular bisector of the line segment joining the points \(P(1, 4)\) and \(Q(k, 3)\) has y-intercept equal to \(-4\), then a value of k is :"),
  opts(r"\(\sqrt{15}\)", r"\(-4\)", r"\(-2\)", r"\(\sqrt{14}\)"),
  ["B"],
  p(r"Mid point PQ \(\left(\frac{k + 1}{2}, \frac{7}{2}\right)\)",
    r"and slope of PQ \(= \frac{1}{1 - k}\)",
    "so equation of perpendicular bisector of PQ",
    r"\(y - \frac{7}{2} = (k - 1)\left(x - \frac{k + 1}{2}\right)\) .........(1)",
    r"Now it's y intercept \(= -4\)",
    r"so equation (1) satisfy \((0, -4)\)",
    r"\(\Rightarrow -\frac{15}{2} = -\left(\frac{k^2 - 1}{2}\right)\)",
    r"\(k^2 = 16 \Rightarrow k = 4\)"),
  note="The working ends with k = 4, but k^2 = 16 gives k = +4 or -4 and only -4 is among the options; the answer key is option (2), -4.")

q(16, "Integrals",
  p(r"The integral \(\int_{\pi/6}^{\pi/3}\tan^3 x \cdot \sin^2 3x\,(2\sec^2 x \sin^2 3x + 3\tan x \sin 6x)\,dx\) is equal to :"),
  opts(r"\(-\frac{1}{9}\)", r"\(\frac{9}{2}\)", r"\(-\frac{1}{18}\)", r"\(\frac{7}{18}\)"),
  ["C"],
  p(r"\(\int_{\pi/6}^{\pi/3}\left(\frac{\frac{d}{dx}(\tan^4 x)}{2}\sin^4 3x + \tan^4 x \cdot \frac{\frac{d}{dx}(\sin^4 3x)}{2}\right)dx = \frac{1}{2}\int_{\pi/6}^{\pi/3}\frac{d}{dx}(\tan^4 x \cdot \sin^4 3x)\,dx\)",
    r"\(= \frac{1}{2}\left[\tan^4 x \cdot \sin^4 3x\right]_{\pi/6}^{\pi/3} = \frac{1}{2}\left[(\sqrt{3})^4 \times 0 - \frac{1}{(\sqrt{3})^4}\right] = -\frac{1}{2} \times \frac{1}{9} = -\frac{1}{18}\)"))

q(17, "Trigonometric Functions",
  p(r"The minimum value of \(2^{\sin x} + 2^{\cos x}\) is :"),
  opts(r"\(2^{-1 + \frac{1}{\sqrt{2}}}\)", r"\(2^{-1 + \sqrt{2}}\)", r"\(2^{1 - \sqrt{2}}\)", r"\(2^{1 - \frac{1}{\sqrt{2}}}\)"),
  ["D"],
  p(r"Using A.M. \(\ge\) G.M.",
    r"\(\frac{2^{\sin x} + 2^{\cos x}}{2} \ge \sqrt{2^{\sin x} \cdot 2^{\cos x}}\)",
    r"\(\frac{2^{\sin x} + 2^{\cos x}}{2} \ge 2^{\frac{\sin x + \cos x}{2}}\) ...(i)",
    r"Now \(-\sqrt{2} \le \sin x + \cos x \le \sqrt{2}\)",
    r"so \(-\frac{1}{\sqrt{2}} \le \frac{\sin x + \cos x}{2} \le \frac{1}{\sqrt{2}}\)",
    r"minimum value of \(2^{\frac{\sin x + \cos x}{2}} = 2^{-\frac{1}{\sqrt{2}}}\)",
    "so by (i)",
    r"minimum value of \(\frac{2^{\sin x} + 2^{\cos x}}{2} = 2^{-\frac{1}{\sqrt{2}}}\)",
    r"minimum value of \(2^{\sin x} + 2^{\cos x} = 2^1 \cdot 2^{-\frac{1}{\sqrt{2}}} = 2^{1 - \frac{1}{\sqrt{2}}}\)"))

at(11)

q(18, "Complex Numbers and Quadratic Equations",
  p(r"If a and b are real numbers such that \((2 + \alpha)^4 = a + b\alpha\), where \(\alpha = \frac{-1 + i\sqrt{3}}{2}\) then \(a + b\) is equal to :"),
  opts("33", "24", "9", "57"),
  ["C"],
  p(r"\((2 + \alpha)^4 = a + b\alpha\)",
    r"\((4 + \alpha^2 + 4\alpha)^2 = a + b\alpha\ \ \because\ 1 + \alpha = -\alpha^2\)",
    r"\(9\alpha^4 = a + b\alpha\)",
    r"\(9\alpha = a + b\alpha \Rightarrow a = 0,\ b = 9 \Rightarrow a + b = 9\)"))

q(19, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\lambda \ne 0\) be in R. If \(\alpha\) and \(\beta\) are the roots of the equation, \(x^2 - x + 2\lambda = 0\) and \(\alpha\) and \(\gamma\) are the roots of the equation, \(3x^2 - 10x + 27\lambda = 0\), then \(\frac{\beta\gamma}{\lambda}\) is equal to :"),
  opts("27", "36", "9", "18"),
  ["D"],
  p(r"Given \(3\alpha^2 - 10\alpha + 27\lambda = 0\) ....(i)",
    r"\(3\alpha^2 - 3\alpha + 6\lambda = 0\) ....(ii)",
    r"subtract \(-7\alpha + 21\lambda = 0\)",
    r"\(3\lambda = \alpha\)",
    r"by (ii) \(9\lambda^2 - 3\lambda + 2\lambda = 0\)",
    r"\(\Rightarrow \lambda = 0, \frac{1}{9}\)",
    r"\(\therefore\) given equation are \(x^2 - x + \frac{2}{9} = 0\) and \(3x^2 - 10x + 3 = 0\)",
    r"\(\therefore\ \alpha = \frac{1}{3},\ \beta = \frac{2}{3},\ \alpha = \frac{1}{3},\ \gamma = 3\)",
    r"\(\therefore\ \frac{\beta\gamma}{\lambda} = \frac{\frac{2}{3} \cdot 3}{\frac{1}{9}} = 18\)"))

at(12)

q(20, "Determinants",
  p("If the system of equations",
    r"\(x + y + z = 2\)",
    r"\(2x + 4y - z = 6\)",
    r"\(3x + 2y + \lambda z = \mu\)",
    "has infinitely many solutions, then :"),
  opts(r"\(\lambda + 2\mu = 14\)", r"\(2\lambda - \mu = 5\)", r"\(2\lambda + \mu = 14\)", r"\(\lambda - 2\mu = -5\)"),
  ["C"],
  p(r"\(D = 0 \Rightarrow \begin{vmatrix}1 & 1 & 1\\ 2 & 4 & -1\\ 3 & 2 & \lambda\end{vmatrix} = 0 \Rightarrow \lambda = \frac{9}{2}\)",
    r"\(D_3 = 0 \Rightarrow \begin{vmatrix}1 & 1 & 2\\ 2 & 4 & 6\\ 3 & 2 & \mu\end{vmatrix} = 0 \Rightarrow \mu = 5\)"),
  key="Verified on review (printed key: option 3)",
  note="The printed question stops after the three equations; the missing condition 'has infinitely many solutions, then :' is restored, as the working (D = 0, D3 = 0) and key require. D = 2 lambda - 9 = 0 and D3 = 2 mu - 10 = 0 give lambda = 9/2, mu = 5, so 2 lambda + mu = 14.")

q(21, "Straight Lines",
  p(r"Let PQ be a diameter of the circle \(x^2 + y^2 = 9\). If \(\alpha\) and \(\beta\) are the lengths of the perpendiculars from P and Q on the straight line, \(x + y = 2\) respectively, then the maximum value of \(\alpha\beta\) is ......"),
  [],
  {"value": 7, "tolerance": 0},
  p(r"Let \(P(3\cos\theta, 3\sin\theta)\ \therefore\ Q(-3\cos\theta, -3\sin\theta)\)",
    r"given line \(x + y - 2 = 0\)",
    r"\(\therefore\ \alpha = \frac{|3\cos\theta + 3\sin\theta - 2|}{\sqrt{2}}\)",
    r"\(\beta = \frac{|-3\cos\theta - 3\sin\theta - 2|}{\sqrt{2}}\)",
    r"\(\therefore\ \alpha\beta = \left|\frac{(3\cos\theta + 3\sin\theta - 2)\cdot(3\cos\theta + 3\sin\theta + 2)}{2}\right| = \left|\frac{9(1 + \sin 2\theta) - 4}{2}\right|\)",
    r"\(\therefore\) maximum \(\alpha\beta = 7\)"))

at(13)

q(22, "Statistics",
  p("If the variance of the following frequency distribution :",
    "Class : 10-20, 20-30, 30-40",
    "Frequency : 2, x, 2",
    r"is 50, then x is equal to ....."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(x_i\): 15, 25, 35 and \(f_i\): 2, \(x\), 2",
    r"\(\bar{x} = \frac{\Sigma f_i x_i}{\Sigma f_i} = \frac{30 + 25x + 70}{4 + x} = 25\)",
    r"\(\sigma^2 = 50 = \frac{\Sigma f_i x_i^2}{\Sigma f_i} - (\bar{x})^2\)",
    r"\(50 = \frac{450 + 625x + 2450}{4 + x} - (25)^2\)",
    r"\(50 = \frac{2900 + 625x}{4 + x} - 625 \Rightarrow 675(4 + x) = 2900 + 625x \Rightarrow 50x = 200 \Rightarrow x = 4\)"))

q(23, "Permutations and Combinations",
  p("A test consists of 6 multiple choice questions, each having 4 alternative answers of which only one is correct. The number of ways, in which a candidate answers all six questions such that exactly four of the answers are correct, is ......"),
  [],
  {"value": 135, "tolerance": 0},
  p(r"No. of ways of giving wrong answer \(= 3\)",
    r"required no. of ways \(= {}^6C_4\,(1)^4 \times (3)^2\)",
    r"\(= 15(9) = 135\)"))

q(24, "Integrals",
  p(r"Let \(\{x\}\) and \([x]\) denote the fractional part of x and the greatest integer \(\le x\) respectively of a real number x. If \(\int_0^n \{x\}dx,\ \int_0^n [x]dx\) and \(10(n^2 - n)\), \((n \in N,\ n \gt 1)\) are three consecutive terms of a G.P. then n is equal to ......"),
  [],
  {"value": 21, "tolerance": 0},
  p(r"\(\int_0^n \{x\}dx = n\int_0^1 x\,dx = n\left(\frac{x^2}{2}\right)_0^1 = \frac{n}{2}\)",
    r"and \(\int_0^n [x]dx = \int_0^n (x - \{x\})dx = \left(\frac{x^2}{2}\right)_0^n - \int_0^n \{x\}dx = \frac{n^2}{2} - \frac{n}{2}\)",
    r"now \(\frac{n}{2}, \frac{n^2 - n}{2}\) and \(10(n^2 - n)\) are in Geometric progression",
    r"\(\Rightarrow \left(\frac{n^2 - n}{2}\right)^2 = \frac{n}{2} \cdot 10(n^2 - n)\)",
    r"\(\Rightarrow \frac{n^2(n - 1)^2}{4} = 5n^2(n - 1)\)",
    r"\(\Rightarrow n - 1 = 20 \Rightarrow n = 21\)"))

at(14)

q(25, "Vector Algebra",
  p(r"If \(\vec{a} = 2\hat{i} + \hat{j} + 2\hat{k}\), then the value of \(|\hat{i} \times (\vec{a} \times \hat{i})|^2 + |\hat{j} \times (\vec{a} \times \hat{j})|^2 + |\hat{k} \times (\vec{a} \times \hat{k})|^2\) is equal to :"),
  [],
  {"value": 18, "tolerance": 0},
  p(r"Let \(\vec{a} = x\hat{i} + y\hat{j} + z\hat{k}\)",
    r"\(\hat{i} \times (\vec{a} \times \hat{i}) = (\hat{i} \cdot \hat{i})\vec{a} - (\vec{a} \cdot \hat{i})\hat{i} = y\hat{j} + z\hat{k}\)",
    r"similarly \(\hat{j} \times (\vec{a} \times \hat{j}) = x\hat{i} + z\hat{k}\) and \(\hat{k} \times (\vec{a} \times \hat{k}) = x\hat{i} + y\hat{j}\)",
    r"\(|\hat{i} \times (\vec{a} \times \hat{i})|^2 + |\hat{j} \times (\vec{a} \times \hat{j})|^2 + |\hat{k} \times (\vec{a} \times \hat{k})|^2\)",
    r"\(|y\hat{j} + z\hat{k}|^2 + |x\hat{i} + z\hat{k}|^2 + |x\hat{i} + y\hat{j}|^2 = 2|\vec{a}|^2 = 2(9) = 18\)"))

paper.save()
