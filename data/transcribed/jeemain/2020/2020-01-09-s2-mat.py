"""9 Jan 2020 Shift 2, Maths (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-09-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(22)

q(1, "Application of Integrals",
  p(r"Given : \(f(x) = \begin{cases} x & ; \; 0 \le x \lt \frac{1}{2} \\ \frac{1}{2} & ; \; x = \frac{1}{2} \\ 1 - x & ; \; \frac{1}{2} \lt x \le 1 \end{cases}\) and \(g(x) = \left(x - \frac{1}{2}\right)^2\), \(x \in R\). Then the area (in sq. units) of the region bounded by the curves \(y = f(x)\) and \(y = g(x)\) between the lines, \(2x = 1\) and \(2x = \sqrt{3}\), is -"),
  opts(r"\(\frac{1}{3} + \frac{\sqrt{3}}{4}\)", r"\(\frac{1}{2} + \frac{\sqrt{3}}{4}\)",
       r"\(\frac{1}{2} - \frac{\sqrt{3}}{4}\)", r"\(\frac{\sqrt{3}}{4} - \frac{1}{3}\)"),
  ["D"],
  p(r"Co-ordinates of \(P\left(\frac{1}{2}, 0\right)\), \(Q\left(\frac{1}{2}, \frac{1}{2}\right)\), \(R\left(\frac{\sqrt{3}}{2}, 1 - \frac{\sqrt{3}}{2}\right)\) and \(S\left(\frac{\sqrt{3}}{2}, 0\right)\)",
    img(1, 22, (185, 750, 770, 1050), "graph of y = f(x), a line rising from the origin to the peak Q(1/2, 1/2) and then falling, and the parabola g(x) = (x - 1/2)^2 with vertex P(1/2, 0); the vertical line x = root 3 / 2 meets the x-axis at S(root 3 / 2, 0) and the curves at R; the region between the line QR and the parabola, from x = 1/2 to R, is shaded"),
    r"Required area = Area of trapezium PQRS \(- \displaystyle\int_{1/2}^{\sqrt{3}/2} \left(x - \frac{1}{2}\right)^2 dx\)",
    r"\(= \frac{1}{2}\left(\frac{\sqrt{3}}{2} - \frac{1}{2}\right)\left(\frac{1}{2} + 1 - \frac{\sqrt{3}}{2}\right) - \frac{1}{3}\left[\left(x - \frac{1}{2}\right)^3\right]_{1/2}^{\sqrt{3}/2}\)",
    r"\(= \frac{1}{2}\left(\frac{\sqrt{3} - 1}{2}\right)\left(\frac{3 - \sqrt{3}}{2}\right) - \frac{1}{3}\left[\left(\frac{\sqrt{3} - 1}{2}\right)^3 - 0\right]\)",
    r"\(= \frac{\sqrt{3}}{4} - \frac{1}{3}\)"))

at(23)

q(2, "Complex Numbers and Quadratic Equations",
  p(r"Let \(a, b \in R\), \(a \ne 0\) be such that the equation, \(ax^2 - 2bx + 5 = 0\) has a repeated root \(\alpha\), which is also a root of the equation, \(x^2 - 2bx - 10 = 0\). If \(\beta\) is the other root of this equation, then \(\alpha^2 + \beta^2\) is equal to -"),
  opts("26", "24", "25", "28"),
  ["C"],
  p(r"Roots of equation \(ax^2 - 2bx + 5 = 0\) are \(\alpha, \alpha\)",
    r"\(\therefore \alpha + \alpha = \frac{2b}{a} \Rightarrow \alpha = \frac{b}{a}\) ...(i)",
    r"and \(\alpha^2 = \frac{5}{a}\) ...(ii)",
    r"from eq. (i) & (ii)",
    r"\(\frac{b^2}{a^2} = \frac{5}{a} \Rightarrow b^2 = 5a\) ...(iii) \((a \ne 0)\)",
    r"Roots of equation \(x^2 - 2bx - 10 = 0\) are \(\alpha, \beta\)",
    r"\(\therefore \alpha + \beta = 2b\) and \(\alpha\beta = -10\)",
    r"Now, \(\alpha = \frac{b}{a}\) is root of equation \(x^2 - 2bx - 10 = 0\)",
    r"\(\therefore \frac{b^2}{a^2} - \frac{2b^2}{a} - 10 = 0\)",
    r"\(\Rightarrow \frac{5}{a} - 10 - 10 = 0\) \((\because b^2 = 5a)\)",
    r"\(\Rightarrow a = \frac{1}{4}\) and \(b^2 = \frac{5}{4}\)",
    r"So, \(\alpha^2 = \frac{b^2}{a^2} = 20\) and \(\beta^2 = 5\)",
    r"\(\Rightarrow \alpha^2 + \beta^2 = 25\)"))

q(3, "Sets",
  p(r"If \(A = \{x \in R : |x| \lt 2\}\) and \(B = \{x \in R : |x - 2| \ge 3\}\); then -"),
  opts(r"\(A \cup B = R - (2, 5)\)", r"\(A \cap B = (-2, -1)\)", r"\(B - A = R - (-2, 5)\)", r"\(A - B = [-1, 2)\)"),
  ["C"],
  p(r"\(A = \{x \in R : |x| \lt 2\}\)",
    r"\(A \in (-2, 2)\)",
    r"and \(B = \{x \in R : |x - 2| \ge 3\}\)",
    r"\(B \in (-\infty, -1] \cup [5, \infty)\)",
    r"\(A \cup B \in (-\infty, 2) \cup [5, \infty)\)",
    r"\(A \cap B \in (-2, -1]\)",
    r"\(B - A \in (-\infty, -2] \cup [5, \infty)\) or \(R - (-2, 5)\)",
    r"\(A - B \in (-1, 2)\)"))

at(24)

q(4, "Sequences and Series",
  p(r"Let \(a_n\) be the \(n^{th}\) term of a G.P. of positive terms. If \(\displaystyle\sum_{n=1}^{100} a_{2n+1} = 200\) and \(\displaystyle\sum_{n=1}^{100} a_{2n} = 100\), then \(\displaystyle\sum_{n=1}^{200} a_n\) is equal to-"),
  opts("175", "225", "300", "150"),
  ["D"],
  p(r"Let the G.P. is \(a, ar, ar^2 \ldots\)",
    r"\(\displaystyle\sum_{n=1}^{100} a_{2n+1} = 200 \Rightarrow a_3 + a_5 + a_7 + \ldots + a_{201} = 200\)",
    r"\(\Rightarrow \frac{ar^2(r^{200} - 1)}{r^2 - 1} = 200\) ...(1)",
    r"\(\displaystyle\sum_{n=1}^{100} a_{2n} = 100 \Rightarrow a_2 + a_4 + \ldots + a_{200} = 100\)",
    r"\(\Rightarrow \frac{ar(r^{200} - 1)}{r^2 - 1} = 100\) ...(2)",
    r"dividing (1) by (2)",
    r"we get, \(r = 2\)",
    r"adding both eq. (1) & (2)",
    r"\(\Rightarrow a_2 + a_3 + a_4 + a_5 + \ldots + a_{201} = 300\)",
    r"\(\Rightarrow r(a_1 + a_2 + \ldots + a_{200}) = 300\)",
    r"\(\Rightarrow a_1 + a_2 + \ldots + a_{200} = \frac{300}{r}\)",
    r"\(\Rightarrow \displaystyle\sum_{n=1}^{200} a_n = \frac{300}{2} = 150\)"))

q(5, "Complex Numbers and Quadratic Equations",
  p(r"If z be a complex number satisfying \(|\text{Re}(z)| + |\text{Im}(z)| = 4\), then \(|z|\) cannot be -"),
  opts(r"\(\sqrt{10}\)", r"\(\sqrt{8}\)", r"\(\sqrt{7}\)", r"\(\sqrt{\frac{17}{2}}\)"),
  ["C"],
  p(r"Let \(z = x + iy\)",
    r"given that \(|\text{Re}(z)| + |\text{Im}(z)| = 4\)",
    r"\(\therefore |x| + |y| = 4\)",
    img(5, 24, (185, 1185, 455, 1390), "the square ABCD formed by |x| + |y| = 4 with vertices A(4, 0), B(0, 4), C(-4, 0) and D(0, -4) about the origin O"),
    r"Maximum value of \(|z| = 4\)",
    r"Minimum value of \(|z|\) = perpendicular distance of line AB from (0, 0) \(= 2\sqrt{2}\)",
    r"So, \(|z| \in [2\sqrt{2}, 4]\)",
    r"So, \(|z|\) can not be \(\sqrt{7}\)"))

at(25)

q(6, "Sequences and Series",
  p(r"If \(x = \displaystyle\sum_{n=0}^{\infty} (-1)^n \tan^{2n}\theta\) and \(y = \displaystyle\sum_{n=0}^{\infty} \cos^{2n}\theta\), for \(0 \lt \theta \lt \frac{\pi}{4}\), then -"),
  opts(r"\(y(1 - x) = 1\)", r"\(x(1 - y) = 1\)", r"\(y(1 + x) = 1\)", r"\(x(1 + y) = 1\)"),
  ["A"],
  p(r"\(x = \displaystyle\sum_{n=0}^{\infty} (-1)^n \tan^{2n}\theta\)",
    r"\(\Rightarrow x = 1 - \tan^2\theta + \tan^4\theta - \tan^6\theta \ldots\)",
    r"\(\Rightarrow x = \frac{1}{1 + \tan^2\theta} = \cos^2\theta\) ...(1)",
    r"and \(y = \displaystyle\sum_{n=0}^{\infty} \cos^{2n}\theta\)",
    r"\(y = 1 + \cos^2\theta + \cos^4\theta + \cos^6\theta + \ldots\)",
    r"\(y = \frac{1}{1 - \cos^2\theta} = \frac{1}{\sin^2\theta}\)",
    r"\(\Rightarrow \sin^2\theta = \frac{1}{y}\) ...(2)",
    r"Adding (1) & (2), we get,",
    r"\(x + \frac{1}{y} = 1\)",
    r"\(\Rightarrow y(1 - x) = 1\)"))

q(7, "Continuity and Differentiability",
  p(r"Let \([t]\) denote the greatest integer \(\le t\) and \(\displaystyle\lim_{x \to 0} x\left[\frac{4}{x}\right] = A\). Then the function, \(f(x) = [x^2]\sin(\pi x)\) is discontinuous, when \(x\) is equal to -"),
  opts(r"\(\sqrt{A + 1}\)", r"\(\sqrt{A}\)", r"\(\sqrt{A + 21}\)", r"\(\sqrt{A + 5}\)"),
  ["A"],
  p(r"\(\displaystyle\lim_{x \to 0} x\left[\frac{4}{x}\right] = A\)",
    r"\(\Rightarrow \displaystyle\lim_{x \to 0} x\left(\frac{4}{x} - \left\{\frac{4}{x}\right\}\right) = A\)",
    r"\(\Rightarrow \displaystyle\lim_{x \to 0}\left(4 - x\left\{\frac{4}{x}\right\}\right) = A\)",
    r"\(\Rightarrow A = 4\)",
    r"Now, \(f(x) = [x^2]\sin(\pi x)\) is continuous at every integer point but discontinuous at non integer points",
    r"then by options, \(\sqrt{A + 1}\) is correct answer."))

at(26)

q(8, "Sets",
  p(r"If \(p \to (p \wedge \sim q)\) is false, then the truth values of p and q are respectively -"),
  opts("F, F", "T, F", "T, T", "F, T"),
  ["C"],
  p(r"\(p \to (p \wedge \sim q)\) will be false only when p is true and \((p \wedge \sim q)\) is false.",
    r"So, \(p = T, q = T\)"))

q(9, "Application of Derivatives",
  p(r"Let a function \(f : [0, 5] \to R\) be continuous, \(f(1) = 3\) and F be defined as \(F(x) = \displaystyle\int_1^x t^2 g(t)\,dt\), where \(g(t) = \displaystyle\int_1^t f(u)\,du\). Then for the function F, the point \(x = 1\) is"),
  opts("not a critical point", "a point of local maxima", "a point of local minima", "a point of inflection"),
  ["C"],
  p(r"\(F(x) = \displaystyle\int_1^x t^2 g(t)\,dt\)",
    r"\(\Rightarrow F'(x) = x^2 g(x)\)",
    r"at \(F'(1) = (1)\,g(1) = 0\) \(\{\because g(1) = 0\}\)",
    r"Now, \(F''(x) = 2x\,g(x) + x^2 g'(x)\)",
    r"\(F''(1) = 2g(1) + g'(1)\)",
    r"\(F''(1) = 0 + g'(1)\) \(\{g'(t) = f(t);\; g'(1) = f'(1) = 3\}\)",
    r"\(F''(1) = 3\)",
    r"So, at \(x = 1\), \(F'(1) = 0\) but \(F''(1) \gt 0\)",
    r"\(\therefore\) For the function \(f(x)\), \(x = 1\) is a point of local minima."))

q(10, "Probability",
  p(r"A random variable X has the following probability distribution :",
    r"X : 1, 2, 3, 4, 5",
    r"P(X) : \(K^2\), \(2K\), \(K\), \(2K\), \(5K^2\)",
    r"Then \(P(X \gt 2)\) is equal to -"),
  opts(r"\(\frac{1}{36}\)", r"\(\frac{1}{6}\)", r"\(\frac{7}{12}\)", r"\(\frac{23}{36}\)"),
  ["D"],
  p(r"\(\displaystyle\sum_{i=1}^{5} P(X) = 1\)",
    r"\(\Rightarrow K^2 + 2K + K + 2K + 5K^2 = 1\)",
    r"\(\Rightarrow 6K^2 + 5K - 1 = 0\)",
    r"\(\Rightarrow K = \frac{1}{6}\), \(K = -1\) (rejected)",
    r"So, \(K = \frac{1}{6}\)",
    r"\(P(X \gt 2) = K + 2K + 5K^2\)",
    r"\(= \frac{1}{6} + \frac{2}{6} + \frac{5}{36}\)",
    r"\(= \frac{23}{36}\)"))

at(27)

q(11, "Integrals",
  p(r"If \(\displaystyle\int \frac{d\theta}{\cos^2\theta(\tan 2\theta + \sec 2\theta)} = \lambda\tan\theta + 2\log_e|f(\theta)| + C\) where C is a constant of integration, then the ordered pair \((\lambda, f(\theta))\) is equal to -"),
  opts(r"\((1, 1 - \tan\theta)\)", r"\((-1, 1 - \tan\theta)\)", r"\((-1, 1 + \tan\theta)\)", r"\((1, 1 + \tan\theta)\)"),
  ["C"],
  p(r"\(\displaystyle\int \frac{d\theta}{\cos^2\theta(\tan 2\theta + \sec 2\theta)}\)",
    r"\(= \displaystyle\int \frac{d\theta}{\cos^2\theta\left(\frac{2\tan\theta}{1 - \tan^2\theta} + \frac{1 + \tan^2\theta}{1 - \tan^2\theta}\right)}\)",
    r"\(= \displaystyle\int \frac{\sec^2\theta\,(1 - \tan^2\theta)}{(1 + \tan\theta)^2}\,d\theta\)",
    r"Put \(\tan\theta = t\)",
    r"\(\Rightarrow \sec^2\theta\,d\theta = dt\)",
    r"\(= \displaystyle\int \frac{(1 - t^2)}{(1 + t)^2}\,dt = \int \left(\frac{1 - t}{1 + t}\right) dt\)",
    r"\(= \displaystyle\int \left(-1 + \frac{2}{1 + t}\right) dt\)",
    r"\(= -t + 2\log_e|1 + t| + C\)",
    r"\(= -\tan\theta + 2\log_e|1 + \tan\theta| + C\)",
    r"\(\therefore \lambda = -1\) and \(f(\theta) = 1 + \tan\theta\)"))

q(12, "Conic Sections",
  p(r"The length of the minor axis (along y-axis) of an ellipse in the standard form is \(\frac{4}{\sqrt{3}}\). If this ellipse touches the line, \(x + 6y = 8\), then its eccentricity is -"),
  opts(r"\(\frac{1}{2}\sqrt{\frac{11}{3}}\)", r"\(\frac{1}{3}\sqrt{\frac{11}{3}}\)", r"\(\frac{1}{2}\sqrt{\frac{5}{3}}\)", r"\(\sqrt{\frac{5}{6}}\)"),
  ["A"],
  p(r"Let the equation of ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\), \((a \gt b)\)",
    r"Given that \(2b = \frac{4}{\sqrt{3}} \Rightarrow b = \frac{2}{\sqrt{3}}\)",
    r"Equation of tangent \(y = mx \pm \sqrt{a^2m^2 + b^2}\) ....(1)",
    r"Given tangent is \(x + 6y = 8\)",
    r"\(\Rightarrow y = -\frac{1}{6}x + \frac{8}{6}\) ...(2)",
    r"from eq. (1) & (2)",
    r"\(m = -\frac{1}{6}\) and \(a^2m^2 + b^2 = \frac{16}{9}\)",
    r"\(\Rightarrow a^2\left(\frac{1}{36}\right) + \frac{4}{3} = \frac{16}{9}\)",
    r"\(\Rightarrow a^2 = 16\)",
    r"Now, \(e = \sqrt{1 - \frac{b^2}{a^2}} = \sqrt{1 - \frac{4/3}{16}} = \sqrt{\frac{11}{12}} = \frac{1}{2}\sqrt{\frac{11}{3}}\)"))

at(28)

q(13, "Binomial Theorem",
  p(r"In the expansion of \(\left(\frac{x}{\cos\theta} + \frac{1}{x\sin\theta}\right)^{16}\), if \(\ell_1\) is the least value of the term independent of x when \(\frac{\pi}{8} \le \theta \le \frac{\pi}{4}\) and \(\ell_2\) is the least value of the term independent of x when \(\frac{\pi}{16} \le \theta \le \frac{\pi}{8}\), then the ratio \(\ell_2 : \ell_1\) is equal to -"),
  opts("16 : 1", "1 : 8", "8 : 1", "1 : 16"),
  ["A"],
  p(r"General term \(T_{r+1} = {}^{16}C_r\left(\frac{x}{\cos\theta}\right)^{16-r}\left(\frac{1}{x\sin\theta}\right)^r\)",
    r"\(T_{r+1} = {}^{16}C_r\left(\frac{1}{\cos\theta}\right)^{16-r}\left(\frac{1}{\sin\theta}\right)^r x^{16-2r}\)",
    r"term is independent of x",
    r"\(\therefore 16 - 2r = 0\)",
    r"\(\Rightarrow r = 8\)",
    r"\(T_9 = {}^{16}C_8\left(\frac{1}{\cos\theta}\right)^8\left(\frac{1}{\sin\theta}\right)^8\)",
    r"\(T_9 = {}^{16}C_8\,\frac{2^8}{(\sin 2\theta)^8}\)",
    r"\(\theta \in \left[\frac{\pi}{8}, \frac{\pi}{4}\right] \Rightarrow 2\theta \in \left[\frac{\pi}{4}, \frac{\pi}{2}\right]\)",
    r"For least value \(\Rightarrow \sin 2\theta\) should be maximum",
    r"\(\therefore 2\theta = \frac{\pi}{2}\)",
    r"So, \(\ell_1 = {}^{16}C_8(2^8)\) ...(1)",
    r"Again, \(\theta \in \left[\frac{\pi}{16}, \frac{\pi}{8}\right] \Rightarrow 2\theta \in \left[\frac{\pi}{8}, \frac{\pi}{4}\right]\)",
    r"Minimum value, \(\ell_2 = {}^{16}C_8\,\frac{2^8}{(1/\sqrt{2})^8} = {}^{16}C_8\,2^{12}\) ...(2)",
    r"\(\frac{\ell_2}{\ell_1} = \frac{2^4}{1} = \frac{16}{1}\)"))

at(29)

q(14, "Application of Derivatives",
  p(r"If \(x = 2\sin\theta - \sin 2\theta\) and \(y = 2\cos\theta - \cos 2\theta\), \(\theta \in [0, 2\pi]\), then \(\frac{d^2y}{dx^2}\) at \(\theta = \pi\) is -"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{3}{4}\)", r"\(-\frac{3}{4}\)", r"\(-\frac{3}{8}\)"),
  ["A", "B", "C", "D"],
  p(r"\(x = 2\sin\theta - \sin 2\theta\)",
    r"\(\Rightarrow \frac{dx}{d\theta} = 2\cos\theta - 2\cos 2\theta\)",
    r"and \(y = 2\cos\theta - \cos 2\theta\)",
    r"\(\Rightarrow \frac{dy}{d\theta} = -2\sin\theta + 2\sin 2\theta\)",
    r"Now, \(\frac{dy}{dx} = \frac{2(\sin 2\theta - \sin\theta)}{(\cos\theta - \cos 2\theta)} = \frac{2\cos\frac{3\theta}{2}\sin\frac{\theta}{2}}{2\sin\frac{3\theta}{2}\sin\frac{\theta}{2}}\)",
    r"\(\frac{dy}{dx} = \cot\frac{3\theta}{2}\)",
    r"\(\Rightarrow \frac{d^2y}{dx^2} = -\text{cosec}^2\frac{3\theta}{2}\left(\frac{3}{2}\right)\frac{d\theta}{dx}\)",
    r"\(\Rightarrow \frac{d^2y}{dx^2} = -\frac{3}{2}\left(\text{cosec}^2\frac{3\theta}{2}\right)\left(\frac{1}{2\cos\theta - 2\cos 2\theta}\right)\)",
    r"at \(\theta = \pi\)",
    r"\(\frac{d^2y}{dx^2} = \left(-\frac{3}{2}\right)(1)\left(\frac{1}{-2 - 2}\right) = \frac{3}{8}\)"),
  status="BONUS",
  key="Career Point answer key (Bonus)",
  note="The source marks the answer as Bonus; its working gets 3/8, which is not among the options (option 4 is -3/8). Recorded as BONUS with all four options accepted.")

q(15, "Differential Equations",
  p(r"If \(\frac{dy}{dx} = \frac{xy}{x^2 + y^2}\); \(y(1) = 1\); then a value of x satisfying \(y(x) = e\) is -"),
  opts(r"\(\frac{1}{2}\sqrt{3}\,e\)", r"\(\sqrt{2}\,e\)", r"\(\frac{e}{\sqrt{2}}\)", r"\(\sqrt{3}\,e\)"),
  ["D"],
  p(r"\(\frac{dy}{dx} = \frac{xy}{x^2 + y^2}\)",
    r"Put \(y = vx\)",
    r"then \(\frac{dy}{dx} = v + x\frac{dv}{dx}\)",
    r"\(\Rightarrow v + x\frac{dv}{dx} = \frac{x(vx)}{x^2 + v^2x^2}\)",
    r"\(\Rightarrow x\frac{dv}{dx} = \frac{v}{1 + v^2} - v\)",
    r"\(\Rightarrow \displaystyle\int \frac{1 + v^2}{v^3}\,dv = -\int \frac{dx}{x}\)",
    r"\(\Rightarrow -\frac{1}{2v^2} + \log v = -\log x + C\)",
    r"\(\Rightarrow -\frac{1}{2}\frac{x^2}{y^2} + \log\left(\frac{y}{x}\right) = -\log x + C\) ...(1)",
    r"put \(x = 1, y = 1\)",
    r"\(\Rightarrow C = -\frac{1}{2}\)",
    r"from eq. (1)",
    r"\(-\frac{1}{2}\frac{x^2}{y^2} + \log\left(\frac{y}{x}\right) = -\log x - \frac{1}{2}\)",
    r"Put \(y = e \Rightarrow -\frac{x^2}{2e^2} + \log\left(\frac{e}{x}\right) + \log x = -\frac{1}{2}\)",
    r"\(\Rightarrow x^2 = 3e^2\)",
    r"\(\Rightarrow x = \pm\sqrt{3}\,e\)",
    r"\(\Rightarrow x = \sqrt{3}\,e\)"))

at(30)

q(16, "Determinants",
  p(r"Let \(a - 2b + c = 1\). If \(f(x) = \begin{vmatrix} x + a & x + 2 & x + 1 \\ x + b & x + 3 & x + 2 \\ x + c & x + 4 & x + 3 \end{vmatrix}\), then -"),
  opts(r"\(f(-50) = -1\)", r"\(f(50) = 1\)", r"\(f(50) = -501\)", r"\(f(-50) = 501\)"),
  ["B"],
  p(r"\(f(x) = \begin{vmatrix} x + a & x + 2 & x + 1 \\ x + b & x + 3 & x + 2 \\ x + c & x + 4 & x + 3 \end{vmatrix}\)",
    r"\(R_1 \to R_1 - 2R_2 + R_3\)",
    r"\(f(x) = \begin{vmatrix} 1 & 0 & 0 \\ x + b & x + 3 & x + 2 \\ x + c & x + 4 & x + 3 \end{vmatrix}\)",
    r"\(f(x) = 1\)",
    r"\(\therefore f(50) = 1\)"))

q(17, "Probability",
  p(r"If 10 different balls are to be placed in 4 distinct boxes at random, then the probability that two of these boxes contain exactly 2 and 3 balls is -"),
  opts(r"\(\frac{945}{2^{10}}\)", r"\(\frac{965}{2^{11}}\)", r"\(\frac{945}{2^{11}}\)", r"\(\frac{965}{2^{10}}\)"),
  ["A"],
  p(r"Total ways \(\Rightarrow n = 4^{10}\)",
    r"Number of ways placing exactly 2 and 3 balls in two of these boxes",
    r"\(= {}^4C_2 \times \frac{5!}{2!\,3!} \times 2! \times {}^{10}C_5 \times 2^5\)",
    r"Required probability \(= \frac{945}{2^{10}}\)"))

at(31)

q(18, "Determinants",
  p(r"The following system of linear equations",
    r"\(7x + 6y - 2z = 0\)",
    r"\(3x + 4y + 2z = 0\)",
    r"\(x - 2y - 6z = 0\), has"),
  opts(r"no solution", r"infinitely many solutions, \((x, y, z)\) satisfying \(y = 2z\)", r"only the trivial solution",
       r"infinitely many solutions, \((x, y, z)\) satisfying \(x = 2z\)"),
  ["D"],
  p(r"\(7x + 6y - 2z = 0\) ....(1)",
    r"\(3x + 4y + 2z = 0\) ....(2)",
    r"\(x - 2y - 6z = 0\) ....(3)",
    r"\(\Delta = \begin{vmatrix} 7 & 6 & -2 \\ 3 & 4 & 2 \\ 1 & -2 & -6 \end{vmatrix}\)",
    r"\(\Delta = 7(-24 + 4) - 6(-18 - 2) - 2(-6 - 4) = 0\)",
    r"\(\Delta = 0\)",
    r"\(\therefore\) infinite non-trivial solution exist",
    r"to eliminate y we operate eq. (1) \(-\) (2) \(+\) (3)",
    r"\(5x = 10z\)",
    r"\(x = 2z\)"))

q(19, "Conic Sections",
  p(r"If one end of a focal chord AB of the parabola \(y^2 = 8x\) is at \(A\left(\frac{1}{2}, -2\right)\), then the equation of the tangent to it at B is -"),
  opts(r"\(2x + y - 24 = 0\)", r"\(x + 2y + 8 = 0\)", r"\(x - 2y + 8 = 0\)", r"\(2x - y - 24 = 0\)"),
  ["C"],
  p(r"\(y^2 = 8x\) \((a = 2)\)",
    r"Let one end of focal chord is \((at^2, 2at) = \left(\frac{1}{2}, -2\right)\)",
    r"\(\Rightarrow 2at = -2\)",
    r"\(\Rightarrow t = -1/2\)",
    r"other end of focal chord will be \(\left(\frac{a}{t^2}, -\frac{2a}{t}\right) \equiv (8, 8)\)",
    r"Now, tangent at B(8, 8)",
    r"\(\Rightarrow y(8) = 8\left(\frac{x + 8}{2}\right)\)",
    r"\(\Rightarrow x - 2y + 8 = 0\)"))

at(32)

q(20, "Continuity and Differentiability",
  p(r"Let \(f\) and \(g\) be differentiable functions on R such that fog is the identity function. If for some \(a, b \in R\), \(g'(a) = 5\) and \(g(a) = b\), then \(f'(b)\) is equal to -"),
  opts(r"\(\frac{1}{5}\)", r"\(\frac{2}{5}\)", "5", "1"),
  ["A"],
  p(r"fog is an identity function",
    r"\(\therefore \text{fog}(x) = x\)",
    r"\(\Rightarrow f'\{g(x)\}\,g'(x) = 1\)",
    r"put \(x = a\)",
    r"\(\Rightarrow f'\{g(a)\}\,g'(a) = 1\)",
    r"\(\Rightarrow f'(b)(5) = 1\)",
    r"\(\Rightarrow f'(b) = \frac{1}{5}\)"))

q(21, "Three Dimensional Geometry",
  p(r"If the distance between the plane, \(23x - 10y - 2z + 48 = 0\) and the plane containing the lines \(\frac{x + 1}{2} = \frac{y - 3}{4} = \frac{z + 1}{3}\) and \(\frac{x + 3}{2} = \frac{y + 2}{6} = \frac{z - 1}{\lambda}\) \((\lambda \in R)\) is equal to \(\frac{k}{\sqrt{633}}\), then k is equal to ____________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Required distance = perpendicular distance of plane \(23x - 10y - 2z + 48 = 0\) either from \((-1, 3, -1)\) or \((-3, -2, 1)\)",
    r"\(\Rightarrow \left|\frac{-23 - 30 + 2 + 48}{\sqrt{(23)^2 + (10)^2 + (2)^2}}\right| = \frac{k}{\sqrt{633}}\)",
    r"\(\Rightarrow \frac{3}{\sqrt{633}} = \frac{k}{\sqrt{633}}\)",
    r"\(\therefore k = 3\)"))

q(22, "Binomial Theorem",
  p(r"If \(C_r = {}^{25}C_r\) and \(C_0 + 5\cdot C_1 + 9\cdot C_2 + \ldots + (101)\cdot C_{25} = 2^{25}\cdot k\), then k is equal to ___________."),
  [],
  {"value": 51, "tolerance": 0},
  p(r"\(C_0 + 5\cdot C_1 + 9\cdot C_2 + \ldots + (101)\cdot C_{25}\)",
    r"\(= \displaystyle\sum_{r=0}^{25} (4r + 1)\,{}^{25}C_r = 4\sum_{r=0}^{25} r\cdot{}^{25}C_r + \sum_{r=0}^{25} {}^{25}C_r\)",
    r"\(= 4\displaystyle\sum_{r=0}^{25} r\cdot\frac{25}{r}\,{}^{24}C_{r-1} + 2^{25}\)",
    r"\(= 100\cdot 2^{24} + 2^{25}\)",
    r"\(= 2^{25}(50 + 1)\)",
    r"\(\therefore k = 51\)"))

at(33)

q(23, "Sequences and Series",
  p(r"The number of terms common to the two A.P.'s \(3, 7, 11, \ldots, 407\) and \(2, 9, 16, \ldots, 709\) is ___________."),
  [],
  {"value": 14, "tolerance": 0},
  p(r"First A.P. is \(3, 7, 11, 15, 19, 23, \ldots, 407\)",
    r"Second A.P. is \(2, 9, 16, 23, \ldots, 709\)",
    r"First common term \(= 23\)",
    r"Common difference \(d = \text{L.C.M.}(4, 7) = 28\)",
    r"Last term \(\le 407\)",
    r"\(\Rightarrow 23 + (n - 1)(28) \le 407\)",
    r"\(\Rightarrow n \le 14.7\)",
    r"So, \(n = 14\)"))

q(24, "Conic Sections",
  p(r"If the curves, \(x^2 - 6x + y^2 + 8 = 0\) and \(x^2 - 8y + y^2 + 16 - k = 0\), \((k \gt 0)\) touch each other at a point, then the largest value of k is ______________."),
  [],
  {"value": 36, "tolerance": 0},
  p(r"\(C_1 = (3, 0)\), \(C_2 = (0, 4)\)",
    r"\(r_1 = \sqrt{9 + 0 - 8} = 1\); \(r_2 = \sqrt{16 - 16 + k} = \sqrt{k}\)",
    r"Two circles touch each other",
    r"\(\therefore C_1C_2 = |r_1 \pm r_2|\)",
    r"\(5 = |1 \pm \sqrt{k}|\)",
    r"\(\Rightarrow 1 + \sqrt{k} = 5\) or \(\sqrt{k} - 1 = 5\)",
    r"\(\Rightarrow k = 16\) or \(k = 36\)",
    r"Maximum value of \(k = 36\)"))

q(25, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}\) and \(\vec{c}\) be three vectors such that \(|\vec{a}| = \sqrt{3}\), \(|\vec{b}| = 5\), \(\vec{b}\cdot\vec{c} = 10\) and the angle between \(\vec{b}\) and \(\vec{c}\) is \(\frac{\pi}{3}\). If \(\vec{a}\) is perpendicular to the vector \(\vec{b} \times \vec{c}\), then \(|\vec{a} \times (\vec{b} \times \vec{c})|\) is equal to ________."),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\(|\vec{a} \times (\vec{b} \times \vec{c})| = |\vec{a}||\vec{b} \times \vec{c}|\sin\frac{\pi}{2}\)",
    r"\(= |\vec{a}||\vec{b}||\vec{c}|\sin\frac{\pi}{3}\)",
    r"\(= (\sqrt{3})(5)|\vec{c}|\cdot\frac{\sqrt{3}}{2}\)",
    r"\(= \frac{15}{2}|\vec{c}|\) ...(1)",
    r"\(\Rightarrow \cos\frac{\pi}{3} = \frac{\vec{b}\cdot\vec{c}}{|\vec{b}||\vec{c}|}\)",
    r"\(\Rightarrow \frac{1}{2} = \frac{10}{5|\vec{c}|} \Rightarrow |\vec{c}| = 4\)",
    r"from eq. (1)",
    r"\(|\vec{a} \times (\vec{b} \times \vec{c})| = \frac{15}{2} \times 4 = 30\)"))

paper.save()
