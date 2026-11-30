"""24 Jan 2023 Shift 1, Maths (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-24-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(x^3\,dy + (xy - 1)\,dx = 0\), \(x \gt 0\), \(y\left(\frac{1}{2}\right) = 3 - e\). Then \(y(1)\) is equal to ."),
  opts(r"\(2 - e\)", r"\(e\)", "1", "3"),
  ["C"],
  p(r"\(x^3\,dy + (xy - 1)\,dx = 0\), \(y\left(\frac{1}{2}\right) = 3 - e\)",
    r"\(\frac{dy}{dx} = \frac{1 - xy}{x^3}\)",
    r"\(\frac{dy}{dx} + \frac{1}{x^2}\,y = \frac{1}{x^3}\)",
    r"I.F. \(= e^{\int \frac{1}{x^2}dx} = e^{-\frac{1}{x}}\)",
    r"\(y \cdot e^{-\frac{1}{x}} = \int \frac{1}{x^3}\,e^{-\frac{1}{x}}dx + C\), put \(-\frac{1}{x} = t\), \(\frac{1}{x^2}dx = dt\)",
    r"\(= \int -t\,e^t\,dt\)",
    r"\(= -\left(e^t(t - 1)\right) + C\)",
    r"\(y\,e^{-\frac{1}{x}} = -e^{-\frac{1}{x}}\left(\frac{-1}{x} - 1\right) + C\)",
    r"\(y = 1 + \frac{1}{x} + C e^{\frac{1}{x}}\)",
    r"\(3 - e = 1 + 2 + C \cdot e^2\)",
    r"\(C = -\frac{1}{e}\)",
    r"\(y = 1 + \frac{1}{x} - \frac{1}{e} \cdot e^{\frac{1}{x}}\)",
    r"\(y(1) = 1 + 1 - \frac{1}{e} \cdot e = 1\)"))

q(62, "Application of Integrals",
  p(r"The area enclosed by the curves \(y^2 + 4x = 4\) and \(y - 2x = 2\) is:"),
  opts(r"\(\frac{23}{3}\)", r"\(\frac{22}{3}\)", "9", r"\(\frac{25}{3}\)"),
  ["C"],
  p(img(62, 2, (160, 1195, 420, 1400), "Parabola y^2 + 4x = 4 and the line y - 2x = 2 meeting at (-3, -4) and (0, 2), with the parabola crossing the axes at (-1, 0), (1, 0), (0, 2) and (0, -2)"),
    r"Required area \(= \int_{-3}^{0} \sqrt{4 - 4x}\,dx - \frac{1}{2}(2)(4) + \frac{1}{2}(1)(2) + 2\int_{0}^{1} \sqrt{4 - 4x}\,dx\)",
    r"\(= 2\int_{-3}^{0} \sqrt{1 - x}\,dx + 4\int_{0}^{1} \sqrt{1 - x}\,dx - 3\)",
    r"\(= -2 \times \frac{2}{3}\left[(1 - x)^{3/2}\right]_{-3}^{0} - 4\,\frac{2}{3}\left[(1 - x)^{3/2}\right]_{0}^{1} - 3\)",
    r"\(= -\frac{4}{3}(1 - 8) - \frac{8}{3}(0 - 1) - 3\)",
    r"\(= \frac{28}{3} + \frac{8}{3} - 3 = 9\)"))

at(3)

q(63, "Probability",
  p(r"Let \(\Omega\) be the sample space and \(A \subseteq \Omega\) be an event.",
    r"Given below are two statements:",
    r"(S1) : If \(P(A) = 0\), then \(A = \emptyset\)",
    r"(S2) : If \(P(A) = 1\), then \(A = \Omega\)"),
  opts(r"both (S1) and (S2) are true", r"only (S1) is true", r"only (S2) is true", r"both (S1) and (S2) are false"),
  ["A"],
  p(r"both (S1) and (S2) are true"),
  status="NEEDS_REVIEW",
  note="Check NTA's final key. For a general sample space both statements are false (an event of probability 0 need not be empty, e.g. a single point of a continuous space, or an outcome given probability 0), which is option (4); with the classical definition on a finite space of equally likely outcomes both are true, option (1), as the source keys it. Printed option (1) kept until checked.")

q(64, "Binomial Theorem",
  p(r"The value of \(\sum_{r=0}^{22} {}^{22}C_r\,{}^{23}C_r\) is"),
  opts(r"\({}^{45}C_{24}\)", r"\({}^{45}C_{23}\)", r"\({}^{44}C_{23}\)", r"\({}^{44}C_{22}\)"),
  ["B"],
  p(r"\(\sum_{r=0}^{22} {}^{22}C_{22-r}\,{}^{23}C_r\)",
    r"\(= {}^{22+23}C_{22} = {}^{45}C_{22} = {}^{45}C_{23}\)"))

q(65, "Determinants",
  p(r"Let \(\alpha\) be a root of the equation \((a - c)x^2 + (b - a)x + (c - b) = 0\) where a, b, c are distinct real numbers such that the matrix \(\begin{vmatrix} \alpha^2 & \alpha & 1 \\ 1 & 1 & 1 \\ a & b & c \end{vmatrix}\) is singular. Then, the value of \(\frac{(a - c)^2}{(b - a)(c - b)} + \frac{(b - a)^2}{(a - c)(c - b)} + \frac{(c - b)^2}{(a - c)(b - a)}\) is"),
  opts("6", "3", "9", "12"),
  ["B"],
  p(r"\(\alpha\) is a root of the given quadratic equation",
    r"\((a - c)\alpha^2 + (b - a)\alpha + (c - b) = 0\) ......(1)",
    r"and the matrix \(\begin{vmatrix} \alpha^2 & \alpha & 1 \\ 1 & 1 & 1 \\ a & b & c \end{vmatrix}\) is singular, so",
    r"\(\Rightarrow \alpha^2(c - b) + \alpha(a - c) + (b - a) = 0\) .......(2)",
    r"both equations (1) and (2) are identical",
    r"\(\frac{a - c}{c - b} = \frac{b - a}{a - c} = \frac{c - b}{b - a}\)",
    r"\(\frac{(a - c)^2}{(c - b)(b - a)} = 1\) ........(3)",
    r"\(\frac{(b - a)^2}{(a - c)(c - b)} = 1\) ..........(4)",
    r"\(\frac{(c - b)^2}{(a - c)(b - a)} = 1\) ..........(5)",
    r"by adding equations (3), (4) and (5) we get \(\frac{(a - c)^2}{(b - a)(c - b)} + \frac{(b - a)^2}{(a - c)(c - b)} + \frac{(c - b)^2}{(a - c)(b - a)} = 3\)"))

at(4)

q(66, "Limits and Derivatives",
  p(r"\(\lim_{t \to 0}\left(1^{\frac{1}{\sin^2 t}} + 2^{\frac{1}{\sin^2 t}} + \ldots + n^{\frac{1}{\sin^2 t}}\right)^{\sin^2 t}\) is equal to"),
  opts(r"\(n^2\)", r"\(n^2 + n\)", r"\(n\)", r"\(\frac{n(n + 1)}{2}\)"),
  ["C"],
  p(r"\(\lim_{t \to 0}\left(n^{\frac{1}{\sin^2 t}}\right)^{\sin^2 t}\left[1 + \left(\frac{1}{n}\right)^{\operatorname{cosec}^2 t} + \left(\frac{2}{n}\right)^{\operatorname{cosec}^2 t} + \ldots + \left(\frac{n - 1}{n}\right)^{\operatorname{cosec}^2 t}\right]^{\sin^2 t}\)",
    r"as \(0 \lt \frac{1}{n} \lt 1\), so \(\left(\frac{1}{n}\right)^{\infty} = 0\)",
    r"So, \(n\,[1 + 0]^0 = n\)"))

q(67, "Three Dimensional Geometry",
  p(r"The distance of the point \((-1, 9, -16)\) from the plane \(2x + 3y - z = 5\) measured parallel to the line \(\frac{x + 4}{3} = \frac{2 - y}{4} = \frac{z - 3}{12}\) is"),
  opts(r"\(20\sqrt{2}\)", "31", r"\(13\sqrt{2}\)", "26"),
  ["D"],
  p(r"We find the equation of the line which is parallel to the line \(\frac{x + 4}{3} = \frac{2 - y}{4} = \frac{z - 3}{12}\) and passes through the point \((-1, 9, -16)\).",
    r"So the line is \(\frac{x + 1}{3} = \frac{y - 9}{-4} = \frac{z + 16}{12} = r\)",
    r"\(x = 3r - 1\)",
    r"\(y = 9 - 4r\)",
    r"\(z = 12r - 16\)",
    r"The above point lies on the plane.",
    r"So, \(2(3r - 1) + 3(9 - 4r) - (12r - 16) = 5\)",
    r"\(\Rightarrow -18r + 41 = 5\)",
    r"\(\Rightarrow 18r = 36\)",
    r"\(r = 2\)",
    r"So the point is \((5, 1, 8)\)",
    r"distance \(= \sqrt{6^2 + (8)^2 + 24^2}\)",
    r"\(= \sqrt{36 + 64 + 576} = 26\)"))

at(5)

q(68, "Determinants",
  p(r"Let N denote the number that turns up when a fair die is rolled. If the probability that the system of equations",
    r"\(x + y + z = 1\)",
    r"\(2x + Ny + 2z = 2\)",
    r"\(3x + 3y + Nz = 3\)",
    r"has unique solution is \(\frac{k}{6}\), then the sum of value of k and all possible values of N is"),
  opts("18", "19", "20", "21"),
  ["C"],
  p(r"\(N = \lbrace 1, 2, 3, 4, 5, 6\rbrace\)",
    r"\(\Delta \ne 0\) for unique solution",
    r"\(\begin{vmatrix} 1 & 1 & 1 \\ 2 & N & 2 \\ 3 & 3 & N \end{vmatrix} \ne 0\)",
    r"\(1(N^2 - 6) - 1(2N - 6) + 1(6 - 3N) \ne 0\)",
    r"\(N^2 - 5N + 6 \ne 0\)",
    r"\(N \ne 2, 3\)",
    r"So, we take only \(N = \lbrace 1, 4, 5, 6\rbrace\)",
    r"Probability \(= \frac{4}{6}\)",
    r"\(K = 4\)",
    r"required ans is \((1 + 4 + 5 + 6) + 4 = 20\)"))

q(69, "Continuity and Differentiability",
  p(r"Let \(f(x) = \begin{cases} x^2 \sin\left(\frac{1}{x}\right), & x \ne 0 \\ 0, & x = 0 \end{cases}\)",
    r"then at \(x = 0\)"),
  opts(r"f is continuous but not differentiable", r"f is continuous but f′ is not continuous", r"f′ is continuous but not differentiable", r"f and f′ both are continuous"),
  ["B"],
  p(r"at \(x = 0\)",
    r"LHD \(= \lim_{h \to 0^+} \frac{f(0 - h) - f(0)}{-h} = \lim_{h \to 0^+} \frac{-h^2 \sin(1/h)}{-h} = \lim_{h \to 0} \frac{\sin(1/h)}{(1/h)} = 0\)",
    r"RHD \(= \lim_{h \to 0^+} \frac{f(0 + h) - f(0)}{h} = \lim_{h \to 0^+} \frac{h^2 \sin(1/h)}{h} = \lim_{h \to 0^+} \frac{\sin(1/h)}{1/h} = 0\)",
    r"\(\Rightarrow f(x)\) is continuous and differentiable at \(x = 0\)",
    r"Now \(f'(x) = \begin{cases} 2x \sin(1/x) - \cos(1/x), & x \ne 0 \\ 0, & x = 0 \end{cases}\)",
    r"clearly \(f'(x)\) is discontinuous at \(x = 0\)"))

at(6)

q(70, "Vector Algebra",
  p(r"Let PQR be a triangle. The point A, B and C are on the sides QR, RP and PQ respectively such that \(\frac{QA}{AR} = \frac{RB}{BP} = \frac{PC}{CQ} = \frac{1}{2}\). Then \(\frac{\text{Area}(\triangle PQR)}{\text{Area}(\triangle ABC)}\) is equal to"),
  opts("4", "3", "2", r"\(\frac{5}{2}\)"),
  ["B"],
  p(img(70, 6, (165, 345, 455, 575), "Triangle PQR with P at the origin, Q = a, R = b; C on PQ with PC = 1 and CQ = 2, A on QR with QA = 1 and AR = 2, B on RP with RB = 1 and BP = 2"),
    r"Let the position vectors of P, Q, R be \(\vec{0}, \vec{a}\) and \(\vec{b}\) respectively",
    r"\(\Rightarrow\) P.V of C \(= \frac{\vec{a}}{3}\), P.V of A \(= \frac{2\vec{a} + \vec{b}}{3}\) and P.V of B \(= \frac{2\vec{b}}{3}\)",
    r"\(\therefore \overrightarrow{CA} = \frac{\vec{a} + \vec{b}}{3}\) and \(\overrightarrow{AB} = \frac{\vec{b} - 2\vec{a}}{3}\)",
    r"\(\triangle PQR = \frac{1}{2}\left|\overrightarrow{PQ} \times \overrightarrow{PR}\right| = \frac{1}{2}\left|\vec{a} \times \vec{b}\right|\)",
    r"\(\triangle ABC = \frac{1}{2}\left|\overrightarrow{CA} \times \overrightarrow{AB}\right| = \frac{1}{2}\left|\frac{(\vec{a} + \vec{b})}{3} \times \frac{(\vec{b} - 2\vec{a})}{3}\right| = \frac{1}{2}\left|\frac{\vec{a} \times \vec{b}}{3}\right|\)",
    r"\(= \frac{\triangle PQR}{\triangle ABC} = 3\)"))

q(71, "Sequences and Series",
  p(r"For the positive integers \(p, q, r, x^{pq^2} = y^{qr} = z^{p^2 r}\) and \(r = pq + 1\) such that \(3, 3\log_y x, 3\log_z y, 7\log_x z\) are in A.P with common difference \(\frac{1}{2}\). The \(r - p - q\) is equal to"),
  opts("6", "2", "12", r"\(-6\)"),
  ["B"],
  p(r"Here",
    r"\(\frac{3\log x}{\log y} - 3 = \frac{1}{2} \Rightarrow \frac{\log x}{\log y} = \frac{7}{6}\) ........(1)",
    r"\(\Rightarrow \frac{3\log y}{\log z} - \frac{3\log x}{\log y} = \frac{1}{2} \Rightarrow \frac{\log y}{\log z} = \frac{4}{3}\) ........(2)",
    r"\(\Rightarrow \frac{7\log z}{\log x} - \frac{3\log y}{\log z} = \frac{1}{2} \Rightarrow \frac{\log z}{\log x} = \frac{9}{14}\) ........(3)",
    r"Now by \(x^{pq^2} = y^{qr} = z^{p^2 r}\)",
    r"\(pq^2 \log x = qr \log y = p^2 r \log z\) ......(4)",
    r"by equation (1), (2), (3) and (4)",
    r"\(\frac{\log x}{\log y} = \frac{r}{pq} = \frac{7}{6}\) ......(5)",
    r"\(\frac{\log y}{\log z} = \frac{p^2}{q} = \frac{4}{3}\) ......(6)",
    r"\(\frac{\log z}{\log x} = \frac{q^2}{pr} = \frac{9}{14}\) ......(7)",
    r"\(r = pq + 1\) (given) .......(8)",
    r"By solving equation (5), (6), (7) and (8) we get",
    r"\(r = 7\), \(p = 2\) and \(q = 3\)",
    r"So, \(r - p - q = 7 - 2 - 3 = 2\)"))

at(7)

q(72, "Inverse Trigonometric Functions",
  p(r"\(\tan^{-1}\left(\frac{1 + \sqrt{3}}{3 + \sqrt{3}}\right) + \sec^{-1}\left(\sqrt{\frac{8 + 4\sqrt{3}}{6 + 3\sqrt{3}}}\right)\) is equal to:"),
  opts(r"\(\frac{\pi}{2}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{3}\)"),
  ["D"],
  p(r"\(E = \tan^{-1}\left(\frac{1 + \sqrt{3}}{\sqrt{3}(\sqrt{3} + 1)}\right) + \sec^{-1}\left(\frac{16 + 8\sqrt{3}}{12 + 6\sqrt{3}}\right)^{1/2}\)",
    r"\(\because \frac{16 + 8\sqrt{3}}{12 + 6\sqrt{3}} = \frac{4(\sqrt{3} + 1)^2}{(3 + \sqrt{3})^2}\)",
    r"\(\therefore \left(\frac{16 + 8\sqrt{3}}{12 + 6\sqrt{3}}\right)^{1/2} = \frac{2(\sqrt{3} + 1)}{3 + \sqrt{3}} = \frac{2}{\sqrt{3}}\)",
    r"\(E = \tan^{-1}\left(\frac{1}{\sqrt{3}}\right) + \sec^{-1}\left(\frac{2}{\sqrt{3}}\right) = \tan^{-1}\left(\frac{1}{\sqrt{3}}\right) + \cos^{-1}\left(\frac{\sqrt{3}}{2}\right)\)",
    r"\(E = \tan^{-1}\left(\frac{1}{\sqrt{3}}\right) + \cos^{-1}\left(\frac{\sqrt{3}}{2}\right)\)",
    r"\(= \frac{\pi}{6} + \frac{\pi}{6} = \frac{\pi}{3}\)"))

at(8)

q(73, "Complex Numbers and Quadratic Equations",
  p(r"The equation \(x^2 - 4x + [x] + 3 = x[x]\), where \([x]\) denotes the greatest integer function, has:"),
  opts(r"no solution", r"exactly two solutions in \((-\infty, \infty)\)", r"a unique solution in \((-\infty, 1)\)", r"a unique solution in \((-\infty, \infty)\)"),
  ["D"],
  p(r"\(x^2 - x[x] - 4x + [x] + 3 = 0\)",
    r"\(x^2 - x[x] - (x - [x]) - 3(x - 1) = 0\)",
    r"\(x(x - [x]) - 1(x - [x]) - 3(x - 1) = 0\)",
    r"\((x - 1)(x - [x]) - 3(x - 1) = 0\)",
    r"\((x - 1)(x - [x] - 3) = 0\)",
    r"\(\Rightarrow x = 1\) as \(\lbrace x\rbrace \ne 3\)"))

q(74, "Complex Numbers and Quadratic Equations",
  p(r"Let \(p, q \in \mathbb{R}\) and \((1 - \sqrt{3}i)^{200} = 2^{199}(p + iq)\), \(i = \sqrt{-1}\) then \(p + q + q^2\) and \(p - q + q^2\) are roots of the equation"),
  opts(r"\(x^2 - 4x + 1 = 0\)", r"\(x^2 + 4x + 1 = 0\)", r"\(x^2 - 4x - 1 = 0\)", r"\(x^2 + 4x - 1 = 0\)"),
  ["A"],
  p(r"\(2^{200}\left(\cos\frac{\pi}{3} - i\sin\frac{\pi}{3}\right)^{200} = 2^{200}\left(\cos\frac{200\pi}{3} - i\sin\frac{200\pi}{3}\right)\)",
    r"\(= 2^{200}\left(\cos\frac{2\pi}{3} - i\sin\frac{2\pi}{3}\right)\)",
    r"\(= 2^{200}\left(-\frac{1}{2} - \frac{\sqrt{3}i}{2}\right)\)",
    r"\(= 2^{199}\left(-1 - \sqrt{3}i\right) \Rightarrow p = -1,\ q = -\sqrt{3}\)",
    r"roots are \((p - q + q^2,\ p + q + q^2) = \left(2 + \sqrt{3},\ 2 - \sqrt{3}\right)\)",
    r"equation is \(x^2 - 4x + 1 = 0\)"))

q(75, "Matrices",
  p(r"If A and B are two non-zero \(n \times n\) matrices such that \(A^2 + B = A^2 B\), then"),
  opts(r"\(A^2 = I\) or \(B = I\)", r"\(A^2 B = BA^2\)", r"\(AB = I\)", r"\(A^2 B = I\)"),
  ["B"],
  p(r"\(A^2 + B = A^2 B\)",
    r"\(A^2 - A^2 B + B = 0\)",
    r"\(A^2(I - B) + B - I = -I\)",
    r"\(A^2(I - B) - (I - B) = -I\)",
    r"\((A^2 - I)(B - I) = I = (B - I)(A^2 - I)\)",
    r"\(A^2 B - B - A^2 + I = BA^2 - B - A^2 + I\)",
    r"\(A^2 B = BA^2\)"))

at(9)

q(76, "Conic Sections",
  p(r"Let a tangent to the curve \(y^2 = 24x\) meet the curve \(xy = 2\) at points A and B. Then the mid points of such line segments AB lie on a parabola with the"),
  opts(r"length of latus rectum \(\frac{3}{2}\)", r"length of latus rectum 2", r"directrix \(4x = 3\)", r"directrix \(4x = -3\)"),
  ["C"],
  p(img(76, 9, (170, 400, 450, 630), "The parabola y^2 = 24x and the curve xy = 2, with a tangent to the parabola meeting xy = 2 at A and B"),
    r"\(y^2 = 24x\) ..................... (1)",
    r"\(xy = 2\) ..................... (2)",
    r"let mid-point of chord AB of \(xy = 2\) be \(M(x_1, y_1)\)",
    r"\(\therefore\) equation of AB be \(T = S_1\)",
    r"\(\frac{x(y_1) + y(x_1)}{2} - 2 = x_1 y_1 - 2\)",
    r"\(\Rightarrow x(y_1) + y(x_1) = 2x_1 y_1 \Rightarrow y(x_1) = -x(y_1) + 2x_1 y_1\)",
    r"\(\Rightarrow y = x\left(\frac{-y_1}{x_1}\right) + 2y_1\) \(\ldots\)(3)",
    r"\(\because\) (3) is tangent to (1)",
    r"\(\therefore c = \frac{a}{m} \Rightarrow 2y_1 = -\frac{6x_1}{y_1}\)",
    r"\(\therefore y_1^2 = -3x_1\)",
    r"\(\therefore\) locus of mid-point \(M(x_1, y_1)\) is",
    r"\(y^2 = -3x\)",
    r"length of latus rectum \(= 3\)",
    r"Directrix \(\Rightarrow x = a\)",
    r"\(x = \frac{3}{4} \Rightarrow 4x = 3\)"))

at(10)

q(77, "Three Dimensional Geometry",
  p(r"The distance of the point \((7, -3, -4)\) from the plane passing through the points \((2, -3, 1)\), \((-1, 1, -2)\) and \((3, -4, 2)\) is"),
  opts(r"\(5\sqrt{2}\)", r"\(4\sqrt{2}\)", "4", "5"),
  ["A"],
  p(r"Let \(P(2, -3, 1)\), \(Q(-1, 1, -2)\) and \(R(3, -4, 2)\).",
    r"\(\vec{n} = \overrightarrow{QP} \times \overrightarrow{QR} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & -4 & 3 \\ 4 & -5 & 4 \end{vmatrix}\)",
    r"\(= \hat{i}(-16 + 15) - \hat{j}(12 - 12) + \hat{k}(-15 + 16)\)",
    r"\(= -\hat{i} + 0\hat{j} + \hat{k}\)",
    r"So equation of plane",
    r"\(-1(x + 1) - 0(y - 1) + 1(z + 2) = 0\)",
    r"\(-x + z + 1 = 0\)",
    r"\(\therefore\) distance \(= \frac{|-7 - 4 + 1|}{\sqrt{2}} = \frac{10}{\sqrt{2}} = 5\sqrt{2}\)"))

q(78, "Sets",
  p(r"The compound statement \((\sim(P \wedge Q)) \vee ((\sim P) \wedge Q) \Rightarrow ((\sim P) \wedge (\sim Q))\) is equivalent to"),
  opts(r"\(((\sim P) \vee Q) \wedge ((\sim Q) \vee P)\)", r"\((\sim Q) \vee P\)", r"\(((\sim P) \vee Q) \wedge (\sim Q)\)", r"\((\sim P) \vee Q\)"),
  ["A"],
  p(r"\((\sim(P \wedge Q)) \vee ((\sim P) \wedge Q) \Rightarrow ((\sim P) \wedge (\sim Q))\)",
    r"\((\sim P \vee \sim Q) \vee (\sim P \wedge Q) \Rightarrow ((\sim P) \wedge (\sim Q))\)",
    r"\([(\sim P \vee \sim Q) \vee (\sim P)] \wedge [(\sim P \vee \sim Q) \vee Q] \Rightarrow ((\sim P) \wedge (\sim Q))\)",
    r"\((\sim P \vee \sim P) \vee (\sim Q \vee \sim P) \Rightarrow ((\sim P) \wedge (\sim Q))\)",
    r"\(\sim P \vee \sim Q \vee \sim P \Rightarrow ((\sim P) \wedge (\sim Q))\) \([\because a \Rightarrow b = \sim a \vee b]\)",
    r"\(\sim(\sim P \vee \sim Q) \vee ((\sim P) \wedge (\sim Q))\)",
    r"\((P \wedge Q) \vee (\sim P \wedge \sim Q)\)",
    r"\([(P \wedge Q) \vee \sim P] \wedge [(P \wedge Q) \vee \sim Q]\)",
    r"\([(P \vee \sim P) \wedge (Q \vee \sim P)] \wedge [(P \vee \sim Q) \wedge (Q \vee \sim Q)]\)",
    r"\((Q \vee \sim P) \wedge (P \vee \sim Q)\)",
    r"\(((\sim P) \vee Q) \wedge ((\sim Q) \vee P)\) Ans."),
  note="Fourth and fifth lines of the printed working do not follow from the line before them; the final equivalence (P and Q equivalent) is correct.")

at(11)

q(79, "Relations and Functions",
  p(r"The relation \(R = \lbrace(a, b) : \gcd(a, b) = 1;\ 2a \ne b;\ a, b \in \mathbb{Z}\rbrace\) is:"),
  opts(r"reflexive but not symmetric", r"transitive but not reflexive", r"symmetric but not transitive", r"neither symmetric nor transitive"),
  ["D"],
  p(r"(1) Reflexive",
    r"Let \(a \in \mathbb{Z}\)",
    r"\(aRa \Rightarrow \gcd(a, a) = a\)",
    r"\(\Rightarrow\) R is not reflexive",
    r"(2) Let \(a, b \in \mathbb{Z}\) and \(aRb\)",
    r"So, \(aRb \Rightarrow \gcd(a, b) = 1\)",
    r"But \(2 \cdot 2 \ne 1\) and \(\gcd(2, 1) = 1\), so \((2, 1) \in R\), while \(2 \cdot 1 = 2\), so \((1, 2) \notin R\) \(\Rightarrow\) R is not symmetric",
    r"(3) \((2, 3) \in R\) and \((3, 2) \in R\), but \(\gcd(2, 2) = 2\), so \((2, 2) \notin R\) \(\Rightarrow\) R is not transitive",
    "Hence R is neither symmetric nor transitive."),
  key="Verified on review (Resonance's key: option 3)",
  note="The source's working ignores the condition 2a ≠ b: (2, 1) is in R but (1, 2) is not, so R is not symmetric, and (2, 3), (3, 2) in R with (2, 2) not in R shows it is not transitive. Answer option (4); the symmetry step of the solution is corrected and the transitivity check added.")

q(80, "Vector Algebra",
  p(r"Let \(\vec{u} = \hat{i} - \hat{j} - 2\hat{k}\), \(\vec{v} = 2\hat{i} + \hat{j} - \hat{k}\), \(\vec{v} \cdot \vec{w} = 2\) and \(\vec{v} \times \vec{w} = \vec{u} + \lambda\vec{v}\). Then \(\vec{u} \cdot \vec{w}\) is equal to"),
  opts("1", "2", r"\(\frac{3}{2}\)", r"\(-\frac{2}{3}\)"),
  ["A"],
  p(r"Given \(\vec{v} \times \vec{w} = \vec{u} + \lambda\vec{v}\)",
    r"\((\vec{v} \times \vec{w}) \cdot \vec{v} = \vec{u} \cdot \vec{v} + \lambda\vec{v} \cdot \vec{v}\)",
    r"\(0 = \vec{u} \cdot \vec{v} + \lambda|\vec{v}|^2\)",
    r"\(\lambda = -\left(\frac{\vec{u} \cdot \vec{v}}{|\vec{v}|^2}\right) = -\left(\frac{2 - 1 + 2}{6}\right) = -\frac{1}{2}\)",
    r"Now, \((\vec{v} \times \vec{w}) \cdot \vec{w} = \vec{u} \cdot \vec{w} + \lambda\vec{v} \cdot \vec{w}\)",
    r"\(\Rightarrow 0 = \vec{u} \cdot \vec{w} + 2\lambda \Rightarrow \vec{u} \cdot \vec{w} = -2\lambda\)",
    r"\(\Rightarrow \vec{u} \cdot \vec{w} = -2\left(-\frac{1}{2}\right) = 1\)"),
  key="Verified on review (Resonance's key: option 3)",
  note="The source keys option (3) but its own working, which is correct, gives u·w = -2λ = 1 with λ = -1/2: option (1).")

q(81, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\lambda \in \mathbb{R}\) and let the equation E be \(|x|^2 - 2|x| + |\lambda - 3| = 0\). Then the largest element in the set \(S = \lbrace x + \lambda : x \text{ is an integer solution of E}\rbrace\) is"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(|x| = \frac{2 \pm \sqrt{4 - 4|\lambda - 3|}}{2 \times 1}\)",
    r"\(|x| = 1 \pm \sqrt{1 - |\lambda - 3|}\)",
    r"\(1 - |\lambda - 3| \ge 0\)",
    r"\(|\lambda - 3| \le 1\)",
    r"\(-1 \le \lambda - 3 \le 1\)",
    r"\(2 \le \lambda \le 4\)",
    r"here x is an integer so, possible value of \(\lambda = 2, 3, 4\)",
    r"for \(\lambda = 3 \Rightarrow |x| = 2, 0 \Rightarrow x = \pm 2, 0\)",
    r"\(\lambda = 2 \Rightarrow |x| = 1, \Rightarrow x = \pm 1\)",
    r"\(\lambda = 4 \Rightarrow |x| = 1, \Rightarrow x = \pm 1\)",
    r"So, \(S = \lbrace 5, 1, 3\rbrace\)",
    r"hence largest element of S is 5"))

at(12)

q(82, "Permutations and Combinations",
  p(r"A boy needs to select five courses from 12 available courses, out of which 5 courses are language course. If he can choose at most 2 language courses, then the number of ways he can choose five courses is"),
  [],
  {"value": 546, "tolerance": 0},
  p(r"Required number of ways to select \(= {}^7C_5 \cdot {}^5C_0 + {}^7C_4 \cdot {}^5C_1 + {}^7C_3 \cdot {}^5C_2\)",
    r"\(= 21 + 175 + 350\)",
    r"\(= 546\)"))

q(83, "Integrals",
  p(r"The value of \(\frac{8}{\pi}\int_0^{\pi/2} \frac{(\cos x)^{2023}}{(\sin x)^{2023} + (\cos x)^{2023}}\,dx\) is"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(I = \frac{8}{\pi}\int_0^{\pi/2} \frac{(\cos x)^{2023}}{(\cos x)^{2023} + (\sin x)^{2023}}\,dx\) ......(i)",
    r"Applying \(\int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx\), we get",
    r"\(I = \frac{8}{\pi}\int_0^{\pi/2} \frac{(\sin x)^{2023}}{(\sin x)^{2023} + (\cos x)^{2023}}\,dx\) .......(ii)",
    r"add (i) and (ii), we get",
    r"\(2I = \frac{8}{\pi}\int_0^{\pi/2} (1)\,dx = \frac{8}{\pi}\left(\frac{\pi}{2}\right)\)",
    r"\(\therefore I = 2\)"))

at(13)

q(84, "Three Dimensional Geometry",
  p(r"The shortest distance between the lines \(\frac{x - 2}{3} = \frac{y + 1}{2} = \frac{z - 6}{2}\) and \(\frac{x - 6}{3} = \frac{1 - y}{2} = \frac{z + 8}{0}\) is equal to"),
  [],
  {"value": 14, "tolerance": 0},
  p(r"Line \(L_1\) passes through \(A(2, -1, 6)\) with \(\vec{p} = 3\hat{i} + 2\hat{j} + 2\hat{k}\); line \(L_2\) passes through \(B(6, 1, -8)\) with \(\vec{q} = 3\hat{i} - 2\hat{j} + 0\hat{k}\).",
    r"Required shortest distance \(= \left|\frac{\overrightarrow{AB} \cdot (\vec{p} \times \vec{q})}{|\vec{p} \times \vec{q}|}\right|\)",
    r"\(\because \vec{p} \times \vec{q} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 2 & 2 \\ 3 & -2 & 0 \end{vmatrix}\)",
    r"\(= \hat{i}(4) - \hat{j}(-6) + \hat{k}(-12)\)",
    r"\(= 4\hat{i} + 6\hat{j} - 12\hat{k}\)",
    r"\(\because \overrightarrow{AB} = 4\hat{i} + 2\hat{j} - 14\hat{k}\)",
    r"\(\therefore\) Distance \(= \left|\frac{16 + 12 + 168}{\sqrt{16 + 36 + 144}}\right| = \frac{196}{14} = 14\) Ans."))

q(85, "Sequences and Series",
  p(r"The 4<sup>th</sup> term of GP is 500 and its common ratio is \(\frac{1}{m}\), \(m \in \mathbb{N}\). Let \(S_n\) denote the sum of the first n terms of this GP. If \(S_6 \gt S_5 + 1\) and \(S_7 \lt S_6 + \frac{1}{2}\), then the number of possible values of m is"),
  [],
  {"value": 12, "tolerance": 0},
  p(r"Given 4<sup>th</sup> term of GP \(= 500\)",
    r"C.R. \(= \frac{1}{m}\)",
    r"\(\frac{a}{m^3} = 500\) \(\ldots\)(1)",
    r"\(S_n = \frac{a\left[\left(\frac{1}{m}\right)^n - 1\right]}{\frac{1}{m} - 1}\)",
    r"\(S_n = \frac{a(1 - m^n)}{m^n \cdot \frac{(1 - m)}{m}}\)",
    r"\(S_n = \frac{a(1 - m^n)}{m^{n-1}(1 - m)}\)",
    r"\(S_6 \gt S_5 + 1\)",
    r"\(\frac{a(1 - m^6)}{m^5(1 - m)} \gt \frac{a(1 - m^5)}{m^4(1 - m)} + 1\)",
    r"\(a - am^6 \gt m^5 - m^6 + am - am^6\)",
    r"\(a(1 - m) \gt m^5(1 - m)\)",
    r"\(a \gt m^5\) \(\ldots\) (2)",
    r"\(S_7 \lt S_6 + \frac{1}{2}\)",
    r"\(\frac{a(1 - m^7)}{m^6(1 - m)} \lt \frac{a(1 - m^6)}{m^5(1 - m)} + \frac{1}{2}\)",
    r"\(a - am^7 \lt am - am^7 + \frac{1}{2}m^6 - \frac{m^7}{2}\)",
    r"\(a(1 - m) \lt \frac{1}{2}m^6(1 - m)\)",
    r"\(a \lt \frac{m^6}{2}\) \(\ldots\)(3)",
    r"So \(m^5 \lt a \lt \frac{m^6}{2}\) \(\ldots\) (4)",
    r"\(m^2 \lt \frac{a}{m^3} \lt \frac{m^3}{2}\)",
    r"\(m^2 \lt 500 \lt \frac{m^3}{2}\)",
    r"\(m \in [11, 22]\)",
    r"so, no. of possible value of m is 12"))

at(14)

q(86, "Conic Sections",
  p(r"Let C be the largest circle centred at \((2, 0)\) and inscribed in the ellipse \(\frac{x^2}{36} + \frac{y^2}{16} = 1\). If \((1, \alpha)\) lies on C, then \(10\alpha^2\) is equal to .........."),
  [],
  {"value": 118, "tolerance": 0},
  p(img(86, 14, (165, 990, 445, 1178), "Ellipse x^2/36 + y^2/16 = 1 with the circle centred at (2, 0) touching it at P(6cosθ, 4sinθ)"),
    r"equation of ellipse \(\frac{x^2}{36} + \frac{y^2}{16} = 1\)",
    r"\(\frac{x}{18} + \frac{yy'}{8} = 0\)",
    r"\(y' = \frac{-x}{18} \cdot \frac{8}{y}\)",
    r"\(Y_N = \frac{9y}{4x} = 9 \cdot \frac{4\sin\theta}{4 \cdot 6\cos\theta} = \frac{3\sin\theta}{2\cos\theta}\)",
    r"\(Y_N(\text{Slope}) = \frac{4\sin\theta}{6\cos\theta - 2} = \frac{2\sin\theta}{3\cos\theta - 1}\)",
    r"\(\frac{3}{2}\frac{\sin\theta}{\cos\theta} = \frac{2\sin\theta}{3\cos\theta - 1}\)",
    r"\(\cos\theta = \frac{3}{5}\)",
    r"\(P : \left(\frac{18}{5}, \frac{16}{5}\right)\)",
    r"\(S = \sqrt{\left(\frac{8}{5}\right)^2 + \left(\frac{16}{5}\right)^2}\)",
    r"Now \((x - 2)^2 + y^2 = r^2\)",
    r"\((1, \alpha) \rightarrow 1 + \alpha^2 = \frac{8^2}{5^2} + \frac{16^2}{5^2} = 12.8\)",
    r"\(\alpha^2 = 11.8\)",
    r"\(10\alpha^2 = 118\)"))

at(15)

q(87, "Conic Sections",
  p(r"Let a tangent to the curve \(9x^2 + 16y^2 = 144\), intersects the coordinate axes at A and B. Then the minimum length of the line segment AB is"),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(\frac{x^2}{16} + \frac{y^2}{9} = 1\)",
    r"Equation of tangent \(\frac{x}{4}\cos\theta + \frac{y}{3}\sin\theta = 1\)",
    r"\(A(4\sec\theta, 0)\), \(B(0, 3\operatorname{cosec}\theta)\)",
    r"\(AB = \sqrt{16\sec^2\theta + 9\operatorname{cosec}^2\theta} = \sqrt{25 + (4\tan\theta - 3\cot\theta)^2 + 24} \ge \sqrt{49} \ge 7\)",
    r"\(AB_{\min} = 7\)"))

q(88, "Binomial Theorem",
  p(r"Suppose \(\sum_{r=0}^{2023} r^2 \cdot {}^{2023}C_r = 2023 \times \alpha \times 2^{2022}\). Then the value of \(\alpha\) is"),
  [],
  {"value": 1012, "tolerance": 0},
  p(r"\(\sum r \cdot r\,{}^{2023}C_r = \sum r \cdot (2023)\,{}^{2022}C_{r-1}\)",
    r"\(= 2023\sum r \cdot {}^{2022}C_{r-1}\)",
    r"\(= 2023\left(\sum_{1}^{2023}(r - 1)\,{}^{2022}C_{r-1} + {}^{2022}C_{r-1}\right)\)",
    r"\(= 2023\left(\left(\sum_{r=2}^{2023}(2022)\,{}^{2021}C_{r-2}\right) + \sum_{r=1}^{2023}{}^{2022}C_{r-1}\right) = 2023\left(2022 \cdot 2^{2021} + 2^{2022}\right)\)",
    r"\(= 2^{2022} \cdot 2023(1011 + 1)\) \(= 2^{2022}(1012)(2023)\)",
    r"\(\therefore \alpha = 1012\)"))

at(16)

q(89, "Integrals",
  p(r"The value of \(12\int_0^3 \left|x^2 - 3x + 2\right|\,dx\) is"),
  [],
  {"value": 22, "tolerance": 0},
  p(r"\(I = \int_0^3 |(x - 1)(x - 2)|\,dx\)",
    r"\(I = \int_0^1 (x^2 - 3x + 2)\,dx + \int_1^2 (-x^2 + 3x - 2)\,dx + \int_2^3 (x^2 - 3x + 2)\,dx\)",
    r"\(= \left[\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right]_0^1 - \left[\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right]_1^2 + \left[\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right]_2^3\)",
    r"\(= 2\left(\frac{1}{3} - \frac{3}{2} + 2\right) - 2\left(\frac{8}{3} - \frac{12}{2} + 4\right) + \left(\frac{27}{3} - \frac{27}{2} + 6\right)\)",
    r"\(= \frac{2}{3} - \frac{6}{2} + 4 - \frac{16}{3} + \frac{24}{2} - 8 + \frac{27}{3} - \frac{27}{2} + 6\)",
    r"\(= \frac{13}{3} - \frac{9}{2} + 2\)",
    r"\(= \frac{26 - 27}{6} + 2 = \frac{11}{6}\)",
    r"\(\Rightarrow 12I = 12 \times \frac{11}{6} = 22\)"))

q(90, "Permutations and Combinations",
  p(r"The number of 9 digit numbers, that can be formed using all the digits of the number 123412341 so that the even digits occupy only even places, is"),
  [],
  {"value": 60, "tolerance": 0},
  p(r"Four even digits at four places in \(\frac{4!}{2!\,2!} = 6\) ways",
    r"Five odd digits at odd places \(= \frac{5!}{3!\,2!} = 10\) ways",
    r"Required number of numbers \(= 60\) ways."))

paper.save()
