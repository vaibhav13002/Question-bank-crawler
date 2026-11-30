"""28 Jul 2022 Shift 2, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-28-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(22)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S = \{x \in [-6, 3] - \{-2, 2\} : \dfrac{|x + 3| - 1}{|x| - 2} \ge 0\}\) and \(T = \{x \in \mathbb{Z} : x^2 - 7|x| + 9 \le 0\}\). Then the number of elements in \(S \cap T\) is"),
  opts(r"7", r"5", r"4", r"3"),
  ["D"],
  p(r"\(|x|^2 - 7|x| + 9 \le 0\)",
    r"\(\Rightarrow |x| \in \left[\dfrac{7 - \sqrt{13}}{2}, \dfrac{7 + \sqrt{13}}{2}\right]\)",
    r"As \(x \in \mathbb{Z}\)",
    r"So, \(x\) can be \(\pm 2, \pm 3, \pm 4, \pm 5\)",
    r"Out of these values of \(x\),",
    r"\(x = 3, -4, -5\)",
    r"satisfy S as well",
    r"\(n(S \cap T) = 3\)"))

q(2, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta\) be the roots of the equation \(x^2 - \sqrt{2}\,x + \sqrt{6} = 0\) and \(\dfrac{1}{\alpha^2} + 1, \dfrac{1}{\beta^2} + 1\) be the roots of the equation \(x^2 + ax + b = 0\). Then the roots of the equation \(x^2 - (a + b - 2)x + (a + b + 2) = 0\) are"),
  opts(r"non-real complex number", r"real and both negative", r"real and both positive", r"real and exactly one of them is positive"),
  ["B"],
  p(r"\(\alpha + \beta = \sqrt{2}\), \(\alpha\beta = \sqrt{6}\)",
    r"\(\dfrac{1}{\alpha^2} + 1 + \dfrac{1}{\beta^2} + 1 = 2 + \dfrac{\alpha^2 + \beta^2}{6}\)",
    r"\(= 2 + \dfrac{2 - 2\sqrt{6}}{6} = -a\)",
    r"\(\left(\dfrac{1}{\alpha^2} + 1\right)\left(\dfrac{1}{\beta^2} + 1\right) = 1 + \dfrac{1}{\alpha^2} + \dfrac{1}{\beta^2} + \dfrac{1}{\alpha^2\beta^2}\)",
    r"\(= \dfrac{7}{6} + \dfrac{2 - 2\sqrt{6}}{6} = b\)",
    r"\(\Rightarrow a + b = \dfrac{-5}{6}\)",
    r"So, equation is \(x^2 + \dfrac{17x}{6} + \dfrac{7}{6} = 0\)",
    r"OR \(6x^2 + 17x + 7 = 0\)",
    r"Both roots of equation are \(-\)ve and distinct"))

at(23)

q(3, "Matrices",
  p(r"Let A and B be any two \(3 \times 3\) symmetric and skew symmetric matrices respectively. Then which of the following is NOT true ?"),
  opts(r"\(A^4 - B^4\) is a symmetric matrix", r"\(AB - BA\) is a symmetric matrix",
       r"\(B^5 - A^5\) is a skew-symmetric matrix", r"\(AB + BA\) is a skew-symmetric matrix"),
  ["C"],
  p(r"(1) \(M = A^4 - B^4\)",
    r"\(M^T = (A^4 - B^4)^T = (A^T)^4 - (B^T)^4\)",
    r"\(= A^4 - (-B)^4 = A^4 - B^4 = M\)",
    r"(2) \(M = AB - BA\)",
    r"\(M^T = (AB - BA)^T = (AB)^T - (BA)^T\)",
    r"\(= B^TA^T - A^TB^T\)",
    r"\(= -BA - A(-B)\)",
    r"\(= AB - BA = M\)",
    r"(3) \(M = B^5 - A^5\)",
    r"\(M^T = (B^T)^5 - (A^T)^5 = -(B^5 + A^5) \ne -M\)",
    r"(4) \(M = AB + BA\)",
    r"\(M^T = (AB)^T + (BA)^T\)",
    r"\(= B^TA^T + A^TB^T\)",
    r"\(= -BA - AB = -M\)"))

q(4, "Relations and Functions",
  p(r"Let \(f(x) = ax^2 + bx + c\) be such that \(f(1) = 3\), \(f(-2) = \lambda\) and \(f(3) = 4\). If \(f(0) + f(1) + f(-2) + f(3) = 14\), then \(\lambda\) is equal to"),
  opts(r"\(-4\)", r"\(13/2\)", r"\(23/2\)", r"4"),
  ["D"],
  p(r"\(f(1) = a + b + c = 3\) \(\ldots\)(i)",
    r"\(f(3) = 9a + 3b + c = 4\) \(\ldots\)(ii)",
    r"\(f(0) + f(1) + f(-2) + f(3) = 14\)",
    r"OR",
    r"\(c + 3 + (4a - 2b + c) + 4 = 14\)",
    r"OR",
    r"\(4a - 2b + 2c = 7\) \(\ldots\)(iii)",
    r"From (i) and (ii)",
    r"\(8a + 2b = 1\) \(\ldots\)(iv)",
    r"From (iii) \(-2 \times\) (i)",
    r"\(\Rightarrow 2a - 4b = 1\) \(\ldots\)(v)",
    r"From (iv) and (v)",
    r"\(a = \dfrac{1}{6}\), \(b = \dfrac{-1}{6}\) and \(c = 3\)",
    r"\(f(-2) = 4a - 2b + c\)",
    r"\(= \dfrac{4}{6} + \dfrac{2}{6} + 3 = 4\)"))

at(24)

q(5, "Continuity and Differentiability",
  p(r"The function \(f : \mathbb{R} \to \mathbb{R}\) defined by \(f(x) = \displaystyle\lim_{n \to \infty} \dfrac{\cos(2\pi x) - x^{2n}\sin(x - 1)}{1 + x^{2n+1} - x^{2n}}\) is continuous for all \(x\) in"),
  opts(r"\(\mathbb{R} - \{-1\}\)", r"\(\mathbb{R} - \{-1, 1\}\)", r"\(\mathbb{R} - \{1\}\)", r"\(\mathbb{R} - \{0\}\)"),
  ["B"],
  p(r"\(f(x) = \displaystyle\lim_{n \to \infty} \dfrac{\cos(2\pi x) - x^{2n}\sin(x - 1)}{1 + x^{2n+1} - x^{2n}}\)",
    r"For \(|x| \lt 1\), \(f(x) = \cos 2\pi x\), continuous function",
    r"\(|x| \gt 1\), \(f(x) = \displaystyle\lim_{n \to \infty} \dfrac{\dfrac{\cos 2\pi x}{x^{2n}} - \sin(x - 1)}{\dfrac{1}{x^{2n}} + x - 1}\)",
    r"\(= \dfrac{-\sin(x - 1)}{x - 1}\), continuous",
    r"For \(|x| = 1\), \(f(x) = \begin{cases} 1; & x = 1 \\ -(1 + \sin 2); & x = -1 \end{cases}\)",
    r"Now, \(\displaystyle\lim_{x \to 1^+} f(x) = -1\), \(\displaystyle\lim_{x \to 1^-} f(x) = 1\), so discontinuous at \(x = 1\)",
    r"\(\displaystyle\lim_{x \to -1^+} f(x) = 1\), \(\displaystyle\lim_{x \to -1^-} f(x) = -\dfrac{\sin 2}{2}\), so discontinuous at \(x = -1\)",
    r"\(\therefore f(x)\) is continuous for all \(x \in \mathbb{R} - \{-1, 1\}\)"))

q(6, "Application of Derivatives",
  p(r"The function \(f(x) = xe^{x(1-x)}\), \(x \in \mathbb{R}\), is"),
  opts(r"Increasing in \(\left(-\dfrac{1}{2}, 1\right)\)", r"Decreasing in \(\left(\dfrac{1}{2}, 2\right)\)",
       r"increasing in \(\left(-1, -\dfrac{1}{2}\right)\)", r"Decreasing in \(\left(-\dfrac{1}{2}, \dfrac{1}{2}\right)\)"),
  ["A"],
  p(r"\(f(x) = xe^{x(1-x)}\), \(x \in \mathbb{R}\)",
    r"\(f'(x) = xe^{x(1-x)} \cdot (1 - 2x) + e^{x(1-x)}\)",
    r"\(= e^{x(1-x)}[x - 2x^2 + 1]\)",
    r"\(= -e^{x(1-x)}[2x^2 - x - 1]\)",
    r"\(= -e^{x(1-x)}(2x + 1)(x - 1)\)",
    r"\(\therefore f(x)\) is increasing in \(\left(-\dfrac{1}{2}, 1\right)\) and decreasing in \(\left(-\infty, -\dfrac{1}{2}\right) \cup (1, \infty)\)"))

q(7, "Inverse Trigonometric Functions",
  p(r"The sum of the absolute maximum and absolute minimum values of the function \(f(x) = \tan^{-1}(\sin x - \cos x)\) in the interval \([0, \pi]\) is"),
  opts(r"0", r"\(\tan^{-1}\left(\dfrac{1}{\sqrt{2}}\right) - \dfrac{\pi}{4}\)", r"\(\cos^{-1}\left(\dfrac{1}{\sqrt{3}}\right) - \dfrac{\pi}{4}\)", r"\(\dfrac{-\pi}{12}\)"),
  ["C"],
  p(r"\(f(x) = \tan^{-1}(\sin x - \cos x)\), \([0, \pi]\)",
    r"Let \(g(x) = \sin x - \cos x\)",
    r"\(= \sqrt{2}\sin\left(x - \dfrac{\pi}{4}\right)\) and \(x - \dfrac{\pi}{4} \in \left[\dfrac{-\pi}{4}, \dfrac{3\pi}{4}\right]\)",
    r"\(\therefore g(x) \in [-1, \sqrt{2}]\)",
    r"and \(\tan^{-1}x\) is an increasing function",
    r"\(\therefore f(x) \in [\tan^{-1}(-1), \tan^{-1}\sqrt{2}]\)",
    r"\(\in \left[-\dfrac{\pi}{4}, \tan^{-1}\sqrt{2}\right]\)",
    r"\(\therefore\) Sum of \(f_{\max}\) and \(f_{\min} = \tan^{-1}\sqrt{2} - \dfrac{\pi}{4}\)",
    r"\(= \cos^{-1}\left(\dfrac{1}{\sqrt{3}}\right) - \dfrac{\pi}{4}\)"))

at(25)

q(8, "Continuity and Differentiability",
  p(r"Let \(x(t) = 2\sqrt{2}\cos t\sqrt{\sin 2t}\) and \(y(t) = 2\sqrt{2}\sin t\sqrt{\sin 2t}\), \(t \in \left(0, \dfrac{\pi}{2}\right)\). Then \(\dfrac{1 + \left(\dfrac{dy}{dx}\right)^2}{\dfrac{d^2y}{dx^2}}\) at \(t = \dfrac{\pi}{4}\) is equal to"),
  opts(r"\(\dfrac{-2\sqrt{2}}{3}\)", r"\(\dfrac{2}{3}\)", r"\(\dfrac{1}{3}\)", r"\(\dfrac{-2}{3}\)"),
  ["D"],
  p(r"\(x = 2\sqrt{2}\cos t\sqrt{\sin 2t}\) and \(y = 2\sqrt{2}\sin t\sqrt{\sin 2t}\)",
    r"\(\therefore \dfrac{dx}{dt} = \dfrac{2\sqrt{2}\cos 3t}{\sqrt{\sin 2t}}\), \(\dfrac{dy}{dt} = \dfrac{2\sqrt{2}\sin 3t}{\sqrt{\sin 2t}}\)",
    r"\(\therefore \dfrac{dy}{dx} = \tan 3t\), \(\left(\text{at } t = \dfrac{\pi}{4}, \dfrac{dy}{dx} = -1\right)\)",
    r"and \(\dfrac{d^2y}{dx^2} = 3\sec^2 3t \cdot \dfrac{dt}{dx} = \dfrac{3\sec^2 3t \cdot \sqrt{\sin 2t}}{2\sqrt{2}\cos 3t}\) \(\left(\text{At } t = \dfrac{\pi}{4}, \dfrac{d^2y}{dx^2} = -3\right)\)",
    r"\(\therefore \dfrac{1 + \left(\dfrac{dy}{dx}\right)^2}{\dfrac{d^2y}{dx^2}} = \dfrac{2}{-3} = \dfrac{-2}{3}\)"))

q(9, "Integrals",
  p(r"Let \(I_n(x) = \displaystyle\int_0^x \dfrac{1}{(t^2 + 5)^n}\,dt\), \(n = 1, 2, 3, \ldots\) Then"),
  opts(r"\(50I_6 - 9I_5 = xI_5'\)", r"\(50I_6 - 11I_5 = xI_5'\)", r"\(50I_6 - 9I_5 = I_5'\)", r"\(50I_6 - 11I_5 = I_5'\)"),
  ["A"],
  p(r"\(I_n(x) = \displaystyle\int_0^x \dfrac{1}{(t^2 + 5)^n}\,dt = \int_0^x \dfrac{1}{(t^2 + 5)^n} \times 1\,dt\)",
    r"\(= \left.\dfrac{t}{(t^2 + 5)^n}\right|_0^x - \displaystyle\int_0^x \dfrac{-2nt}{(t^2 + 5)^{n+1}} \times t\,dt\)",
    r"\(= \dfrac{x}{(x^2 + 5)^n} + \displaystyle\int_0^x 2n\left(\dfrac{t^2 + 5 - 5}{(t^2 + 5)^{n+1}}\right)dt\)",
    r"\(I_n(x) = \dfrac{x}{(x^2 + 5)^n} + 2nI_n(x) - 10nI_{n+1}(x)\)",
    r"\(10nI_{n+1}(x) - (2n - 1)I_n(x) = xI_n'(x)\)",
    r"For \(n = 5\)",
    r"\(50I_6(x) - 9I_5(x) = xI_5'(x)\)"))

at(26)

q(10, "Application of Integrals",
  p(r"The area enclosed by the curve \(y = \log_e(x + e^2)\), \(x = \log_e\left(\dfrac{2}{y}\right)\) and \(x = \log_e 2\), above the line \(y = 1\) is"),
  opts(r"\(2 + e - \log_e 2\)", r"\(1 + e - \log_e 2\)", r"\(e - \log_e 2\)", r"\(1 + \log_e 2\)"),
  ["B"],
  p(img(10, 26, (185, 480, 625, 840), "graph with the increasing curve y = ln(x + e squared) through (1 - e squared, 0) and (0, 2), the decreasing curve y = 2e to the power minus x through (0, 2) and (0, 1), the dotted horizontal line y = 1 and the vertical line x = ln 2; the region A1 between the two curves from x = 0 to x = ln 2 is shaded with parallel lines, and the small region A2 near (0, 2) and (0, 1) above the line y = 1 is shaded with crossed lines"),
    r"According to NTA, the required region \(A_2\) which is shaded in crossed lines and comes out to be",
    r"\(A_2 = \displaystyle\int_1^2 \left(\ln\dfrac{2}{y} - e^y + e^2\right)dy = 1 + e - \ln 2\)",
    r"But according to us the required region \(A_1\) comes out to be shaded in parallel lines, which can be obtained as",
    r"\(A_1 = \displaystyle\int_0^{\ln 2} \left(\ln(x + e^2) - 2e^{-x}\right)dx\)",
    r"\(= \left.\left\{(x + e^2)\ln(x + e^2) - x + 2e^{-x}\right\}\right|_0^{\ln 2}\)",
    r"\(= (\ln 2 + e^2)\ln(\ln 2 + e^2) - \ln 2 + 1 - 2e^2 - 2\)",
    r"\(= (\ln 2 + e^2)\ln(\ln 2 + e^2) - \ln 2 - 2e^2 - 1\)",
    r"Not given in any option.",
    r"The region asked in the question is bounded by three curves",
    r"\(y = \ln(x + e^2)\)",
    r"\(x = \ln\left(\dfrac{2}{y}\right)\)",
    r"\(x = \ln 2\)",
    r"There is only one region which satisfies above requirement and which also lies above line \(y = 1\)",
    r"Line \(y = 1\) may or may not be the boundary of the region."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point (Career Point's own region A1 gives a value that is in no option)",
  note="Decide between option 2 and Bonus; both computations are verified. The region enclosed by the three named curves (A1, between x = 0 and x = ln 2, which lies wholly above y = 1) has area (ln 2 + e^2) ln(ln 2 + e^2) - ln 2 - 2e^2 - 1 = 0.418, in no option. NTA's region A2 (bounded by the two curves and y = 1; x = ln 2 only touches its corner (ln 2, 1)) has area 1 + e - ln 2, option 2. Option 2 is kept; check NTA's final key for 28 Jul 2022 Shift 2: if it kept option 2, mark OK; if it dropped the question, mark BONUS.")

at(27)

q(11, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution curve of the differential equation \(\dfrac{dy}{dx} + \dfrac{1}{x^2 - 1}y = \left(\dfrac{x - 1}{x + 1}\right)^{1/2}\), \(x \gt 1\) passing through the point \(\left(2, \sqrt{\dfrac{1}{3}}\right)\). Then \(\sqrt{7}\,y(8)\) is"),
  opts(r"\(11 + 6\log_e 3\)", r"19", r"\(12 - 2\log_e 3\)", r"\(19 - 6\log_e 3\)"),
  ["D"],
  p(r"\(\dfrac{dy}{dx} + \dfrac{1}{x^2 - 1}y = \sqrt{\dfrac{x - 1}{x + 1}}\), \(x \gt 1\)",
    r"Integrating factor I.F. \(= e^{\int \frac{1}{x^2 - 1}dx} = e^{\frac{1}{2}\ln\left|\frac{x - 1}{x + 1}\right|}\)",
    r"\(= \sqrt{\dfrac{x - 1}{x + 1}}\)",
    r"Solution of differential equation",
    r"\(y\sqrt{\dfrac{x - 1}{x + 1}} = \displaystyle\int \dfrac{x - 1}{x + 1}dx = \int\left(1 - \dfrac{2}{x + 1}\right)dx\)",
    r"\(y\sqrt{\dfrac{x - 1}{x + 1}} = x - 2\ln|x + 1| + c\)",
    r"Curve passes through \(\left(2, \sqrt{\dfrac{1}{3}}\right)\)",
    r"\(\dfrac{1}{\sqrt{3}} \times \dfrac{1}{\sqrt{3}} = 2 - 2\ln 3 + c\)",
    r"\(c = 2\ln 3 - \dfrac{5}{3}\)",
    r"\(y(8) \times \dfrac{\sqrt{7}}{3} = 8 - 2\ln 9 + 2\ln 3 - \dfrac{5}{3}\)",
    r"\(\sqrt{7}\cdot y(8) = 19 - 6\ln 3\)"))

q(12, "Differential Equations",
  p(r"The differential equation of the family of circles passing through the points (0, 2) and (0, \(-2\)) is"),
  opts(r"\(2xy\dfrac{dy}{dx} + (x^2 - y^2 + 4) = 0\)", r"\(2xy\dfrac{dy}{dx} + (x^2 + y^2 - 4) = 0\)",
       r"\(2xy\dfrac{dy}{dx} + (y^2 - x^2 + 4) = 0\)", r"\(2xy\dfrac{dy}{dx} - (x^2 - y^2 + 4) = 0\)"),
  ["A"],
  p(r"Family of circles passing through the points (0, 2) and (0, \(-2\))",
    r"\(x^2 + (y - 2)(y + 2) + \lambda x = 0\), \(\lambda \in \mathbb{R}\)",
    r"\(x^2 + y^2 + \lambda x - 4 = 0\) \(\ldots\)(1)",
    r"Differential w.r.t. \(x\)",
    r"\(2x + 2y\dfrac{dy}{dx} + \lambda = 0\) \(\ldots\)(2)",
    r"Using (1) and (2), eliminate \(\lambda\)",
    r"\(x^2 + y^2 - \left(2x + 2y\dfrac{dy}{dx}\right)x - 4 = 0\)",
    r"\(2xy\dfrac{dy}{dx} + x^2 - y^2 + 4 = 0\)"))

at(28)

q(13, "Conic Sections",
  p(r"Let the tangents at two points A and B on the circle \(x^2 + y^2 - 4x + 3 = 0\) meet at origin O(0, 0). Then the area of the triangle OAB is"),
  opts(r"\(\dfrac{3\sqrt{3}}{2}\)", r"\(\dfrac{3\sqrt{3}}{4}\)", r"\(\dfrac{3}{2\sqrt{3}}\)", r"\(\dfrac{3}{4\sqrt{3}}\)"),
  ["B"],
  p(r"\(x^2 + y^2 - 4x + 3 = 0\)",
    r"\(\Rightarrow (x - 2)^2 + y^2 = 1\)",
    img(13, 28, (205, 325, 460, 500), "the circle with centre C(2, 0) and radius 1, and the two tangents drawn from the origin O touching it at A (above the x-axis) and B (below the x-axis); the angle between the x-axis and the tangent OA is marked theta, and CA is marked as 1"),
    r"\(AO = \sqrt{(OC)^2 - (AC)^2}\)",
    r"\(= \sqrt{4 - 1} = \sqrt{3}\)",
    r"\(\sin\theta = \dfrac{1}{2} \Rightarrow \theta = \dfrac{\pi}{6}\)",
    r"Also, \(AO = BO\)",
    r"Area of \(\Delta OAB = \dfrac{1}{2} \cdot OA \cdot OB \sin 60^\circ\)",
    r"\(= \dfrac{1}{2} \times \sqrt{3} \cdot \sqrt{3} \cdot \dfrac{\sqrt{3}}{2} = \dfrac{3\sqrt{3}}{4}\)"))

q(14, "Conic Sections",
  p(r"Let the hyperbola H : \(\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1\) pass through the point \((2\sqrt{2}, -2\sqrt{2})\). A parabola is drawn whose focus is same as the focus of H with positive abscissa and the directrix of the parabola passes through the other focus of H. If the length of the latus rectum of the parabola is e times the length of the latus rectum of H, where e is the eccentricity of H, then which of the following points lies on the parabola ?"),
  opts(r"\((2\sqrt{3}, 3\sqrt{2})\)", r"\((3\sqrt{3}, -6\sqrt{2})\)", r"\((\sqrt{3}, -\sqrt{6})\)", r"\((3\sqrt{6}, 6\sqrt{2})\)"),
  ["B"],
  p(r"H : \(\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1\)",
    r"Focus of parabola : \((ae, 0)\)",
    r"Directrix : \(x = -ae\).",
    r"Equation of parabola \(= y^2 = 4aex\)",
    r"Length of latus rectum of parabola \(= 4ae\)",
    r"Length of latus rectum of hyperbola \(= \dfrac{2b^2}{a}\)",
    r"as given, \(4ae = \dfrac{2b^2}{a} \cdot e\)",
    r"\(2 = \dfrac{b^2}{a^2}\) \(\ldots\)(i)",
    r"\(\because\) H passes through \((2\sqrt{2}, -2\sqrt{2}) \Rightarrow \dfrac{8}{a^2} - \dfrac{8}{b^2} = 1\) \(\ldots\)(ii)",
    r"From (i) and (ii)",
    r"\(a^2 = 4\) and \(b^2 = 8 \Rightarrow e = \sqrt{3}\)",
    r"\(\Rightarrow\) Equation of parabola is \(y^2 = 8\sqrt{3}\,x\)"))

at(29)

q(15, "Three Dimensional Geometry",
  p(r"Let the lines \(\dfrac{x - 1}{\lambda} = \dfrac{y - 2}{1} = \dfrac{z - 3}{2}\) and \(\dfrac{x + 26}{-2} = \dfrac{y + 18}{3} = \dfrac{z + 28}{\lambda}\) be coplanar and P be the plane containing these two lines. Then which of the following points does NOT lie on P?"),
  opts(r"\((0, -2, -2)\)", r"\((-5, 0, -1)\)", r"\((3, -1, 0)\)", r"\((0, 4, 5)\)"),
  ["D"],
  p(r"\(L_1 : \dfrac{x - 1}{\lambda} = \dfrac{y - 2}{1} = \dfrac{z - 3}{2}\),",
    r"through a point \(\vec{a}_1 = (1, 2, 3)\) parallel to \(\vec{b}_1 = (\lambda, 1, 2)\)",
    r"\(L_2 : \dfrac{x + 26}{-2} = \dfrac{y + 18}{3} = \dfrac{z + 28}{\lambda}\)",
    r"through a point \(\vec{a}_2 = (-26, -18, -28)\)",
    r"parallel to \(\vec{b}_2 = (-2, 3, \lambda)\)",
    r"If lines are coplanar then, \((\vec{a}_2 - \vec{a}_1) \cdot \vec{b}_1 \times \vec{b}_2 = 0\)",
    r"\(\Rightarrow \begin{vmatrix} 27 & 20 & 31 \\ \lambda & 1 & 2 \\ -2 & 3 & \lambda \end{vmatrix} = 0 \Rightarrow \lambda = 3\)",
    r"Vector normal to the required plane \(\vec{n} = \vec{b}_1 \times \vec{b}_2\)",
    r"\(\Rightarrow \vec{n} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 1 & 2 \\ -2 & 3 & 3 \end{vmatrix} = -3\hat{i} - 13\hat{j} + 11\hat{k}\)",
    r"Equation of plane",
    r"\(= ((x - 1), (y - 2), (z - 3)) \cdot (-3, -13, 11) = 0\)",
    r"\(\Rightarrow 3x + 13y - 11z + 4 = 0\)",
    r"Checking the option gives \((0, 4, 5)\) does not lie on the plane."))

q(16, "Three Dimensional Geometry",
  p(r"A plane P is parallel to two lines whose direction rations are \(-2, 1, -3\) and \(-1, 2, -2\) and it contains the point \((2, 2, -2)\). Let P intersect the co-ordinate axes at the points A, B, C making the intercepts \(\alpha, \beta, \gamma\). If V is the volume of the tetrahedron OABC, where O is the origin and \(p = \alpha + \beta + \gamma\), then the ordered pair \((V, p)\) is equal to"),
  opts(r"\((48, -13)\)", r"\((24, -13)\)", r"\((48, 11)\)", r"\((24, -5)\)"),
  ["B"],
  p(r"Let \(\vec{a}_1 = (-2, 1, -3)\) and \(\vec{a}_2 = (-1, 2, -2)\)",
    r"Vector normal to plane \(\vec{n} = \vec{a}_1 \times \vec{a}_2\)",
    r"\(\vec{n} = (4, -1, -3)\)",
    r"Plane through \((2, 2, -2)\) and normal to \(\vec{n}\)",
    r"\((x - 2, y - 2, z + 2) \cdot (4, -1, -3) = 0\)",
    r"\(\Rightarrow 4x - y - 3z = 12\)",
    r"\(\Rightarrow \dfrac{x}{3} + \dfrac{y}{-12} + \dfrac{z}{-4} = 1\)",
    r"Intercepts \(\alpha, \beta, \gamma\) are \(3, -12, -4\)",
    r"\(P = \alpha + \beta + \gamma = -13\)",
    r"\(V = \dfrac{1}{6} \times 3 \times 12 \times 4 = 24\)"))

at(30)

q(17, "Vector Algebra",
  p(r"Let S be the set of all \(a \in \mathbb{R}\) for which the angle between the vectors \(\vec{u} = a(\log_e b)\hat{i} - 6\hat{j} + 3\hat{k}\) and \(\vec{v} = (\log_e b)\hat{i} + 2\hat{j} + 2a(\log_e b)\hat{k}\), \((b \gt 1)\) is acute. Then S is equal to"),
  opts(r"\(\left(-\infty, -\dfrac{4}{3}\right)\)", r"\(\phi\)", r"\(\left(-\dfrac{4}{3}, 0\right)\)", r"\(\left(\dfrac{12}{7}, \infty\right)\)"),
  ["B"],
  p(r"\(\vec{u} = a(\log_e b)\hat{i} - 6\hat{j} + 3\hat{k}\)",
    r"\(\vec{v} = (\log_e b)\hat{i} + 2\hat{j} + 2a(\log_e b)\hat{k}\)",
    r"For acute angle \(\vec{u} \cdot \vec{v} \gt 0\)",
    r"\(\Rightarrow a(\log_e b)^2 - 12 + 6a(\log_e b) \gt 0\)",
    r"\(\because b \gt 1\)",
    r"Let \(\log_e b = t \Rightarrow t \gt 0\) as \(b \gt 1\)",
    r"\(at^2 + 6at - 12 \gt 0\) \(\forall\, t \gt 0\)",
    r"\(\Rightarrow a \in \phi\)"))

q(18, "Trigonometric Functions",
  p(r"A horizontal park is in the shape of a triangle OAB with AB = 16. A vertical lamp post OP is erected at the point O such that \(\angle PAO = \angle PBO = 15^\circ\) and \(\angle PCO = 45^\circ\), where C is the midpoint of AB. Then \((OP)^2\) is equal to"),
  opts(r"\(\dfrac{32}{\sqrt{3}}(\sqrt{3} - 1)\)", r"\(\dfrac{32}{\sqrt{3}}(2 - \sqrt{3})\)", r"\(\dfrac{16}{\sqrt{3}}(\sqrt{3} - 1)\)", r"\(\dfrac{16}{\sqrt{3}}(2 - \sqrt{3})\)"),
  ["B"],
  p(img(18, 30, (185, 975, 385, 1220), "vertical lamp post OP standing at O; the triangle OAB lies in the horizontal plane with a right angle marked at O, A above and to the right of O, B below and to the right, and C the midpoint of the dotted side AB"),
    r"\(OP = OA\tan 15^\circ = OB\tan 15^\circ\) \(\ldots\)(i)",
    r"\(OP = OC\tan 45^\circ \Rightarrow OP = OC\) \(\ldots\)(ii)",
    r"\(OA = OB\)",
    r"\(OC^2 + 8^2 = OA^2\)",
    r"\(OP^2 + 64 = OP^2\left(\dfrac{\sqrt{3} + 1}{\sqrt{3} - 1}\right)^2\)",
    r"\(64 = OP^2\left[\dfrac{(\sqrt{3} + 1)^2 - (\sqrt{3} - 1)^2}{(\sqrt{3} - 1)^2}\right]\)",
    r"\(= OP^2\left(\dfrac{4\sqrt{3}}{(\sqrt{3} - 1)^2}\right)\)",
    r"\(OP^2 = \dfrac{64(\sqrt{3} - 1)^2}{4\sqrt{3}} = \dfrac{32}{\sqrt{3}}(2 - \sqrt{3})\)"))

at(31)

q(19, "Probability",
  p(r"Let A and B be two events such that \(P(B \backslash A) = \dfrac{2}{5}\), \(P(A \backslash B) = \dfrac{1}{7}\) and \(P(A \cap B) = \dfrac{1}{9}\). Consider",
    r"(S1) \(P(A' \cup B) = \dfrac{5}{6}\),",
    r"(S2) \(P(A' \cap B') = \dfrac{1}{18}\). Then"),
  opts(r"Both (S1) and (S2) are true", r"Both (S1) and (S2) are false", r"Only (S1) is true", r"Only (S2) is true"),
  ["A"],
  p(r"\(P(A/B) = \dfrac{1}{7} \Rightarrow \dfrac{P(A \cap B)}{P(B)} = \dfrac{1}{7}\)",
    r"\(\Rightarrow P(B) = \dfrac{7}{9}\)",
    r"\(P(B/A) = \dfrac{2}{5} \Rightarrow \dfrac{P(A \cap B)}{P(A)} = \dfrac{2}{5}\)",
    r"\(P(A) = \dfrac{5}{2} \cdot \dfrac{1}{9} = \dfrac{5}{18}\)",
    r"S2 : \(P(A' \cap B') = \dfrac{1}{18}\)",
    r"S2 : and \(P(A' \cup B) = \dfrac{1}{9} + \dfrac{6}{9} + \dfrac{1}{18} = \dfrac{5}{6}\)"),
  note="The question prints P(B\\A) and P(A\\B) with a backslash; the solution reads them as the conditional probabilities P(B/A) and P(A/B).")

q(20, "Sets",
  p(r"Let",
    r"p : Ramesh listens to music.",
    r"q : Ramesh is out of his village",
    r"r : It is Sunday",
    r"s : It is Saturday",
    r"Then the statement \"Ramesh listens to music only if he is in his village and it is Sunday or Saturday\" can be expressed as"),
  opts(r"\(((\sim q) \wedge (r \vee s)) \Rightarrow p\)", r"\((q \wedge (r \vee s)) \Rightarrow p\)",
       r"\(p \Rightarrow (q \wedge (r \vee s))\)", r"\(p \Rightarrow ((\sim q) \wedge (r \vee s))\)"),
  ["D"],
  p(r"p : Ramesh listens to music",
    r"q : Ramesh is out of his village",
    r"r : It is Sunday",
    r"s : It is Saturday",
    r"\(p \to q\) conveys the same \(p\) only if \(q\)",
    r"Statement \"Ramesh listens to music only if he is in his village and it is Sunday or Saturday\"",
    r"\(p \Rightarrow ((\sim q) \wedge (r \vee s))\)"),
  note="The taxonomy has no Mathematical Reasoning chapter, so this question is filed under Sets.")

at(32)

q(21, "Binomial Theorem",
  p(r"Let the coefficients of the middle terms in the expansion of \(\left(\dfrac{1}{\sqrt{6}} + \beta x\right)^4\), \((1 - 3\beta x)^2\) and \(\left(1 - \dfrac{\beta}{2}x\right)^6\), \(\beta \gt 0\), respectively form the first three terms of an A.P. If d is the common difference of this A.P., then \(50 - \dfrac{2d}{\beta^2}\) is equal to ........"),
  [],
  {"value": 57, "tolerance": 0},
  p(r"Coefficients of middle terms of given expansions are",
    r"\({}^4C_2\,\dfrac{1}{6}\beta^2\), \({}^2C_1(-3\beta)\), \({}^6C_3\left(\dfrac{-\beta}{2}\right)^3\) form an A.P.",
    r"\(\therefore 2.2(-3\beta) = \beta^2 - \dfrac{5\beta^3}{2}\)",
    r"\(\Rightarrow -24 = 2\beta - 5\beta^2\)",
    r"\(\Rightarrow 5\beta^2 - 2\beta - 24 = 0\)",
    r"\(\Rightarrow 5\beta^2 - 12\beta + 10\beta - 24 = 0\)",
    r"\(\Rightarrow \beta(5\beta - 12) + 2(5\beta - 12) = 0\)",
    r"\(\beta = \dfrac{12}{5}\)",
    r"\(d = -6\beta - \beta^2\)",
    r"\(\therefore 50 - \dfrac{2d}{\beta^2} = 50 - 2\,\dfrac{(-6\beta - \beta^2)}{\beta^2}\)",
    r"\(= 50 + \dfrac{12}{\beta} + 2 = 57\)"))

q(22, "Permutations and Combinations",
  p(r"A class contains b boys and g girls. If the number of ways of selecting 3 boys and 2 girls from the class is 168, then \(b + 3g\) is equal to ........"),
  [],
  {"value": 17, "tolerance": 0},
  p(r"\({}^bC_3 \cdot {}^gC_2 = 168\)",
    r"\(\Rightarrow \dfrac{b(b - 1)(b - 2)}{6} \cdot \dfrac{g(g - 1)}{2} = 168\)",
    r"\(\Rightarrow b(b - 1)(b - 2)\,g(g - 1) = 2^5 \cdot 3^2 \cdot 7\)",
    r"\(\Rightarrow b(b - 1)(b - 2)\,g(g - 1) = 6 \cdot 7 \cdot 8 \cdot 3 \cdot 2\)",
    r"\(\therefore b = 8\) and \(g = 3\)",
    r"\(\therefore b + 3g = 17\)"))

q(23, "Conic Sections",
  p(r"Let the tangents at points P and Q on the ellipse \(\dfrac{x^2}{2} + \dfrac{y^2}{4} = 1\) meet at the point \(R(\sqrt{2}, 2\sqrt{2} - 2)\). If S is the focus of the ellipse on its negative major axis, then \(SP^2 + SQ^2\) is equal to ........"),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\(E \equiv \dfrac{x^2}{2} + \dfrac{y^2}{4} = 1\)",
    r"\(T \equiv y = mx \pm \sqrt{2m^2 + 4}\)",
    r"passing through \((\sqrt{2}, 2\sqrt{2} - 2)\)",
    r"\(\Rightarrow (2\sqrt{2} - 2 - m\sqrt{2}) = \pm\sqrt{2m^2 + 4}\)",
    r"\(\Rightarrow 2m^2 - 2m\sqrt{2}(2\sqrt{2} - 2) + 4(3 - 2\sqrt{2}) = 2m^2 + 4\)",
    r"\(\Rightarrow -2\sqrt{2}\,m(2\sqrt{2} - 2) = 4 - 12 + 8\sqrt{2}\)",
    r"\(\Rightarrow -4\sqrt{2}\,m(\sqrt{2} - 1) = 8(\sqrt{2} - 1)\)",
    r"\(\Rightarrow m = -\sqrt{2}\) and \(m \to \infty\)",
    r"\(\therefore\) Tangents are \(x = \sqrt{2}\) and \(y = -\sqrt{2}\,x + \sqrt{8}\)",
    r"\(\therefore P(\sqrt{2}, 0)\) and \(Q(1, \sqrt{2})\)",
    r"and \(S = (0, -\sqrt{2})\)",
    r"\(\therefore (PS)^2 + (QS)^2 = 4 + 9 = 13\)"))

at(33)

q(24, "Binomial Theorem",
  p(r"\(1 + \left(2 + {}^{49}C_1 + {}^{49}C_2 + \ldots + {}^{49}C_{49}\right)\left({}^{50}C_2 + {}^{50}C_4 + \ldots + {}^{50}C_{50}\right)\) is equal to \(2^n \cdot m\) where m is odd, then \(n + m\) is equal to ......."),
  [],
  {"value": 99, "tolerance": 0},
  p(r"\(l = 1 + \left(1 + {}^{49}C_0 + {}^{49}C_1 + \ldots + {}^{49}C_{49}\right)\left({}^{50}C_2 + {}^{50}C_4 + \ldots + {}^{50}C_{50}\right)\)",
    r"As \({}^{49}C_0 + {}^{49}C_1 + \ldots + {}^{49}C_{49} = 2^{49}\)",
    r"and \({}^{50}C_0 + {}^{50}C_2 + \ldots + {}^{50}C_{50} = 2^{49}\)",
    r"\(\Rightarrow {}^{50}C_2 + {}^{50}C_4 + \ldots + {}^{50}C_{50} = 2^{49} - 1\)",
    r"\(\therefore l = 1 + (2^{49} + 1)(2^{49} - 1)\)",
    r"\(= 2^{98}\)",
    r"\(\therefore m = 1\) and \(n = 98\)",
    r"\(m + n = 99\)"))

q(25, "Conic Sections",
  p(r"Two tangent lines \(l_1\) and \(l_2\) are drawn from the point (2, 0) to the parabola \(2y^2 = -x\). If the lines \(l_1\) and \(l_2\) are also tangent to the circle \((x - 5)^2 + y^2 = r\), then 17r is equal to .........."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"Given : \(y^2 = \dfrac{-x}{2}\)",
    r"\(T \equiv y = mx - \dfrac{1}{8m}\)",
    r"passing through \((2, 0)\)",
    r"\(\Rightarrow m^2 = \dfrac{1}{16} \Rightarrow m = \pm\dfrac{1}{4}\)",
    r"Tangents are \(y = \dfrac{1}{4}x - \dfrac{1}{2}\), \(y = \dfrac{-x}{4} + \dfrac{1}{2}\)",
    r"\(4y = x - 2\) and \(4y + x = 2\)",
    r"If these are also tangent to circle then \(d_c = r\)",
    r"\(\Rightarrow \left|\dfrac{5 - 2}{\sqrt{17}}\right| = \sqrt{r} \Rightarrow r = \left(\dfrac{3}{\sqrt{17}}\right)^2\)",
    r"\(\Rightarrow 17r = 17 \cdot \dfrac{9}{17} = 9\)"))

at(34)

q(26, "Sequences and Series",
  p(r"If \(\dfrac{6}{3^{12}} + \dfrac{10}{3^{11}} + \dfrac{20}{3^{10}} + \dfrac{40}{3^9} + \ldots + \dfrac{10240}{3} = 2^n \cdot m\), where m is odd, then \(m \cdot n\) is equal to ........"),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\dfrac{1}{3^{12}} + 5\left(\dfrac{2^0}{3^{12}} + \dfrac{2^1}{3^{11}} + \dfrac{2^2}{3^{10}} + \ldots + \dfrac{2^{11}}{3}\right) = 2^n \cdot m\)",
    r"\(\Rightarrow \dfrac{1}{3^{12}} + 5\left(\dfrac{1}{3^{12}}\cdot\dfrac{((6)^{12} - 1)}{(6 - 1)}\right) = 2^n \cdot m\)",
    r"\(\Rightarrow \dfrac{1}{3^{12}} + \dfrac{5}{5}\left(\dfrac{1}{3^{12}} \cdot 2^{12} \cdot 3^{12} - \dfrac{1}{3^{12}}\right) = 2^n \cdot m\)",
    r"\(\Rightarrow \dfrac{1}{3^{12}} + 2^{12} - \dfrac{1}{3^{12}} = 2^n \cdot m\)",
    r"\(\Rightarrow 2^n \cdot m = 2^{12}\)",
    r"\(\Rightarrow m = 1\) and \(n = 12\)",
    r"\(m \cdot n = 12\)"),
  key="Verified on review (printed key: 12)",
  note="The source prints 'm-n', a misprint for 'm.n' (the key 12 and the solution's last line are m . n); the question text is restored to m . n. The sum telescopes to exactly 2^12, so m = 1, n = 12 and m . n = 12.")

q(27, "Trigonometric Functions",
  p(r"Let \(S = \left[-\pi, \dfrac{\pi}{2}\right) - \left[-\dfrac{\pi}{2}, -\dfrac{\pi}{4}, -\dfrac{3\pi}{4}, \dfrac{\pi}{4}\right]\). Then the number of elements in the set \(A = \{\theta \in S : \tan\theta(1 + \sqrt{5}\tan(2\theta)) = \sqrt{5} - \tan(2\theta)\}\) is .........."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Let \(\tan\alpha = \sqrt{5}\)",
    r"\(\therefore \tan\theta = \dfrac{\tan\alpha - \tan 2\theta}{1 + \tan\alpha\tan 2\theta}\)",
    r"\(\therefore \tan\theta = \tan(\alpha - 2\theta)\)",
    r"\(\alpha - 2\theta = n\pi + \theta\)",
    r"\(\Rightarrow 3\theta = \alpha - n\pi\)",
    r"\(\Rightarrow \theta = \dfrac{\alpha}{3} - \dfrac{n\pi}{3}\); \(n \in \mathbb{Z}\)",
    r"If \(\theta \in [-\pi, \pi/2)\) then",
    r"\(n = 0, 1, 2, 3, 4\) are acceptable",
    r"\(\therefore\) 5 solutions."),
  note="In the working, n = 0, 1, 2, 3, 4 does not exactly fit the interval (n = 4 gives a value below -pi, and n = -1 gives an admissible value), but there are five solutions either way, matching the key.")

q(28, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z = a + ib\), \(b \ne 0\) be complex numbers satisfying \(z^2 = \bar{z} \cdot 2^{1 - |z|}\). Then the least value of \(n \in \mathbb{N}\), such that \(z^n = (z + 1)^n\), is equal to ........."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\because z^2 = \bar{z} \cdot 2^{1 - |z|}\) \(\ldots\)(1)",
    r"\(\Rightarrow |z|^2 = |\bar{z}| \cdot 2^{1 - |z|}\)",
    r"\(\Rightarrow |z| = 2^{1 - |z|}\), \(\because b \ne 0 \Rightarrow |z| \ne 0\)",
    r"\(\therefore |z| = 1\) \(\ldots\)(2)",
    r"\(\because z = a + ib\) then equation (1), equation (2), equation (3) we get :",
    r"\(a^2 - b^2 + i2ab = (a - ib)2^0\)",
    r"\(\therefore a^2 - b^2 = a\) and \(2ab = -b\)",
    r"\(\therefore a = -\dfrac{1}{2}\) and \(b = \pm\dfrac{\sqrt{3}}{2}\)",
    r"\(\therefore z = -\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i\) or \(z = -\dfrac{1}{2} - \dfrac{\sqrt{3}}{2}i\)",
    r"\(z^n = (z + 1)^n \Rightarrow \left(\dfrac{z + 1}{z}\right)^n = 1\)",
    r"\(\left(1 + \dfrac{1}{z}\right)^n = 1\)",
    r"\(\left(\dfrac{1 + \sqrt{3}i}{z}\right)^n = 1\), then minimum value of n is 6."),
  note="The solution refers to an equation (3) that is not printed, and its last line (1 + root 3 i)/z does not equal 1 + 1/z as written (z + 1 is 1/2 + (root 3 / 2) i); the answer 6 is still correct.")

at(35)

q(29, "Probability",
  p(r"A bag contains 4 white and 6 black balls. Three balls are drawn at random from the bag. Let X be the number of white balls, among the drawn balls. If \(\sigma^2\) is the variance of X, then \(100\sigma^2\) is equal to ........."),
  [],
  {"value": 56, "tolerance": 0},
  p(r"X = Number of white balls drawn",
    r"\(P(X = 0) = \dfrac{{}^6C_3}{{}^{10}C_3} = \dfrac{1}{6}\)",
    r"\(P(X = 1) = \dfrac{{}^6C_2 \times {}^4C_1}{{}^{10}C_3} = \dfrac{1}{2}\)",
    r"\(P(X = 2) = \dfrac{{}^6C_1 \times {}^4C_2}{{}^{10}C_3} = \dfrac{3}{10}\)",
    r"and \(P(X = 3) = \dfrac{{}^6C_0 \times {}^4C_3}{{}^{10}C_3} = \dfrac{1}{30}\)",
    r"Variance \(= \sigma^2 = \sum P_iX_i^2 - \left(\sum P_iX_i\right)^2\)",
    r"\(\sigma^2 = \dfrac{1}{2} + \dfrac{12}{10} + \dfrac{3}{10} - \left(\dfrac{1}{2} + \dfrac{6}{10} + \dfrac{1}{10}\right)^2\)",
    r"\(= \dfrac{56}{100}\)",
    r"\(100\sigma^2 = 56\)"))

at(36)

q(30, "Integrals",
  p(r"The value of the integral \(\displaystyle\int_0^{\pi/2} 60 \cdot \dfrac{\sin 6x}{\sin x}\,dx\) is equal to .........."),
  [],
  {"value": 104, "tolerance": 0},
  p(r"\(I = \displaystyle\int_0^{\pi/2} 60 \cdot \dfrac{\sin 6x}{\sin x}\,dx\)",
    r"\(= 60 \cdot 2\displaystyle\int_0^{\pi/2} (3 - 4\sin^2 x)(4\cos^2 x - 3)\cos x\,dx\)",
    r"\(= 120\displaystyle\int_0^{\pi/2} (3 - 4\sin^2 x)(1 - 4\sin^2 x)\cos x\,dx\)",
    r"Let \(\sin x = t \Rightarrow \cos x\,dx = dt\)",
    r"\(= 120\displaystyle\int_0^1 (3 - 4t^2)(1 - 4t^2)\,dt\)",
    r"\(= 120\displaystyle\int_0^1 (3 - 16t^2 + 16t^4)\,dt\)",
    r"\(= 120\left[3t - \dfrac{16t^3}{3} + \dfrac{16t^5}{5}\right]_0^1\)",
    r"\(= 104\)"))

paper.save()
