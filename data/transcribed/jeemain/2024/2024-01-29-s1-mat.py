"""29 Jan 2024 Shift 1, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-29-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(18)

q(61, "Integrals",
  p(r"If the value of the integral \(\displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \left(\frac{x^2 \cos x}{1 + \pi^x} + \frac{1 + \sin^2 x}{1 + e^{\sin x^{2003}}}\right) dx = \frac{\pi}{4}(\pi + a) - 2\), then the value of <i>a</i> is-"),
  opts(r"\(\frac{3}{2}\)", "3", "2", r"\(-\frac{3}{2}\)"),
  ["B"],
  p(r"\[I = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \left(\frac{x^2 \cos x}{1 + \pi^x} + \frac{1 + \sin^2 x}{1 + e^{\sin x^{2003}}}\right) dx\]",
    r"\[I = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \left(\frac{x^2 \cos x}{1 + \pi^{-x}} + \frac{1 + \sin^2 x}{1 + e^{-\sin x^{2003}}}\right) dx\]",
    r"\[2I = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} (x^2 \cos x + \sin^2 x + 1)\, dx\]",
    r"\[2I = 2\int_0^{\frac{\pi}{2}} (x^2 \cos x + \sin^2 x + 1)\, dx\]",
    r"\[I = \int_0^{\frac{\pi}{2}} \left(x^2 \cos x + \frac{1 - \cos 2x}{2} + 1\right) dx = \int_0^{\frac{\pi}{2}} \left(x^2 \cos x + \frac{3}{2} - \frac{\cos 2x}{2}\right) dx\]",
    r"\(= x^2 \sin x - \int 2x \sin x\, dx + \frac{3}{2}x - \frac{\sin 2x}{4}\)",
    r"\(= x^2 \sin x - \left[2x(-\cos x) - \int 2(-\cos x)\, dx + \frac{3x}{2} - \frac{\sin 2x}{4}\right]\)",
    r"\(= \left[x^2 \sin x + 2x \cos x - 2\sin x + \frac{3x}{2} - \frac{\sin 2x}{4}\right]_0^{\frac{\pi}{2}}\)",
    r"\(= \frac{\pi^2}{4} + \frac{3\pi}{4} - 2\)",
    r"\(\Rightarrow a = 3\)"))

at(19)

q(62, "Integrals",
  p(r"For \(x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\), if \(y(x) = \displaystyle\int \frac{\operatorname{cosec} x + \sin x}{\operatorname{cosec} x \sec x + \tan x \sin^2 x}\, dx\), and \(\displaystyle\lim_{x \to \left(\frac{\pi}{2}\right)^-} y(x) = 0\) then \(y\left(\frac{\pi}{4}\right)\) is equal to-"),
  opts(r"\(\frac{1}{2}\tan^{-1}\left(\frac{1}{\sqrt{2}}\right)\)", r"\(-\frac{1}{\sqrt{2}}\tan^{-1}\left(\frac{1}{\sqrt{2}}\right)\)",
       r"\(\tan^{-1}\left(\frac{1}{\sqrt{2}}\right)\)", r"\(\frac{1}{\sqrt{2}}\tan^{-1}\left(-\frac{1}{2}\right)\)"),
  ["D"],
  p(r"\[y(x) = \int \frac{\operatorname{cosec} x + \sin x}{\operatorname{cosec} x \sec x + \tan x \sin^2 x}\, dx = \int \frac{\frac{1}{\sin x} + \sin x}{\frac{1}{\sin x \cos x} + \frac{\sin^3 x}{\cos x}}\, dx\]",
    r"\[= \int \frac{\frac{1 + \sin^2 x}{\sin x}}{\frac{1 + \sin^4 x}{\sin x \cos x}}\, dx = \int \frac{(1 + \sin^2 x)\cos x}{1 + \sin^4 x}\, dx\]",
    r"Put \(\sin x = t\) \(\therefore \cos x\, dx = dt\)",
    r"\[\int \frac{1 + t^2}{1 + t^4}\, dt = \int \frac{1 + \frac{1}{t^2}}{t^2 + \frac{1}{t^2}}\, dt\]",
    r"Let \(t - \frac{1}{t} = u\), \(\left(1 + \frac{1}{t^2}\right) dt = du\)",
    r"and \(\left(t - \frac{1}{t}\right)^2 = u^2 \Rightarrow t^2 + \frac{1}{t^2} = u^2 + 2\)",
    r"\[\therefore \int \frac{du}{u^2 + 2} = \frac{1}{\sqrt{2}}\tan^{-1}\frac{u}{\sqrt{2}} + c\]",
    r"\[y(x) = \frac{1}{\sqrt{2}}\tan^{-1}\left(\frac{\sin x - \frac{1}{\sin x}}{\sqrt{2}}\right) + c\]",
    r"\[\lim_{x \to \left(\frac{\pi}{2}\right)^-} \frac{1}{\sqrt{2}}\tan^{-1}\frac{\sin^2 x - 1}{\sqrt{2}\sin x} + c = 0 \Rightarrow c = 0\]",
    r"\[\therefore y(x) = \frac{1}{\sqrt{2}}\tan^{-1}\left(\frac{\sin^2 x - 1}{\sqrt{2}\sin x}\right)\]",
    r"\[y\left(\frac{\pi}{4}\right) = \frac{1}{\sqrt{2}}\tan^{-1}\left(\frac{\frac{1}{2} - 1}{\sqrt{2} \times \frac{1}{\sqrt{2}}}\right) = \frac{1}{\sqrt{2}}\tan^{-1}\left(\frac{-1}{2}\right)\]"))

at(20)

q(63, "Straight Lines",
  p(r"In a \(\Delta ABC\), suppose \(y = x\) is the equation of the bisector of the angle B and the equation of the side AC is \(2x - y = 2\). If \(2AB = BC\) and the points A and B are respectively \((4, 6)\) and \((\alpha, \beta)\), then \(\alpha + 2\beta\) is equal to"),
  opts("39", "42", "48", "45"),
  ["B"],
  p(img(63, 20, (182, 815, 455, 1028), "Triangle ABC with A(4, 6), B(alpha, beta), C(h, k), bisector y = x from B meeting AC at D(2, 2), and A'(6, 4) on BC"),
    r"\(\because\) B lies on \(y = x\) \(\therefore \alpha = \beta\)",
    r"Let coordinate of C be \((h, k)\)",
    r"Here AB : CB = 1 : 2 = AD : CD",
    r"Equation of line AC : \(2x - y = 2\) ...(1)",
    r"and BD : \(x = y\) ...(2)",
    r"From (1) and (2) coordinate of D = \((2, 2)\)",
    r"\(\because \left(\frac{h + 8}{3}, \frac{k + 12}{3}\right) = (2, 2)\) \(\therefore (h, k) = (-2, -6)\)",
    r"Equation of line BA'C is : \(y - 4 = \frac{5}{4}(x - 6)\)",
    r"\(\because x = y = \alpha \Rightarrow \alpha = 14\)",
    r"\(\therefore \alpha + 2\beta = 3 \times 14 = 42\)"))

at(21)

q(64, "Limits and Derivatives",
  p(r"\[\lim_{x \to \frac{\pi}{2}} \left(\frac{1}{\left(x - \frac{\pi}{2}\right)^2} \int_{x^3}^{\left(\frac{\pi}{2}\right)^3} \cos\left(t^{1/3}\right) dt\right)\]", "is equal to-"),
  opts(r"\(\frac{3\pi}{4}\)", r"\(\frac{3\pi}{8}\)", r"\(\frac{3\pi^2}{4}\)", r"\(\frac{3\pi^2}{8}\)"),
  ["D"],
  p(r"\[\lim_{x \to \frac{\pi}{2}} \left(\frac{1}{\left(x - \frac{\pi}{2}\right)^2} \int_{x^3}^{\left(\frac{\pi}{2}\right)^3} \cos\left(t^{1/3}\right) dt\right)\]",
    "Applying L-H rule (by Leibnitz theorem)",
    r"\[\lim_{x \to \frac{\pi}{2}} \frac{\cos\left(\frac{\pi}{2}\right) \times 0 - \cos x\,(3x^2)}{2\left(x - \frac{\pi}{2}\right)(1)}\]",
    r"\[\lim_{x \to \frac{\pi}{2}} \left(-\frac{\sin\left(\frac{\pi}{2} - x\right)}{\left(x - \frac{\pi}{2}\right)}\right)\left(\frac{3}{2}x^2\right) = \frac{3}{2}\left(\frac{\pi}{2}\right)^2 = \frac{3\pi^2}{8}\]",
    "So, option (4) is correct."))

q(65, "Three Dimensional Geometry",
  p(r"Let PQR be a triangle with \(R(-1, 4, 2)\). Suppose \(M(2, 1, 2)\) is the mid-point of PQ. The distance of the centroid of \(\Delta PQR\) from the point of intersection of the lines \(\frac{x - 2}{0} = \frac{y}{2} = \frac{z + 3}{-1}\) and \(\frac{x - 1}{1} = \frac{y + 3}{-3} = \frac{z + 1}{1}\) is-"),
  opts(r"\(\sqrt{69}\)", "69", r"\(\sqrt{99}\)", "9"),
  ["A"],
  p(img(65, 21, (185, 1008, 530, 1256), "Triangle PQR with P(x1, y1, z1), Q(x2, y2, z2), R(-1, 4, 2) and M(2, 1, 2) the mid-point of PQ"),
    r"Given two lines are \(\frac{x - 2}{0} = \frac{y}{2} = \frac{z + 3}{-1} = \lambda\) (let) and \(\frac{x - 1}{1} = \frac{y + 3}{-3} = \frac{z + 1}{1} = \mu\) (let)",
    "for point of intersection",
    r"\(x = 2, y = 2\lambda, z = -\lambda - 3\) (General point of line 1)",
    r"\(x = \mu + 1, y = -3\mu - 3, z = \mu - 1\) (General point of line 2)",
    r"\(2 = \mu + 1 \Rightarrow \mu = 1\)",
    r"\(2\lambda = -3\mu - 3 \Rightarrow \lambda = -3\)",
    r"Point of intersection of two lines is \((2, -6, 0)\)",
    r"\(\because\) M is the mid point of PQ, \(\therefore x_1 + x_2 = 4, y_1 + y_2 = 2, z_1 + z_2 = 4\)",
    r"Centroid of \(\Delta PQR = \left(\frac{x_1 + x_2 - 1}{3}, \frac{y_1 + y_2 + 4}{3}, \frac{z_1 + z_2 + 2}{3}\right) = (1, 2, 2)\)",
    r"\(\therefore\) distance between \((1, 2, 2)\) and \((2, -6, 0)\) \(= \sqrt{1^2 + 8^2 + 2^2} = \sqrt{69}\)"))

at(22)

q(66, "Vector Algebra",
  p(r"Let O be the origin and the position vectors of A and B be \(2\hat{i} + 2\hat{j} + \hat{k}\) and \(2\hat{i} + 4\hat{j} + 4\hat{k}\) respectively. If the internal bisector of \(\angle AOB\) meets the line AB at C, then the length of OC is-"),
  opts(r"\(\frac{2}{3}\sqrt{34}\)", r"\(\frac{3}{2}\sqrt{34}\)", r"\(\frac{3}{2}\sqrt{31}\)", r"\(\frac{2}{3}\sqrt{31}\)"),
  ["A"],
  p(img(66, 22, (190, 648, 432, 815), "Triangle OAB with OA = 3, OB = 6, A(2,2,1), B(2,4,4) and C dividing AB in ratio 1 : 2"),
    r"Position vector of C \(= \frac{6\hat{i} + 8\hat{j} + 6\hat{k}}{3}\)",
    r"\(\therefore |\overrightarrow{OC}| = \frac{1}{3}\sqrt{36 + 64 + 36} = \frac{1}{3}\sqrt{136} = \frac{2}{3}\sqrt{34}\)"))

q(67, "Differential Equations",
  p(r"A function \(y = f(x)\) satisfies \(f(x)\sin 2x + \sin x - (1 + \cos^2 x) f'(x) = 0\) with condition \(f(0) = 0\). Then, \(f\left(\frac{\pi}{2}\right)\) is equal to-"),
  opts("-1", "1", "2", "0"),
  ["B"],
  p(r"\(y \cdot \sin 2x + \sin x - (1 + \cos^2 x)\frac{dy}{dx} = 0\)",
    r"\((1 + \cos^2 x)\frac{dy}{dx} - (\sin 2x)y = \sin x\)",
    r"\(\frac{dy}{dx} - \left(\frac{\sin 2x}{1 + \cos^2 x}\right)y = \frac{\sin x}{1 + \cos^2 x}\)",
    r"It is of the form : \(\frac{dy}{dx} + P(x)y = Q(x)\)",
    r"I.F. \(= e^{\int P(x)\, dx} = e^{-\int \frac{\sin 2x}{1 + \cos^2 x} dx}\)",
    r"Let \(I = \int \frac{\sin 2x}{1 + \cos^2 x}\, dx = 2\int \frac{\sin x \cos x}{1 + \cos^2 x}\, dx = -\int \frac{2t\, dt}{1 + t^2}\) \([\cos x = t, -\sin x\, dx = dt]\)",
    r"\(= -\int \frac{du}{u}\) \([1 + t^2 = u, 2t\, dt = du]\) \(= -\ln u = -\ln|1 + t^2|\)",
    r"\(I = -\ln|1 + \cos^2 x|\)",
    r"\(\therefore\) I.F. \(= e^{\ln|1 + \cos^2 x|} = 1 + \cos^2 x\)",
    r"\(\Rightarrow y \cdot (\text{I.F.}) = \int Q(x)(\text{I.F.})\, dx\)",
    r"\(y(1 + \cos^2 x) = \int \frac{\sin x}{(1 + \cos^2 x)}(1 + \cos^2 x)\, dx\)",
    r"\(y(1 + \cos^2 x) = -\cos x + c\)",
    r"\(\because f(0) = 0\) ; \(c = 1\)",
    r"\(\Rightarrow y(1 + \cos^2 x) = -\cos x + 1\)",
    r"Now, \(f\left(\frac{\pi}{2}\right)\) is \(\Rightarrow y\left(1 + \cos^2\frac{\pi}{2}\right) = -\cos\frac{\pi}{2} + 1 \Rightarrow y = 1\)"))

at(23)

q(68, "Complex Numbers and Quadratic Equations",
  p(r"If \(z = \frac{1}{2} - 2i\) is such that \(|z + 1| = \alpha z + \beta(1 + i)\), \(i = \sqrt{-1}\) and \(\alpha, \beta \in \mathbb{R}\), then \(\alpha + \beta\) is equal to-"),
  opts("-4", "2", "-1", "3"),
  ["D"],
  p(r"\(\left|\frac{1}{2} - 2i + 1\right| = \alpha\left(\frac{1}{2} - 2i\right) + \beta(1 + i)\)",
    r"\(\sqrt{\frac{9}{4} + 4} = \alpha\left(\frac{1}{2} - 2i\right) + \beta(1 + i)\)",
    r"\(\frac{5}{2} = \alpha\left(\frac{1}{2}\right) + \beta + i(-2\alpha + \beta)\)",
    r"\(\frac{\alpha}{2} + \beta = \frac{5}{2}\) ...(i)",
    r"\(-2\alpha + \beta = 0\) ...(ii)",
    r"Solving (i) and (ii): \(\frac{\alpha}{2} + 2\alpha = \frac{5}{2} \Rightarrow \frac{5}{2}\alpha = \frac{5}{2}\)",
    r"\(\alpha = 1\) and \(\beta = 2\)",
    r"\(\therefore \alpha + \beta = 3\)"))

at(24)

q(69, "Application of Derivatives",
  p(r"Consider the function \(f : \left[\frac{1}{2}, 1\right] \to \mathbb{R}\) defined by \(f(x) = 4\sqrt{2}x^3 - 3\sqrt{2}x - 1\). Consider the statements",
    r"(I) The curve \(y = f(x)\) intersects the x-axis exactly at one point.",
    r"(II) The curve \(y = f(x)\) intersects the x-axis at \(x = \cos\frac{\pi}{12}\)",
    "Then"),
  opts("Both (I) and (II) are incorrect.", "Only (II) is correct.", "Only (I) is correct.", "Both (I) and (II) are correct."),
  ["D"],
  p(r"\(f'(x) = 12\sqrt{2}x^2 - 3\sqrt{2}\)",
    r"Which is positive for \(x \in \left[\frac{1}{2}, 1\right]\) and \(f\left(\frac{1}{2}\right) \lt 0, f(1) \gt 0\)",
    r"Hence, only one solution in \(\left[\frac{1}{2}, 1\right]\)",
    r"\(\therefore\) Statement I is correct.",
    r"Let \(x = \cos\theta\)",
    r"\(f(x) = \sqrt{2}(4\cos^3\theta - 3\cos\theta) - 1 = 0\)",
    r"\(\sqrt{2}\cos 3\theta - 1 = 0 \Rightarrow \cos 3\theta = \cos\frac{\pi}{4}\)",
    r"\(\theta = \frac{\pi}{12}\)",
    "Statement II is also correct."))

q(70, "Sequences and Series",
  p(r"In an A.P., the sixth term \(a_6 = 2\). If the product \(a_1 a_4 a_5\) is the greatest, then the common difference of the A.P. is equal to"),
  opts(r"\(\frac{5}{8}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{2}\)", r"\(\frac{8}{5}\)"),
  ["D"],
  p("Let first term = a, Common difference = d",
    r"Given, \(a + 5d = 2\) ...(1)",
    r"Product (P) \(= a_1 a_4 a_5 = a(a + 3d)(a + 4d)\)",
    r"From (1), \(P = (2 - 5d)(2 - 2d)(2 - d)\)",
    r"\(\frac{dP}{dd} = (2 - 5d)(2 - d)(-2) + (2 - 5d)(2 - 2d)(-1) + (-5)(2 - d)(2 - 2d)\)",
    r"\(= -2[(d - 2)(5d - 2) + (d - 1)(5d - 2) + 5(d - 1)(d - 2)]\)",
    r"\(= -2[5d^2 + 4 - 12d + 5d^2 + 2 - 7d + 5d^2 + 10 - 15d]\)",
    r"\(= -2[15d^2 - 34d + 16] \Rightarrow d = \frac{8}{5}\) or \(\frac{2}{3}\) (Critical points)",
    img(70, 24, (252, 1225, 428, 1292), "Sign scheme of dP/dd: negative before 2/3, positive between 2/3 and 8/5, negative after 8/5"),
    r"at \(\left(\frac{8}{5}\right)\), Product attains maxima",
    r"Answer is \(\frac{8}{5}\)"))

at(25)

q(71, "Trigonometric Functions",
  p(r"If \(\alpha, -\frac{\pi}{2} \lt \alpha \lt \frac{\pi}{2}\) is the solution of \(4\cos\theta + 5\sin\theta = 1\), then the value of \(\tan\alpha\) is-"),
  opts(r"\(\frac{10 - \sqrt{10}}{6}\)", r"\(\frac{\sqrt{10} - 10}{12}\)", r"\(\frac{\sqrt{10} - 10}{6}\)", r"\(\frac{10 - \sqrt{10}}{12}\)"),
  ["B"],
  p(r"\(\alpha, -\frac{\pi}{2} \lt \alpha \lt \frac{\pi}{2}\) is solution of \(4\cos\theta + 5\sin\theta = 1\)",
    r"So, \(4\cos\alpha + 5\sin\alpha = 1\)",
    r"Divide both sides by \(\cos\alpha\) \(\left(\text{as } \alpha \ne \frac{\pi}{2}, -\frac{\pi}{2}, \text{ so we can divide by } \cos\alpha\right)\)",
    r"\(\Rightarrow 4 + 5\tan\alpha = \sec\alpha\)",
    r"\(\Rightarrow 4 + 5\tan\alpha = \sqrt{1 + \tan^2\alpha}\)",
    "Square both sides,",
    r"\(\Rightarrow 16 + 25\tan^2\alpha + 40\tan\alpha = 1 + \tan^2\alpha\)",
    r"\(\Rightarrow 24\tan^2\alpha + 40\tan\alpha + 15 = 0\)",
    r"\(\Rightarrow \tan\alpha = \frac{-40 \pm \sqrt{1600 - 4 \times 24 \times 15}}{48}\)",
    r"\(\Rightarrow \tan\alpha = \frac{-10 \pm \sqrt{10}}{12}\)",
    r"So \(\tan\alpha = \frac{-10 + \sqrt{10}}{12}\)"))

q(72, "Determinants",
  p(r"Let \(A = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \alpha & \beta \\ 0 & \beta & \alpha \end{bmatrix}\) and \(|2A|^3 = 2^{21}\) where \(\alpha, \beta \in \mathbb{Z}\), then a value of \(\alpha\) is-"),
  opts("5", "9", "17", "3"),
  ["A"],
  p(r"\[A = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \alpha & \beta \\ 0 & \beta & \alpha \end{bmatrix}, \quad 2A = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2\alpha & 2\beta \\ 0 & 2\beta & 2\alpha \end{bmatrix}\]",
    r"\(|2A| = 2(4\alpha^2 - 4\beta^2)\)",
    r"\(|2A|^3 = 8(4\alpha^2 - 4\beta^2)^3 = 2^{21}\) (given)",
    r"\(\Rightarrow (4\alpha^2 - 4\beta^2)^3 = 2^{18} = (2^6)^3\)",
    r"\(\Rightarrow 4(\alpha^2 - \beta^2) = 2^6\)",
    r"\(\Rightarrow \alpha^2 - \beta^2 = 2^4 = 16\)",
    r"Now as \(\alpha, \beta \in \mathbb{Z}\), \((\alpha, \beta) = (5, 3)\) is a possible pair.",
    r"So \(\alpha = 5\)"))

at(26)

q(73, "Vector Algebra",
  p(r"Let \(\vec{a}\), \(\vec{b}\) and \(\vec{c}\) be three non-zero vectors such that \(\vec{b}\) and \(\vec{c}\) are non-collinear. If \(\vec{a} + 5\vec{b}\) is collinear with \(\vec{c}\), \(\vec{b} + 6\vec{c}\) is collinear with \(\vec{a}\) and \(\vec{a} + \alpha\vec{b} + \beta\vec{c} = \vec{0}\), then \(\alpha + \beta\) is equal to-"),
  opts("35", "-30", "-25", "30"),
  ["A"],
  p(r"\(\vec{a} + 5\vec{b}\) is collinear with \(\vec{c}\)",
    r"\(\vec{a} + 5\vec{b} = \lambda\vec{c}\)",
    r"\(\vec{a} = \lambda\vec{c} - 5\vec{b}\) ...(i)",
    r"\(\vec{b} + 6\vec{c}\) is collinear with \(\vec{a}\)",
    r"\(\vec{b} + 6\vec{c} = \mu\vec{a} = \mu(\lambda\vec{c} - 5\vec{b}) = \mu\lambda\vec{c} - 5\mu\vec{b}\)",
    r"\(\vec{b}(1 + 5\mu) = \vec{c}(\lambda\mu - 6)\)",
    r"\(\Rightarrow 1 + 5\mu = 0 \Rightarrow \mu = -\frac{1}{5}\) and \(\lambda\mu - 6 = 0\)",
    r"\(\lambda\left(-\frac{1}{5}\right) = 6 \Rightarrow \lambda = -30\)",
    r"By equation (i), we get : \(\vec{a} + 5\vec{b} + 30\vec{c} = 0\)",
    r"Compare it with \(\vec{a} + \alpha\vec{b} + \beta\vec{c} = 0\)",
    r"\(\alpha = 5, \beta = 30\)",
    r"\(\Rightarrow \alpha + \beta = 35\)"))

q(74, "Relations and Functions",
  p(r"If \(f(x) = \begin{cases} 2 + 2x, & -1 \le x \lt 0 \\ 1 - \frac{x}{3}, & 0 \le x \le 3 \end{cases}\) ; \(g(x) = \begin{cases} -x, & -3 \le x \le 0 \\ x, & 0 \lt x \le 1 \end{cases}\), then range of \((f \circ g)(x)\) is-"),
  opts("[0, 1]", "(0, 1]", "[0, 1)", "[0, 3)"),
  ["A"],
  p(r"\(g(x) = \begin{cases} -x, & -3 \le x \le 0 \\ x, & 0 \lt x \le 1 \end{cases} \Rightarrow g(x)\) is nothing but a part of \(|x|\)",
    r"\(\Rightarrow g(x) = |x|, x \in [-3, 1] \Rightarrow g(x) \ge 0\) \((\because |x| \ge 0)\)",
    r"\(\Rightarrow f(g(x)) = \begin{cases} 2 + 2|x|, & -1 \lt |x| \lt 0 \\ 1 - \frac{|x|}{3}, & 0 \le |x| \le 3 \end{cases}\)",
    r"\(\Rightarrow f(g(x)) = 1 - \frac{|x|}{3}, |x| \in [0, 3]\)",
    r"Range of \(f(g(x))\): \(|x| \in [0, 3] \Rightarrow -\frac{|x|}{3} \in [-1, 0]\)",
    r"\(1 - \frac{|x|}{3} \in [0, 1]\)",
    r"Range of \(f(g(x)) = [0, 1]\)"))

at(27)

q(75, "Sequences and Series",
  p("If in a G.P. of 64 terms, the sum of all the terms is 7 times the sum of the odd terms of the G.P. then the common ratio of the G.P. is equal to"),
  opts("6", "7", "4", "5"),
  ["A"],
  p(r"Let the G.P. is \(a, ar, ar^2, \ldots\)",
    "As given",
    r"\[\frac{a(r^{64} - 1)}{r - 1} = 7 \cdot \frac{a((r^2)^{32} - 1)}{r^2 - 1}\]",
    r"\(\Rightarrow r^2 - 1 = 7r - 7\)",
    r"\(\Rightarrow r^2 - 7r + 6 = 0\)",
    r"\(\Rightarrow r = 1\) (Rejected) or \(r = 6\)."))

q(76, "Continuity and Differentiability",
  p(r"Suppose \(f(x) = \dfrac{(2^x + 2^{-x})\tan x\sqrt{\tan^{-1}(x^2 - x + 1)}}{(7x^2 + 3x + 1)^3}\). Then the value of \(f'(0)\) is equal to-"),
  opts(r"\(\frac{\pi}{2}\)", r"\(\sqrt{\pi}\)", "0", r"\(\pi\)"),
  ["B"],
  p(r"Let \(f(x) = \tan x\, g(x)\)",
    r"where \(g(x) = \dfrac{(2^x + 2^{-x})\sqrt{\tan^{-1}(x^2 - x + 1)}}{(7x^2 + 3x + 1)^3}\)",
    r"\(\Rightarrow f'(x) = \sec^2 x\, g(x) + \tan x\, g'(x)\)",
    r"\(f'(0) = \sec^2(0)g(0) + \tan 0\, g'(0) = g(0)\)",
    r"\[g(0) = \frac{(2^0 + 2^{-0})\sqrt{\tan^{-1}(0^2 - 0 + 1)}}{(7(0)^2 + 3(0) + 1)^3} = 2\sqrt{\tan^{-1}1} = 2\sqrt{\frac{\pi}{4}} = \sqrt{\pi}\]"))

q(77, "Matrices",
  p(r"Let A be a square matrix such that \(AA^T = I\). Then \(\frac{1}{2}A[(A + A^T)^2 + (A - A^T)^2]\) is equal to-"),
  opts(r"\(A^2 + A^T\)", r"\(A^2 + I\)", r"\(A^3 + I\)", r"\(A^3 + A^T\)"),
  ["D"],
  p(r"Let \(B = \frac{1}{2}A[(A + A^T)^2 + (A - A^T)^2]\)",
    r"\(B = \frac{1}{2}A(A^2 + (A^T)^2 + AA^T + A^TA + A^2 + (A^T)^2 - AA^T - A^TA)\)",
    r"\(B = \frac{1}{2}A(2A^2 + 2(A^T)^2) = A(A^2 + A^T \cdot A^T)\)",
    r"\(= A^3 + AA^TA^T = A^3 + A^T\)"))

at(28)

q(78, "Straight Lines",
  p(r"Let \(\left(5, \frac{a}{4}\right)\) be the circumcentre of a triangle with vertices \(A(a, -2)\), \(B(a, 6)\) and \(C\left(\frac{a}{4}, -2\right)\). Let \(\alpha\) denote the circumradius, \(\beta\) denote the area and \(\gamma\) denote the perimeter of the triangle. Then \(\alpha + \beta + \gamma\) is-"),
  opts("62", "60", "30", "53"),
  ["D"],
  p(img(78, 28, (190, 266, 528, 452), "Points A(a, -2) and B(a, 6) on the line x = a with the perpendicular bisector of AB through (a, 2)"),
    r"Circumcentre lie on perpendicular bisector of AB \(\Rightarrow y = 2\)",
    r"\(\Rightarrow \frac{a}{4} = 2 \Rightarrow a = 8\)",
    img(78, 28, (188, 552, 522, 822), "Right triangle with C(2, -2), A(8, -2), B(8, 6); CA = 6 and AB = 8"),
    r"\(\Rightarrow\) Perimeter \(= 6 + 8 + 10 = 24\)",
    r"Area \(= \frac{6 \times 8}{2} = 24\)",
    r"Circumradius = half of hypotenuse \(= \frac{10}{2} = 5\)",
    r"\(\alpha + \beta + \gamma \Rightarrow 24 + 24 + 5 = 53\)"))

q(79, "Relations and Functions",
  p(r"Let R be a relation on \(\mathbb{Z} \times \mathbb{Z}\) defined by \((a, b)\, R\, (c, d)\) if and only if \(ad - bc\) is divisible by 5. Then R is"),
  opts("Reflexive and symmetric but not transitive", "Reflexive but neither symmetric nor transitive",
       "Reflexive and transitive but not symmetric", "Reflexive, symmetric and transitive"),
  ["A"],
  p(r"\((a, b)\, R\, (c, d) \Rightarrow ad - bc\) is divisible by 5",
    r"\(\Rightarrow cb - da\) is also divisible by 5 \(\Rightarrow (c, d)\, R\, (a, b)\)",
    r"\(\Rightarrow\) R is symmetric relation",
    r"If \((a, b)\, R\, (a, b) \Rightarrow ab - ba = 0\) is divisible by 5",
    r"\(\Rightarrow\) R is reflexive",
    r"\(\Rightarrow\) Not transitive",
    r"For example take : \((a, b) \equiv (6, 1), (c, d) = (0, 0), (e, f) = (1, 7)\)"))

at(29)

q(80, "Probability",
  p("A fair die is thrown until 2 appears. Then the probability, that 2 appears in even number of throws, is-"),
  opts(r"\(\frac{6}{11}\)", r"\(\frac{5}{6}\)", r"\(\frac{5}{11}\)", r"\(\frac{1}{6}\)"),
  ["C"],
  p("A : 2 appears in even number of throws",
    "B : 2 appears on die",
    r"\(\Rightarrow P(B) = \frac{1}{6}, P(\bar{B}) = \frac{5}{6}\)",
    r"\(P(A) = P(\bar{B})P(B) + P(\bar{B})P(\bar{B})P(\bar{B})P(B) + P(\bar{B})P(\bar{B})P(\bar{B})P(\bar{B})P(\bar{B})P(B) + \ldots\)",
    r"\(\Rightarrow P(A) = \frac{5}{6} \cdot \frac{1}{6} + \left(\frac{5}{6}\right)^3 \cdot \frac{1}{6} + \left(\frac{5}{6}\right)^5 \cdot \frac{1}{6} + \ldots\)",
    r"\[= \frac{\frac{5}{36}}{1 - \frac{5^2}{6^2}} = \frac{\frac{5}{36}}{\frac{36 - 25}{36}} = \frac{5}{11}\]"))

q(81, "Binomial Theorem",
  p(r"If \(\frac{{}^{11}C_1}{2} + \frac{{}^{11}C_2}{3} + \ldots + \frac{{}^{11}C_9}{10} = \frac{n}{m}\) with \(\gcd(n, m) = 1\), then \(n + m\) is equal to _______."),
  [],
  {"value": 2041, "tolerance": 0},
  p(r"\((1 + x)^{11} = {}^{11}C_0 + {}^{11}C_1 x + {}^{11}C_2 x^2 + \ldots + {}^{11}C_{11} x^{11}\)",
    r"\[\int_0^1 (1 + x)^{11} dx = \left[{}^{11}C_0 x + \frac{{}^{11}C_1 x^2}{2} + \frac{{}^{11}C_2 x^3}{3} + \ldots + \frac{{}^{11}C_9 x^{10}}{10} + \frac{{}^{11}C_{10} x^{11}}{11} + \frac{{}^{11}C_{11} x^{12}}{12}\right]_0^1\]",
    r"\[\therefore \frac{{}^{11}C_1}{2} + \frac{{}^{11}C_2}{3} + \ldots + \frac{{}^{11}C_9}{10} = \frac{2^{12} - 1}{12} - 1 - 1 - \frac{1}{12} = \frac{2035}{6} = \frac{n}{m}\]",
    r"\(n + m = 2041\)"))

q(82, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta\) be the roots of the equation \(x^2 - x + 2 = 0\) with \(\text{Im}(\alpha) \gt \text{Im}(\beta)\). Then \(\alpha^6 + \alpha^4 + \beta^4 - 5\alpha^2\) is equal to _______."),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\(x^2 + 2 = x\)",
    r"\(\Rightarrow x^4 + 4 + 4x^2 = x^2\)",
    r"So, \(x^4 = -4 - 3x^2\)",
    r"\(\Rightarrow x^6 = -4x^2 - 3x^4\)",
    r"\(\Rightarrow x^6 = 12 + 5x^2\)",
    r"Now, \(\alpha^6 - 5\alpha^2 = 12\)",
    r"So \(\alpha^4 + \beta^4 + 12 = 4 - 3(\alpha^2 + \beta^2) = 4 - 3[1 - 4] = 13\)"))

at(30)

q(83, "Three Dimensional Geometry",
  p(r"A line with direction ratios 2, 1, 2 meets the lines \(x = y + 2 = z\) and \(x + 2 = 2y = 2z\) respectively at the points P and Q. If the length of the perpendicular from the point \((1, 2, 12)\) to the line PQ is \(l\), then \(l^2\) is _______."),
  [],
  {"value": 65, "tolerance": 0},
  p(img(83, 30, (185, 352, 600, 598), "Line PQ meeting the two given lines at P(lambda, lambda - 2, lambda) and Q(mu - 2, mu/2, mu/2)"),
    r"\(x = y + 2 = z = \lambda\)",
    r"\(x + 2 = 2y = 2z = \mu\)",
    r"Now PQ is proportional to \(\langle 2, 1, 2 \rangle\)",
    r"\[\therefore \frac{\lambda - \mu + 2}{2} = \frac{\lambda - 2 - \frac{\mu}{2}}{1} = \frac{\lambda - \frac{\mu}{2}}{2}\]",
    r"\(\therefore \mu = 4, \lambda = 6\)",
    r"\(\therefore P(6, 4, 6)\) and \(Q(2, 2, 2)\)",
    r"\(L_{PQ} = \frac{x - 2}{2} = \frac{y - 2}{1} = \frac{z - 2}{2} = K\)",
    r"Point of PQ : \((2K + 2, K + 2, 2K + 2)\)",
    r"\(\langle 2K + 1, K, 2K - 10 \rangle\)",
    r"\(2(2K + 1) + K + 2(2K - 10) = 0\)",
    r"\(9K - 18 = 0 \Rightarrow K = 2\)",
    r"\(\therefore\) Point on PQ \(\equiv (6, 4, 6)\)",
    r"\(l^2 = (6 - 1)^2 + (4 - 2)^2 + (12 - 6)^2 = 25 + 4 + 36 = 65\)"))

q(84, "Permutations and Combinations",
  p("All the letters of the word “GTWENTY” are written in all possible ways with or without meaning and these words are written as in a dictionary. The serial number of word “GTWENTY” is ______."),
  [],
  {"value": 553, "tolerance": 0},
  p("GTWENTY",
    r"(1) E : \(\frac{6!}{2!} = 360\)",
    r"(2) \(\overline{GE}\) : \(\frac{5!}{2!}\), \(\overline{GN}\) : \(\frac{5!}{2!}\)",
    r"(3) GTE : 4!, GTN : 4!, GTT : 4!",
    "(4) GTWENTY = 1",
    r"\(\Rightarrow 360 + 60 + 60 + 24 + 24 + 24 + 1 = 553\)"))

at(31)

q(85, "Application of Integrals",
  p(r"The area (in sq. units) of the part of the circle \(x^2 + y^2 = 169\) which is below the line \(5x - y = 13\) is \(\frac{\pi\alpha}{2\beta} - \frac{65}{2} + \frac{\alpha}{\beta}\sin^{-1}\left(\frac{12}{13}\right)\), where \(\alpha, \beta\) are coprime numbers. Then \(\alpha + \beta\) is equal to ________."),
  [],
  {"value": 171, "tolerance": 0},
  p(img(85, 31, (185, 315, 485, 560), "Circle x^2 + y^2 = 169 cut by the line 5x - y = 13 through (5, 12) and (0, -13), with the segment below the line shaded"),
    r"\[\text{Area} = \frac{\pi(13)^2}{2} - \left[\frac{1}{2} \times 25 \times 5 + \int_{12}^{13} \sqrt{169 - y^2}\, dy\right]\]",
    r"\[= \frac{169\pi}{4} - \frac{65}{2} + \frac{169}{2}\sin^{-1}\frac{12}{13}\]",
    r"\(\Rightarrow \alpha = 169\), \(\beta = 2\)",
    r"\(\therefore \alpha + \beta = 171\)"))

q(86, "Statistics",
  p(r"If the mean and variance of the data 65, 68, 58, 44, 48, 45, 60, \(\alpha\), \(\beta\), 60 where \(\alpha \gt \beta\) are 56 and 66.2 respectively, then \(\alpha^2 + \beta^2\) is equal to _____."),
  [],
  {"value": 6344, "tolerance": 0},
  p(r"\[56 = \frac{65 + 68 + 58 + 44 + 48 + 45 + 60 + 60 + \alpha + \beta}{10}\]",
    r"\(\Rightarrow \alpha + \beta = 112\)",
    r"\(66.2 \times 10 = (65 - 56)^2 + (68 - 56)^2 + (58 - 56)^2 + (44 - 56)^2 + (48 - 56)^2 + (45 - 56)^2 + (60 - 56)^2 + (60 - 56)^2 + (\alpha - 56)^2 + (\beta - 56)^2\)",
    r"\(662 = 81 + 144 + 4 + 144 + 64 + 121 + 16 + 16 + 2 \times (56)^2 + \alpha^2 + \beta^2 - 112(\alpha + \beta)\)",
    r"\(\Rightarrow \alpha^2 + \beta^2 = 6344\)"))

q(87, "Differential Equations",
  p(r"If the solution curve \(y = y(x)\) of the differential equation \((1 + y^2)(1 + \log_e x)\, dx + x\, dy = 0\), \(x \gt 0\) passes through the point \((1, 1)\) and \(y(e) = \dfrac{\alpha - \tan\left(\frac{3}{2}\right)}{\beta + \tan\left(\frac{3}{2}\right)}\) then \(\alpha + 2\beta\) is"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\((1 + y^2)(1 + \ln x)\, dx + x\, dy = 0\)",
    r"\[\int \left(\frac{1 + \ln x}{x}\right) dx + \int \frac{dy}{1 + y^2} = 0\]",
    r"Put \(1 + \ln x = t \Rightarrow \frac{1}{x}dx = dt\)",
    r"\(\int t\, dt + \tan^{-1}y + C = 0\)",
    r"\(\frac{(1 + \ln x)^2}{2} + \tan^{-1}y + C = 0\)",
    r"\(\Rightarrow \frac{(1 + \ln x)^2}{2} = -\tan^{-1}y + C\) passes through \((1, 1)\)",
    r"\(\Rightarrow C = \frac{1}{2} + \frac{\pi}{4}\)",
    r"\(\Rightarrow (1 + \ln x)^2 = -2\tan^{-1}y + 1 + \frac{\pi}{2}\)",
    r"Put \(x = e\)",
    r"\(\Rightarrow 4 = -2\tan^{-1}(y(e)) + 1 + \frac{\pi}{2}\)",
    r"\(\tan^{-1}(y(e)) = \frac{\pi}{4} - \frac{3}{2}\)",
    r"\[y(e) = \frac{1 - \tan\left(\frac{3}{2}\right)}{1 + \tan\left(\frac{3}{2}\right)}\]",
    r"\(\Rightarrow \alpha + 2\beta = 3\)"))

at(32)

q(88, "Conic Sections",
  p(r"Equations of two diameters of a circle are \(2x - 3y = 5\) and \(3x - 4y = 7\). The line joining the points \(\left(-\frac{22}{7}, -4\right)\) and \(\left(-\frac{1}{7}, 3\right)\) intersects the circle at only one point \(P(\alpha, \beta)\). Then \(17\beta - \alpha\) is equal to _____."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Intersection point of diameters \(2x - 3y = 5\) and \(3x - 4y = 7\) is centre of circle \(C(1, -1)\)",
    r"Equation of line joining \(A\left(-\frac{22}{7}, -4\right)\) and \(B\left(-\frac{1}{7}, 3\right)\) is",
    r"\(y = \frac{7}{3}x + \frac{10}{3} \Rightarrow 7x - 3y + 10 = 0\) ....(i)",
    img(88, 32, (188, 940, 524, 1072), "Circle with centre C(1, -1) touching the line AB at P(alpha, beta), with A(-22/7, -4) and B(-1/7, 3)"),
    r"Equation of CP is \(3x + 7y + 4 = 0\) ...(ii)",
    "Solving (i) and (ii)",
    r"\(\alpha = -\frac{41}{29}, \beta = \frac{1}{29}\)",
    r"\(17\beta - \alpha = \frac{17}{29} + \frac{41}{29} = 2\)"))

q(89, "Conic Sections",
  p(r"If the points of intersection of two distinct conics \(x^2 + y^2 = 4b\) and \(\frac{x^2}{16} + \frac{y^2}{b^2} = 1\) lie on the curve \(y^2 = 3x^2\) then \(3\sqrt{3}\) times the area of the rectangle formed by the intersection points is ________."),
  [],
  {"value": 432, "tolerance": 0},
  p(r"\(x^2 + y^2 = 4b\) ...(i)",
    r"\(\frac{x^2}{16} + \frac{y^2}{b^2} = 1\) ...(ii)",
    r"\(y^2 = 3x^2\) ...(iii)",
    r"From (i) and (iii): \(x^2 = b, y^2 = 3b\)",
    r"From (ii): \(\frac{b}{16} + \frac{3b}{b^2} = 1 \Rightarrow \frac{b}{16} + \frac{3}{b} = 1\)",
    r"\(b^2 - 16b + 48 = 0\)",
    r"\(b = 12, b = 4\)",
    r"(i) & (ii) are distinct \(\Rightarrow b \ne 4, b = 12\)",
    r"\(\Rightarrow x = \pm 2\sqrt{3}, y = \pm 6 \Rightarrow 3\sqrt{3}A = 3\sqrt{3} \times 4\sqrt{3} \times 12 = 432\)"))

at(33)

q(90, "Application of Derivatives",
  p(r"Let \(f(x) = 2^x - x^2\), \(x \in \mathbb{R}\). If m and n are respectively the number of points at which the curves \(y = f(x)\) and \(y = f'(x)\) intersect the x-axis then the value of \(m + n\) is _____"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(f(x) = 2^x - x^2\)",
    r"\(f'(x) = 2^x \ln 2 - 2x\)",
    r"When \(f(x) = 0\): \(2^x = x^2\)",
    img(90, 33, (195, 768, 580, 988), "Graphs of y = x^2 and y = 2^x meeting at (2, 4), (4, 16) and one point with negative x"),
    r"\(\Rightarrow m = 3\)",
    r"When \(f'(x) = 0\): \(2^x \ln 2 - 2x = 0 \Rightarrow 2^x = \frac{2}{\ln 2}x\)",
    img(90, 33, (185, 1135, 588, 1342), "Graphs of y = 2^x and the line y = (2/ln 2)x meeting at two points"),
    r"\(n = 2\)",
    r"\(\Rightarrow m + n = 5\)"))

paper.save()
