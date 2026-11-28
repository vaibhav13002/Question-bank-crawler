"""31 Jan 2023 Shift 2, Maths (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-31-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Integrals",
  p(r"If \(\phi(x) = \frac{1}{\sqrt{x}}\int_{\pi/4}^{x}\left(4\sqrt{2}\sin t - 3\phi'(t)\right)dt,\ x > 0\), then \(\phi'\left(\frac{\pi}{4}\right)\) is equal to"),
  opts(r"\(\frac{4}{6 + \sqrt{\pi}}\)", r"\(\frac{8}{6 + \sqrt{\pi}}\)", r"\(\frac{8}{\sqrt{\pi}}\)", r"\(\frac{4}{6 - \sqrt{\pi}}\)"),
  ["B"],
  p(r"\(\phi(x) = \frac{1}{\sqrt{x}}\int_{\pi/4}^{x}\left(4\sqrt{2}\sin t - 3\phi'(t)\right)dt\) ___(1)",
    r"\(\sqrt{x}\,\phi(x) = \int_{\pi/4}^{x}\left(4\sqrt{2}\sin t - 3\phi'(t)\right)dt\)",
    "Differentiate both side w.r.t. x",
    r"\(\frac{1}{2\sqrt{x}}\phi(x) + \sqrt{x}\,\phi'(x) = \left(4\sqrt{2}\sin x - 3\phi'(x)\right)(1) - 0\) ___(2)",
    r"Put \(x = \pi/4 \Rightarrow \phi(\pi/4) = 0\) (from equation 1)",
    r"Now when \(x = \pi/4 \Rightarrow \sqrt{\frac{\pi}{4}}\,\phi'\left(\frac{\pi}{4}\right) = 4\sqrt{2}\cdot\frac{1}{\sqrt{2}} - 3\phi'\left(\frac{\pi}{4}\right)\) (from equation 2)",
    r"\(\Rightarrow \phi'\left(\frac{\pi}{4}\right)\left(3 + \sqrt{\frac{\pi}{4}}\right) = 4\)",
    r"\(\Rightarrow \phi'\left(\frac{\pi}{4}\right) = \frac{8}{6 + \sqrt{\pi}}\)"))

q(62, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \((3y^2 - 5x^2)y\,dx + 2x(x^2 - y^2)dy = 0\) such that \(y(1) = 1\). Then \(|(y(2))^3 - 12y(2)|\) is equal to :"),
  opts("64", r"\(32\sqrt{2}\)", "32", r"\(16\sqrt{2}\)"),
  ["B"],
  p(r"\((3y^2 - 5x^2)y\,dx + 2x(x^2 - y^2)dy = 0\)",
    r"\(\Rightarrow \frac{dy}{dx} = \frac{y(5x^2 - 3y^2)}{2x(x^2 - y^2)}\)",
    "This is homogeneous",
    r"Let \(y = tx \Rightarrow \frac{dy}{dx} = t + x\frac{dt}{dx}\)",
    r"\(t + x\frac{dt}{dx} = \frac{(tx)(5x^2 - 3t^2x^2)}{2x(x^2 - t^2x^2)} = \frac{t(5 - 3t^2)}{2(1 - t^2)}\)",
    r"\(x\frac{dt}{dx} = \frac{5t - 3t^3}{2 - 2t^2} - t = \frac{3t - t^3}{2 - 2t^2}\)",
    r"\(\int\frac{2(1 - t^2)}{3t - t^3}dt = \int\frac{1}{x}dx\)",
    r"Let \(3t - t^3 = z \Rightarrow 3(1 - t^2)dt = dz\)",
    r"\((1 - t^2)dt = \frac{1}{3}dz\)",
    r"\(\frac{2}{3}\int\frac{dz}{z} = \int\frac{1}{x}dx\)",
    r"\(\frac{2}{3}\ln(z) = \ln x + \ln c\)",
    r"\(z^{2/3} = cx \Rightarrow z = c^{3/2}x^{3/2}\)",
    r"\(\Rightarrow 3t - t^3 = c^{3/2}x^{3/2}\)",
    r"Now \(t = y/x \Rightarrow \frac{3y}{x} - \frac{y^3}{x^3} = c^{3/2}x^{3/2}\)",
    r"When \(x = 1,\ y = 1 \Rightarrow c^{3/2} = 2\)",
    r"\(3\frac{y}{x} - \frac{y^3}{x^3} = 2x^{3/2}\)",
    r"\(3x^2y - y^3 = 2x^{9/2}\)",
    r"Put \(x = 2\)  \(12y(2) - y(2)^3 = 2(2)^{9/2} = 32\sqrt{2}\)",
    "Ans. (2)"))

at(3)

q(63, "Three Dimensional Geometry",
  p(r"The foot of perpendicular from the origin O to a plane P which meets the co-ordinate axes at the point A, B, C is \((2, a, 4), a \in N\). If the volume of the tetrahedron OABC is 144 unit\(^3\), then which of the following points is NOT on P ?"),
  opts("(0, 4, 4)", "(3, 0, 4)", "(0, 6, 3)", "(2, 2, 4)"),
  ["B"],
  p(r"Equation of P : \(2(x - 2) + a(y - a) + 4(z - 4) = 0\)",
    r"\(\Rightarrow 2x + ay + 4z = 20 + a^2\)",
    r"\(\Rightarrow \frac{x}{\frac{20 + a^2}{2}} + \frac{y}{\frac{20 + a^2}{a}} + \frac{z}{\frac{20 + a^2}{4}} = 1\)",
    r"Volume of tetrahedron \(= \frac{1}{6}\left(\frac{20 + a^2}{2}\right)\left(\frac{20 + a^2}{a}\right)\left(\frac{20 + a^2}{4}\right) = 144\)",
    r"\(\Rightarrow \left(\frac{20 + a^2}{12}\right)^3 = 4a\)",
    r"Let \(a = 2k^3\)  \(\Rightarrow \left(\frac{20 + 4k^6}{12}\right)^3 = 8k^3\)",
    r"\(\Rightarrow \left(\frac{20 + 4k^6}{12}\right) = 2k\)",
    r"\(\Rightarrow k^6 + 5 = 6k\)",
    r"\(\Rightarrow k = 1 \Rightarrow a = 2\)",
    r"Equation of plane \(2x + 2y + 4z = 24\)",
    r"\(x + y + 2z = 12\)",
    r"all three point (0, 4, 4), (0, 6, 3), (2, 2, 4) satisfy equation of plane but (3, 0, 4) does not satisfy plane"))

at(4)

q(64, "Conic Sections",
  p(r"The set of all values of \(a^2\) for which the line \(x + y = 0\) bisects two distinct chords drawn from a point \(P\left(\frac{1 + a}{2}, \frac{1 - a}{2}\right)\) on the circle \(2x^2 + 2y^2 - (1 + a)x - (1 - a)y = 0\), is equal to :"),
  opts(r"\((8, \infty)\)", r"\((0, 4]\)", r"\((4, \infty)\)", r"\((2, 12]\)"),
  ["A"],
  p(img(64, 4, (170, 605, 520, 835), "Circle with the point P(alpha, beta) on it, two chords from P bisected by the line y = -x at (lambda, -lambda), and the other end Q (2 lambda - alpha, -2 lambda - beta) of one chord"),
    r"\(x^2 + y^2 - \left(\frac{1 + a}{2}\right)x - \left(\frac{1 - a}{2}\right)y = 0\)",
    r"Let \(\frac{1 + a}{2} = \alpha,\ \frac{1 - a}{2} = \beta\)",
    r"circle will be \(x^2 + y^2 - \alpha x - \beta y = 0\)",
    "Point Q will lie on circle",
    r"\((2\lambda - \alpha)^2 + (-2\lambda - \beta)^2 - \alpha(2\lambda - \alpha) - \beta(-2\lambda - \beta) = 0\)",
    r"\(\Rightarrow 4\lambda^2 + 3\lambda(\beta - \alpha) + (\alpha^2 + \beta^2) = 0\)",
    r"Now \(D > 0 \Rightarrow 9(\beta - \alpha)^2 - 4(4)(\alpha^2 + \beta^2) > 0\)",
    r"\(\Rightarrow 9a^2 - 16\left(\frac{1 + a^2}{2}\right) > 0\)",
    r"\(\Rightarrow a^2 > 8\)"))

at(5)

q(65, "Integrals",
  p(r"Let \(\alpha > 0\). If \(\int_0^{\alpha}\frac{x}{\sqrt{x + \alpha} - \sqrt{x}}dx = \frac{16 + 20\sqrt{2}}{15}\), then \(\alpha\) is equal to :"),
  opts("2", r"\(2\sqrt{2}\)", "4", r"\(\sqrt{2}\)"),
  ["A"],
  p(r"\(\int_0^{\alpha}\frac{x\left(\sqrt{\alpha + x} + \sqrt{x}\right)}{\alpha}dx = \frac{1}{\alpha}\left[\int_0^{\alpha}x\sqrt{\alpha + x}\,dx + \int_0^{\alpha}x^{3/2}dx\right]\)",
    r"Put \(\alpha + x = t^2 \Rightarrow dx = 2t\,dt\)",
    r"\(\frac{1}{\alpha}\left[\int_{\sqrt{\alpha}}^{\sqrt{2\alpha}}(t^2 - \alpha)2t^2dt + \frac{2\alpha^{3/2}}{5}\right]\)",
    r"\(\frac{1}{\alpha}\left[\frac{2t^5}{5} - \frac{2\alpha t^3}{3}\right]_{\sqrt{\alpha}}^{\sqrt{2\alpha}} + \frac{2\alpha^{3/2}}{5}\)",
    r"\(\frac{4\alpha\sqrt{2\alpha} + 10\alpha\sqrt{\alpha}}{15} = \frac{16 + 20\sqrt{2}}{15} \Rightarrow \alpha = 2\)"))

q(66, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots\) be an A.P. If \(a_7 = 3\), the product \((a_1a_4)\) is minimum and the sum of its first n terms is zero then \(n! - 4a_{n(n+2)}\) is equal to"),
  opts(r"\(\frac{381}{4}\)", "9", r"\(\frac{33}{4}\)", "24"),
  ["D"],
  p(r"\(a_7 = 3 = a + 6d\)",
    r"\(\Rightarrow a = 3 - 6d\)",
    r"\(a_1a_4 = a(a + 3d)\)",
    r"\(= (3 - 6d)(3 - 3d)\)",
    r"\(= 18d^2 - 27d + 9\)",
    r"\(d = \frac{27}{2 \times 18} = \frac{3}{4}\)",
    r"\(a = 3 - \frac{9}{2} = \frac{-3}{2}\)",
    r"\(S_n = \frac{n}{2}[2a + (n - 1)d] = 0\)",
    r"\(-3 + (n - 1)\frac{3}{4} = 0\)",
    r"\(\Rightarrow n = 5\)",
    r"Now \(n! - 4a_{n(n+2)} = 5! - 4a_{35}\)",
    r"\(= 120 - 4(a + 34d)\)",
    r"\(= 120 - 4\left(\frac{-3}{2} + 34 \times \frac{3}{4}\right)\)",
    r"\(= 120 + 6 - 102 = 24\)"))

at(6)

q(67, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to \infty}\frac{\left(\sqrt{3x + 1} + \sqrt{3x - 1}\right)^6 + \left(\sqrt{3x + 1} - \sqrt{3x - 1}\right)^6}{\left(x + \sqrt{x^2 - 1}\right)^6 + \left(x - \sqrt{x^2 - 1}\right)^6}x^3\)"),
  opts(r"is equal to \(\frac{27}{2}\)", "is equal to 9", "does not exist", "is equal to 27"),
  ["D"],
  p(r"\(\displaystyle\lim_{x \to \infty}x^3\frac{\left(\sqrt{3x + 1} + \sqrt{3x - 1}\right)^6 + \left(\sqrt{3x + 1} - \sqrt{3x - 1}\right)^6}{\left(x + \sqrt{x^2 - 1}\right)^6 + \left(x - \sqrt{x^2 - 1}\right)^6}\)",
    r"\((a + b)^6 + (a - b)^6 = 2(T_1 + T_3 + T_5 + T_7)\)",
    r"\(= 2({}^6C_0a^6 + {}^6C_2a^4b^2 + {}^6C_4a^2b^4 + {}^6C_6b^6)\)",
    r"\(\displaystyle\lim_{x \to \infty}\frac{\left(2(3x + 1)^3 + 30(3x + 1)^2(3x - 1) + 30(3x + 1)(3x - 1)^2 + 2(3x - 1)^3\right)x^3}{2x^6 + 30x^4(x^2 - 1) + 30x^2(x^2 - 1)^2 + (x^2 - 1)^3}\)",
    r"\(\displaystyle\lim_{x \to \infty}\frac{x^6\left[2(3 + 1/x)^3 + 30(3 + 1/x)^2(3 - 1/x) + 30(3 + 1/x)(3 - 1/x)^2 + 2(3 - 1/x)^3\right]}{x^6\left[2 + 30(1 - 1/x^2) + 30(1 - 1/x^2)^2 + 2(1 - 1/x^2)^3\right]}\)",
    r"\(= \frac{2(3)^3 + 30(3)^3 + 30(3)^3 + 2(3)^3}{2 + 30 + 30 + 2} = (3)^3 = 27\)"))

q(68, "Conic Sections",
  p(r"Let H be the hyperbola, whose foci are \(\left(1 \pm \sqrt{2}, 0\right)\) and eccentricity is \(\sqrt{2}\). Then the length of its latus rectum is :"),
  opts("3", r"\(\frac{5}{2}\)", "2", r"\(\frac{3}{2}\)"),
  ["C"],
  p(r"\(S(1 + \sqrt{2}, 0)\)  \(S'(1 - \sqrt{2}, 0)\)",
    r"\(SS' = 2ae = 2\sqrt{2} \Rightarrow ae = \sqrt{2} \Rightarrow a\sqrt{2} = \sqrt{2} \Rightarrow a = 1\)",
    r"L.R. \(= \frac{2b^2}{a} = \frac{2a^2(e^2 - 1)}{a} = 2a(e^2 - 1) = 2\)"))

q(69, "Sets",
  p(r"The number of values of \(r \in \{p, q, \sim p, \sim q\}\) for which \(((p \wedge q) \Rightarrow (r \vee q)) \wedge ((p \wedge r) \Rightarrow q)\) is a tautology, is :"),
  opts("1", "2", "4", "3"),
  ["B"],
  p(r"\(p \wedge q \to (r \vee q) \wedge ((p \wedge r) \to q)\)",
    r"we know \(p \to q \equiv \sim p \vee q\)",
    r"Hence \((p \wedge r) \to q \equiv \sim(p \wedge r) \vee q\)",
    r"\(\equiv (\sim p \vee \sim r) \vee q\)",
    r"\(\Rightarrow p \wedge q \to (r \vee q) \wedge ((\sim p \vee \sim r) \vee q)\)",
    r"\(\Rightarrow \sim(p \wedge q) \vee (r \vee q) \wedge ((\sim p \vee \sim r) \vee q)\)",
    r"\(\Rightarrow (\sim p \vee \sim q) \vee (r \vee q) \wedge ((\sim p \vee \sim r) \vee q)\)",
    r"\(\Rightarrow (\sim p \vee (\sim q \vee r \vee q) \wedge ((\sim p \vee \sim r) \vee q))\)",
    r"\(\Rightarrow (\sim p \vee t) \wedge ((\sim p \vee \sim r) \vee q)\)",
    r"\(\Rightarrow \sim p \vee \sim r \vee q\)",
    r"When \(r = \sim p\) or \(r = q \Rightarrow \sim p \vee \sim r \vee q = t\)"))

at(7)

q(70, "Relations and Functions",
  p("Among the relations",
    r"\(S = \{(a, b) : a, b \in R - \{0\},\ 2 + \frac{a}{b} > 0\}\) and \(T = \{(a, b) : a, b \in R,\ a^2 - b^2 \in Z\}\),"),
  opts("S is transitive but T is not", "both S and T are symmetric", "neither S nor T is transitive", "T is symmetric but S is not"),
  ["D"],
  p(r"\(a\,T\,b \Rightarrow a^2 - b^2 \in I\) always true Hence equivalence",
    r"\(a\,S\,b \Rightarrow 2 + \frac{a}{b} > 0\) not symmetric when \(a = 2, b = -6\)",
    r"When \(a = -8,\ b = 6,\ c = 3\)",
    r"Clearly \((-8, 6) \in S\), \((6, 3) \in S\) but \((-8, 3) \notin S\)",
    "Hence not transitive."))

q(71, "Relations and Functions",
  p(r"The absolute minimum value, of the function \(f(x) = |x^2 - x + 1| + [x^2 - x + 1]\), where \([t]\) denotes the greatest integer function, in the interval \([-1, 2]\), is"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{1}{4}\)", r"\(\frac{5}{4}\)", r"\(\frac{3}{4}\)"),
  ["D"],
  p(r"\(f(x) = [x^2 - x + 1] + |x^2 - x + 1|\)   \(x \in [-1, 2]\)",
    r"Let \(t = x^2 - x + 1\)   \(x \in [-1, 2]\)",
    img(71, 7, (170, 710, 340, 885), "Upward parabola t = x^2 - x + 1 over x from -1 to 2, with its minimum at x = 1/2"),
    r"\(t \in \left[(1/2)^2 - 1/2 + 1,\ (2)^2 - 2 + 1\right]\)",
    r"\(t \in [3/4, 3]\)",
    r"\(y = f(x) = [t] + |t|\)  \(t \in [3/4, 3]\)",
    r"\(y = \begin{cases} t & \frac{3}{4} \le t < 1 \\ t + 1 & 1 \le t < 2 \\ t + 2 & 2 \le t < 3 \\ 6 & t = 3 \end{cases}\)",
    r"\(f(x)_{\min} = 3/4\)   Ans. (4)"))

q(72, "Inverse Trigonometric Functions",
  p(r"Let \((a, b) \subset (0, 2\pi)\) be the largest interval for which \(\sin^{-1}(\sin\theta) - \cos^{-1}(\sin\theta) > 0,\ \theta \in (0, 2\pi)\), holds. If \(\alpha x^2 + \beta x + \sin^{-1}(x^2 - 6x + 10) + \cos^{-1}(x^2 - 6x + 10) = 0\) and \(\alpha - \beta = b - a\), then \(\alpha\) is equal to;"),
  opts(r"\(\frac{\pi}{8}\)", r"\(\frac{\pi}{48}\)", r"\(\frac{\pi}{16}\)", r"\(\frac{\pi}{12}\)"),
  ["D"],
  p(r"\(\sin^{-1}(\sin\theta) - \cos^{-1}(\sin\theta) > 0,\ \theta \in (0, 2\pi)\)",
    r"\(\sin^{-1}(\sin\theta) - (\pi/2 - \sin^{-1}(\sin\theta)) > 0\)",
    r"\(\sin^{-1}(\sin\theta) > \pi/4 \Rightarrow \theta \in (\pi/4, 3\pi/4)\)",
    img(72, 8, (170, 165, 500, 400), "Graph of y = sin^-1(sin theta): a zigzag line rising to pi/2, with the level y = pi/4 cutting it at theta = pi/4 and 3 pi/4"),
    r"\((a, b) = \left(\frac{\pi}{4}, \frac{3\pi}{4}\right) \Rightarrow b - a = \frac{\pi}{2} \Rightarrow \alpha - \beta = \frac{\pi}{2}\) _____(1)",
    r"Now \(\alpha x^2 + \beta x + \sin^{-1}(x^2 - 6x + 10) + \cos^{-1}(x^2 - 6x + 10) = 0\)",
    r"\(x^2 - 6x + 10 = 1 + (x - 3)^2 \ge 1\)",
    r"Hence \(x = 3\) is only possible sol.",
    r"\(9\alpha + 3\beta + \pi/2 = 0\) _____(2)",
    r"On solving 1 and 2 we get \(\alpha = \frac{\pi}{12}\)"))

at(8)

q(73, "Statistics",
  p(r"Let the mean and standard deviation of marks of class A of 100 students be respectively 40 and \(\alpha\ (> 0)\), and the mean and standard deviation of marks of class B of n students be respectively 55 and \(30 - \alpha\). If the mean and variance of the marks of the combined class of \(100 + n\) students are respectively 50 and 350, then the sum of variances of classes A and B is"),
  opts("500", "450", "650", "900"),
  ["A"],
  p("<table><tr><th>A</th><th>B</th><th>A + B</th></tr>"
    r"<tr><td>\(\bar{x}_1 = 40\)</td><td>\(\bar{x}_2 = 55\)</td><td>\(\bar{x} = 50\)</td></tr>"
    r"<tr><td>\(\sigma_1 = \alpha\)</td><td>\(\sigma_2 = 30 - \alpha\)</td><td>\(\sigma_2 = 350\)</td></tr>"
    r"<tr><td>\(n_1 = 100\)</td><td>\(n_2 = n\)</td><td>\(100 + n\)</td></tr></table>",
    r"\(\bar{x} = \frac{100 \times 40 + 55n}{100 + n} = 50\)",
    r"\(\Rightarrow n = 200\)",
    r"\(\sigma_1^2 = \frac{\sum x_i^2}{100} - 40^2 = \alpha^2\)",
    r"\(\sigma_2^2 = \frac{\sum y_i^2}{200} - 55^2 = (30 - \alpha)^2\)",
    r"\(\sigma^2 = \frac{\sum x_i^2 + \sum y_i^2}{300} - 50^2 = 350^2\)",
    r"\(350^2 = \frac{(1600 + \alpha^2) \times 100 + \left[3025 + (30 - \alpha)^2\right] \times 200}{300} - 50^2\)",
    r"on solving \(\alpha^2 - 40\alpha + 300 = 0\)",
    r"\(\Rightarrow \alpha = 10\) or \(30\)",
    r"\(\alpha = 30\) is not possible",
    r"\(\sigma_1^2 + \sigma_2^2 = 10^2 + 20^2 = 500\)"))

at(9)

q(74, "Relations and Functions",
  p(r"Let \(f : R - \{2, 6\} \to R\) be real valued function defined as \(f(x) = \frac{x^2 + 2x + 1}{x^2 - 8x + 12}\). Then range of f is"),
  opts(r"\(\left(-\infty, -\frac{21}{4}\right] \cup \left[\frac{21}{4}, \infty\right)\)",
       r"\(\left(-\infty, -\frac{21}{4}\right] \cup [0, \infty)\)",
       r"\(\left(-\infty, -\frac{21}{4}\right) \cup (0, \infty)\)",
       r"\(\left(-\infty, -\frac{21}{4}\right] \cup [1, \infty)\)"),
  ["B"],
  p(r"\(y = \frac{x^2 + 2x + 1}{x^2 - 8x + 12} = \frac{(x + 1)^2}{(x - 2)(x - 6)}\) ... (1)",
    r"\(\Rightarrow \frac{dy}{dx} = \frac{-2(x + 1)(5x - 16)}{(x - 2)^2(x - 6)^2}\)",
    r"Number line of \(\frac{dy}{dx}\): sign \(-\) for \(x < -1\), \(+\) between \(-1\) and \(\frac{16}{5}\), \(-\) for \(x > \frac{16}{5}\)",
    r"So Graph of \(y = \frac{(x + 1)^2}{(x - 2)(x - 6)}\) for \(x \in (2, 6)\)",
    img(74, 9, (175, 635, 530, 800), "Graph of y = (x+1)^2/((x-2)(x-6)): a branch rising through (-1, 0), a downward arch between the asymptotes x = 2 and x = 6 with maximum at x = 16/5 and value -21/4, and a branch above the axis beyond x = 6"),
    "from graph range is",
    r"Range \(\in \left(-\infty, -\frac{21}{4}\right] \cup [0, \infty)\)"))

q(75, "Complex Numbers and Quadratic Equations",
  p(r"The equation \(e^{4x} + 8e^{3x} + 13e^{2x} - 8e^x + 1 = 0,\ x \in R\) has :"),
  opts("four solutions two of which are negative", "two solutions and both are negative", "no solution", "two solutions and only one of them is negative"),
  ["B"],
  p(r"Let \(e^x = t\)",
    r"\(t^4 + 8t^3 + 13t^2 - 8t + 1 = 0\)",
    r"divide complete equation by \(t^2\)",
    r"\(t^2 + \frac{1}{t^2} + 8\left(t - \frac{1}{t}\right) + 13 = 0\)",
    r"\(\left(t - \frac{1}{t}\right)^2 + 8\left(t - \frac{1}{t}\right) + 15 = 0\)",
    r"\(t - \frac{1}{t} = z\)",
    r"\(z^2 + 8z + 15 = 0\)",
    r"\(z = -3, -5\)",
    r"\(t - \frac{1}{t} = -3\) or \(t - \frac{1}{t} = -5\)",
    r"\(t^2 + 3t - 1 = 0\) or \(t^2 + 5t - 1 = 0\)",
    r"\(t = \frac{-3 \pm \sqrt{13}}{2},\ \frac{-5 \pm \sqrt{29}}{2}\)",
    r"\(e^x = \frac{-3 + \sqrt{13}}{2},\ \frac{-5 + \sqrt{29}}{2} = \alpha, \beta\)",
    r"both \(\frac{-3 + \sqrt{13}}{2}\) and \(\frac{-5 + \sqrt{29}}{2} \in (0, 1)\)",
    r"\(x = \ln(\alpha),\ \ln(\beta)\) both negative"))

at(10)

q(76, "Complex Numbers and Quadratic Equations",
  p(r"The complex number \(z = \frac{i - 1}{\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}}\) is equal to :"),
  opts(r"\(\sqrt{2}i\left(\cos\frac{5\pi}{12} - i\sin\frac{5\pi}{12}\right)\)",
       r"\(\cos\frac{\pi}{12} - i\sin\frac{\pi}{12}\)",
       r"\(\sqrt{2}\left(\cos\frac{\pi}{12} + i\sin\frac{\pi}{12}\right)\)",
       r"\(\sqrt{2}\left(\cos\frac{5\pi}{12} + i\sin\frac{5\pi}{12}\right)\)"),
  ["D"],
  p(r"\(Z = \frac{i - 1}{\cos\pi/3 + i\sin\pi/3} = \frac{\sqrt{2}e^{i3\pi/4}}{e^{i\pi/3}} = \sqrt{2}\,e^{i5\pi/12} = \sqrt{2}\left(\cos\frac{5\pi}{12} + i\sin\frac{5\pi}{12}\right)\)"))

q(77, "Matrices",
  p(r"If a point \(P(\alpha, \beta, \gamma)\) satisfying",
    r"\(\begin{pmatrix}\alpha & \beta & \gamma\end{pmatrix}\begin{pmatrix} 2 & 10 & 8 \\ 9 & 3 & 8 \\ 8 & 4 & 8 \end{pmatrix} = \begin{pmatrix} 0 & 0 & 0 \end{pmatrix}\)",
    r"lies on the plane \(2x + 4y + 3z = 5\), then \(6\alpha + 9\beta + 7\gamma\) is equal to"),
  opts(r"\(\frac{5}{4}\)", "-1", "11", r"\(\frac{11}{5}\)"),
  ["C"],
  p(r"\(\begin{pmatrix}\alpha & \beta & \gamma\end{pmatrix}\begin{pmatrix} 2 & 10 & 8 \\ 9 & 3 & 8 \\ 8 & 4 & 8 \end{pmatrix} = \begin{pmatrix} 0 & 0 & 0 \end{pmatrix}\)",
    r"\(2\alpha + 9\beta + 8\gamma = 0\) _____(1)",
    r"\(10\alpha + 3\beta + 4\gamma = 0\) _____(2)",
    r"\(8\alpha + 8\beta + 8\gamma = 0\) _____(3)",
    r"from (1) & (3) by cross multiplication",
    r"\(\frac{\alpha}{1} = \frac{\beta}{6} = \frac{\gamma}{-7} = k \Rightarrow \alpha = k,\ \beta = 6k,\ \gamma = -7k\)",
    r"Point \(P(\alpha, \beta, \gamma)\) lie on the plane \(2x + 4y + 3z = 5 \Rightarrow 2\alpha + 4\beta + 3\gamma = 5\)",
    r"\(\Rightarrow 2k + 24k - 21k = 5\)",
    r"\(\Rightarrow k = 1\)",
    r"Hence \(6\alpha + 9\beta + 7\gamma = 6k + 54k - 49k = 11k = 11\)"))

at(11)

q(78, "Three Dimensional Geometry",
  p(r"Let P be the plane, passing through the point \((1, -1, -5)\) and perpendicular to the line joining the points \((4, 1, -3)\) and \((2, 4, 3)\). Then the distance of P from the point \((3, -2, 2)\) is"),
  opts("6", "4", "5", "7"),
  ["C"],
  p(r"D'r of Plane Normal : \(2, -3, -6\)",
    r"Equation of Plane : \(2(x - 1) - 3(y + 1) - 6(z + 5) = 0\)",
    r"\(2x - 3y - 6z - 35 = 0\)",
    r"Hence \(\perp\) distance of plane from \((3, -2, 2)\)",
    r"\(\perp\) distance \(= \left|\frac{6 + 6 - 12 - 35}{\sqrt{2^2 + (-3)^2 + (-6)^2}}\right| = 5\)"))

q(79, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + 2\hat{j} + 3\hat{k}\), \(\vec{b} = \hat{i} - \hat{j} + 2\hat{k}\) and \(\vec{c} = 5\hat{i} - 3\hat{j} + 3\hat{k}\), be three vector. If \(\vec{r}\) is a vector such that \(\vec{r} \times \vec{b} = \vec{c} \times \vec{b}\) and \(\vec{r} \cdot \vec{a} = 0\), then \(25|\vec{r}|^2\) is equal to"),
  opts("560", "339", "449", "336"),
  ["B"],
  p(r"Given \(\vec{r} \times \vec{b} = \vec{c} \times \vec{b}\)",
    r"\(\Rightarrow \vec{r} \times \vec{b} - \vec{c} \times \vec{b} = 0\)",
    r"\((\vec{r} - \vec{c}) \times \vec{b} = 0\)",
    r"\(\vec{r} - \vec{c} \parallel \vec{b}\)",
    r"\(\vec{r} = \vec{c} + \lambda\vec{b}\)",
    r"\(\because\ \vec{r} \cdot \vec{a} = 0 \Rightarrow \vec{c} \cdot \vec{a} + \lambda(\vec{b} \cdot \vec{a}) = 0\)",
    r"\(\lambda = \frac{\vec{c} \cdot \vec{a}}{\vec{b} \cdot \vec{a}} = \frac{-8}{5}\)",
    r"\(\vec{r} = \vec{c} - \frac{8}{5}\vec{b} = \left(5\hat{i} - 3\hat{j} + 3\hat{k}\right) - \frac{8}{5}\left(\hat{i} - \hat{j} + 2\hat{k}\right)\)",
    r"\(5\vec{r} = 17\hat{i} - 7\hat{j} - \hat{k}\)",
    r"\(25|\vec{r}|^2 = (17)^2 + (-7)^2 + (-1)^2 = 289 + 49 + 1 = 339\)"))

at(12)

q(80, "Three Dimensional Geometry",
  p(r"Let the plane \(P : 8x + \alpha_1y + \alpha_2z + 12 = 0\) be parallel to the line \(L : \frac{x + 2}{2} = \frac{y - 3}{3} = \frac{z + 4}{5}\). If the intercept of P on the y-axis is 1, then the distance between P and L is"),
  opts(r"\(\sqrt{\frac{2}{7}}\)", r"\(\frac{6}{\sqrt{14}}\)", r"\(\sqrt{\frac{7}{2}}\)", r"\(\sqrt{14}\)"),
  ["D"],
  p(r"Normal \(\perp L \Rightarrow 8 \times 2 + 3\alpha_1 + 5\alpha_2 = 0\) _____(1)",
    "For Y intercept of plane put x = z = 0 in equation of plane",
    r"\(\Rightarrow y = \frac{-12}{\alpha_1} = 1 \Rightarrow \alpha_1 = -12\)",
    r"Put \(\alpha_1\) in equation (1) we get \(\alpha_2 = 4\)",
    r"Hence equation of plane \(P : 2x - 3y + z + 3 = 0\)",
    r"Now distance of point \(A(-2, 3, -4)\) from the plane P is \(= \left|\frac{2(-2) - 3(3) - 4 + 3}{\sqrt{(2)^2 + (-3)^2 + (1)^2}}\right| = \sqrt{14}\)"))

q(81, "Permutations and Combinations",
  p(r"Let \(A = [a_{ij}],\ a_{ij} \in Z \cap [0, 4],\ 1 \le i, j \le 2\). The number of matrices A such that the sum of all entries is a prime number \(p \in (2, 13)\) is _______ ."),
  [],
  {"value": 196, "tolerance": 0},
  p(r"Let \(A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}\)  \(a_{11}, a_{12}, a_{21}, a_{22} \in \{0, 1, 2, 3, 4\}\)",
    r"Now \(a_{11} + a_{12} + a_{23} + a_{22} =\) prime number \(p = 3, 5, 7, 11\)",
    r"\(\Rightarrow (x^0 + x^1 + x^2 + x^3 + x^4)^4\)",
    r"\(\Rightarrow \left(\frac{1 - x^5}{1 - x}\right)^4 = (1 - x^5)^4(1 - x)^{-4}\)",
    r"\(= \left({}^4C_{r_1}(-x^5)^{r_1}\right)\left({}^{4 + r_2 - 1}C_{r_2}x^{r_2}\right)\)",
    r"\(= {}^4C_{r_1}\,{}^{3 + r_2}C_{r_2}(-1)^{r_1}(x)^{5r_1 + r_2}\)",
    r"\(5r_1 + r_2 = 3, 5, 7, 11\)",
    r"when \(5r_1 + r_2 = 3 \Rightarrow r_1 = 0,\ r_2 = 3\)",
    r"when \(5r_1 + r_2 = 5 \Rightarrow r_1 = 0,\ r_2 = 5\) or \(r_1 = 1,\ r_2 = 0\)",
    r"when \(5r_1 + r_2 = 7 \Rightarrow r_1 = 1,\ r_2 = 2\) or \(r_1 = 0,\ r_2 = 7\)",
    r"when \(5r_1 + r_2 = 11 \Rightarrow r_1 = 0,\ r_2 = 11\) or \(r_1 = 1,\ r_2 = 6\) or \(r_1 = 2,\ r_2 = 1\)",
    r"sum of all coefficient \(= {}^4C_0 \times {}^6C_3 + {}^4C_0\,{}^8C_5 - {}^4C_1\,{}^3C_0 + {}^4C_0\,{}^{10}C_7 - {}^4C_1\,{}^5C_2 + {}^4C_0\,{}^{14}C_{11} - {}^4C_1\,{}^9C_6 + {}^4C_2\,{}^4C_1\)",
    r"\(= 204\)"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 204)",
  note="Resonance prints NTA Ans. 196 but its own answer and working give 204 (counting matrices with entries 0 to 4 and entry sum 3, 5, 7 or 11 gives 20 + 52 + 80 + 52 = 204). Answer entered is NTA's 196. The working prints a_23 in the sum where a_21 is meant.")

at(13)

q(82, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}, \vec{c}\) be three vectors such that \(|\vec{a}| = \sqrt{31},\ 4|\vec{b}| = |\vec{c}| = 2\) and \(2(\vec{a} \times \vec{b}) = 3(\vec{c} \times \vec{a})\). If the angle between \(\vec{b}\) and \(\vec{c}\) is \(\frac{2\pi}{3}\), then \(\left(\frac{\vec{a} \times \vec{c}}{\vec{a} \cdot \vec{b}}\right)^2\) is equal to _______ ."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Given \(|\vec{a}| = \sqrt{31},\ 4|\vec{b}| = |\vec{c}| = 2\)",
    r"\(2(\vec{a} \times \vec{b}) = 3(\vec{c} \times \vec{a})\)    \(\vec{b} \,\hat{}\, \vec{c} = 2\pi/3\)",
    r"\(3(\vec{c} \times \vec{a}) + 2(\vec{b} \times \vec{a}) = 0\)",
    r"\((3\vec{c} \times 2\vec{b}) \times \vec{a} = 0\)",
    r"\(3\vec{c} \times 2\vec{b} = \lambda\vec{a}\)",
    "Squaring both sides",
    r"\(9|\vec{c}|^2 + 4|\vec{b}|^2 + 12(\vec{b} \cdot \vec{c}) = \lambda^2|\vec{a}|^2\)",
    r"\(36 + 1 + 12 \times \frac{1}{2} \times 2(\cos(2\pi/3)) = \lambda^2(31)\)",
    r"\(\lambda^2 = 1\)",
    r"\(\lambda = \pm 1\)",
    r"\(3\vec{c} + 2\vec{b} = \pm\vec{a}\) .........(1)",
    r"Dot with \(\vec{b} = 3(\vec{b} \cdot \vec{c}) + 2(\vec{b} \cdot \vec{b}) = \pm\vec{a} \cdot \vec{b}\)",
    r"\(\vec{a} \cdot \vec{b} = \pm\left(-\frac{3}{2} + \frac{1}{2}\right) = \pm(-1)\)",
    r"\((\vec{a} \cdot \vec{b})^2 = 1\)",
    r"\(3(\vec{c} \times \vec{a}) = 2(\vec{a} \times \vec{b})\)",
    r"\((\vec{c} \times \vec{a})^2 = \frac{4}{9}(\vec{a} \times \vec{b})^2\)",
    r"\(= \frac{4}{9}\left[|\vec{a}|^2|\vec{b}|^2 - (\vec{a} \cdot \vec{b})^2\right]\)",
    r"\(= \frac{4}{9}\left[\frac{31}{4} - 1\right]\)",
    r"\(= \frac{4}{9} \times \frac{27}{4} = 3\)"))

q(83, "Binomial Theorem",
  p(r"The coefficient of \(x^{-6}\), in the expansion of \(\left(\frac{4x}{5} + \frac{5}{2x^2}\right)^9\), is _______ ."),
  [],
  {"value": 5040, "tolerance": 0},
  p(r"\(T_{r+1} = {}^9C_r\left(\frac{5}{2x^2}\right)^r \cdot \left(\frac{4x}{5}\right)^{9 - r} = {}^9C_r\frac{2^{18 - 3r}}{5^{9 - 2r}}x^{9 - 3r}\)",
    r"for coefficient of \(x^{-6} \Rightarrow 9 - 3r = -6 \Rightarrow r = 5\)",
    r"coff. of \(x^{-6} = \frac{{}^9C_5 \cdot 2^3}{5^{-1}} = \frac{9 \cdot 8 \cdot 7 \cdot 5}{4 \cdot 3 \cdot 2 \cdot 1}(8 \times 5)\)",
    r"\(= 5040\)"))

at(14)

q(84, "Probability",
  p(r"Let A be the event that the absolute difference between two randomly choosen real numbers in the sample space \([0, 60]\) is less than or equal to a. If \(P(A) = \frac{11}{36}\), then a is equal to _______ ."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(|x - y| \lt a \Rightarrow -a \lt x - y \lt a\)",
    r"\(\Rightarrow x - y \lt a\) and \(x - y > -a\)",
    img(84, 14, (640, 310, 965, 545), "Square OBDF with O at the origin, B(60, 0), D(60, 60), F(0, 60), and the two lines x - y = a and x - y = -a cutting off the corner triangles ABC and EFG; A(a, 0), C(60, 60 - a), G(0, a), E(60 - a, 60)"),
    r"\(P(A) = \frac{\text{ar(OACDEG)}}{\text{(OBDF)}}\)",
    r"\(= \frac{\text{ar(OBDF)} - \text{ar(ABC)} - \text{ar(EFG)}}{\text{ar(OBDF)}}\)",
    r"\(\Rightarrow \frac{11}{36} = \frac{(60)^2 - \frac{1}{2}(60 - a)^2 - \frac{1}{2}(60 - a)^2}{3600}\)",
    r"\(\Rightarrow 1100 = 3600 - (60 - a)^2\)",
    r"\(\Rightarrow (60 - a)^2 = 2500 \Rightarrow 60 - a = 50\)",
    r"\(\Rightarrow a = 10\)"))

q(85, "Binomial Theorem",
  p(r"If the constant term in the binomial expansion of \(\left(\frac{x^{5/2}}{2} - \frac{4}{x^{\ell}}\right)^9\) is \(-84\) and the coefficient of \(x^{-3\ell}\) is \(2^{\alpha}\beta\) where \(\beta < 0\) is an odd number, then \(|\alpha\ell - \beta|\) is equal to _______ ."),
  [],
  {"value": 98, "tolerance": 0},
  p(r"General Term \(T_{r+1} = {}^9C_r\left(\frac{x^{5/2}}{2}\right)^{9 - r}\left(\frac{-4}{x^{\ell}}\right)^r = (-1)^r\,{}^9C_r\,x^{\frac{45}{2} - \frac{5r}{2} - \ell r}\,2^{3r - 9}\)",
    r"for constant term \(45 - 5r - 2\ell r = 0 \Rightarrow r = \frac{45}{5 + 2\ell}\)",
    r"and coefficient of constant term \(= (-1)^r\,{}^9C_r\,2^{3r - 9} = -84 \Rightarrow r = 3\)",
    r"\(\Rightarrow \ell = 5\)",
    r"Now coefficient of \(x^{-3\ell} = x^{-15} \Rightarrow \frac{45}{2} - \frac{5r}{2} - \ell r = -15 \Rightarrow r = 5\) when \(\ell = 5\)",
    r"Now coefficient of \(x^{-15} = (-1)^5\,{}^9C_5\,2^6 = -63\,(2^7)\)",
    r"Hence \(\alpha = 7,\ \beta = -63,\ \ell = 5\)",
    r"Hence \(|\alpha\ell - \beta| = 98\)"),
  key="NTA answer as quoted by Resonance (Resonance's own answer line is blank; its working gives 98)",
  note="Resonance prints NTA Ans. 98 and leaves its own answer blank; the working also gives 98.")

at(15)

q(86, "Application of Integrals",
  p(r"Let the area of the region \(\{(x, y) : |2x - 1| \le y \le |x^2 - x|,\ 0 \le x \le 1\}\) be A. Then \((6A + 11)^2\) is equal to _____ ."),
  [],
  {"value": 125, "tolerance": 0},
  p(r"\(y \ge |2x - 1|\)        \(y \le |x^2 - x|\)",
    img(86, 15, (170, 225, 470, 410), "Graphs of y = |2x - 1| (a V with vertex at x = 1/2) and y = |x^2 - x| (arch between 0 and 1, rising outside), with the region between them shaded between x = (3 - sqrt5)/2 and x = (sqrt5 - 1)/2"),
    r"Both curve are symmetric about \(x = \frac{1}{2}\) Hence",
    r"\(A = 2\int_{\frac{3 - \sqrt{5}}{2}}^{\frac{1}{2}}\left((x - x^2) - (1 - 2x)\right)dx\)",
    r"\(A = 2\int_{\frac{3 - \sqrt{5}}{2}}^{\frac{1}{2}}\left(-x^2 + 3x - 1\right)dx = 2\left(\frac{-x^3}{3} + \frac{3}{2}x^2 - x\right)_{\frac{3 - \sqrt{5}}{2}}^{\frac{1}{2}}\)",
    r"on solving \(6A + 11 = 5\sqrt{5}\)",
    r"\((6A + 11)^2 = 125\)"))

q(87, "Determinants",
  p(r"Let A be a \(n \times n\) matrix such that \(|A| = 2\). If the determinant of the matrix \(\operatorname{Adj}(2 \cdot \operatorname{Adj}(2A^{-1}))\) is \(2^{84}\), then n is equal to _____ ."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Given \(|A| = 2\)",
    r"Hence \(\operatorname{Adj}(2 \cdot \operatorname{Adj}(2A^{-1})) = |2 \cdot \operatorname{Adj}(2A^{-1})|^{n-1}\)",
    r"\(= \left(2^n|\operatorname{Adj}(2A^{-1})|\right)^{n-1}\)",
    r"\(= \left(2^n|2A^{-1}|^{n-1}\right)^{n-1}\)",
    r"\(= 2^{n(n-1)}\left(\left(2^n|A^{-1}|\right)^{(n-1)}\right)^{(n-1)}\)   \(\because\ |A^{-1}| = \frac{1}{|A|} = \frac{1}{2}\)",
    r"\(= 2^{n(n-1)}\left(\left(2^{(n-1)}\right)^{(n-1)}\right)^{(n-1)}\)",
    r"\(= 2^{n(n-1) + (n-1)^3} = 2^{84}\)",
    r"\(\Rightarrow n = 5\)"))

at(16)

q(88, "Sequences and Series",
  p(r"The sum \(1^2 - 2.3^2 + 3.5^2 - 4.7^2 + 5.9^2 - \ldots + 15.29^2\) is _____ ."),
  [],
  {"value": 6952, "tolerance": 0},
  p(r"\(1^2 - 2.3^2 + 3.5^2 - 4.7^2 + \ldots + 15.29^2 =\)",
    r"\(1 + \sum_{r=1}^{7}\left[(2r + 1)(4r + 1)^2 - 2r(4r - 1)^2\right]\)",
    r"\(1 + \sum_{r=1}^{7}2r\left(16r + (4r + 1)^2\right)\)",
    r"\(1 + 48\sum_{r=1}^{7}r^2 + 8\sum r + \sum 1\)",
    r"\(1 + 48 \times \frac{7 \times 8 \times 15}{6} + 8 \times \frac{7 \times 8}{2} + 7\)",
    r"\(1 + 56 \times 120 + 56 \times 4 + 7\)",
    r"\(8 + 56 \times 124 = 6944 + 8 = 6952\)"))

q(89, "Permutations and Combinations",
  p(r"If \({}^{2n+1}P_{n-1} : {}^{2n-1}P_n = 11 : 21\), then \(n^2 + n + 15\) is equal to :"),
  [],
  {"value": 45, "tolerance": 0},
  p(r"\(\frac{\frac{(2n + 1)!}{(n + 2)!}}{\frac{(2n - 1)!}{(n - 1)!}} = \frac{11}{21}\)",
    r"\(\Rightarrow \frac{(2n + 1)(2n)}{(n + 2)(n + 1)n} = \frac{11}{21}\)",
    r"\(\Rightarrow 42(2n + 1) = 11(n + 1)(n + 2)\)",
    r"\(\Rightarrow 11n^2 - 51n - 20 = 0\)",
    r"\(\Rightarrow (n - 5)(11n + 4) = 0\)",
    r"\(\Rightarrow n = 5\)",
    r"\(\Rightarrow n^2 + n + 15 = 45\)"))

at(17)

q(90, "Conic Sections",
  p(r"Let S be the set of all \(a \in N\) such that the area of the triangle formed by the tangent at the point \(P(b, c),\ b, c \in N\), on the parabola \(y^2 = 2ax\) and the lines \(x = b,\ y = 0\) is 16 unit\(^2\), then \(\sum_{a \in S}a\) is equal to _____ ."),
  [],
  {"value": 146, "tolerance": 0},
  p(img(90, 17, (170, 270, 500, 490), "Parabola y^2 = 2ax with the point P(b, c), the tangent at P meeting the x-axis at B(-b, 0), and the line x = b meeting the x-axis at A"),
    r"Tangent at \(P(b, c)\) will be \(\Rightarrow ax - cy + ab = 0\)",
    r"it meets x-axis at \((-b, 0)\)",
    r"Area of triangle \((PAB) = \frac{1}{2}(2b)(c) = 16 \Rightarrow bc = 16\)",
    r"\(\Rightarrow (b, c) = (1, 16), (2, 8), (4, 4), (8, 2), (16, 1)\)",
    "Now (b, c) lie on parabola hence satisfy it",
    r"\(c^2 = 2ab \Rightarrow c^2 = 2a\left(\frac{16}{c}\right) \Rightarrow a = \frac{c^3}{32}\)",
    r"when possible value of c is \(c = 4, 8, 16 \Rightarrow a = 2, 16, 128\)",
    r"\(\sum_{a \in S}a = 2 + 16 + 128 = 146\)"))

paper.save()
