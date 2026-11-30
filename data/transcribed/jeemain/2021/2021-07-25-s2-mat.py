"""25 Jul 2021 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-25-s2-mat")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number {n}."

at(2)

q(1, "Conic Sections",
  p(r"If a tangent to the ellipse \(x^2 + 4y^2 = 4\) meets the tangents at the extremities of its major axis at B and C, then the circle with BC as diameter passes through the point :"),
  opts(r"\((-1, 1)\)", r"\((\sqrt{3}, 0)\)", r"\((1, 1)\)", r"\((\sqrt{2}, 0)\)"),
  ["B"],
  p(img(1, 2, (165, 380, 450, 580), "Ellipse centred at the origin with the vertical tangent lines x = -2 and x = 2 on either side; a tangent at the point P(2cos theta, sin theta) on the upper part of the ellipse meets the line x = -2 at B and the line x = 2 at C"),
    r"Equation of ellipse is \(\frac{x^2}{4} + \frac{y^2}{1} = 1\)",
    r"Equation of tangent to the ellipse at the point P is \(\frac{2\cos\theta\, x}{4} + \frac{y\sin\theta}{1} = 1\)",
    r"Co-ordinates of \(B\left(-2, \cot\frac{\theta}{2}\right)\) &amp; \(C\left(2, \tan\frac{\theta}{2}\right)\)",
    r"Equation of circle whose end points of diameter are B and C is",
    r"\((x - 2)(x + 2) + \left(y - \cot\frac{\theta}{2}\right)\left(y - \tan\frac{\theta}{2}\right) = 0\)",
    r"\(x^2 + y^2 - \left(\tan\frac{\theta}{2} + \cot\frac{\theta}{2}\right)y - 3 = 0\)",
    r"at \(y = 0,\ x = \pm\sqrt{3}\)",
    r"Hence circle is passes through the point \((\pm\sqrt{3}, 0)\)"))

q(2, "Binomial Theorem",
  p(r"The sum of all those terms which are rational numbers in the expansion of \(\left(2^{\frac{1}{3}} + 3^{\frac{1}{4}}\right)^{12}\) is :"),
  opts("89", "27", "35", "43"),
  ["D"],
  p(r"General term of \(\left(2^{\frac{1}{3}} + 3^{\frac{1}{4}}\right)^{12} = T_{r+1} = {}^{12}C_r\,((2)^{1/3})^{12-r}\cdot(3^{1/4})^r\)",
    r"\(= {}^{12}C_r\,(2)^{\frac{12-r}{3}}\cdot(3)^{\frac{r}{4}}\)",
    r"For rational numbers, both \(\frac{12 - r}{3}\) &amp; \(\frac{r}{4}\) must be integers simultaneously",
    r"Hence possible values of \(r = 0\) or \(12\)",
    r"\(\therefore\) Sum of rational numbers terms are \({}^{12}C_0\, 2^4 + {}^{12}C_{12}\, 3^3\)",
    r"\(= 16 + 27 = 43\)"))

at(3)

q(3, "Probability",
  p(r"Let X be a random variable such that the probability function of a distribution is given by \(P(x = 0) = \frac{1}{2}\), \(P(X = j) = \frac{1}{3^j}\) \((j = 1, 2, 3, \ldots, \infty)\). Then the mean of the distribution and P(X is positive and even) respectively are :"),
  opts(r"\(\frac{3}{4}\) and \(\frac{1}{8}\)", r"\(\frac{3}{4}\) and \(\frac{1}{9}\)", r"\(\frac{3}{8}\) and \(\frac{1}{8}\)", r"\(\frac{3}{4}\) and \(\frac{1}{16}\)"),
  ["A"],
  p(r"""<table><tr><td>\(x_i\)</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>\(\ldots\)</td></tr><tr><td>\(p_i\)</td><td>\(\frac{1}{2}\)</td><td>\(\frac{1}{3}\)</td><td>\(\frac{1}{3^2}\)</td><td>\(\frac{1}{3^3}\)</td><td>\(\frac{1}{3^4}\)</td><td>\(\frac{1}{3^5}\)</td><td>\(\ldots\)</td></tr></table>""",
    r"Mean of distribution \(= \sum p_i x_i\)",
    r"\(M = \frac{1}{3} + \frac{2}{3^2} + \frac{3}{3^3} + \frac{4}{3^4} + \ldots\) ......... (1)",
    r"\(\frac{M}{3} = \frac{1}{3^2} + \frac{2}{3^3} + \frac{3}{3^4} + \ldots\) ......... (2)",
    "(1) − (2)",
    r"\(\frac{2M}{3} = \frac{1}{3} + \frac{1}{3^2} + \frac{1}{3^3} + \frac{1}{3^4} + \ldots\)",
    r"\(\frac{2M}{3} = \frac{\frac{1}{3}}{1 - \frac{1}{3}} = \frac{1}{2} \Rightarrow M = \frac{3}{4}\)",
    r"\(p(x \text{ is positive and even}) = \frac{1}{3^2} + \frac{1}{3^4} + \frac{1}{3^6} + \ldots\)",
    r"\(= \frac{1}{8}\)"))

q(4, "Permutations and Combinations",
  p(r"If \({}^nP_r = {}^nP_{r+1}\) and \({}^nC_r = {}^nC_{r-1}\), then the value of r is equal to :"),
  opts("1", "4", "3", "2"),
  ["D"],
  p(r"\({}^nC_r = {}^nC_{r-1} \Rightarrow \frac{n - r + 1}{r} = 1 \Rightarrow n + 1 = 2r\) ...... (1)",
    r"and \({}^nP_r = {}^nP_{r+1} \Rightarrow \frac{n!}{(n - r)!} = \frac{n!}{(n - r - 1)!}\)",
    r"\(\Rightarrow n - r = 1\) ...... (2)",
    r"Solving (1) &amp; (2) \(n + 1 = 2(n - 1) \Rightarrow n = 3\) and \(r = 2\)"))

at(4)

q(5, "Continuity and Differentiability",
  p(r"If \(f(x) = \begin{cases} \int_0^x (5 + |1 - t|)\,dt & ; \ x \gt 2 \\ 5x + 1 & ; \ x \le 2 \end{cases}\), then"),
  opts(r"\(f(x)\) is everywhere differentiable", r"\(f(x)\) is not differentiable at \(x = 1\)", r"\(f(x)\) is continuous but not differentiable at \(x = 2\)", r"\(f(x)\) is not continuous at \(x = 2\)"),
  ["C"],
  p(r"LHL \(= \lim_{x \to 2^-}(5x + 1) = 11\)",
    r"RHL \(= \lim_{x \to 2^+}\int_0^x (5 + |1 - t|)\,dt = \int_0^1 (5 + (1 - t))\,dt + \int_1^2 (5 - (1 - t))\,dt = 11\)",
    r"\(f(2) = 11\)",
    r"So, \(f(x)\) is continuous at \(x = 2\)",
    r"LHD at \(x = 2\) is \(\left.\frac{d}{dx}(5x + 1)\right|_{x=2} = 5\)",
    r"RHD at \(x = 2\) is \(\left.\frac{d}{dx}\int_0^x (5 + |1 - t|)\,dt\right|_{x=2} = 6\)",
    r"LHD \(\ne\) RHD, so function is not differentiable at \(x = 2\)."))

q(6, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(x\,dy = (y + x^3\cos x)\,dx\) with \(y(\pi) = 0\), then \(y\left(\frac{\pi}{2}\right)\) is equal to :"),
  opts(r"\(\frac{\pi^2}{4} + \frac{\pi}{2}\)", r"\(\frac{\pi^2}{2} - \frac{\pi}{4}\)", r"\(\frac{\pi^2}{2} + \frac{\pi}{4}\)", r"\(\frac{\pi^2}{4} - \frac{\pi}{2}\)"),
  ["A"],
  p(r"\(\frac{x\,dy - y\,dx}{x^2} = x\cos x\,dx\)",
    r"\(\Rightarrow \int d\left(\frac{y}{x}\right) = \int x\cos x\,dx\)",
    r"\(\Rightarrow \frac{y}{x} = x\sin x + \cos x + c\)",
    r"\(\Rightarrow 0 = 0 - 1 + c \Rightarrow c = 1\)",
    r"\(\Rightarrow y = x^2\sin x + x\cos x + x\)",
    r"\(\Rightarrow f\left(\frac{\pi}{2}\right) = \frac{\pi^2}{4} + 0 + \frac{\pi}{2} = \frac{\pi^2}{4} + \frac{\pi}{2}\)"))

at(5)

q(7, "Trigonometric Functions",
  p(r"The value of \(\cot\frac{\pi}{24}\) is :"),
  opts(r"\(\sqrt{2} - \sqrt{3} - 2 + \sqrt{6}\)", r"\(3\sqrt{2} - \sqrt{3} - \sqrt{6}\)", r"\(\sqrt{2} + \sqrt{3} + 2 - \sqrt{6}\)", r"\(\sqrt{2} + \sqrt{3} + 2 + \sqrt{6}\)"),
  ["D"],
  p(r"\(\cot\theta = \frac{\cos\theta}{\sin\theta} = \frac{2\cos^2\theta}{2\sin\theta\cos\theta}\)",
    r"\(= \frac{1 + \cos 2\theta}{\sin 2\theta}\)",
    r"\(\therefore \cot\frac{\pi}{24} = \frac{1 + \cos\frac{\pi}{12}}{\sin\frac{\pi}{12}}\) \(\left(\sin\frac{\pi}{12} = \frac{\sqrt{3} - 1}{2\sqrt{2}}\right.\) &amp; \(\left.\cos\frac{\pi}{12} = \frac{\sqrt{3} + 1}{2\sqrt{2}}\right)\)",
    r"\(\Rightarrow \frac{1 + \frac{\sqrt{3} + 1}{2\sqrt{2}}}{\frac{\sqrt{3} - 1}{2\sqrt{2}}} = \frac{2\sqrt{2} + \sqrt{3} + 1}{\sqrt{3} - 1}\)",
    r"\(\Rightarrow \frac{(2\sqrt{2} + \sqrt{3} + 1)(\sqrt{3} + 1)}{2}\)",
    r"\(\Rightarrow \frac{2\sqrt{6} + 2\sqrt{2} + 3 + \sqrt{3} + \sqrt{3} + 1}{2} = \sqrt{6} + \sqrt{2} + \sqrt{3} + 2\)"))

at(6)

q(8, "Determinants",
  p(r"The number of distinct real roots of \(\begin{vmatrix} \sin x & \cos x & \cos x \\ \cos x & \sin x & \cos x \\ \cos x & \cos x & \sin x \end{vmatrix} = 0\) in the interval \(-\frac{\pi}{4} \le x \le \frac{\pi}{4}\) is :"),
  opts("3", "1", "4", "2"),
  ["B"],
  p(r"\(\begin{vmatrix} \sin x & \cos x & \cos x \\ \cos x & \sin x & \cos x \\ \cos x & \cos x & \sin x \end{vmatrix} = 0\)",
    r"\(R_1 \to R_1 + R_2 + R_3\)",
    r"\(\Rightarrow \begin{vmatrix} \sin x + 2\cos x & \sin x + 2\cos x & \sin x + 2\cos x \\ \cos x & \sin x & \cos x \\ \cos x & \cos x & \sin x \end{vmatrix} = 0\)",
    r"\((\sin x + 2\cos x)\begin{vmatrix} 1 & 1 & 1 \\ \cos x & \sin x & \cos x \\ \cos x & \cos x & \sin x \end{vmatrix} = 0\)",
    r"\(C_2 \to C_2 - C_1,\ C_3 \to C_3 - C_1\)",
    r"\((\sin x + 2\cos x)\begin{vmatrix} 1 & 0 & 0 \\ \cos x & \sin x - \cos x & 0 \\ \cos x & 0 & \sin x - \cos x \end{vmatrix} = 0\)",
    r"\((\sin x + 2\cos x)(\sin x - \cos x)^2 = 0\)",
    r"\(\sin x = \cos x\) or \(\sin x = -2\cos x\)",
    r"\(\tan x = 1\) or \(\tan x = -2\)",
    r"\(\because x \in \left[-\frac{\pi}{4}, \frac{\pi}{4}\right]\)",
    r"\(x = \frac{\pi}{4}\)"))

q(9, "Statistics",
  p(r"The first of the two samples in a group has 100 items with mean 15 and standard deviation 3. If the whole group has 250 items with mean 15.6 and standard deviation \(\sqrt{13.44}\), then the standard deviation of the second sample is :"),
  opts("6", "5", "4", "8"),
  ["C"],
  p(r"Combined mean \(= 15.6\)",
    r"\(\therefore\ 15.6 = \frac{100 \times 15 + 150 \times \bar{x}_B}{250}\)",
    r"\(\Rightarrow \bar{x}_B = 16\) (mean of sample B)",
    r"Combined standard deviation \(= \sqrt{13.44}\)",
    r"\(\Rightarrow\) combined variance \((\sigma^2) = 13.44\)",
    r"\(\sigma^2 = \frac{\sum x_i^2}{n} - (\bar{x})^2\)",
    r"\(13.44 = \frac{\sum x_i^2}{250} - 243.36\)",
    r"\(\Rightarrow \sum x_i^2 = 64200\) ..........(1)",
    "for sample A",
    r"\(9 = \frac{\sum x_{iA}^2}{100} - 225\)",
    r"\(\Rightarrow \sum x_{iA}^2 = 23400\)",
    r"\(\Rightarrow \sum x_{iB}^2 = 64200 - 23400 = 40800\)",
    "standard deviation of sample B will be",
    r"\(\sqrt{\frac{\sum x_{iB}^2}{n_B} - (\bar{x}_B)^2} = \sqrt{\frac{40800}{150} - 256} = 4\) Ans."))

at(7)

q(10, "Vector Algebra",
  p(r"If \(|\vec{a}| = 2\), \(|\vec{b}| = 5\) and \(|\vec{a} \times \vec{b}| = 8\), then \(|\vec{a} \cdot \vec{b}|\) is equal to :"),
  opts("5", "6", "4", "3"),
  ["B"],
  p(r"\(|\vec{a} \times \vec{b}| = |\vec{a}||\vec{b}|\sin\theta\)",
    r"\(8 = 2 \times 5 \times \sin\theta\)",
    r"\(\sin\theta = \frac{4}{5} \Rightarrow \cos\theta = \pm\frac{3}{5} \Rightarrow |\cos\theta| = \frac{3}{5}\)",
    r"\(|\vec{a} \cdot \vec{b}| = |\vec{a}||\vec{b}||\cos\theta| = 2 \times 5 \times \frac{3}{5} = 6\)"))

at(8)

q(11, "Integrals",
  p(r"The value of the integral \(\int_{-1}^{1} \log\left(x + \sqrt{x^2 + 1}\right)dx\) is :"),
  opts("1", "1", "0", "-1"),
  ["C"],
  p(r"\(I = \int_{-1}^{1} \log\left(x + \sqrt{x^2 + 1}\right)dx\)",
    r"\(f(x) = \log\left(\sqrt{x^2 + 1} + x\right)\)",
    r"\(f(-x) = \log\left(\sqrt{x^2 + 1} - x\right)\)",
    r"\(= -f(x)\)",
    r"So \(f(x)\) is a odd function.",
    r"\(\Rightarrow I = 0\)"),
  note="The first two options are both printed as 1 in the source (the second is probably a misprint). The answer, option 3 (0), is not affected.")

q(12, "Binomial Theorem",
  p(r"If the greatest value of the term independent of 'x' in the expansion of \(\left(x\sin\alpha + a\frac{\cos\alpha}{x}\right)^{10}\) is \(\frac{10!}{(5!)^2}\), then the value of 'a' is equal to :"),
  opts("1", "2", "-1", "-2"),
  ["B"],
  p(r"General term of \(\left(x\sin\alpha + a\frac{\cos\alpha}{x}\right)^{10}\) is \(T_{r+1} = {}^{10}C_r(x\sin\alpha)^{10-r}\left(\frac{a\cos\alpha}{x}\right)^r\)",
    r"\(T_{r+1} = {}^{10}C_r(\sin\alpha)^{10-r}(\cos\alpha)^r \cdot a^r \cdot x^{10-2r}\)",
    r"for term independent of x, \(10 - 2r = 0 \Rightarrow r = 5\)",
    r"\(T_6 = {}^{10}C_5(\sin\alpha\cos\alpha)^5 \cdot a^5\)",
    r"\(T_6 = {}^{10}C_5\frac{(\sin 2\alpha)^5}{2^5} \cdot a^5\)",
    r"\(\Rightarrow T_6\) will be greatest at \(\sin 2\alpha = 1\)",
    r"\(\Rightarrow \frac{10!}{(5!)^2} = {}^{10}C_5\left(\frac{a}{2}\right)^5\)",
    r"\(\Rightarrow a = 2\)",
    r"Greatest value of term when \(\sin 2\alpha = 1\)",
    r"\(2^5 = a^5\)",
    r"\(a = 2\)"))

at(9)

q(13, "Complex Numbers and Quadratic Equations",
  p(r"The number of real solutions of the equation, \(x^2 - |x| - 12 = 0\) is :"),
  opts("3", "4", "2", "1"),
  ["C"],
  p(r"\(|x|^2 - |x| - 12 = 0\)",
    r"\(|x| = 4,\ -3\) (not possible)",
    r"\(\Rightarrow |x| = 4 \Rightarrow x = \pm 4\)",
    r"\(\therefore\) Number of real solutions \(= 2\)"))

q(14, "Relations and Functions",
  p(r"Consider functions \(f : A \to B\) and \(g : B \to C\) \((A, B, C \subseteq R)\) such that \((g \circ f)^{-1}\) exists, then :"),
  opts(r"\(f\) is onto and \(g\) is one-one", r"\(f\) is one-one and \(g\) is onto", r"\(f\) and \(g\) both are onto", r"\(f\) and \(g\) both are one-one"),
  ["B"],
  p(r"Let \(f\) is not a one-one function then",
    r"Let \(f(x_1) = f(x_2) = y \in B\) and \(g(y) = z\)",
    r"\(\Rightarrow g \circ f(x_1) = g(f(x_1)) = g(y) = z\)",
    r"and \(g \circ f(x_2) = g(f(x_2)) = g(y) = z\)",
    r"\(\Rightarrow (g \circ f)^{-1}(z) = \langle x_1, x_2 \rangle\) does not exists",
    r"Hence \(f\) must be one-one",
    r"Again let \(g\) is not onto function and \(f\) is one-one then clearly \((g \circ f)^{-1}\) does not exists.",
    "Hence (2) correct."))

q(15, "Matrices",
  p(r"If \(P = \begin{bmatrix} 1 & 0 \\ \frac{1}{2} & 1 \end{bmatrix}\), then \(P^{50}\) is :"),
  opts(r"\(\begin{bmatrix} 1 & 25 \\ 0 & 1 \end{bmatrix}\)", r"\(\begin{bmatrix} 1 & 50 \\ 0 & 1 \end{bmatrix}\)", r"\(\begin{bmatrix} 1 & 0 \\ 25 & 1 \end{bmatrix}\)", r"\(\begin{bmatrix} 1 & 0 \\ 50 & 1 \end{bmatrix}\)"),
  ["C"],
  p(r"\(P^2 = \begin{bmatrix} 1 & 0 \\ \frac{1}{2} & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ \frac{1}{2} & 1 \end{bmatrix}\)",
    r"\(P^2 = \begin{bmatrix} 1 & 0 \\ \frac{2}{2} & 1 \end{bmatrix}\)",
    r"\(P^3 = \begin{bmatrix} 1 & 0 \\ \frac{3}{2} & 1 \end{bmatrix}\)",
    "Similarly",
    r"\(P^{50} = \begin{bmatrix} 1 & 0 \\ \frac{50}{2} & 1 \end{bmatrix}\)",
    r"\(P^{50} = \begin{bmatrix} 1 & 0 \\ 25 & 1 \end{bmatrix}\)"))

at(10)

q(16, "Vector Algebra",
  p(r"Let a, b and c be distinct positive numbers. If the vectors \(a\hat{i} + a\hat{j} + c\hat{k}\), \(\hat{i} + \hat{k}\) and \(c\hat{i} + c\hat{j} + b\hat{k}\) are co-planar, then c is equal to :"),
  opts(r"\(\sqrt{ab}\)", r"\(\frac{a + b}{2}\)", r"\(\frac{2}{\frac{1}{a} + \frac{1}{b}}\)", r"\(\frac{1}{a} + \frac{1}{b}\)"),
  ["A"],
  p(r"\(\begin{vmatrix} 1 & 0 & 1 \\ a & a & c \\ c & c & b \end{vmatrix} = 0\)",
    r"\(1(ab - c^2) + 1(ac - ac) = 0 \Rightarrow ab = c^2\)",
    r"\(c = \sqrt{ab}\)"))

q(17, "Straight Lines",
  p(r"Let the equation of the pair of lines, \(y = px\) and \(y = qx\), can be written as \((y - px)(y - qx) = 0\). Then the equation of the pair of the angle bisectors of the lines \(x^2 - 4xy - 5y^2 = 0\) is :"),
  opts(r"\(x^2 + 4xy - y^2 = 0\)", r"\(x^2 - 3xy - y^2 = 0\)", r"\(x^2 + 3xy + y^2 = 0\)", r"\(x^2 + 3xy - y^2 = 0\)"),
  ["D"],
  p(r"Equation of angle bisector of homogeneous equation of pair of straight line \(ax^2 + 2hxy + by^2\) is",
    r"\(\frac{x^2 - y^2}{a - b} = \frac{xy}{h}\)",
    r"for \(x^2 - 4xy - 5y^2 = 0\)",
    r"\(a = 1,\ h = -2,\ b = -5\)",
    "so, equation of angle bisector is",
    r"\(\frac{x^2 - y^2}{1 - (-5)} = \frac{xy}{-2} \Rightarrow x^2 - y^2 + 3xy = 0\)",
    r"so, combined equation of angle bisector is \(x^2 + 3xy - y^2 = 0\)"))

at(11)

q(18, "Sets",
  p(r"Consider the statement &quot;The match will be played only if the weather is good and ground is not wet&quot;. Select the correct negation from the following :"),
  opts("The match will be played and weather is not good or ground is wet.",
       "The match will not be played or weather is good and ground is not wet.",
       "If the match will not be played, then either weather is not good or ground is wet.",
       "The match will not be played and weather is not good and ground is wet."),
  ["D"],
  p(r"\(p\) : The match will be played",
    r"\(q\) : Weather is good",
    r"\(r\) : ground is not wet",
    r"\(\sim[p \to (q \wedge r)] = p \wedge \sim(q \wedge r)\)",
    r"\(= p \wedge (\sim q \vee \sim r)\)",
    "The match will be played and weather is not good or ground is wet."),
  status="NEEDS_REVIEW",
  note="The source's answer key says (4), but its own working ends with 'The match will be played and weather is not good or ground is wet', which is option (1). The answer is given here as printed in the key (D); NTA's final key for this question should be checked.",
  key="Resonance (provisional, not the NTA final key); its answer is (4) but its working gives option (1)")

q(19, "Binomial Theorem",
  p(r"The lowest integer which is greater than \(\left(1 + \frac{1}{10^{100}}\right)^{10^{100}}\) is ____________."),
  opts("4", "3", "1", "2"),
  ["B"],
  p(r"Let \(10^{100} = n\)",
    r"So, \(\left(1 + \frac{1}{n}\right)^n = {}^nC_0 + {}^nC_1\left(\frac{1}{n}\right) + {}^nC_2\left(\frac{1}{n}\right)^2 + {}^nC_3\left(\frac{1}{n}\right)^3 + \ldots\)",
    r"\(= 1 + 1 + \frac{n(n - 1)}{2n^2} + \frac{n(n - 1)(n - 2)}{6n^3} + \ldots\)",
    r"\(\Rightarrow \left(1 + \frac{1}{n}\right)^n \gt 2\)",
    r"Also \(\lim_{n \to \infty}\left(1 + \frac{1}{n}\right)^n = e \lt 3\)."))

q(20, "Sequences and Series",
  p(r"If [x] be the greatest integer less than or equal to x, then \(\sum_{n=8}^{100}\left[\frac{(-1)^n n}{2}\right]\) is equal to :"),
  opts("-2", "2", "4", "0"),
  ["C"],
  p(r"\(\sum_{n=8}^{100}\left[(-1)^n\frac{n}{2}\right] \Rightarrow [4] + [-4.5] + [5] + [-5.5] + \ldots\ldots [49] + [-49.5] + [50]\)",
    r"where each pair \([4] + [-4.5],\ [5] + [-5.5],\ \ldots\) equals \(-1\)",
    r"\(\Rightarrow -1 \times 46 + 50 = 4\)"))

at(12)

q(21, "Probability",
  p(r"A fair coin is tossed n-times such that the probability of getting at least one head is at least 0.9. Then the minimum value of n is ____________."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(1 - \left(\frac{1}{2}\right)^n \gt 0.9 \Rightarrow 0.1 \gt \left(\frac{1}{2}\right)^n \Rightarrow n = 4\)"),
  note=NUM_NOTE.format(n=1))

q(22, "Vector Algebra",
  p(r"If \((\vec{a} + 3\vec{b})\) is perpendicular to \((7\vec{a} - 5\vec{b})\) and \((\vec{a} - 4\vec{b})\) is perpendicular to \((7\vec{a} - 2\vec{b})\), then the angle between \(\vec{a}\) and \(\vec{b}\) (in degrees) is ____________."),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\((\vec{a} + 3\vec{b}) \cdot (7\vec{a} - 5\vec{b}) = 0\)",
    r"\(7|\vec{a}|^2 - 15|\vec{b}|^2 + 16\,\vec{a} \cdot \vec{b} = 0\) ....... (1)",
    r"\((\vec{a} - 4\vec{b}) \cdot (7\vec{a} - 2\vec{b}) = 0\)",
    r"\(7|\vec{a}|^2 + 8|\vec{b}|^2 - 30\,\vec{a} \cdot \vec{b} = 0\) ....... (2)",
    "Equation (1) × 30",
    r"\(210|\vec{a}|^2 - 450|\vec{b}|^2 + 480\,\vec{a} \cdot \vec{b} = 0\) ....... (3)",
    "Equation (2) × 16",
    r"\(112|\vec{a}|^2 + 128|\vec{b}|^2 - 480\,\vec{a} \cdot \vec{b} = 0\) ....... (4)",
    "(3) + (4)",
    r"\(332|\vec{a}|^2 - 332|\vec{b}|^2 = 0\)",
    r"\(|\vec{a}|^2 = |\vec{b}|^2\)",
    r"\(|\vec{a}| = |\vec{b}|\)",
    "From equation (2)",
    r"\(15|\vec{a}|^2 = 30\,\vec{a} \cdot \vec{b}\)",
    r"\(15|\vec{a}|^2 = 30|\vec{a}||\vec{b}|\cos\theta\)",
    r"\(\cos\theta = \frac{15}{30} = \frac{1}{2}\)",
    r"\(\theta = 60^\circ\)"),
  note=NUM_NOTE.format(n=2))

q(23, "Binomial Theorem",
  p(r"If the co-efficients of \(x^7\) and \(x^8\) in the expansion of \(\left(2 + \frac{x}{3}\right)^n\) are equal, then the value of n is equal to ____________."),
  [],
  {"value": 55, "tolerance": 0},
  p(r"\(\left(2 + \frac{x}{3}\right)^n = \sum_{r=0}^{n}{}^nC_r\,2^{n-r}\left(\frac{x}{3}\right)^r\)",
    r"Coefficient of \(x^7 = {}^nC_7\,2^{n-7}\cdot\left(\frac{1}{3}\right)^7\)",
    r"Coefficient of \(x^8 = {}^nC_8\,2^{n-8}\cdot\left(\frac{1}{3}\right)^8\)",
    r"\(\therefore\ {}^nC_7\,\frac{2^{n-7}}{3^7} = {}^nC_8\,\frac{2^{n-8}}{3^8}\)",
    r"\(\Rightarrow {}^nC_7 \cdot 6 = {}^nC_8\)",
    r"\(\Rightarrow \frac{6 \cdot n!}{7!\,(n - 7)!} = \frac{n!}{8!\,(n - 8)!}\)",
    r"\(\Rightarrow 48 = n - 7 \Rightarrow n = 55\)"),
  note=NUM_NOTE.format(n=3))

at(13)

q(24, "Three Dimensional Geometry",
  p(r"If the lines \(\frac{x - k}{1} = \frac{y - 2}{2} = \frac{z - 3}{3}\) and \(\frac{x + 1}{3} = \frac{y + 2}{2} = \frac{z + 3}{1}\) are co-planar, then the value of k is ____________."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\begin{vmatrix} k + 1 & 2 + 2 & 3 + 3 \\ 1 & 2 & 3 \\ 3 & 2 & 1 \end{vmatrix} = 0\)",
    r"\(\Rightarrow (k + 1)(-4) - 4(-8) + 6(2 - 6) = 0\)",
    r"\(\Rightarrow (k + 1)(-4) = -8\)",
    r"\(k = 1\)."),
  note=NUM_NOTE.format(n=4))

q(25, "Limits and Derivatives",
  p(r"Consider the function \(f(x) = \begin{cases} \frac{P(x)}{\sin(x - 2)}, & x \ne 2 \\ 7, & x = 2 \end{cases}\) where \(P(x)\) is a polynomial such that \(P''(x)\) is always a constant and \(P(3) = 9\). If \(f(x)\) is continuous at \(x = 2\), then \(P(5)\) is equal to ____________."),
  [],
  {"value": 39, "tolerance": 0},
  p(r"\(P(x) = K(x - 2)(x - \beta)\)",
    r"\(\lim_{x \to 2} f(x) = \lim_{x \to 2}\frac{K(x - 2)(x - \beta)}{\sin(x - 2)}\)",
    r"\(\Rightarrow K(2 - \beta) = 7\) ....(1)",
    r"and \(P(3) = K(3 - 2)(3 - \beta) = 9\)",
    r"\(K(3 - \beta) = 9\) ......(2)",
    "Divide equation (1) by (2)",
    r"\(\frac{2 - \beta}{3 - \beta} = \frac{7}{9} \Rightarrow \beta = \frac{-3}{2}\)",
    r"So, \(K = 2\)",
    r"Then \(P(x) = 2(x - 2)\left(x + \frac{3}{2}\right)\)",
    r"\(P(5) = 2 \times (5 - 2) \times \left(5 + \frac{3}{2}\right) = 39\)"),
  note=NUM_NOTE.format(n=5))

at(14)

q(26, "Application of Derivatives",
  p(r"If a rectangle is inscribed in an equilateral triangle of side length \(2\sqrt{2}\) as shown in the figure, then the square of the largest area of such a rectangle is ____________.",
    img(26, 14, (500, 530, 695, 690), "Equilateral triangle with its base at the bottom and a rectangle inscribed in it, the rectangle's base lying on the triangle's base and its two upper corners touching the two slanted sides")),
  [],
  {"value": 3, "tolerance": 0},
  p(img(26, 14, (170, 740, 470, 964), "Equilateral triangle ABC with B at the bottom left and C at the bottom right; the inscribed rectangle DFGE has D on AB, F on AC and E, G on BC; angle B is marked 60 degrees, the height DE is marked h and the base EG is marked x"),
    r"Area of rectangle \(= x \cdot h\) ......(i)",
    r"from \(\triangle BDE\)",
    r"\(h = BE\tan 60^\circ\)",
    r"\(h = \frac{(2\sqrt{2} - x)}{2}\cdot\sqrt{3}\) ......(ii)",
    r"So area, \(A = \frac{\sqrt{3}}{2}(2\sqrt{2}\,x - x^2)\)",
    r"For maxima \(\frac{dA}{dx} = \frac{\sqrt{3}}{2}(2\sqrt{2} - 2x) = 0\)",
    r"\(\Rightarrow x = \sqrt{2}\)",
    r"From (ii) \(h = \sqrt{\frac{3}{2}}\)",
    r"Area \(= x \cdot h = \sqrt{3}\)",
    r"\((\text{Area})^2 = 3\)"),
  note=NUM_NOTE.format(n=6))

at(15)

q(27, "Complex Numbers and Quadratic Equations",
  p(r"If \(a + b + c = 1\), \(ab + bc + ca = 2\) and \(abc = 3\), then the value of \(a^4 + b^4 + c^4\) is equal to ____________."),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\((a + b + c)^2 = 1\)",
    r"\(\Rightarrow a^2 + b^2 + c^2 + 2(ab + bc + ca) = 1\)",
    r"\(\Rightarrow a^2 + b^2 + c^2 = -3\) ....(i)",
    r"\(\Rightarrow ab + bc + ca = 2\) ....(ii)",
    "Squaring of equation (ii),",
    r"\(\Rightarrow a^2b^2 + b^2c^2 + c^2a^2 + 2(ab^2c + bc^2a + ca^2b) = 4\)",
    r"\(\Rightarrow a^2b^2 + b^2c^2 + c^2a^2 + 2abc(a + b + c) = 4\)",
    r"\(\Rightarrow a^2b^2 + b^2c^2 + c^2a^2 + 6 = 4\)",
    r"\(\Rightarrow a^2b^2 + b^2c^2 + c^2a^2 = -2\) ....(iii)",
    "Squaring of equation (i),",
    r"\(\Rightarrow a^4 + b^4 + c^4 + 2(a^2b^2 + b^2c^2 + c^2a^2) = 9\)",
    r"\(\Rightarrow a^4 + b^4 + c^4 - 4 = 9\)",
    r"\(\Rightarrow a^4 + b^4 + c^4 = 13\)"),
  note=NUM_NOTE.format(n=7))

q(28, "Differential Equations",
  p(r"Let a curve \(y = f(x)\) pass through the point \((2, (\log_e 2)^2)\) and have slope \(\frac{2y}{x\log_e x}\) for all positive real value of x. Then the value of \(f(e)\) is equal to ____________."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Slope of \(f(x)\) is \(\frac{2y}{x\log_e x}\)",
    r"\(\frac{dy}{dx} = \frac{2y}{x\log_e x}\)",
    r"\(\frac{dy}{2y} = \frac{2\,dx}{x\log_e x}\)",
    r"Let \(\log_e x = t\), \(\frac{1}{x}dx = dt\)",
    r"\(\ln y = 2\ln(\ln x) + \ln C\)",
    r"\(\ln y = \ln\frac{(\ln x)^2}{C}\)",
    r"\(y = \frac{(\ln x)^2}{C}\)",
    r"\(y(x)\) passes through the point \((2, (\log_e 2)^2)\)",
    r"\((\ln 2)^2 = \frac{(\ln 2)^2}{C}\)",
    r"\(C = 1\)",
    r"\(y = (\ln x)^2\)",
    r"\(f(x) = (\ln x)^2\)",
    r"\(f(e) = (\ln e)^2 = 1\)"),
  note=NUM_NOTE.format(n=8))

at(16)

q(29, "Binomial Theorem",
  p(r"Let \(n \in N\) and [x] denote the greatest integer less than or equal to x. If the sum of \((n + 1)\) terms \({}^nC_0,\ 3\cdot{}^nC_1,\ 5\cdot{}^nC_2,\ 7\cdot{}^nC_3,\ \ldots\ldots\) is equal to \(2^{100}\cdot 101\), then \(2\left[\frac{n - 1}{2}\right]\) is equal to ____________."),
  [],
  {"value": 98, "tolerance": 0},
  p(r"\({}^nC_0 + 3\cdot{}^nC_1 + 5\cdot{}^nC_2 + 7\cdot{}^nC_3 + \ldots\ldots\ (n + 1)\) terms \(= \sum_{r=0}^{n}(2r + 1)\cdot{}^nC_r\)",
    r"\(= 2\sum_{r=0}^{n} r\cdot{}^nC_r + \sum_{r=0}^{n}{}^nC_r\)",
    r"\(= 2n\cdot 2^{n-1} + 2^n = (n + 1)\cdot 2^n = (100 + 1)\,2^{100}\)",
    r"\(\Rightarrow n = 100\)",
    r"\(\Rightarrow 2\left[\frac{n - 1}{2}\right] = 2\left[\frac{99}{2}\right] = 2 \times 49 = 98\)"),
  note=NUM_NOTE.format(n=9))

q(30, "Conic Sections",
  p(r"The equation of a circle is \(\text{Re}(z^2) + 2(\text{Im}(z))^2 + 2\,\text{Re}(z) = 0\), where \(z = x + iy\). A line which passes through the center of the given circle and the vertex of the parabola, \(x^2 - 6x - y + 13 = 0\), has y-intercept equal to ____________."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(z = (x + iy)\)",
    r"So, \(z^2 = x^2 - y^2 + i2xy\)",
    r"Now \(x^2 - y^2 + 2y^2 + 2x = 0\)",
    r"\(x^2 + y^2 + 2x = 0 \Rightarrow\) centre \(= (-1, 0)\) and \(x^2 - 6x - y + 13 = 0\)",
    r"\((x - 3)^2 = (y - 4)\)",
    r"Vertex \((3, 4)\)",
    r"\(\therefore\) Equation of line is \((y - 0) = \frac{4 - 0}{3 + 1}(x + 1) \Rightarrow 4y = 4(x + 1)\)",
    r"\(x - y + 1 = 0 \Rightarrow \frac{x}{-1} + \frac{y}{1} = 1\)"),
  note=NUM_NOTE.format(n=10))

paper.save()
