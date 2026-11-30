"""18 Mar 2021 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-18-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Conic Sections",
  p(r"Let \(S_1: x^2 + y^2 = 9\) and \(S_2: (x - 2)^2 + y^2 = 1\). Then the locus of center of a variable circle S which touches \(S_1\) internally and \(S_2\) externally always passes through the points:"),
  opts(r"\((1, \pm 2)\)", r"\(\left(0, \pm\sqrt{3}\right)\)", r"\(\left(2, \pm\frac{3}{2}\right)\)", r"\(\left(\frac{1}{2}, \pm\frac{\sqrt{5}}{2}\right)\)"),
  ["C"],
  p(r"\(C_1(0,0),\ r_1 = 3\)",
    r"\(C_2(2,0),\ r_2 = 1\)",
    r"Let centre of variable circle be \(P(h, k)\) and radius be \(r\).",
    "From the given data it is clear that given circles touch each other internally so variable circle touches \\(S_1\\) internally and \\(S_2\\) externally as shown in diagram",
    img(1, 2, (190, 600, 500, 890), "Two circles centred at C1 at the origin (radius 3) and C2 at (2, 0) (radius 1), with a variable circle of centre P touching the big circle internally and the small circle externally"),
    r"Clearly \(PC_1 = 3 - r\) and \(PC_2 = 1 + r\) and \(C_1C_2 = 2\)",
    r"\(\Rightarrow PC_1 + PC_2 = 4 \gt C_1C_2\)",
    r"\(\Rightarrow\) Locus of P is an ellipse whose foci are \(C_1\) and \(C_2\)",
    r"And major axis is \(2a = 4\) and \(2ae = C_1C_2 = 2\)",
    r"\(\Rightarrow e = \frac{1}{2}\)",
    r"\(\Rightarrow b^2 = 4\left(1 - \frac{1}{4}\right) = 3\)",
    r"Centre is mid point of \(C_1(0,0)\) and \(C_2(2,0)\)",
    r"Centre of ellipse is \((1, 0)\)",
    r"\(\Rightarrow \frac{(x - 1)^2}{4} + \frac{y^2}{3} = 1\) is equation of locus of centre of variable circle",
    r"\(\Rightarrow\) Now by cross checking the options"))

at(3)

q(2, "Continuity and Differentiability",
  p(r"Let \(f: \mathbb{R} \to \mathbb{R}\) be function defined as",
    r"\(f(x) = \begin{cases} \dfrac{\sin(a + 1)x + \sin 2x}{2x} & , \text{if } x \lt 0 \\ b & , \text{if } x = 0 \\ \dfrac{\sqrt{x + bx^3} - \sqrt{x}}{bx^{5/2}} & , \text{if } x \gt 0 \end{cases}\)",
    r"If f is continuous at \(x = 0\), then the value of \(a + b\) is equal to:"),
  opts("-2", r"\(-\frac{3}{2}\)", r"\(-\frac{5}{2}\)", "-3"),
  ["B"],
  p(r"at \(x = 0\), L.H.L. = R.H.L. = \(f(0)\)",
    r"\(\Rightarrow\) L.H.L. \(= \lim_{x \to 0^-}\left(\frac{\sin((a + 1)x)(a + 1)}{(a + 1)2x} + \frac{\sin 2x}{2x}\right)\)",
    r"\(= \frac{a + 1}{2} + 1\) ........(1)",
    r"\(\Rightarrow\) R.H.L. \(= \lim_{x \to 0^+}\frac{\sqrt{x + bx^3} - \sqrt{x}}{bx^{5/2}}\)",
    r"\(= \lim_{x \to 0^+}\frac{\sqrt{1 + bx^2} - 1}{bx^2} = \lim_{x \to 0^+}\frac{\left(1 + \frac{1}{2}bx^2 + \ldots\right) - 1}{bx^2}\)",
    r"R.H.L. \(= \frac{1}{2}\) ........(2)",
    r"R.H.L. = L.H.L. = \(f(0) = b\)",
    "using equation (1) and equation (2)",
    r"\(\frac{a + 1}{2} + 1 = \frac{1}{2} = b\)",
    r"\(\Rightarrow a = -2,\ b = \frac{1}{2}\)",
    r"Then the value of \(a + b = -\frac{3}{2}\)"))

at(4)

q(3, "Vector Algebra",
  p(r"In a triangle ABC, if \(|\overrightarrow{BC}| = 8,\ |\overrightarrow{CA}| = 7,\ |\overrightarrow{AB}| = 10\), then the projection of the vector \(\overrightarrow{AB}\) on \(\overrightarrow{AC}\) is equal to :"),
  opts(r"\(\frac{115}{16}\)", r"\(\frac{25}{4}\)", r"\(\frac{85}{14}\)", r"\(\frac{127}{20}\)"),
  ["C"],
  p(r"Projection of AB on AC is \(= AB\cos\theta\)",
    r"\(\Rightarrow 10\cos\theta\)",
    img(3, 4, (505, 372, 685, 530), "Triangle ABC with AB = 10, BC = 8, AC = 7 and the angle theta marked at vertex A"),
    r"\(= 10\left[\frac{10^2 + 7^2 - 8^2}{2 \times 7 \times 10}\right]\)",
    r"\(= \frac{85}{14}\)"))

q(4, "Relations and Functions",
  p(r"Let \(f: \mathbb{R} - \{3\} \to \mathbb{R} - \{1\}\) be defined by \(f(x) = \frac{x - 2}{x - 3}\).",
    r"Let \(g: \mathbb{R} \to \mathbb{R}\) be given as \(g(x) = 2x - 3\). Then, the sum of all the values of x for which \(f^{-1}(x) + g^{-1}(x) = \frac{13}{2}\) is equal to."),
  opts("3", "5", "2", "7"),
  ["B"],
  p(r"\(y = \frac{x - 2}{x - 3} \Rightarrow xy - 3y = x - 2\)",
    r"\(x(y - 1) = 3y - 2\)",
    r"\(f^{-1}(x) = \frac{3x - 2}{x - 1}\)",
    r"\(g^{-1}(x) = \frac{x + 3}{2}\)",
    r"\(\frac{3x - 2}{x - 1} + \frac{x + 3}{2} = \frac{13}{2}\)",
    r"\(x^2 + 8x - 7 = 13(x - 1)\)",
    r"\(x^2 - 5x - 6 = 0\)",
    "Sum = 5"))

at(5)

q(5, "Statistics",
  p(r"Let in a series of 2n observations, half of them are equal to a and remaining half are equal to \(-a\). Also by adding a constant b in each of these observations, the mean and standard deviation of new set become 5 and 20, respectively. Then the value of \(a^2 + b^2\) is equal to :"),
  opts("925", "425", "250", "650"),
  ["B"],
  p(r"Mean \(= 5 = \frac{(a + b + \ldots + a + b) \times n + ((-a + b) + \ldots + (-a + b))n}{2n}\)",
    r"\(b = 5\)",
    r"SD \(= \sqrt{\frac{\sum(x_i - \bar{x})^2}{2n}}\)",
    r"\(= \sqrt{\frac{(a + b - 5)^2 + \ldots + (a + b - 5)^2 + (-a + b - 5)^2 + \ldots + (-a + b - 5)^2}{2n}}\)",
    r"\(= \sqrt{\frac{a^2 + \ldots + a^2 + a^2 \ldots + a^2}{2n}} = \sqrt{\frac{2na^2}{2n}} = \sqrt{a^2}\)",
    r"\(400 = a^2\)",
    r"\(b^2 = 25 \Rightarrow a^2 + b^2 = 425\)"))

q(6, "Sets",
  p(r"If p and q are two statements, then which of the following compound statement is a tautology ?"),
  opts(r"\(((p \to q) \wedge {\sim} q) \to p\)", r"\(((p \to q) \wedge {\sim} q) \to q\)", r"\(((p \to q) \wedge {\sim} q) \to (p \wedge q)\)", r"\(((p \to q) \wedge {\sim} q) \to {\sim} p\)"),
  ["D"],
  p(r"(1) \(((p \to q) \wedge {\sim} q) \to p\)",
    r"\(\equiv (({\sim} p \vee q) \wedge {\sim} q) \to p\)",
    r"\(\equiv (({\sim} p \wedge {\sim} q) \vee (q \wedge {\sim} q)) \to p\)",
    r"\(\equiv ({\sim} p \wedge {\sim} q) \to p\)",
    r"\(\equiv (p \vee q) \vee p \equiv (p \vee q)\)",
    r"(2) \(((p \to q) \wedge {\sim} q) \to q\)",
    r"\(\equiv ({\sim} p \wedge {\sim} q) \to q\)",
    r"\(\equiv (p \vee q) \vee q \equiv p \vee q\)",
    r"(3) \(((p \to q) \wedge {\sim} q) \to p \wedge q\)",
    r"\(\equiv (p \vee q) \vee (p \wedge q)\)",
    r"\(\equiv ((p \vee q) \vee p) \wedge ((p \vee q) \vee q)\)",
    r"\(\equiv (p \vee q) \wedge (p \vee q)\)",
    r"\(\equiv (p \vee q)\)",
    r"(4) \(((p \to q) \wedge {\sim} q) \to {\sim} p\)",
    r"\(\equiv (p \vee q) \vee {\sim} p\)",
    r"\(\equiv t\)"),
  note="The taxonomy has no Mathematical Reasoning chapter; filed under Sets.")

at(6)

q(7, "Application of Integrals",
  p(r"The area bounded by the curve \(4y^2 = x^2(4 - x)(x - 2)\) is equal to:"),
  opts(r"\(\frac{3\pi}{8}\)", r"\(\frac{\pi}{16}\)", r"\(\frac{\pi}{8}\)", r"\(\frac{3\pi}{2}\)"),
  ["D"],
  p(r"Domain of \(4y^2 = x^2(4 - x)(x - 2)\) is \(x \in [2, 4]\)",
    img(7, 6, (170, 330, 400, 475), "The curve is a closed loop in the x-y plane lying between the points (2, 0) and (4, 0) on the x-axis"),
    r"Area of loop \(= 2 \cdot \frac{1}{2}\int_2^4 x\sqrt{(4 - x)(x - 2)}\,dx\)",
    r"Put \(x = 4\sin^2\theta + 2\cos^2\theta\)",
    r"\(dx = 4\sin\theta\cos\theta\,d\theta\)",
    r"\(= \int_0^{\pi/2} 32\sin^4\theta\cos^2\theta\,d\theta + 16\int_0^{\pi/2}\sin^2\theta\cos^4\theta\,d\theta\)",
    "Using Walli's formula",
    r"\(= 32\cdot\frac{3\cdot 1\cdot 1}{6\cdot 4\cdot 2}\cdot\frac{\pi}{2} + 16\cdot\frac{3\cdot 1\cdot 1}{6\cdot 4\cdot 2}\cdot\frac{\pi}{2} = \pi + \frac{\pi}{2} = \frac{3\pi}{2}\)"))

q(8, "Trigonometric Functions",
  p(r"If \(15\sin^4\alpha + 10\cos^4\alpha = 6\), for some \(\alpha \in \mathbb{R}\), then the value of \(27\sec^6\alpha + 8\operatorname{cosec}^6\alpha\) is equal to:"),
  opts("350", "400", "250", "500"),
  ["C"],
  p(r"\(15\sin^4\alpha + 10\cos^4\alpha = 6\) ...........(1)",
    r"after dividing equation (1) by \(\cos^4\alpha\)",
    r"\(\Rightarrow 15\tan^4\alpha + 10 = 6\sec^4\alpha\)",
    r"Let \(\tan\alpha = t\)",
    r"\(\Rightarrow 15t^4 + 10 = 6(1 + t^2)^2\)",
    r"\(\Rightarrow 9t^4 - 12t^2 + 4 = 0\)",
    r"\(\Rightarrow (3t^2 - 2)^2 = 0\)",
    r"\(\tan^2\alpha = \frac{2}{3} \Rightarrow \cos^2\alpha = \frac{3}{5}\) and \(\sin^2\alpha = \frac{2}{5}\)",
    r"So, \(27\sec^6\alpha + 8\operatorname{cosec}^6\alpha\)",
    r"\(= 27\left(\frac{5}{3}\right)^3 + 8 \times \left(\frac{5}{2}\right)^3 \Rightarrow 125 + 125 = 250\)"))

at(7)

q(9, "Application of Derivatives",
  p(r"Let a tangent be drawn to the ellipse \(\frac{x^2}{27} + y^2 = 1\) at \((3\sqrt{3}\cos\theta, \sin\theta)\) where \(\theta \in \left(0, \frac{\pi}{2}\right)\).",
    r"Then the value of \(\theta\) such that the sum of intercepts on axes made by this tangent is minimum is equal to :"),
  opts(r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{8}\)", r"\(\frac{\pi}{3}\)"),
  ["A"],
  p(r"\(\frac{x}{3\sqrt{3}}\cos\theta + y\sin\theta = 1\)",
    r"\(P = (3\sqrt{3}\cos\theta, \sin\theta)\)",
    r"\(A(3\sqrt{3}\sec\theta, 0)\ B(0, \operatorname{cosec}\theta)\)",
    r"\(S = \text{Sum} = 3\sqrt{3}\sec\theta + \operatorname{cosec}\theta\)",
    r"\(\frac{dS}{d\theta} = 3\sqrt{3}\sec\theta\tan\theta - \operatorname{cosec}\theta\cot\theta = 0\)",
    r"\(\frac{3\sqrt{3}\sin\theta}{\cos^2\theta} = \frac{\cos\theta}{\sin^2\theta}\)",
    r"\(\tan^3\theta = \frac{1}{3\sqrt{3}} \Rightarrow \theta = \frac{\pi}{6}\)"))

q(10, "Straight Lines",
  p(r"Let the centroid of an equilateral triangle ABC be at the origin. Let one of the sides of the equilateral triangle be along the straight line \(x + y = 3\). If R and r be the radius of circumcircle and incircle respectively of \(\triangle ABC\), then \((R + r)\) is equal to:"),
  opts(r"\(\frac{9}{\sqrt{2}}\)", r"\(3\sqrt{2}\)", r"\(7\sqrt{2}\)", r"\(2\sqrt{2}\)"),
  ["A"],
  p(img(10, 7, (160, 995, 335, 1170), "Equilateral triangle ABC with the centroid at the origin (0,0), side BC along x + y = 3, circumradius R drawn from the centroid to B, inradius r drawn perpendicular to BC, and the angle 30 degrees marked at B"),
    r"\(r = \left|\frac{0 + 0 - 3}{\sqrt{2}}\right| = \frac{3}{\sqrt{2}}\)",
    "In equilateral triangle",
    r"\(\frac{r}{R} = \sin 30^\circ = \frac{1}{2}\)",
    r"\(2r = R\) so, \(r + R = 3r = \frac{9}{\sqrt{2}}\)"))

at(8)

q(11, "Trigonometric Functions",
  p(r"A pole stands vertically inside a triangular park ABC. Let the angle of elevation of the top of the pole from each corner of the park be \(\frac{\pi}{3}\). If the radius of the circumcircle of \(\triangle ABC\) is 2, then the height of the pole is equal to:"),
  opts(r"\(\sqrt{3}\)", r"\(\frac{1}{\sqrt{3}}\)", r"\(2\sqrt{3}\)", r"\(\frac{2\sqrt{3}}{3}\)"),
  ["C"],
  p(r"\(\tan\frac{\pi}{3} = \frac{PO}{OC}\)",
    img(11, 8, (170, 415, 440, 660), "Triangular park ABC with the foot O of the pole at its circumcentre, OC = 2, the pole PO of height h standing at O, and the angle of elevation pi/3 marked at C"),
    r"\(\Rightarrow \sqrt{3} = \frac{h}{2}\)",
    r"\(\Rightarrow h = 2\sqrt{3}\)"))

q(12, "Determinants",
  p("Let the system of linear equations",
    r"\(4x + \lambda y + 2z = 0\)",
    r"\(2x - y + z = 0\)",
    r"\(\mu x + 2y + 3z = 0,\ \lambda, \mu \in \mathbb{R}\).",
    "has a non-trivial solution. Then which of the following is true?"),
  opts(r"\(\lambda = 3,\ \mu \in \mathbb{R}\)", r"\(\mu = -6,\ \lambda \in \mathbb{R}\)", r"\(\lambda = 2,\ \mu \in \mathbb{R}\)", r"\(\mu = 6,\ \lambda \in \mathbb{R}\)"),
  ["D"],
  p(r"\(\Delta = 0\)",
    r"\(\Rightarrow \begin{vmatrix} 4 & \lambda & 2 \\ 2 & -1 & 1 \\ \mu & 2 & 3 \end{vmatrix} = 0\)",
    r"\(\Rightarrow 4(-3 - 2) - \lambda(6 - \mu) + 2(4 + \mu) = 0\)",
    r"\(\Rightarrow -\lambda(6 - \mu) - 2(6 - \mu) = 0\)",
    r"\(\Rightarrow (6 - \mu)(\lambda + 2) = 0\)",
    r"\(\lambda = -2\) and \(\mu \in \mathbb{R}\) or \(\mu = 6\) and \(\lambda \in \mathbb{R}\)"))

q(13, "Conic Sections",
  p(r"Consider a hyperbola \(H: x^2 - 2y^2 = 4\). Let the tangent at a point \(P(4, \sqrt{6})\) meet the x-axis at Q and latus rectum at \(R(x_1, y_1),\ x_1 \gt 0\). If F is a focus of H which is nearer to the point P, then the area of \(\triangle QFR\) is equal to."),
  opts(r"\(\frac{7}{\sqrt{6}} - 2\)", r"\(4\sqrt{6} - 1\)", r"\(\sqrt{6} - 1\)", r"\(4\sqrt{6}\)"),
  ["A"],
  p(img(13, 9, (150, 150, 460, 410), "Hyperbola with the tangent at P(4, root 6) meeting the x-axis at Q(1, 0) and the latus rectum x = root 6 at R(root 6, 2(root 6 - 1)/root 6); the focus F(root 6, 0) is marked"),
    r"\(\frac{x^2}{4} - \frac{y^2}{2} = 1 \Rightarrow a = 2,\ b = \sqrt{2},\ \Rightarrow e = \sqrt{1 + \frac{1}{2}} = \sqrt{\frac{3}{2}}\)",
    r"So focus \((\pm ae, 0) = (\pm\sqrt{6}, 0)\)",
    r"Equation of tangent at \((4, \sqrt{6})\) is \(4x - 2\sqrt{6}y = 4\)",
    r"\(\Rightarrow 2x - \sqrt{6}y = 2\)",
    r"\(\Rightarrow Q(1, 0)\)",
    "Equation of corresponding latus rectum is:",
    r"\(x = \sqrt{6}\)",
    r"\(\Rightarrow R\left(\sqrt{6}, \frac{2(\sqrt{6} - 1)}{\sqrt{6}}\right)\)",
    r"Area of triangle \(QFR = \frac{1}{2}(QF)(RF)\)",
    r"\(= \frac{1}{2}(\sqrt{6} - 1)\frac{2(\sqrt{6} - 1)}{\sqrt{6}} = \frac{(\sqrt{6} - 1)^2}{\sqrt{6}} = \left(\frac{7}{\sqrt{6}} - 2\right)\)"))

at(9)

q(14, "Integrals",
  p(r"Let \(g(x) = \int_0^x f(t)\,dt\), where f is continuous function in [0, 3] such that \(\frac{1}{3} \le f(t) \le 1\) for all \(t \in [0, 1]\) and \(0 \le f(t) \le \frac{1}{2}\) for all \(t \in (1, 3]\). The largest possible interval in which g(3) lies is :"),
  opts(r"\(\left[-\frac{3}{2}, -1\right]\)", "[1, 3]", r"\(\left[\frac{1}{3}, 2\right]\)", r"\(\left[-1, -\frac{1}{2}\right]\)"),
  ["C"],
  p(r"\(g(x) = \int_0^x f(t)\,dt\)",
    r"\(g(3) = \int_0^3 f(t)\,dt = \int_0^1 f(t)\,dt + \int_1^3 f(t)\,dt\)",
    r"\(\int_0^1 \frac{1}{3}dt + \int_1^3 0\,dt \le g(3) \le \int_0^1 1\,dt + \int_1^3 \frac{1}{2}dt\)",
    r"\(\Rightarrow \frac{1}{3} \le g(3) \le 1 + 1\)",
    r"\(\Rightarrow \frac{1}{3} \le g(3) \le 2\)"))

at(10)

q(15, "Sequences and Series",
  p(r"Let \(S_1\) be the sum of first 2n terms of an arithmetic progression. Let \(S_2\) be the sum of first 4n terms of the same arithmetic progression. If \((S_2 - S_1)\) is 1000, then the sum of the first 6n terms of the arithmetic progression is equal to:"),
  opts("3000", "7000", "1000", "5000"),
  ["A"],
  p(r"AP \(\to S_{4n} - S_{2n} = 1000\), \(S_{6n} = ?\)",
    r"\(\Rightarrow \frac{4n}{2}(2a + (4n - 1)d) - \frac{2n}{2}(2a + (2n - 1)d) = 1000\)",
    r"\(\Rightarrow 2n[(2a + (4n - 1)d] - n[(2a + (2n - 1)d)] = 1000\)",
    r"\(\Rightarrow 2an + n(8n - 2 - 2n + 1)d = 1000\)",
    r"\(\Rightarrow 2an + n(6n - 1)d = 1000 \Rightarrow n[(2a + (6n - 1)d] = 1000\)",
    r"\(S_{6n} = \frac{6n}{2}(2a + (6n - 1)d) = 3000\)"))

q(16, "Probability",
  p("Let in a Binomial distribution, consisting of 5 independent trials, probabilities of exactly 1 and 2 successes are 0.4096 and 0.2048 respectively. Then the probability of getting exactly 3 successes is equal to:"),
  opts(r"\(\frac{128}{625}\)", r"\(\frac{80}{243}\)", r"\(\frac{40}{243}\)", r"\(\frac{32}{625}\)"),
  ["D"],
  p(r"\({}^5C_1\,p^1q^4 = 0.4096\) ..................(1)",
    r"\({}^5C_2\,p^2q^3 = 0.2048\) ..................(2)",
    r"\(\frac{(1)}{(2)} \Rightarrow \frac{q}{2p} = 2 \Rightarrow q = 4p\)",
    r"\(p = \frac{1}{5},\ q = \frac{4}{5}\)",
    r"\(P(\text{Exactly } 3) = {}^5C_3\left(\frac{1}{5}\right)^3\left(\frac{4}{5}\right)^2 = \frac{160}{125 \times 25} = \frac{32}{625}\)"))

at(11)

q(17, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\frac{dy}{dx} = (y + 1)\left((y + 1)e^{x^2/2} - x\right),\ 0 \lt x \lt 2.1\), with \(y(2) = 0\). Then the value of \(\frac{dy}{dx}\) at \(x = 1\) is equal to"),
  opts(r"\(\frac{-e^{3/2}}{(e^2 + 1)^2}\)", r"\(\frac{e^{5/2}}{(1 + e^2)^2}\)", r"\(\frac{-2e^2}{(1 + e^2)^2}\)", r"\(\frac{5e^{1/2}}{(e^2 + 1)^2}\)"),
  ["A"],
  p(r"\(\frac{dy}{dx} = (y + 1)[(y + 1)e^{x^2/2} - x]\) ....(1)",
    r"\(\frac{dy}{dx} + x(y + 1) = (y + 1)^2 e^{x^2/2}\)",
    r"\(\frac{1}{(y + 1)^2}\frac{dy}{dx} + \frac{1}{y + 1}\cdot x = e^{x^2/2}\)",
    r"Let \(\frac{1}{y + 1} = t \Rightarrow -\frac{1}{(y + 1)^2}\frac{dy}{dx} = \frac{dt}{dx}\)",
    r"\(\Rightarrow -\frac{dt}{dx} + tx = e^{x^2/2}\)",
    r"\(\Rightarrow \frac{dt}{dx} + (-x)\cdot t = -e^{x^2/2}\)",
    r"I.F. \(= e^{-\int x\,dx} = e^{-x^2/2}\)",
    "Now solution of differential equation is,",
    r"\(\Rightarrow t\cdot e^{-x^2/2} = -\int e^{-x^2/2}\cdot e^{x^2/2}dx + c\)",
    r"\(\Rightarrow \left(\frac{1}{y + 1}\right)e^{-x^2/2} = -x + c\)",
    r"\(\because y(2) = 0 \Rightarrow e^{-2} = -2 + c\)",
    r"\(\Rightarrow c = e^{-2} + 2\)",
    r"Now at \(x = 1\)",
    r"\(\frac{1}{y + 1}e^{-1/2} = -1 + e^{-2} + 2\)",
    r"\(y + 1 = \frac{e^{-1/2}}{1 + e^{-2}}\)",
    r"Now put value of \(y + 1\) in equation 1",
    r"\(y'(1) = \frac{e^{-1/2}}{1 + e^{-2}}\left(\frac{e^{-1/2}}{1 + e^{-2}}e^{1/2} - 1\right) \Rightarrow \frac{e^{-1/2}}{1 + e^{-2}}\left(\frac{1 - 1 - e^{-2}}{1 + e^{-2}}\right)\)",
    r"\(\Rightarrow \frac{-(e^{-5/2})}{(1 + e^{-2})^2} \Rightarrow \frac{-e^{3/2}}{(e^2 + 1)^2}\)"))

at(12)

q(18, "Complex Numbers and Quadratic Equations",
  p(r"Let a complex number be \(w = 1 - \sqrt{3}i\). Let another complex number z be such that \(|zw| = 1\) and \(\arg(z) - \arg(w) = \frac{\pi}{2}\). Then the area of the triangle with vertices origin, z and w is equal to:"),
  opts("4", r"\(\frac{1}{2}\)", r"\(\frac{1}{4}\)", "2"),
  ["B"],
  p(r"\(|w| = 2,\ |z| = \frac{1}{|w|} = \frac{1}{2}\)",
    img(18, 12, (170, 470, 470, 670), "Argand diagram with the origin 0, the point z at distance 1/2 from the origin, and the point w(1, -root 3) at distance 2, with a right angle (pi/2) at the origin between them"),
    r"Area of \(\Delta = \frac{1}{2}\cdot\frac{1}{2} \times 2 = \frac{1}{2}\)"))

q(19, "Vector Algebra",
  p(r"Let \(\vec{a}\) and \(\vec{b}\) be two non-zero vectors perpendicular to each other and \(|\vec{a}| = |\vec{b}|\). If \(|\vec{a} \times \vec{b}| = |\vec{a}|\), then the angle between the vectors \(\left(\vec{a} + \vec{b} + (\vec{a} \times \vec{b})\right)\) and \(\vec{a}\) is equal to:"),
  opts(r"\(\cos^{-1}\left(\frac{1}{\sqrt{2}}\right)\)", r"\(\cos^{-1}\left(\frac{1}{\sqrt{3}}\right)\)", r"\(\sin^{-1}\left(\frac{1}{\sqrt{3}}\right)\)", r"\(\sin^{-1}\left(\frac{1}{\sqrt{6}}\right)\)"),
  ["B"],
  p(r"\(|\vec{a} \times \vec{b}| = |\vec{a}| = |\vec{b}|\)",
    r"\(\cos\theta = \frac{\vec{a}\cdot\left(\vec{a} + \vec{b} + (\vec{a} \times \vec{b})\right)}{|\vec{a}||\vec{a} + \vec{b} + \vec{a} \times \vec{b}|}\)",
    r"Let \(|\vec{a}| = K = |\vec{b}|\)",
    r"\(\cos\theta = \frac{K^2 + 0 + 0}{K \times \sqrt{K^2 + K^2 + K^2}} = \frac{K^2}{K^2\sqrt{3}}\)",
    r"\(\theta = \cos^{-1}\left(\frac{1}{\sqrt{3}}\right)\)"))

at(13)

q(20, "Relations and Functions",
  p(r"Define a relation R over a class of \(n \times n\) real matrices A and B as \(\text{``}ARB\) iff there exists a non-singular matrix P such that \(PAP^{-1} = B\text{''}\). Then which of the following is true?"),
  opts("R is symmetric, transitive but not reflexive", "R is reflexive, transitive but not symmetric", "R is reflexive, symmetric but not transitive", "R is an equivalence relation"),
  ["D"],
  p("For reflexive relation:",
    r"\(\forall (A, A) \in R\) for matrix P",
    r"\(\Rightarrow A = PAP^{-1}\) is true for \(P = I\)",
    "So, R is reflexive relation.",
    "For symmetric relation:",
    r"Let \((A, B) \in R\) for matrix P",
    r"\(\Rightarrow A = PBP^{-1}\)",
    r"After pre multiply by \(P^{-1}\) and post multiply by P.",
    r"\(P^{-1}AP = B\)",
    r"So, \((B, A) \in R\) for matrix \(P^{-1}\)",
    "So, R is symmetric relation.",
    "For transitive relation: Let ARB and BRC",
    r"So, \(A = PBP^{-1}\) and \(B = PCP^{-1}\)",
    r"Now, \(A = P(PCP^{-1})P^{-1}\)",
    r"\(A = (P)^2 C(P^{-1})^2\)",
    r"\(A = (P)^2 C(P^2)^{-1}\)",
    r"So, \((A, C) \in R\) for matrix \(P^2\)",
    "So, R is transitive relation.",
    r"\(\therefore\) R is equivalence relation."))

q(21, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(x\,dy - y\,dx = \sqrt{(x^2 - y^2)}\,dx,\ x \ge 1\), with \(y(1) = 0\). If the area bounded by the line \(x = 1,\ x = e^\pi,\ y = 0\) and \(y = y(x)\) is \(\alpha e^{2\pi} + \beta\), then the value of \(10(\alpha + \beta)\) is equal to ______."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\frac{x\,dy - y\,dx}{x^2} = \frac{\sqrt{1 - \left(\frac{y}{x}\right)^2}}{x}dx\)",
    r"\(\Rightarrow d\left(\frac{y}{x}\right) = \frac{1}{x}\sqrt{1 - \left(\frac{y}{x}\right)^2}\,dx \Rightarrow \int\frac{d(y/x)}{\sqrt{1 - \left(\frac{y}{x}\right)^2}} = \int\frac{1}{x}dx \Rightarrow \sin^{-1}\left(\frac{y}{x}\right) = \ln x + C\)",
    r"\(\because y(1) = 0,\ C = 0 \Rightarrow y = x\sin(\ln x)\)",
    r"area \((A) = \int_1^{e^\pi} x\sin(\ln x)\,dx\)",
    r"Let \(\ln x = t \Rightarrow x = e^t \Rightarrow dx = e^t\,dt\)",
    r"Area \((A) = \int_0^\pi e^t\sin t\,e^t\,dt = \int_0^\pi e^{2t}\sin t\,dt\)",
    r"\(= \left[\frac{e^{2t}}{(2)^2 + (1)^2}(2\sin t - \cos t)\right]_0^\pi = \frac{1}{5}[e^{2\pi}(+1) - (-1)] = \frac{e^{2\pi} + 1}{5} = e^{2\pi}\alpha + \beta \Rightarrow \alpha = \beta = \frac{1}{5}\)"))

at(14)

q(22, "Three Dimensional Geometry",
  p(r"Let the mirror image of the point \((1, 3, a)\) with respect to the plane \(\vec{r}\cdot\left(2\hat{i} - \hat{j} + \hat{k}\right) - b = 0\) be \((-3, 5, 2)\). Then the value of \(|a + b|\) is equal to ______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Equation of plane : \(2x - y + z - b = 0\)",
    r"Let \(P(1, 3, a)\) and its image \(P'(-3, 5, 2)\)",
    r"now mid point of \(PP'\) is \(Q\left(-1, 4, \frac{a + 2}{2}\right)\) which lies on plane",
    "So",
    r"\(-2 - 4 + \frac{a + 2}{2} - b = 0\)",
    r"\(-12 + a + 2 - 2b = 0\)",
    r"\(a - 2b = 10\) .......(1)",
    r"Now, direction ratio of \(PP' = -4, 2, 2 - a\) which is parallel to perpendicular of plane",
    r"so, \(-\frac{4}{2} = \frac{2}{-1} = \frac{2 - a}{1}\)",
    r"\(\Rightarrow a = 4 \Rightarrow 4 - 2b = 10 \Rightarrow b = -3\)",
    r"\(\Rightarrow |a + b| = 1\)"))

q(23, "Binomial Theorem",
  p(r"The term independent of x in the expansion of \(\left[\frac{x + 1}{x^{2/3} - x^{1/3} + 1} - \frac{x - 1}{x - x^{1/2}}\right]^{10}\), \(x \ne 1\), is equal to ______."),
  [],
  {"value": 210, "tolerance": 0},
  p(r"\(\left(\left(x^{1/3} + 1\right) - \left(\frac{\sqrt{x} + 1}{\sqrt{x}}\right)\right)^{10}\)",
    r"\(\left(x^{1/3} - x^{-1/2}\right)^{10}\)",
    r"\(T_{r+1} = {}^{10}C_r\left(x^{1/3}\right)^{10 - r}\left(-x^{-1/2}\right)^r\)",
    r"\(\frac{10 - r}{3} - \frac{r}{2} = 0 \Rightarrow 20 - 2r - 3r = 0\)",
    r"\(\Rightarrow r = 4\)",
    r"\(T_5 = {}^{10}C_4 = \frac{10 \times 9 \times 8 \times 7}{4 \times 3 \times 2 \times 1} = 210\)"))

at(15)

q(24, "Binomial Theorem",
  p(r"Let \({}^nC_r\) denote the binomial coefficient of \(x^r\) in the expansion of \((1 + x)^n\). If \(\sum_{k=0}^{10}(2^2 + 3k)\,{}^{n}C_k = \alpha\cdot 3^{10} + \beta\cdot 2^{10},\ \alpha, \beta \in \mathbb{R}\), then \(\alpha + \beta\) is equal to ______."),
  [],
  {"value": 19, "tolerance": 0},
  p(r"\(\sum_{k=0}^{10}(2^2 + 3k)\cdot{}^nC_k = 4\sum_{k=0}^{10}{}^nC_k + 3\sum_{k=0}^{10}k\cdot{}^nC_k\)",
    r"\(\Rightarrow 4 \times 2^n + 3 \times n\sum_{k=1}^{10}{}^{n-1}C_{k-1}\)",
    r"\(\Rightarrow 4 \times 2^n + 3n \times 2^{n-1}\)",
    r"\(\left(4 + \frac{3n}{2}\right)2^n + 0 \times 3^n\)",
    r"\(n = 10\)",
    r"\(\alpha = 0\)",
    r"\(\beta = 19\)",
    r"\(\alpha + \beta = 19\)"))

q(25, "Three Dimensional Geometry",
  p(r"Let P be a plane containing the line \(\frac{x - 1}{3} = \frac{y + 6}{4} = \frac{z + 5}{2}\) and parallel to the line \(\frac{x - 3}{4} = \frac{y - 2}{-3} = \frac{z + 5}{7}\). If the point \((1, -1, \alpha)\) lies on the plane P, then the value of \(|5\alpha|\) is equal to ______."),
  [],
  {"value": 38, "tolerance": 0},
  p("Equation of plane is",
    r"\(\begin{vmatrix} x - 1 & y + 6 & z + 5 \\ 3 & 4 & 2 \\ 4 & -3 & 7 \end{vmatrix} = 0\)",
    r"This plane passes through \((1, -1, \alpha)\)",
    r"\(\begin{vmatrix} 0 & 5 & \alpha + 5 \\ 3 & 4 & 2 \\ 4 & -3 & 7 \end{vmatrix} = 0\)",
    r"\(\Rightarrow -5(21 - 8) + (\alpha + 5)(-9 - 16) = 0\)",
    r"\(\Rightarrow 25\alpha = -190\)",
    r"\(\Rightarrow |5\alpha| = 38\)"))

at(16)

q(26, "Matrices",
  p(r"Let I be an identity matrix of order \(2 \times 2\) and \(P = \begin{bmatrix} 2 & -1 \\ 5 & -3 \end{bmatrix}\). Then the value of \(n \in \mathbb{N}\) for which \(P^n = 5I - 8P\) is equal to ______."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\begin{vmatrix} 2 - \lambda & -1 \\ 5 & -3 - \lambda \end{vmatrix} = 0 \Rightarrow (2 - \lambda)(\lambda + 3) - 5 = 0\)",
    r"\(= \lambda^2 + \lambda - 1 = 0\) (by Cayley Hamilton theorem)",
    r"\(P^2 + P - I = O\)",
    r"\(P^3 = P - P^2 = P - (I - P) = 2P - I\)",
    r"\(P^4 = 2P^2 - P = 2(I - P) - P = -3P + 2I\)",
    r"\(P^5 = -3P^2 + 2P = -3(I - P) + 2P = 5P - 3I\)",
    r"\(P^6 = 5P^2 - 3P = 5(I - P) - 3P = 5I - 8P\)",
    r"\(n = 6\)"))

q(27, "Application of Derivatives",
  p(r"Let P(x) be a real polynomial of degree 3 which vanishes at \(x = -3\). Let P(x) have local minima at \(x = 1\), local maxima at \(x = -1\) and \(\int_{-1}^{1}P(x)\,dx = 18\), then the sum of all the coefficients of the polynomial P(x) is equal to ______."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"Let \(P'(x) = a(x - 1)(x + 1)\)",
    r"\(P'(x) = a(x^2 - 1)\)",
    r"\(P(x) = \frac{ax^3}{3} - ax + b\) ....(1)",
    r"\(P(-3) = 0 \Rightarrow 0 = -9a + 3a + b \Rightarrow b = 6a\) and \(\int_{-1}^{1}P(x)\,dx = 18 \Rightarrow \int_{-1}^{1}\left(\frac{ax^3}{3} - ax - 6a\right)dx = 18\)",
    r"\((6ax)_{-1}^{1} = 18 \Rightarrow 12a = 18\)",
    r"\(a = \frac{3}{2},\ b = 9\)",
    r"\(\therefore P(x) = \frac{x^3}{2} - \frac{3x}{2} + 9\)",
    r"Sum of coefficients \(= \frac{1}{2} - \frac{3}{2} + 9 = 8\)"))

at(17)

q(28, "Complex Numbers and Quadratic Equations",
  p(r"If f(x) and g(x) are two polynomials such that the polynomial \(P(x) = f(x^3) + x\,g(x^3)\) is divisible by \(x^2 + x + 1\), then P(1) is equal to ______."),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(P(\omega) = 0 \Rightarrow f(1) + \omega g(1) = 0\)",
    r"\(f(1) + \left(-\frac{1}{2} + i\frac{\sqrt{3}}{2}\right)g(1) = 0\)",
    "Compare real and imaginary part from both sides",
    r"\(g(1) = 0\) and \(f(1) - \frac{g(1)}{2} = 0\)",
    r"\(f(1) = 0\)",
    r"\(P(1) = f(1) + g(1) = 0\)"))

q(29, "Permutations and Combinations",
  p(r"If \(\sum_{r=1}^{10} r!\left(r^3 + 6r^2 + 2r + 5\right) = \alpha(11!)\), then the value of \(\alpha\) is equal to ______."),
  [],
  {"value": 160, "tolerance": 0},
  p(r"\(\sum_{r=1}^{10} r!\left(r^3 + 6r^2 + 2r + 5\right)\)",
    r"\(\sum_{r=1}^{10} r!\left(\left(r^3 + 3r^2 + 3r + 1\right) + \left(3r^2 + 3r\right) - (4r + 4)\right) + 8\)",
    r"\(\sum_{r=1}^{10} r!\left((r + 1)^3 + 3r(r + 1) - 4(r + 1)\right) + 8\)",
    r"\(\sum_{r=1}^{10}\left((r + 1)^2(r + 1)! + 3r(r + 1)! - 4(r + 1)!\right) + 8r!\)",
    r"\(\sum_{r=1}^{10}(r + 1)!\left((r + 1)^2 + 3r - 4\right) + 8r!\)",
    r"\(\sum_{r=1}^{10}(r + 1)!\left(r^2 + 5r - 3\right) + 8r!\)",
    r"\(\sum_{r=1}^{10}(r + 1)!\left(\left(r^2 + 4r + 4\right) + (r + 2) - 9\right) + 8r!\)",
    r"\(\sum_{r=1}^{10}(r + 3)! - 9(r + 1)! + 8r!\)",
    r"\(\sum_{r=1}^{10}\left((r + 3)! - (r + 1)!\right) - 8\sum_{r=1}^{10}\left((r + 1)! - r!\right)\)",
    r"\(= (4! - 2!) + (5! - 3!) + (6! - 4!) + \ldots + (13! - 11!) - 8(2! - 1! + 3! - 2! + \ldots + 11! - 10!)\)",
    r"\(= (13! + 12! - 2! - 3!) - 8(11! - 1!) = 160(11!)\)"))

at(18)

q(30, "Continuity and Differentiability",
  p(r"Let \(f: \mathbb{R} \to \mathbb{R}\) satisfy the equation \(f(x + y) = f(x)\cdot f(y)\) for all \(x, y \in \mathbb{R}\) and \(f(x) \ne 0\) for any \(x \in \mathbb{R}\). If the function f is differentiable at \(x = 0\) and \(f'(0) = 3\), then \(\lim_{h \to 0}\frac{1}{h}(f(h) - 1)\) is equal to ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\lim_{h \to 0}\frac{1}{h}(f(h) - 1)\ \left(\frac{0}{0}\right)\)",
    "By L-H rule",
    r"\(\lim_{h \to 0}\frac{f'(h) - 0}{1} = f'(0) = 3\)"))

paper.save()
