"""JEE Advanced 2020 Paper 1, Maths (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-p1-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"Suppose a, b denote the distinct real roots of the quadratic polynomial \(x^2 + 20x - 2020\) and suppose c, d denote the distinct complex roots of the quadratic polynomial \(x^2 - 20x + 2020\), then the value of",
    r"\(ac(a - c) + ad(a - d) + bc(b - c) + bd(b - d)\) is"),
  opts("0", "8000", "8080", "16000"),
  ["D"],
  p(r"Now \(ac(a - c) + ad(a - d) + bc(b - c) + bd(b - d)\)",
    r"\(= a^2(c + d) - a(c^2 + d^2) + b^2(c + d) - b(c^2 + d^2)\)",
    r"\(= (a^2 + b^2)(c + d) - (a + b)(c^2 + d^2)\)",
    r"\(= \{(a + b)^2 - 2ab\}(c + d) - (a + b)\{(c + d)^2 - 2cd\}\)",
    r"\(= 16000\)"))

q(2, "Relations and Functions",
  p(r"If the function \(f: \mathbb{R} \to \mathbb{R}\) is defined by \(f(x) = |x|(x - \sin x)\), then which of the following statements is TRUE ?"),
  opts(r"\(f\) is one-one, but NOT onto", r"\(f\) is onto, but NOT one-one", r"\(f\) is BOTH one-one and onto", r"\(f\) is NEITHER one-one NOR onto"),
  ["C"],
  p(r"\(f(x) = |x|(x - \sin x)\) is odd function",
    r"\(\because f(-x) = -f(x)\)",
    r"Now \(f(x) = x^2 - x\sin x,\ x \ge 0\)",
    r"\(f'(x) = 2x - x\cos x - \sin x\)",
    r"\(f'(x) = (x - \sin x) + x(1 - \cos x) > 0\)",
    r"\(\therefore\) graph of \(y = f(x)\) is",
    img(2, 3, (170, 948, 380, 1085), "graph of y = |x|(x - sin x), passing through the origin and rising steeply for positive x and falling steeply for negative x"),
    "one-one and onto"))

q(3, "Application of Integrals",
  p(r"Let the functions \(f: \mathbb{R} \to \mathbb{R}\) and \(g: \mathbb{R} \to \mathbb{R}\) be defined by",
    r"\(f(x) = e^{x-1} - e^{-|x-1|}\) and \(g(x) = \frac{1}{2}\left(e^{x-1} + e^{1-x}\right)\)",
    r"Then the area of the region in the first quadrant bounded by the curves \(y = f(x)\), \(y = g(x)\) and \(x = 0\) is"),
  opts(r"\((2 - \sqrt{3}) + \frac{1}{2}(e - e^{-1})\)", r"\((2 + \sqrt{3}) + \frac{1}{2}(e - e^{-1})\)",
       r"\((2 - \sqrt{3}) + \frac{1}{2}(e + e^{-1})\)", r"\((2 + \sqrt{3}) + \frac{1}{2}(e + e^{-1})\)"),
  ["A"],
  p(img(3, 4, (170, 150, 650, 432), "the region between the curves y = g(x) and y = f(x) in the first quadrant, bounded on the left by x = 0, with g(0) = (e + e^-1)/2, the minimum point (1, 1) of g, and f meeting the x-axis at (1 + ln sqrt3, 0)"),
    r"\(= \int_0^1 g(x)\,dx + \int_1^{1+\ln\sqrt{3}} \{g(x) - f(x)\}\,dx\)",
    r"\(= \int_0^1 \frac{1}{2}\left(e^{x-1} + e^{1-x}\right)dx + \int_1^{1+\ln\sqrt{3}} \left\{\frac{1}{2}\left(e^{x-1} + e^{1-x}\right) - \left(e^{x-1} - e^{1-x}\right)\right\} dx\)",
    r"\(= \frac{1}{2}\int_0^1 \left(e^{x-1} + e^{1-x}\right)dx + \frac{1}{2}\int_1^{1+\ln\sqrt{3}} \left(3e^{1-x} - e^{x-1}\right)dx\)",
    r"\(= \frac{1}{2}\left[e^{x-1} - e^{1-x}\right]_0^1 - \frac{1}{2}\left[3e^{1-x} + e^{x-1}\right]_1^{1+\ln\sqrt{3}}\)",
    r"\(= \frac{1}{2}(e - e^{-1}) - \frac{1}{2}\left[2\sqrt{3} - 4\right] = \frac{e - e^{-1}}{2} + 2 - \sqrt{3}\)"))

at(4)

q(4, "Conic Sections",
  p(r"Let \(a\), \(b\) and \(\lambda\) be positive real numbers. Suppose P is an end point of the latus rectum of the parabola \(y^2 = 4\lambda x\), and suppose the ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\) passes through the point P. If the tangents to the parabola and the ellipse at the point P are perpendicular to each other, then the eccentricity of the ellipse is"),
  opts(r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{3}\)", r"\(\frac{2}{5}\)"),
  ["A"],
  p(img(4, 4, (170, 985, 385, 1120), "a parabola and an ellipse centred at the origin meeting at the point P(lambda, 2 lambda) at the end of the latus rectum"),
    r"\(y^2 = 4\lambda x \Rightarrow \left(\frac{dy}{dx}\right)_A = 1 = m_1\)",
    r"\(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1 \Rightarrow \left(\frac{dy}{dx}\right)_A = \frac{-b^2}{2a^2} = m_2\)",
    r"\(\Rightarrow m_1 m_2 = -1 \Rightarrow b^2 = 2a^2\)",
    r"and \(a^2 = b^2(1 - e^2)\)",
    r"\(\Rightarrow 1 = 2(1 - e^2)\)",
    r"\(e = \frac{1}{\sqrt{2}}\)"))

at(5)

q(5, "Probability",
  p(r"Let \(C_1\) and \(C_2\) be two biased coins such that the probabilities of getting head in a single toss are \(\frac{2}{3}\) and \(\frac{1}{3}\), respectively. Suppose \(\alpha\) is the number of heads that appear when \(C_1\) is tossed twice, independently, and suppose \(\beta\) is the number of heads that appear when \(C_2\) is tossed twice, independently. Then the probability that the roots of the quadratic polynomial \(x^2 - \alpha x + \beta\) are real and equal, is"),
  opts(r"\(\frac{40}{81}\)", r"\(\frac{20}{81}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{4}\)"),
  ["B"],
  p(r"Roots of equation \(x^2 - \alpha x + \beta = 0\) are real and equal when \(D = 0\)",
    r"\(\alpha^2 - 4\beta = 0\)",
    r"\(\alpha^2 = 4\beta\)",
    r"\((\alpha = 0, \beta = 0)\) or \((\alpha = 2, \beta = 1)\)",
    r"prob. \(= {}^2C_0\left(\frac{1}{3}\right)^2 \cdot {}^2C_0\left(\frac{2}{3}\right)^2 + {}^2C_2\left(\frac{2}{3}\right)^2 \cdot {}^2C_1\left(\frac{1}{3}\right)^1\left(\frac{2}{3}\right)\)",
    r"\(= \frac{1}{9} \times \frac{4}{9} + \frac{4}{9} \times \frac{4}{9} = \frac{20}{81}\)"))

q(6, "Application of Derivatives",
  p(r"Consider all rectangles lying in the region",
    r"\(\left\{(x, y) \in \mathbb{R} \times \mathbb{R} : 0 \le x \le \frac{\pi}{2}\ \text{and}\ 0 \le y \le 2\sin(2x)\right\}\)",
    r"and having one side on the x-axis. The area of the rectangle which has the maximum perimeter among all such rectangles, is"),
  opts(r"\(\frac{3\pi}{2}\)", r"\(\pi\)", r"\(\frac{\pi}{2\sqrt{3}}\)", r"\(\frac{\pi\sqrt{3}}{2}\)"),
  ["C"],
  p(img(6, 5, (290, 930, 620, 1135), "the curve y = 2 sin 2x on 0 to pi/2 with a rectangle ABCD having A(theta1, 0), B(theta2, 0) on the x-axis and D(theta1, 2 sin 2 theta1), C(theta2, 2 sin 2 theta2) on the curve"),
    r"\(2\sin 2\theta_1 = 2\sin 2\theta_2\)",
    r"\(2\theta_1 = \pi - 2\theta_2\)",
    r"\(\theta_2 = \frac{\pi}{2} - \theta_1\) ....(1)",
    r"Now perimeter \(p(\theta_1, \theta_2) = 2\{(\theta_2 - \theta_1) + 2\sin 2\theta_1\}\)",
    r"\(p(\theta_1) = 2\left[\frac{\pi}{2} - 2\theta_1 + 2\sin 2\theta_1\right]\)",
    r"\(p'(\theta_1) = 2(-2 + 4\cos 2\theta_1)\)",
    r"\(p''(\theta_1) = 2(-8\sin 2\theta_1)\)",
    r"for maximum perimeter \(p'(\theta_1) = 0\) and \(p''(\theta_1) \lt 0\)",
    r"\(\cos 2\theta_1 = \frac{1}{2} \Rightarrow 2\theta_1 = \frac{\pi}{3} \Rightarrow \theta_1 = \frac{\pi}{6}\)",
    r"Now area at \(\theta_1 = \frac{\pi}{6}\)",
    r"\(= (\theta_2 - \theta_1) \times 2\sin 2\theta_1\)",
    r"\(= \left(\frac{\pi}{2} - 2\theta_1\right) \cdot 2\sin 2\theta_1\)",
    r"\(= \left(\frac{\pi}{2} - \frac{\pi}{3}\right) \times 2\sin\frac{\pi}{3} = \frac{\pi}{6} \cdot \sqrt{3} = \frac{\pi}{2\sqrt{3}}\)"))

at(6)

q(7, "Continuity and Differentiability",
  p(r"Let the function \(f: \mathbb{R} \to \mathbb{R}\) be defined by \(f(x) = x^3 - x^2 + (x - 1)\sin x\) and let \(g: \mathbb{R} \to \mathbb{R}\) be an arbitrary function. Let \(fg: \mathbb{R} \to \mathbb{R}\) be the product function defined by \((fg)(x) = f(x)g(x)\). Then which of the following statements is/are TRUE?"),
  opts(r"If \(g\) is continuous at \(x = 1\), then \(fg\) is differentiable at \(x = 1\)",
       r"If \(fg\) is differentiable at \(x = 1\), then \(g\) is continuous at \(x = 1\)",
       r"If \(g\) is differentiable at \(x = 1\), then \(fg\) is differentiable at \(x = 1\)",
       r"If \(fg\) is differentiable at \(x = 1\), then \(g\) is differentiable at \(x = 1\)"),
  ["A", "C"],
  p(r"Differentiability of \(fg\) at \(x = 1\)",
    r"\((fg)'(1) = \lim_{h \to 0} \frac{fg(1 + h) - fg(1)}{h}\)",
    r"\(\lim_{h \to 0} \frac{\{(1 + h)^3 - (1 + h)^2 + h\sin(1 + h)\}g(1 + h) - 0}{h}\)",
    r"\(\lim_{h \to 0} \{(1 + h)^2 + \sin(1 + h)\}g(1 + h)\)",
    r"If \(g(x)\) is continuous at \(x = 1\) then \(\lim_{h \to 0} g(1 + h) = g(1)\)",
    r"so \(\lim_{h \to 0} (fg)'(1) = (1 + \sin 1)g(1)\)"),
  multi=True)

at(7)

q(8, "Matrices",
  p(r"Let \(M\) be a \(3 \times 3\) invertible matrix with real entries and let \(I\) denote the \(3 \times 3\) identity matrix. If \(M^{-1} = \text{adj}(\text{adj}\,M)\), then which of the following statements is/are ALWAYS TRUE?"),
  opts(r"\(M = I\)", r"\(\det M = 1\)", r"\(M^2 = I\)", r"\((\text{adj}\,M)^2 = I\)"),
  ["B", "C", "D"],
  p(r"\(M^{-1} = \text{Adj}(\text{Adj}\,M)\)",
    r"\(\text{Adj}\,M \cdot M^{-1} = \text{Adj}\,M \cdot \text{Adj}(\text{Adj}\,M)\)",
    r"\(\text{Adj}\,M \cdot M^{-1} = |\text{Adj}\,M|\,I\)",
    r"\(\text{Adj}\,M = |M|^2 M\) ........(1)",
    r"\(|\text{Adj}\,M| = ||M|^2 M| = |M|^6|M|\)",
    r"\(|M|^2 = |M|^7 \Rightarrow |M| \ne 0,\ |M| = 1\) ........(2)",
    r"by equation (1)",
    r"\(\text{Adj}\,M = M\)",
    r"\(M \cdot \text{Adj}\,M = M^2\)",
    r"\(|M|\,I = M^2 \Rightarrow M^2 = I\)",
    r"again by (1), (2) \(\text{Adj}\,M = M\)",
    r"\((\text{Adj}\,M)^2 = M^2 = I\)"),
  multi=True)

q(9, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S\) be the set of all complex numbers \(Z\) satisfying \(|z^2 + z + 1| = 1\). Then which of the following statements is/are TRUE?"),
  opts(r"\(\left|z + \frac{1}{2}\right| \le \frac{1}{2}\) for all \(z \in S\)", r"\(|z| \le 2\) for all \(z \in S\)",
       r"\(\left|z + \frac{1}{2}\right| \ge \frac{1}{2}\) for all \(z \in S\)", r"The set \(S\) has exactly four elements."),
  ["B", "C"],
  p(r"\(Z^2 + Z + 1 = e^{i\theta}\), \(\theta \in (-\pi, \pi]\)",
    r"\(Z^2 + Z + 1 - e^{i\theta} = 0\)",
    r"\(Z = \frac{-1 \pm \sqrt{4e^{i\theta} - 3}}{2}\) .....(i)",
    r"\(Z + \frac{1}{2} = \pm\sqrt{(4\cos\theta - 3) + i\,4\sin\theta}\)",
    r"\(\left|Z + \frac{1}{2}\right| = \left[(4\cos\theta - 3)^2 + (4\sin\theta)^2\right]^{1/4}\)",
    r"Now \(|25 - 24\cos\theta|^{1/4} \in [1, \sqrt{7}]\)",
    r"\(\left|Z + \frac{1}{2}\right| \in [1, \sqrt{7}]\), option (C) correct",
    "By equation (i)",
    r"\(|2Z| \le 1 + \sqrt{|4e^{i\theta} - 3|}\)",
    r"\(|2Z| \le 1 + (25 - 24\cos\theta)^{1/4}\)",
    r"\(|2Z| \le 1 + \sqrt{7} \lt 4\)",
    r"\(|Z| \le 2\), option (B) is correct"),
  multi=True)

at(9)

q(10, "Trigonometric Functions",
  p(r"Let \(x\), \(y\) and \(z\) be positive real numbers. Suppose \(x\), \(y\) and \(z\) are the lengths of the sides of a triangle opposite to its angles \(X\), \(Y\) and \(Z\), respectively. If",
    r"\[\tan\frac{X}{2} + \tan\frac{Z}{2} = \frac{2y}{x + y + z}\]",
    "then which of the following statements is/are TRUE?"),
  opts(r"\(2Y = X + Z\)", r"\(Y = X + Z\)", r"\(\tan\frac{X}{2} = \frac{x}{y + z}\)", r"\(x^2 + z^2 - y^2 = xz\)"),
  ["B", "C"],
  p(r"\(\tan\frac{X}{2} + \tan\frac{Z}{2} = \frac{2y}{x + y + z}\)",
    r"\(\frac{\Delta}{s(s - x)} + \frac{\Delta}{s(s - z)} = \frac{y}{s} \Rightarrow \Delta = (s - x)(s - z)\)",
    r"\(\Delta^2 = s(s - x)(s - y)(s - z) = (s - x)^2(s - z)^2\)",
    r"\(\Rightarrow y^2 = x^2 + z^2 \Rightarrow \angle Y = 90^\circ\)",
    r"\(\angle Y = \angle X + \angle Z\) option B is correct",
    r"Now \(\tan\frac{X}{2} = \frac{\Delta}{s(s - x)} = \frac{4\Delta}{(y + z + x)(y + z - x)} = \frac{4 \times \frac{1}{2}xz}{(y + z)^2 - x^2}\)",
    r"\(= \frac{2xz}{2z^2 + 2yz} = \frac{x}{z + y}\) option C is correct"),
  multi=True)

q(11, "Three Dimensional Geometry",
  p(r"Let \(L_1\) and \(L_2\) be the following straight lines.",
    r"\(L_1: \frac{x - 1}{1} = \frac{y}{-1} = \frac{z - 1}{3}\) and \(L_2: \frac{x - 1}{-3} = \frac{y}{-1} = \frac{z - 1}{1}\)",
    r"Suppose the straight line \(L: \frac{x - \alpha}{l} = \frac{y - 1}{m} = \frac{z - \gamma}{-2}\) lies in the plane containing \(L_1\) and \(L_2\), and passes through the point of intersection of \(L_1\) and \(L_2\). If the line \(L\) bisects the acute angle between the lines \(L_1\) and \(L_2\), then which of the following statements is/are TRUE?"),
  opts(r"\(\alpha - \gamma = 3\)", r"\(l + m = 2\)", r"\(\alpha - \gamma = 1\)", r"\(l + m = 0\)"),
  ["A", "B"],
  p(r"\(L_1: \frac{x - 1}{1} = \frac{y}{-1} = \frac{z - 1}{3} = \lambda \Rightarrow (\lambda + 1, -\lambda, 3\lambda + 1)\)",
    r"&amp; \(\frac{x - 1}{-3} = \frac{y}{-1} = \frac{z - 1}{1} = \mu \Rightarrow (-3\mu + 1, -\mu, \mu + 1)\)",
    r"Both intersect \(\Rightarrow (\lambda + 1, -\lambda, 3\lambda + 1) = (-3\mu + 1, -\mu, \mu + 1)\)",
    r"\(\Rightarrow \lambda + 3\mu = 0\)",
    r"\(\lambda = \mu \Rightarrow \lambda = \mu = 0\) and \(3\lambda = \mu\)",
    r"Both lines pass through \((1, 0, 1)\)",
    r"Direction ratio of the acute angle bisector between two lines is \((-1, -1, 2)\)",
    r"Hence equation of acute angle bisector between two lines \(L_1\) &amp; \(L_2\)",
    r"\(\frac{x - 1}{-1} = \frac{y - 0}{-1} = \frac{z - 1}{2} \Rightarrow \frac{x - \alpha}{l} = \frac{y - 1}{m} = \frac{z - \gamma}{-2}\)",
    r"\(\Rightarrow \alpha = 2\) &amp; \(\gamma = -1\)",
    r"and \(l = 1, m = 1 \Rightarrow \alpha - \gamma = 3,\ l + m = 2\)",
    "A &amp; B correct."),
  multi=True)

at(9)

q(12, "Integrals",
  p("Which of the following inequalities is/are TRUE ?"),
  opts(r"\(\int_0^1 x\cos x\,dx \ge \frac{3}{8}\)", r"\(\int_0^1 x\sin x\,dx \ge \frac{3}{10}\)",
       r"\(\int_0^1 x^2\cos x\,dx \ge \frac{1}{2}\)", r"\(\int_0^1 x^2\sin x\,dx \ge \frac{2}{9}\)"),
  ["A", "B", "D"],
  p(r"\(\cos x \approx 1 - \frac{x^2}{2} + \frac{x^4}{4}\) ..............",
    r"\(\Rightarrow \cos x \ge 1 - \frac{x^2}{2}\)",
    r"\(x\cos x \ge x - \frac{x^3}{2}\)",
    r"\(\int_0^1 x\cos x\,dx \ge \frac{1}{2} - \frac{1}{8} = \frac{3}{8}\) (A) correct",
    "Now",
    r"\(\sin x \cong x - \frac{x^3}{3!} + \frac{x^5}{5!}\) ..................",
    r"\(\sin x \ge x - \frac{x^3}{3!}\)",
    r"\(x\sin x \ge x^2 - \frac{x^4}{6}\)",
    r"\(\int_0^1 x\sin x\,dx \ge \frac{1}{3} - \frac{1}{6} \cdot \frac{1}{5} = \frac{9}{30} = \frac{3}{10}\) (B) correct",
    r"\(x^2\cos x \ge x^2\left(1 - \frac{x^2}{2}\right)\)",
    r"\(x^2\cos x \ge x^2 - \frac{1}{2}x^4\)",
    r"\(\int_0^1 x^2\cos x\,dx \ge \frac{1}{3} - \frac{1}{2} \cdot \frac{1}{5} = \frac{7}{30}\) (C) Wrong",
    r"Now \(x^2\sin x \ge x^2\left(x - \frac{x^3}{3!}\right)\)",
    r"\(\int_0^1 x^2\sin x\,dx \ge \frac{1}{4} - \frac{1}{6} \cdot \frac{1}{6} = \frac{8}{36} = \frac{2}{9}\) (D) Correct"),
  multi=True)

at(10)

q(13, "Sequences and Series",
  p(r"Let \(m\) be the minimum possible value of \(\log_3(3^{y_1} + 3^{y_2} + 3^{y_3})\), where \(y_1, y_2, y_3\) are real numbers for which \(y_1 + y_2 + y_3 = 9\). Let \(M\) be the maximum possible value of \((\log_3 x_1 + \log_3 x_2 + \log_3 x_3)\), where \(x_1, x_2, x_3\) are positive real numbers for which \(x_1 + x_2 + x_3 = 9\). Then the value of \(\log_2(m^3) + \log_3(M^2)\) is ______."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\left(\frac{3^{y_1} + 3^{y_2} + 3^{y_3}}{3}\right) \ge \left(3^{y_1} \cdot 3^{y_2} \cdot 3^{y_3}\right)^{1/3} = \left(3^{y_1 + y_2 + y_3}\right)^{1/3}\)",
    r"\(\Rightarrow 3^{y_1 + y_2 + y_3} \ge 81\) so \(m = \log_3(81) = 4\)",
    r"\(\log_3 x_1 + \log_3 x_2 + \log_3 x_3 = \log_3(x_1 \cdot x_2 \cdot x_3)\)",
    r"\(\because \frac{x_1 + x_2 + x_3}{3} \ge (x_1 \cdot x_2 \cdot x_3)^{1/3} \Rightarrow x_1 x_2 x_3 \le 27\)",
    r"\(M = \log_3 27 = 3\)",
    r"so \(\log_2(m^3) + \log_3(M^2) = 8\)"))

q(14, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots\) be a sequence of positive integers in arithmetic progression with common difference 2. Also, let \(b_1, b_2, b_3, \ldots\) be a sequence of positive integers in geometric progression with common ratio 2. If \(a_1 = b_1 = c\), then the number of all possible values of \(c\), for which the equality",
    r"\(2(a_1 + a_2 + \ldots + a_n) = b_1 + b_2 + \ldots + b_n\)",
    "holds for some positive integer n, is ______"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(2[a_1 + a_2 + \ldots + a_n] = b_1 + b_2 + \ldots + b_n\)",
    r"\(\Rightarrow 2\frac{n}{2}[2a_1 + (n - 1)\cdot 2] = \frac{b(2^n - 1)}{2 - 1}\)",
    r"\(\Rightarrow n[2c + 2n - 2] = c(2^n - 1)\)",
    r"\(\Rightarrow 2n[c + n - 1] = c(2^n - 1)\)",
    r"\(\Rightarrow c(2^n - 2n - 1) = 2n^2 - 2n\)",
    r"\(\Rightarrow c = \frac{2n^2 - 2n}{2^n - 2n - 1} \ge 1\) ..................(1)",
    r"\(\Rightarrow 2n(n - 1) \ge 2^n - 2n - 1\)",
    r"\(\Rightarrow 2n^2 + 1 \ge 2^n \Rightarrow n \le 6\)",
    r"now put \(n = 1, 2, \ldots 6\) in equation (1) and using \(c \in I\)",
    r"we get \(c = 12\), when \(n = 3\) (only one value of c)"))

at(11)

q(15, "Trigonometric Functions",
  p(r"Let \(f: [0, 2] \to \mathbb{R}\) be the function defined by",
    r"\(f(x) = (3 - \sin(2\pi x))\sin\left(\pi x - \frac{\pi}{4}\right) - \sin\left(3\pi x + \frac{\pi}{4}\right)\).",
    r"If \(\alpha, \beta \in [0, 2]\) are such that \(\{x \in [0, 2] : f(x) \ge 0\} = [\alpha, \beta]\), then the value of \(\beta - \alpha\) is ______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(3 - \sin 2\pi x > 0\ \ \forall x\)",
    r"\(\Rightarrow \sin\left(\pi x - \frac{\pi}{4}\right) - \sin\left(3\pi x + \frac{\pi}{4}\right) \ge 0\)",
    r"\(\Rightarrow 2\sin\left(-\pi x - \frac{\pi}{4}\right)\cos(2\pi x) \ge 0\)",
    r"\(\Rightarrow 2\sin\left(\pi x + \frac{\pi}{4}\right)\cos 2\pi x \le 0\)",
    r"Case I \(\sin\left(\pi x + \frac{\pi}{4}\right) \ge 0\) and \(\cos 2\pi x \le 0\)",
    r"\(\pi \times x + \frac{\pi}{4} \in \left[\frac{\pi}{4}, \pi\right] \cup \left[2\pi, 2\pi + \frac{\pi}{4}\right]\) and \(x \in \left[\frac{1}{4}, \frac{3}{4}\right] \cup \left[\frac{5}{4}, \frac{7}{4}\right]\)",
    r"\(\Rightarrow x \in \left[0, \frac{3}{4}\right] \cup \left[\frac{7}{4}, 2\right]\) and \(x \in \left[\frac{1}{4}, \frac{3}{4}\right] \cup \left[\frac{5}{4}, \frac{7}{4}\right]\)",
    r"\(\Rightarrow x \in \left[\frac{1}{4}, \frac{3}{4}\right]\) .... (i)",
    r"Case II \(\sin\left(\pi x + \frac{\pi}{4}\right) \lt 0\) and \(\cos 2\pi x > 0\)",
    r"\(\Rightarrow x \in \left[\frac{3}{4}, \frac{7}{4}\right]\) and \(\left[0, \frac{1}{4}\right] \cup \left[\frac{3}{4}, \frac{5}{4}\right] \cup \left[\frac{7}{4}, 2\right]\)",
    r"\(\Rightarrow x \in \left(\frac{3}{4}, \frac{5}{4}\right)\) .... (ii)",
    r"Hence \(x \in \left[\frac{1}{4}, \frac{5}{4}\right]\)"))

q(16, "Vector Algebra",
  p(r"In a triangle PQR, let \(\vec{a} = \overrightarrow{QR}\), \(\vec{b} = \overrightarrow{RP}\) and \(\vec{c} = \overrightarrow{PQ}\). If \(|\vec{a}| = 3\), \(|\vec{b}| = 4\) and \(\frac{\vec{a}\cdot(\vec{c} - \vec{b})}{\vec{c}\cdot(\vec{a} - \vec{b})} = \frac{|\vec{a}|}{|\vec{a}| + |\vec{b}|}\), then the value of \(|\vec{a} \times \vec{b}|^2\) is ______."),
  [],
  {"value": 108, "tolerance": 0},
  p(r"\(\vec{a} + \vec{b} + \vec{c} = 0\)",
    img(16, 11, (240, 1175, 390, 1320), "triangle PQR with P at the top, Q bottom left and R bottom right, and the vectors c from P to Q, b from R to P and a from Q to R"),
    r"\(\frac{\vec{a}\cdot(\vec{c} - \vec{b})}{\vec{c}\cdot(\vec{a} - \vec{b})} = \frac{-(\vec{b} + \vec{c})\cdot(\vec{c} - \vec{b})}{-(\vec{a} + \vec{b})\cdot(\vec{a} - \vec{b})} = \frac{|\vec{a}|}{|\vec{a}| + |\vec{b}|}\)",
    r"\(\Rightarrow \frac{|\vec{c}|^2 - |\vec{b}|^2}{|\vec{a}|^2 - |\vec{b}|^2} = \frac{3}{3 + 4} = \frac{3}{7}\)",
    r"\(\Rightarrow |\vec{c}|^2 = 13\)",
    r"\(\vec{a} + \vec{b} = -\vec{c} \Rightarrow |\vec{a} + \vec{b}|^2 = |-\vec{c}|^2\)",
    r"\(\Rightarrow |\vec{a}|^2 + |\vec{b}|^2 + 2\vec{a}\cdot\vec{b} = |\vec{c}|^2\)",
    r"\(\Rightarrow 9 + 16 + 2(\vec{a}\cdot\vec{b}) = 13\)",
    r"\(\vec{a}\cdot\vec{b} = -6\)",
    r"\(|\vec{a} \times \vec{b}|^2 + (\vec{a}\cdot\vec{b})^2 = |\vec{a}|^2|\vec{b}|^2\)",
    r"\(|\vec{a} \times \vec{b}|^2 + 36 = (9)(16) \Rightarrow |\vec{a} \times \vec{b}|^2 = 108\)"))

q(17, "Application of Derivatives",
  p(r"For a polynomial \(g(x)\) with real coefficients, let \(m_g\) denote the number of distinct real roots of \(g(x)\). Suppose \(S\) is the set of polynomials with real coefficients defined by",
    r"\(S = \{(x^2 - 1)^2(a_0 + a_1 x + a_2 x^2 + a_3 x^3) : a_0, a_1, a_2, a_3 \in \mathbb{R}\}\)",
    r"For a polynomial \(f\), let \(f'\) and \(f''\) denote its first and second order derivatives, respectively. Then the minimum possible value of \((m_{f'} + m_{f''})\), where \(f \in S\), is ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(f(x)\) is 7 degree polynomial in \(x\)",
    r"\(f'(x) = 2(x^2 - 1)2x(a_0 + a_1 x + a_2 x^2 + a_3 x^3) + (x^2 - 1)^2(a_1 + 2a_2 x + 3a_3 x^2)\)",
    r"\(f'(x) = (x^2 - 1)\left[4x(a_0 + a_1 x + a_2 x^2 + a_3 x^3) + (x^2 - 1)(a_1 + 2a_2 x + 3a_3 x^2)\right]\)",
    r"\(f'(x) = 0\) has at least 2 real roots",
    r"\(f'(x)\) is 6 degree polynomial in \(x\)",
    r"\(f''(x)\) is 5 degree polynomial in \(x\)",
    "has at least 1 real root.",
    r"so minimum value of \(m + n = 3\)"))

q(18, "Limits and Derivatives",
  p(r"Let \(e\) denote the base of the natural logarithm. The value of the real number \(a\) for which the right hand limit",
    r"\[\lim_{x \to 0^+} \frac{(1 - x)^{1/x} - e^{-1}}{x^a}\]",
    "is equal to a nonzero real number, is ______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\lim_{x \to 0^+} \frac{(1 - x)^{1/x}}{ax^{a-1}} \cdot \frac{d}{dx}\left[\frac{\ln(1 - x)}{x}\right] = \lim_{x \to 0^+} \frac{(1 - x)^{1/x}}{ax^{a-1}}\left[\frac{1}{x(x - 1)} - \frac{\ln(1 - x)}{x^2}\right]\)",
    r"\(= \lim_{x \to 0^+} \frac{(1 - x)^{1/x}}{ax^{a-1}}\left[\frac{x - (x - 1)\ln(1 - x)}{x^2(x - 1)}\right]\)",
    r"\(\lim_{x \to 0^+} \frac{(1 - x)^{1/x}\left\{ x + (x - 1)\left(x + \frac{x^2}{2} + \frac{x^3}{3} + \ldots\right)\right\}}{-a(1 - x)x^{a+1}}\)",
    r"\(= \lim_{x \to 0} \frac{(1 - x)^{1/x}\left\{\frac{x^2}{2} + x^3\left(\frac{1}{2} - \frac{1}{3}\right) + x^4\left(\frac{1}{3} - \frac{1}{4}\right) + \ldots\right\}}{-a(1 - x)x^{a+1}}\)",
    r"which is real number iff \(a + 1 = 2 \Rightarrow a = 1\)"))

paper.save()
