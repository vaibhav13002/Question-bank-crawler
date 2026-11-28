"""28 Jan 2026 Shift 2, Maths (Q1-Q25), from Career Point's whole-paper PDF (Maths on pages 1-14)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-28-s2-mat")
q, img, at = paper.q, paper.img, paper.at

FR = {"2/15": r"\(\frac{2}{15}\)", "1/15": r"\(\frac{1}{15}\)", "1/5": r"\(\frac{1}{5}\)"}
PX = ["2/15", "1/15", "2/15", "1/5", "1/15", "2/15", "1/5", "1/15"]


def table(xs):
    top = "".join(f"<td>{x}</td>" for x in xs)
    bottom = "".join(f"<td>{FR[v]}</td>" for v in PX)
    return f"<table><tr><th>X</th>{top}</tr><tr><th>P(X)</th>{bottom}</tr></table>"


at(1)

q(1, "Binomial Theorem",
  p("Given below two statements :",
    r"<b>Statement I :</b> \(25^{13} + 20^{13} + 8^{13} + 3^{13}\) is divisible by 7 .",
    r"<b>Statement II :</b> The integral part of \((7 + 4\sqrt{3})^{25}\) is an odd number.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are false.", "Both Statement I and Statement II are true.",
       "Statement I is false but Statement II is true.", "Statement I is true but Statement II is false."),
  ["B"],
  p("<b>Statement I :</b>",
    img(1, 1, (185, 720, 448, 908), "25^13 + 3^13 is divisible by (25 + 3) and 20^13 + 8^13 is divisible by (20 + 8)"),
    r"\(\therefore\) divisible by 7",
    "<b>Statement II :</b>",
    r"\(R = (7 + 4\sqrt{3})^{25} = I + f\)",
    r"\(R' = (7 - 4\sqrt{3})^{25} = f'\)",
    r"\(\therefore R + R' = 2\left[{}^{25}C_0 7^{25} + {}^{25}C_2 7^{23}(4\sqrt{3})^2 + \ldots\right]\)",
    r"\(I + f + f' =\) even integer",
    r"\(\therefore I =\) odd integer",
    r"\(\because 0 \lt f + f' \lt 2 \Rightarrow f + f' = 1\)",
    r"\(\Rightarrow\) Both the statements are correct"))

q(2, "Binomial Theorem",
  p(r"The sum of the coefficients of \(x^{499}\) and \(x^{500}\) in \((1 + x)^{1000} + x(1 + x)^{999} + x^2(1 + x)^{998} + \ldots + x^{1000}\) is"),
  opts(r"\({}^{1001}C_{501}\)", r"\({}^{1002}C_{500}\)", r"\({}^{1002}C_{501}\)", r"\({}^{1000}C_{501}\)"),
  ["B"],
  p(r"\(S = (1 + x)^{1000} + x(1 + x)^{999} + x^2(1 + x)^{998} + \ldots + x^{1000}\)",
    r"\(= (1 + x)^{1000}\frac{\left(1 - \left(\frac{x}{1 + x}\right)^{1001}\right)}{1 - \frac{x}{1 + x}}\)",
    r"\(= (1 + x)^{1001} - x^{1001}\)",
    r"Required sum \(= {}^{1001}C_{499} + {}^{1001}C_{500} = {}^{1002}C_{500}\)"))

at(2)

q(3, "Conic Sections",
  p(r"Let A be the focus of the parabola \(y^2 = 8x\). Let the line \(y = mx + c\) intersect the parabola at two distinct points B and C . If the centroid of the triangle ABC is \(\left(\frac{7}{3}, \frac{4}{3}\right)\), then \((BC)^2\) is equal to :"),
  opts("41", "80", "89", "32"),
  ["B"],
  p(img(3, 2, (185, 525, 408, 702), "parabola with focus A(2,0) and chord through B(2t1², 4t1) and C(2t2², 4t2)"),
    "Coordinates of centroid of triangle ABC are",
    r"\(\frac{2}{3}\left(t_1^2 + t_2^2 + 1\right) = \frac{7}{3} \Rightarrow t_1^2 + t_2^2 = \frac{5}{2}\)",
    r"\(\frac{4}{3}(t_1 + t_2) = \frac{4}{3} \Rightarrow t_1 + t_2 = 1\)",
    r"\((t_1 + t_2)^2 = t_1^2 + t_2^2 + 2t_1t_2 \Rightarrow t_1t_2 = \frac{-3}{4}\)",
    r"\((t_1 - t_2)^2 = (t_1 + t_2)^2 - 4t_1t_2 = 4\)",
    r"\((BC)^2 = 4\left(t_1^2 - t_2^2\right)^2 + 16(t_1 - t_2)^2\)",
    r"\(\Rightarrow (BC)^2 = 80\)"))

q(4, "Probability",
  p("The probability distribution of a random variable X is given below :",
    table(["4k", r"\(\frac{30}{7}k\)", r"\(\frac{32}{7}k\)", r"\(\frac{34}{7}k\)", r"\(\frac{36}{7}k\)", r"\(\frac{38}{7}k\)", r"\(\frac{40}{7}k\)", "6k"]),
    r"If \(E(X) = \frac{263}{15}\), then \(P(X \lt 20)\) is equal to :"),
  opts(r"\(\frac{3}{5}\)", r"\(\frac{8}{15}\)", r"\(\frac{11}{15}\)", r"\(\frac{14}{15}\)"),
  ["C"],
  p(r"\(E(X) = \sum X_iP(X_i) = \frac{526k}{15 \times 7} = \frac{263}{15} \Rightarrow k = \frac{7}{2}\)",
    table(["14", "15", "16", "17", "18", "19", "20", "21"]),
    r"\(P(X \lt 20) = 1 - P(X \geq 20) = 1 - P(X = 20) - P(X = 21) = 1 - \frac{1}{5} - \frac{1}{15} = \frac{11}{15}\)"))

at(3)

q(5, "Continuity and Differentiability",
  p(r"Let \(f(x) = \lim_{\theta \to 0}\left(\frac{\cos\pi x - x^{\left(\frac{2}{\theta}\right)}\sin(x - 1)}{1 + x^{\left(\frac{2}{\theta}\right)}(x - 1)}\right), x \in \mathbb{R}\). Consider the following two statements :",
    r"(I) \(f(x)\) is discontinous at \(x = 1\).",
    r"(II) \(f(x)\) is continous at \(x = -1\).",
    "Then,"),
  opts("Neither (I) nor (II) is True", "Both (I) and (II) are True", "Only (II) is True", "Only (I) is True"),
  ["A"],
  p(r"\(f(x) = \begin{cases} \cos\pi x & x \to 1^- \\ \frac{-\sin(x - 1)}{(x - 1)} & x \to 1^+ \end{cases}\) \(\quad \because 0 \lt x \lt 1 \to x^\infty = 0;\ x = 1 \to x^\infty = 1;\ x > 1 \to x^\infty = \infty\)",
    r"\(RHL = \lim_{x \to 1}\frac{-\sin(x - 1)}{(x - 1)} = -1\)",
    r"\(LHL = \lim_{x \to 1}\cos\pi x = -1, f(1) = -1\)",
    r"\(f(x)\) is continuous at \(x = 1\)",
    r"\(f(x) = \begin{cases} \frac{-\sin(x - 1)}{(x - 1)} & x \to -1^- \\ \cos\pi x & x \to -1^+ \end{cases}\)",
    r"\(RHL = \lim_{x \to -1}\cos\pi x = -1\)",
    r"\(LHL = \lim_{x \to -1}\frac{-\sin(x - 1)}{(x - 1)} = \frac{\sin 2}{-2}\)",
    r"\(f(x)\) is discontinuous at \(x = -1\)"))

q(6, "Inverse Trigonometric Functions",
  p(r"Considering the principal values of inverse trigonometric functions, the value of the expression \(\tan\left(2\sin^{-1}\left(\frac{2}{\sqrt{13}}\right) - 2\cos^{-1}\left(\frac{3}{\sqrt{10}}\right)\right)\) is equal to :"),
  opts(r"\(-\frac{33}{56}\)", r"\(\frac{33}{56}\)", r"\(\frac{16}{63}\)", r"\(-\frac{16}{63}\)"),
  ["B"],
  p(r"Let \(\sin^{-1}\frac{2}{\sqrt{13}} = \theta\) &amp; \(\cos^{-1}\frac{3}{\sqrt{10}} = \phi\)",
    r"\(\sin\theta = \frac{2}{\sqrt{13}}\) &amp; \(\cos\phi = \frac{3}{\sqrt{10}}\)",
    r"\(\tan(2\theta - 2\phi) = \frac{\tan 2\theta - \tan 2\phi}{1 + \tan 2\theta\tan 2\phi}\)",
    r"\(\left(\because \tan 2\theta = \frac{2\tan\theta}{1 - \tan^2\theta}\right)\)",
    r"\(= \frac{\frac{12}{5} - \frac{3}{4}}{1 + \frac{12}{5} \cdot \frac{3}{4}}\)",
    r"\(= \frac{33}{56}\)"))

at(4)

q(7, "Complex Numbers and Quadratic Equations",
  p(r"Let the arithmetic mean of \(\frac{1}{a}\) and \(\frac{1}{b}\) be \(\frac{5}{16}\), \(a > 2\). If \(\alpha\) is such that \(a, 4, \alpha, b\) are in A.P., then the equation \(\alpha x^2 - ax + 2(\alpha - 2b) = 0\) has:"),
  opts(r"One root in \((1, 4)\) and another in \((-2, 0)\)", r"One root in \((0, 2)\) and another in \((-4, -2)\)",
       "Complex roots of magnitude less than 2", r"Both roots in the interval \((-2, 0)\)"),
  ["A"],
  p(r"\(a = 4 - d, \alpha = 4 + d, b = 4 + 2d\)",
    r"\(\Rightarrow (4 + d)x^2 - (4 - d)x + 2(4 + d - 8 - 4d) = 0\)",
    r"\(\Rightarrow (4 + d)x^2 - (4 - d)x + 2(-4 - 3d) = 0\)",
    r"Also \(\frac{\frac{1}{a} + \frac{1}{b}}{2} = \frac{5}{16}\)",
    r"\(\Rightarrow \frac{\frac{1}{4 - d} + \frac{1}{4 + 2d}}{2} = \frac{5}{16}\)",
    r"\(\Rightarrow d = \frac{-4}{5}, 2\) (reject) \(\because a > 2\)",
    "Equation becomes",
    r"\(16x^2 - 24x - 16 = 0\)",
    r"\(2x^2 - 3x - 2 = 0\)",
    r"\(x = 2, \frac{-1}{2}\)"))

at(5)

q(8, "Relations and Functions",
  p("Given below are two statements :",
    r"<b>Statement I :</b> The function \(f : \mathbb{R} \to \mathbb{R}\) defined by \(f(x) = \frac{x}{1 + |x|}\) is one-one.",
    r"<b>Statement II :</b> The function \(f : \mathbb{R} \to \mathbb{R}\) defined by \(f(x) = \frac{x^2 + 4x - 30}{x^2 - 8x + 18}\) is many-one.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both <b>Statement I</b> and <b>Statement II</b> are false.", "Both <b>Statement I</b> and <b>Statement II</b> are true.",
       "<b>Statement I</b> is false but <b>Statement II</b> is true .", "<b>Statement I</b> is true but <b>Statement II</b> is false."),
  ["B"],
  p(r"<b>Statement 1:</b> \(f(x) = \frac{x}{1 + |x|}\)",
    r"\(f(x) = \begin{cases} \frac{x}{1 + x} & x \geq 0 \\ \frac{x}{1 - x} & x \lt 0 \end{cases}\)",
    img(8, 5, (185, 580, 568, 765), "graph of f rising through the origin between the asymptotes y = −1 and y = 1"),
    r"\(f(x)\) is one-one",
    r"<b>Statement 2:</b> \(f(x) = \frac{x^2 + 4x - 30}{x^2 - 8x + 18}, f(0) = \frac{-30}{18} = \frac{-5}{3}\)",
    r"\(\frac{-5}{3} = \frac{x^2 + 4x - 30}{x^2 - 8x + 18}\)",
    r"On solving \(x = 0, \frac{7}{2}\)",
    r"\(\Rightarrow f(0) = f\left(\frac{7}{2}\right) = \frac{-5}{3}\)",
    r"\(\therefore f(x)\) is many-one"))

q(9, "Conic Sections",
  p("An ellipse has its center at (1,−2) , one focus at (3,−2) and one vertex at (5,-2). Then the length of its latus rectum is :"),
  opts(r"\(\frac{16}{\sqrt{3}}\)", "6", r"\(4\sqrt{3}\)", r"\(6\sqrt{3}\)"),
  ["B"],
  p(img(9, 5, (185, 1290, 542, 1395), "ellipse with centre C(1,−2), focus F1(3,−2) and vertex A1(5,−2) on the major axis"),
    r"\(CA_1 = a = 4\)",
    r"\(CF_1 = ae = 2\)",
    r"\(e = \frac{1}{2}\)",
    r"\(LR = 2e\left(\frac{a}{e} - ae\right)\)",
    r"\(= 2 \times \frac{1}{2} \times \left(\frac{4}{1/2} - 2\right)\)",
    "= 6"))

at(6)

q(10, "Conic Sections",
  p(r"Let the ellipse \(E : \frac{x^2}{144} + \frac{y^2}{169} = 1\) and the hyperbola \(H : \frac{x^2}{16} - \frac{y^2}{\lambda^2} = -1\) have the same foci. If e and L respectively denote the eccentricity and the length of the latus rectum of H , then the value of \(24(e + L)\) is :"),
  opts("296", "126", "148", "67"),
  ["A"],
  p(r"Equation of hyperbola: \(\frac{y^2}{\lambda^2} - \frac{x^2}{16} = 1\)",
    r"Equation of ellipse: \(\frac{x^2}{144} + \frac{y^2}{169} = 1\)",
    r"\(e' = \sqrt{1 - \frac{144}{169}} = \frac{5}{13}\)",
    r"focus \(\Rightarrow (0, \pm 5) \rightarrow\) Taking (0, 5)",
    r"\(\Rightarrow \lambda\sqrt{1 + \frac{16}{\lambda^2}} = 5\)",
    r"\(\Rightarrow \lambda^2 + 16 = 25\)",
    r"\(\lambda = 3\)",
    r"Eccentricity of hyperbola \(= \sqrt{1 + \frac{16}{\lambda^2}} = \frac{5}{3}\)",
    r"Length of latus rectum of hyperbola \(= \frac{2(16)}{3} = \frac{32}{3}\)",
    r"\(24(e + \ell) = 24\left[\frac{5}{3} + \frac{32}{3}\right] = 8 \times 37 = 296\)"))

q(11, "Application of Integrals",
  p(r"Let \(P_1 : y = 4x^2\) and \(P_2 : y = x^2 + 27\) be two parabolas. If the area of the bounded region enclosed between \(P_1\) and \(P_2\) is six times the area of the bounded region enclosed between the line \(y = \alpha x, \alpha > 0\) and \(P_1\), then \(\alpha\) is equal to:"),
  opts("8", "15", "12", "6"),
  ["C"],
  p(img(11, 7, (185, 105, 482, 322), "P1: y = 4x² and P2: y = x² + 27 meeting at (−3,36) and (3,36); the region between them is shaded"),
    r"Area bounded between \(P_1\) &amp; \(P_2\) is",
    r"\(\int_{-3}^{3}\left(\left(x^2 + 27\right) - \left(4x^2\right)\right)dx\)",
    r"(P.O.I. of \(P_1\) &amp; \(P_2\) is \(x = \pm 3\) )",
    r"\(= 2\int_0^3\left(27 - 3x^2\right)dx = 2\left[27x - x^3\right]_0^3\)",
    r"\(= 2[81 - 27] = 108\)",
    r"\(\therefore\) Area bounded between \(P_1\) &amp; L is 18 sq. units",
    r"(Area between \(x^2 = 4ay\) &amp; line \(x = my\) ) is \(\frac{8a^2}{3m^3}\)",
    r"\(\therefore\) Area between \(x^2 = \frac{y}{4}\) &amp; \(x = \frac{y}{\alpha}\) is",
    r"\(\frac{8 \cdot \left(\frac{1}{16}\right)^2}{3 \cdot \left(\frac{1}{\alpha}\right)^3} = 18\)",
    r"\(\Rightarrow \frac{8}{16.16} \cdot \frac{\alpha^3}{3} = 18 \Rightarrow \alpha^3 = 2^6.3^3\)",
    r"\(\Rightarrow \alpha = 12\)"))

at(7)

q(12, "Conic Sections",
  p(r"Let the circle \(x^2 + y^2 = 4\) intersect x -axis at the points \(A(a, 0), a > 0\) and \(B(b, 0)\). Let \(P(2\cos\alpha, 2\sin\alpha), 0 \lt \alpha \lt \frac{\pi}{2}\) and \(Q(2\cos\beta, 2\sin\beta)\) be two points such that \((\alpha - \beta) = \frac{\pi}{2}\). Then the point of intersection of AQ and BP lies on :"),
  opts(r"\(x^2 + y^2 - 4y - 4 = 0\)", r"\(x^2 + y^2 - 4x - 4 = 0\)", r"\(x^2 + y^2 - 4x - 4y = 0\)", r"\(x^2 + y^2 - 4x - 4y - 4 = 0\)"),
  ["A"],
  p(r"Let point of intersection \(R(h, k)\)",
    r"\(m_{BR} = m_{BP} \Rightarrow \frac{k}{h + 2} = \frac{2\sin\alpha}{2\cos\alpha + 2} \Rightarrow \frac{k}{h + 2} = \tan\frac{\alpha}{2}\)",
    r"\(m_{AR} = m_{AQ} \Rightarrow \frac{k}{h - 2} = \frac{2\sin\beta}{2\cos\beta - 2} = \frac{\sin\beta}{\cos\beta - 1} = -\cot\frac{\beta}{2} \Rightarrow \tan\frac{\beta}{2} = -\left(\frac{h - 2}{k}\right)\)",
    r"\(\frac{\alpha}{2} - \frac{\beta}{2} = \frac{\pi}{4}\)",
    r"\(\tan\left(\frac{\alpha}{2} - \frac{\beta}{2}\right) = \tan\frac{\pi}{4} = 1\)",
    r"\(\frac{\tan\frac{\alpha}{2} - \tan\frac{\beta}{2}}{1 + \tan\frac{\alpha}{2}\tan\frac{\beta}{2}} = 1\)",
    r"\(\frac{\frac{k}{h + 2} + \frac{h - 2}{k}}{1 - \left(\frac{k}{h + 2}\right)\left(\frac{h - 2}{k}\right)} = 1 \Rightarrow \frac{\frac{k^2 + h^2 - 4}{k(h + 2)}}{\frac{4k}{k(h + 2)}} = 1\)",
    r"\(\frac{h^2 + k^2 - 4}{4k} = 1\)",
    r"\(x^2 + y^2 - 4y - 4 = 0\)"))

at(8)

q(13, "Integrals",
  p(r"Let [.] denote the greatest integer function. Then \(\int_{-\pi/2}^{\pi/2}\left(\frac{12(3 + [x])}{3 + [\sin x] + [\cos x]}\right)dx\) is equal to:"),
  opts(r"\(15\pi + 4\)", r"\(11\pi + 2\)", r"\(13\pi + 1\)", r"\(12\pi + 5\)"),
  ["B"],
  p(r"\(I = \int_{-\pi/2}^{\pi/2}\frac{12(3 + [x])dx}{3 + [\sin x] + [\cos x]}\)",
    r"\(I = \int_{-\pi/2}^{-1}\frac{12(1)dx}{2} + \int_{-1}^{0}\frac{12(2)dx}{2} + \int_0^1\frac{12(3)dx}{3} + \int_1^{\pi/2}\frac{12(4)dx}{3}\)",
    r"\(I = 6\left(\frac{\pi}{2} - 1\right) + 12(0 + 1) + 12(1 - 0) + 16\left(\frac{\pi}{2} - 1\right)\)",
    r"\(I = 3\pi - 6 + 12 + 12 + 8\pi - 16\)",
    r"\(I = 11\pi + 2\)"))

q(14, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(x\frac{dy}{dx} - y = x^2\cot x, x \in (0, \pi)\). If \(y\left(\frac{\pi}{2}\right) = \frac{\pi}{2}\), then \(6y\left(\frac{\pi}{6}\right) - 8y\left(\frac{\pi}{4}\right)\) is equal to :"),
  opts(r"\(3\pi\)", r"\(-3\pi\)", r"\(-\pi\)", r"\(\pi\)"),
  ["C"],
  p(r"\(xdy - ydx = x^2\cot x\,dx\)",
    r"\(x^2d\left(\frac{y}{x}\right) = x^2\cot x\,dx\)",
    r"\(d\left(\frac{y}{x}\right) = \cot x\,dx\)",
    r"\(\int d\left(\frac{y}{x}\right) = \int\cot x\,dx\)",
    r"\(\frac{y}{x} = \log_e\sin x + C\)",
    r"given \(y\left(\frac{\pi}{2}\right) = \frac{\pi}{2}\)",
    r"\(\Rightarrow c = 1\)",
    r"\(y = x(\log_e\sin x + 1)\)",
    r"\(y\left(\frac{\pi}{6}\right) = \frac{\pi}{6}[-\log_e 2 + 1]\)",
    r"\(y\left(\frac{\pi}{4}\right) = \frac{\pi}{4}\left[-\frac{1}{2}\log_e 2 + 1\right]\)",
    r"\(6y\left(\frac{\pi}{6}\right) - 8y\left(\frac{\pi}{4}\right)\)",
    r"\(= \pi\left[(-\log_e 2 + 1) + 2\left(\frac{1}{2}\log_e 2 - 1\right)\right]\)",
    r"\(= \pi[1 - 2] = -\pi\)"))

at(9)

q(15, "Relations and Functions",
  p(r"The sum of all the elements in the range of \(f(x) = \text{Sgn}(\sin x) + \text{Sgn}(\cos x) + \text{Sgn}(\tan x) + \text{Sgn}(\cot x)\), \(x \neq \frac{n\pi}{2}, n \in \mathbb{Z}\), where \(\text{Sgn}(t) = \begin{cases} 1, & \text{if } t > 0 \\ -1 & \text{if } t \lt 0 \end{cases}\), is"),
  opts("4", "2", "−2", "0"),
  ["B"],
  p(r"\(x \in (0, \pi/2) \Rightarrow y = 1 + 1 + 1 + 1 = 4\)",
    r"\(x \in (\pi/2, \pi) \Rightarrow y = 1 - 1 - 1 - 1 = -2\)",
    r"\(x \in (\pi, 3\pi/2) \Rightarrow y = -1 - 1 + 1 + 1 = 0\)",
    r"\(x \in (3\pi/2, 2\pi) \Rightarrow y = -1 + 1 - 1 - 1 = -2\)",
    r"\(\therefore\) Range of y is \(\{-2, 0, 4\}\)",
    r"Required sum \(= -2 + 0 + 4 = 2\)"))

at(10)

q(16, "Three Dimensional Geometry",
  p(r"Let \(Q(a, b, c)\) be the image of the point \(P(3, 2, 1)\) in the line \(\frac{x - 1}{1} = \frac{y}{2} = \frac{z - 1}{1}\). Then the distance of Q from the line \(\frac{x - 9}{3} = \frac{y - 9}{2} = \frac{z - 5}{-2}\) is"),
  opts("6", "8", "7", "5"),
  ["C"],
  p(img(16, 10, (185, 315, 412, 502), "P(3,2,1) and its image Q on either side of the line through (r+1, 2r, r+1) with direction <1,2,1>, N the foot of the perpendicular"),
    r"drs of \(PN = \langle r - 2, 2r - 2, r\rangle\)",
    r"\(1.(r - 2) + 2(2r - 2) + 1.(r) = 0\)",
    r"\(6r = 6 \Rightarrow r = 1\)",
    r"\(\therefore N \equiv (2, 2, 2)\)",
    r"\(\Rightarrow Q \equiv (1, 2, 3)\)",
    img(16, 10, (185, 718, 438, 890), "Q(1,2,3) joined to A(9,9,5) on the second line (direction <3,2,−2>), with AQ along <8,7,2> and M the foot of the perpendicular from Q"),
    r"\(AQ = \sqrt{64 + 49 + 4} = \sqrt{117}\)",
    r"\(AM = \left|\frac{24 + 14 - 4}{\sqrt{9 + 4 + 4}}\right| = \frac{34}{\sqrt{17}} = 2\sqrt{17} \quad \because\left(\text{by Projection} = \frac{\overrightarrow{AQ} \cdot \overrightarrow{AM}}{\left|\overrightarrow{AM}\right|}\right)\)",
    r"\(\therefore QM = \sqrt{117 - 68} = \sqrt{49} = 7\)"))

q(17, "Vector Algebra",
  p(r"Let P be a point in the plane of the vector \(\overrightarrow{AB} = 3\hat{i} + \hat{j} - \hat{k}\) and \(\overrightarrow{AC} = \hat{i} - \hat{j} + 3\hat{k}\) such that P is equidistant from the lines AB and AC . If \(\left|\overrightarrow{AP}\right| = \frac{\sqrt{5}}{2}\), then the area of the triangle ABP is :"),
  opts("2", r"\(\frac{3}{2}\)", r"\(\frac{\sqrt{30}}{4}\)", r"\(\frac{\sqrt{26}}{4}\)"),
  ["C"],
  p(r"\(\cos 2\theta = \frac{3 - 1 - 3}{\sqrt{11} \cdot \sqrt{11}} = -\frac{1}{11}\)",
    img(17, 11, (185, 108, 465, 284), "triangle ABC with AB = √11; AP = √5/2 along the bisector of angle A, making angle θ with AB"),
    r"\(1 - 2\sin^2\theta = -\frac{1}{11} \Rightarrow 2\sin^2\theta = \frac{12}{11} \Rightarrow \sin\theta = \sqrt{\frac{6}{11}}\)",
    r"\(\therefore \text{Area}(\Delta APB) = \frac{1}{2} \times \sqrt{11} \cdot \frac{\sqrt{5}}{2} \cdot \sqrt{\frac{6}{11}} = \frac{\sqrt{30}}{4}\)"))

at(11)

q(18, "Complex Numbers and Quadratic Equations",
  p(r"Let \(A = \{z \in \mathbb{C} : |z - 2| \leq 4\}\) and \(B = \{z \in \mathbb{C} : |z - 2| + |z + 2| = 5\}\). Then the max \(\{|z_1 - z_2| : z_1 \in A \text{ and } z_2 \in B\}\) is"),
  opts(r"\(\frac{15}{2}\)", "8", r"\(\frac{17}{2}\)", "9"),
  ["C"],
  p(r"\(|z - 2| \leq 4 \Rightarrow (x - 2)^2 + y^2 \leq 16\)",
    r"\(|z - 2| + |z + 2| = 5 \Rightarrow \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\)",
    r"\(\Rightarrow \frac{4x^2}{25} + \frac{4y^2}{9} = 1\)",
    img(18, 11, (185, 750, 568, 985), "disc centred at (2,0) of radius 4 reaching A(z1) = (6,0), and the ellipse with vertices (±5/2, 0); B(z2) = (−5/2, 0)"),
    r"Maximum value of \(|z_1 - z_2| = 6 + \frac{5}{2} = \frac{17}{2}\)"))

q(19, "Integrals",
  p(r"Let \(f(x) = \int\frac{dx}{x^{\left(\frac{2}{3}\right)} + 2x^{\left(\frac{1}{2}\right)}}\) be such that \(f(0) = -26 + 24\log_e(2)\). If \(f(1) = a + b\log_e(3)\), where \(a, b \in \mathbb{Z}\), then \(a + b\) is equal to:"),
  opts("−18", "−5", "−11", "−26"),
  ["C"],
  p(r"\(f(x) = \int\frac{dx}{x^{2/3} + 2x^{1/2}}\)",
    r"Put \(x = t^6 \Rightarrow dx = 6t^5dt\)",
    r"\(= \int\frac{6t^5dt}{t^4 + 2t^3} = 6\int\frac{\left(t^2 - 4\right) + 4}{t + 2}dt\)",
    r"\(= 6\left[\int(t - 2)dt + 4\int\frac{1}{t + 2}dt\right]\)",
    r"\(= 6\left[\frac{t^2}{2} - 2t + 4\ln(t + 2)\right] + C\)",
    r"\(= 3x^{1/3} - 12x^{1/6} + 24\ln\left(x^{1/6} + 2\right) + C\)",
    r"\(f(0) = 24\ln 2 + C = -26 + 24\ln 2\) (given)",
    r"\(\Rightarrow C = -26\)",
    "Now",
    r"\(f(1) = -35 + 24\ln 3 = a + b\ln 3\) (as given in ques.)",
    r"\(\Rightarrow a = -35\) &amp; \(b = 24\)",
    r"\(\Rightarrow a + b = -11\)"))

at(12)

q(20, "Sequences and Series",
  p(r"\(\frac{6}{3^{26}} + \frac{10.1}{3^{25}} + \frac{10.2}{3^{24}} + \frac{10.2^2}{3^{23}} + \ldots + \frac{10.2^{24}}{3}\) is equal to"),
  opts(r"\(2^{25}\)", r"\(2^{26}\)", r"\(3^{25}\)", r"\(3^{26}\)"),
  ["B"],
  p(r"\(S = \frac{6}{3^{26}} + \frac{10}{3^{25}}\left[\frac{(6)^{25} - 1}{6 - 1}\right]\)",
    r"\(S = \frac{6}{3^{26}} + \frac{10}{3^{25}}\left[\frac{6^{25} - 1}{5}\right]\)",
    r"\(S = \frac{2}{3^{25}} + 2\left[2^{25} - \frac{1}{3^{25}}\right]\)",
    r"\(S = 2^{26}\)"))

q(21, "Sequences and Series",
  p(r"If \(\sum_{r=1}^{25}\left(\frac{r}{r^4 + r^2 + 1}\right) = \frac{p}{q}\), where p and q are positive integers such that \(\gcd(p, q) = 1\), then \(p + q\) is equal to ____ ."),
  [],
  {"value": 976, "tolerance": 0},
  p(r"\(S = \sum\frac{r}{\left(r^2 + r + 1\right)\left(r^2 - r + 1\right)}\)",
    r"\(= \frac{1}{2}\sum_{r=1}^{25}\left(\frac{1}{r^2 - r + 1} - \frac{1}{r^2 + r + 1}\right)\)",
    r"\(= \frac{1}{2}\left[\left(\frac{1}{1} - \frac{1}{3}\right) + \left(\frac{1}{3} - \frac{1}{7}\right) + \ldots + \left(\frac{1}{601} - \frac{1}{651}\right)\right]\)",
    r"\(= \frac{1}{2}\left[\frac{1}{1} - \frac{1}{651}\right]\)",
    r"\(= \frac{1}{2}\left[\frac{650}{651}\right] = \frac{325}{651}\)",
    r"\(\frac{p}{q} = \frac{325}{651} \Rightarrow p + q = 976\)"))

at(13)

q(22, "Permutations and Combinations",
  p(r"Three persons enter in a lift at the ground floor. The lift will go upto 10<sup>th</sup> floor. The number of ways, in which the three persons can exit the lift at three different floors, if the lift does not stop at first, second and third floors, is equal to ____ ."),
  [],
  {"value": 210, "tolerance": 0},
  p(r"\({}^{7}C_3 \times 3!\)",
    "= 210"))

q(23, "Application of Derivatives",
  p("Let f be a differentiable function satisfying",
    r"\(f(x) = 1 - 2x + \int_0^x e^{(x-t)}f(t)dt, x \in \mathbb{R}\) and let \(g(x) = \int_0^x (f(t) + 2)^{15}(t - 4)^6(t + 12)^{17}dt, x \in \mathbb{R}\).",
    r"If p and q are respectively the points of local minima and local maxima of g , then the value of \(|p + q|\) is equal to ____ ."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(f(x) = 1 - 2x + e^x\int_0^x e^{-t}f(t)dt\)",
    r"\(e^{-x}f(x) = (1 - 2x)e^{-x} + \int_0^x e^{-t}f(t)dt\)",
    r"\(e^{-x}f'(x) - e^{-x}f(x) = -2e^{-x} + (1 - 2x)e^{-x}(-1) + e^{-x}f(x)\)",
    r"\(f'(x) - 2f(x) = 2x - 3\)",
    r"\(\frac{dy}{dx} - 2y = 2x - 3\)",
    r"\(\Rightarrow y.e^{-2x} = \int e^{-2x}(2x - 3)dx \quad \because f(0) = 1\)",
    "On solving we get",
    r"\(f(x) = 1 - x\)",
    r"\(g(x) = \int_0^x (3 - t)^{15}(t - 4)^6(t + 12)^{17}dt\)",
    r"\(g'(x) = (3 - x)^{15}(x - 4)^6(x + 12)^{17}\)",
    r"\(= -(x - 3)^{15}(x - 4)^6(x + 12)^{17}\)",
    img(23, 13, (185, 1022, 452, 1088), "sign of g′: negative before −12, positive between −12 and 3, negative after 3 (and after 4)"),
    r"Local maxima \(\Rightarrow q = 3\)",
    r"Local minima \(\Rightarrow p = -12\), \(|p + q| = 9\)"))

q(24, "Three Dimensional Geometry",
  p(r"If the distance of the point \(P(43, \alpha, \beta), \beta \lt 0\), from the line \(\vec{r} = 4\hat{i} - \hat{k} + \mu\left(2\hat{i} + 3\hat{k}\right), \mu \in \mathbb{R}\) along a line with direction ratios 3, −1, 0 is \(13\sqrt{10}\), then \(\alpha^2 + \beta^2\) is equal to ____ ."),
  [],
  {"value": 170, "tolerance": 0},
  p(r"\(\frac{x - 43}{3} = \frac{y - \alpha}{-1} = \frac{z - \beta}{0} \Rightarrow P_1(43 + 3\lambda, \alpha - \lambda, \beta)\)",
    r"\(\frac{x - 4}{2} = \frac{y}{0} = \frac{z + 1}{3} \Rightarrow P_1(2\mu + 4, 0, 3\mu - 1)\)",
    r"\(\therefore \mu = \frac{3\lambda + 39}{2}, \alpha = \lambda, \beta = \frac{9\lambda + 115}{2}\)",
    r"\(P(43, \alpha, \beta), P_1(43 + 3\alpha, 0, \beta)\)",
    r"\((PP_1)^2 = 1690 = 10\alpha^2, \quad \alpha = \pm 13\)",
    r"\(\Rightarrow \alpha = +13 \rightarrow \beta = \frac{117 + 115}{2} = 116\) (rejected)",
    r"\(\Rightarrow \alpha = -13 \rightarrow \beta = \frac{-117 + 115}{2} = -1 \quad \because (\beta \lt 0)\)",
    r"\(\therefore \alpha^2 + \beta^2 = 170\)",
    r"So, \(\alpha = -13, \beta = -1\)"))

at(14)

q(25, "Matrices",
  p(r"Let \(A = \begin{bmatrix} 3 & -4 \\ 1 & -1 \end{bmatrix}\) and B be two matrices such that \(A^{100} = 100B + I\). Then the sum of all the elements of \(B^{100}\) is ____ ."),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(A = I + \begin{bmatrix} 2 & -4 \\ 1 & -2 \end{bmatrix}\), let \(M = \begin{bmatrix} 2 & -4 \\ 1 & -2 \end{bmatrix}\)",
    r"\(M^2 = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} = M^3 = M^4 = \ldots = M^{100}\)",
    r"\(A^{100} = (I + M)^{100} = \sum_{r=0}^{100}\binom{100}{r}M^r.I\)",
    r"\(A^{100} = I + 100M = I + 100B\)",
    r"\(\therefore M = B \Rightarrow M^{100} = B^{100} = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}\)"))

paper.save()
