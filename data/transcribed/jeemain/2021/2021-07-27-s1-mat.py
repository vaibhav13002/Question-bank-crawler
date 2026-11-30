"""27 Jul 2021 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF.
Q21-Q30 are the paper's Integer Type questions, printed there as 1-10."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-27-s1-mat")
q, img, at = paper.q, paper.img, paper.at


at(2)

q(1, "Integrals",
  p(r"The value of \(\lim_{n \to \infty} \frac{1}{n}\sum_{j=1}^{n} \frac{(2j - 1) + 8n}{(2j - 1) + 4n}\) is equal to:"),
  opts(r"\(1 + 2\log_e\left(\frac{3}{2}\right)\)", r"\(3 + 2\log_e\left(\frac{2}{3}\right)\)",
       r"\(2 - \log_e\left(\frac{2}{3}\right)\)", r"\(5 + \log_e\left(\frac{3}{2}\right)\)"),
  ["A"],
  p(r"\(\lim_{n \to \infty} \frac{1}{n}\sum_{j=1}^{n} \frac{2\frac{j}{n} - \frac{1}{n} + 8}{2\frac{j}{n} - \frac{1}{n} + 4}\)",
    r"\(= \int_0^1 \frac{2x + 8}{2x + 4}dx\)",
    r"\(= \int_0^1 dx + \int_0^1 \frac{4}{2x + 4}dx\)",
    r"\(= 1 + 4 \cdot \frac{1}{2}\left[\ln(2x + 4)\right]_0^1\)",
    r"\(= 1 + 2\left[\ln 6 - \ln 4\right]\)",
    r"\(= 1 + 2\ln\left(\frac{3}{2}\right)\)"))

q(2, "Conic Sections",
  p(r"Let \(A = \{(x, y) \in \mathbb{R} \times \mathbb{R} \mid 2x^2 + 2y^2 - 2x - 2y = 1\}\), \(B = \{(x, y) \in \mathbb{R} \times \mathbb{R} \mid 4x^2 + 4y^2 - 16y + 7 = 0\}\) and \(C = \{(x, y) \in \mathbb{R} \times \mathbb{R} \mid x^2 + y^2 - 4x - 2y + 5 \le r^2\}\).",
    r"Then the minimum value of \(|r|\) such that \(A \cup B \subseteq C\) is equal to:"),
  opts(r"\(\frac{3 + \sqrt{10}}{2}\)", r"\(\frac{2 + \sqrt{10}}{2}\)", r"\(\frac{3 + 2\sqrt{5}}{2}\)", r"\(1 + \sqrt{5}\)"),
  ["C"],
  p(img(2, 3, (100, 140, 480, 450), "Three circles: circle C centred at P(2, 1) enclosing circle A centred at (1, 1) and circle B centred at Q(0, 2) with radius 3/2, drawn on x and y axes, with the line from P through Q to the far point of B"),
    r"Let centre of circle \(C\) is \(P\)",
    r"Centre of circle \(B\) is \(Q\)",
    r"For \(A \cup B \subseteq C\)",
    r"\(r \ge PQ + \frac{3}{2}\)",
    r"\(r \ge \sqrt{2^2 + 1^2} + \frac{3}{2}\)",
    r"\(r \ge \frac{3 + 2\sqrt{5}}{2} \Rightarrow r_{\min} = \frac{3 + 2\sqrt{5}}{2}\)"))


at(3)

q(3, "Continuity and Differentiability",
  p(r"Let \(f : \left(-\frac{\pi}{4}, \frac{\pi}{4}\right) \to \mathbb{R}\) be defined as",
    r"\(f(x) = \begin{cases} (1 + |\sin x|)^{\frac{3a}{|\sin x|}} & , \ -\frac{\pi}{4} \lt x \lt 0 \\ b & , \ x = 0 \\ e^{\cot 4x / \cot 2x} & , \ 0 \lt x \lt \frac{\pi}{4} \end{cases}\)",
    r"If \(f\) is continuous at \(x = 0\), then the value of \(6a + b^2\) is equal to :"),
  opts(r"\(e\)", r"\(1 + e\)", r"\(1 - e\)", r"\(e - 1\)"),
  ["B"],
  p(r"\(\text{RHL} = f(0^+) = \lim_{x \to 0^+} e^{\cot 4x / \cot 2x} = \lim_{x \to 0^+} e^{\tan 2x / \tan 4x} = e^{\frac{1}{2}}\)",
    r"\(\text{LHL} = f(0^-) = \lim_{x \to 0^-} (1 - \sin x)^{\frac{3a}{-\sin x}}\)",
    r"\(= e^{\lim_{x \to 0^-} \frac{-3a}{\sin x}(-\sin x)} = e^{3a}\)",
    r"For \(f(x)\) to be continuous",
    r"\(f(0^+) = f(0^-) = f(0)\)",
    r"\(\Rightarrow e^{\frac{1}{2}} = e^{3a} = b \Rightarrow a = \frac{1}{6}\) and \(b = e^{\frac{1}{2}}\)",
    r"\(\Rightarrow 6a + b^2 = 1 + e\)"))


at(4)

q(4, "Sets",
  p(r"The compound statement \((P \vee Q) \wedge (\sim P) \Rightarrow Q\) is equivalent to"),
  opts(r"\(\sim(P \Rightarrow Q) \Leftrightarrow P \wedge \sim Q\)", r"\(\sim(P \Rightarrow Q)\)", r"\(P \wedge \sim Q\)", r"\(P \vee Q\)"),
  ["A"],
  p(r"\((P \vee Q) \wedge (\sim P) \Rightarrow Q\)",
    '<table><tr><th>\\(P\\)</th><th>\\(Q\\)</th><th>\\(P \\vee Q\\)</th><th>\\(\\sim P\\)</th><th>\\((P \\vee Q) \\wedge (\\sim P)\\)</th><th>\\((P \\vee Q) \\wedge (\\sim P) \\Rightarrow Q\\)</th><th>\\(P \\Rightarrow Q\\)</th><th>\\(\\sim(P \\Rightarrow Q)\\)</th><th>\\(\\sim Q\\)</th><th>\\(P \\wedge \\sim Q\\)</th><th>\\(\\sim(P \\Rightarrow Q) \\Leftrightarrow (P \\wedge \\sim Q)\\)</th></tr>'
    '<tr><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td></tr>'
    '<tr><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>'
    '<tr><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td></tr>'
    '<tr><td>F</td><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td></tr></table>'))

q(5, "Conic Sections",
  p(r"Let \(P\) and \(Q\) be two distinct points on a circle which has centre at \(C(2, 3)\) and which passes through origin \(O\). If \(OC\) is perpendicular to both the line segments \(CP\) and \(CQ\), then the set \(\{P, Q\}\) is equal to:"),
  opts(r"\(\{(-1, 5), (5, 1)\}\)", r"\(\{(2 + 2\sqrt{2},\ 3 - \sqrt{5}),\ (2 - 2\sqrt{2},\ 3 + \sqrt{5})\}\)",
       r"\(\{(2 + 2\sqrt{2},\ 3 + \sqrt{5}),\ (2 - 2\sqrt{2},\ 3 - \sqrt{5})\}\)", r"\(\{(4, 0), (0, 6)\}\)"),
  ["A"],
  p(r"\((x - 2)^2 + (y - 3)^2 = 13\)",
    img(5, 4, (170, 1195, 400, 1352), "Circle with centre C(2, 3), a diameter line through P and Q with the radius CO from the origin (0, 0) drawn dotted and meeting that diameter at a right angle at C"),
    "Equation of line OC",
    r"\(y = \frac{3}{2}x\)",
    r"line perpendicular to the above line and passing through \((2, 3)\) is \(3y + 2x = 13\)",
    r"Coordinates of \(P, Q \Rightarrow (2 \pm \sqrt{13}\cos\theta,\ 3 \pm \sqrt{13}\sin\theta)\)",
    r"\(\Rightarrow \left(2 \pm \sqrt{13}\left(\frac{-3}{\sqrt{13}}\right),\ 3 \pm \sqrt{13}\left(\frac{2}{\sqrt{13}}\right)\right)\)",
    r"\(\Rightarrow (-1, 5)\) & \((5, 1)\)"))


at(5)

q(6, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + \hat{j} + 2\hat{k}\) and \(\vec{b} = -\hat{i} + 2\hat{j} + 3\hat{k}\). Then the vector product \((\vec{a} + \vec{b}) \times \left(\left(\vec{a} \times \left((\vec{a} - \vec{b}) \times \vec{b}\right)\right) \times \vec{b}\right)\) is equal to :"),
  opts(r"\(7(30\hat{i} - 5\hat{j} + 7\hat{k})\)", r"\(5(34\hat{i} - 5\hat{j} + 3\hat{k})\)",
       r"\(5(30\hat{i} - 5\hat{j} + 7\hat{k})\)", r"\(7(34\hat{i} - 5\hat{j} + 3\hat{k})\)"),
  ["D"],
  p(r"\(\vec{a} = \hat{i} + \hat{j} + 2\hat{k},\ \vec{b} = -\hat{i} + 2\hat{j} + 3\hat{k}\)",
    r"\(\vec{a} + \vec{b} = 3\hat{j} + 5\hat{k},\ \vec{a} - \vec{b} = 2\hat{i} - \hat{j} - \hat{k}\)",
    r"\((\vec{a} - \vec{b}) \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & -1 & -1 \\ -1 & 2 & 3 \end{vmatrix} = -\hat{i} - 5\hat{j} + 3\hat{k}\)",
    r"\(\vec{a} \times ((\vec{a} - \vec{b}) \times \vec{b}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 2 \\ -1 & -5 & 3 \end{vmatrix} = 13\hat{i} - 5\hat{j} - 4\hat{k}\)",
    r"\((\vec{a} \times ((\vec{a} - \vec{b}) \times \vec{b})) \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 13 & -5 & -4 \\ -1 & 2 & 3 \end{vmatrix} = -7\hat{i} - 35\hat{j} + 21\hat{k}\)",
    r"\((\vec{a} + \vec{b}) \times ((\vec{a} \times ((\vec{a} - \vec{b}) \times \vec{b})) \times \vec{b}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 0 & 3 & 5 \\ -7 & -35 & 21 \end{vmatrix}\)",
    r"\(= 7\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 0 & 3 & 5 \\ -1 & -5 & 3 \end{vmatrix}\)",
    r"\(= 7(34\hat{i} - 5\hat{j} + 3\hat{k})\)"))


at(6)

q(7, "Matrices",
  p(r"Let \(A = \begin{bmatrix} 1 & 2 \\ -1 & 4 \end{bmatrix}\). If \(A^{-1} = \alpha I + \beta A\), \(\alpha, \beta \in \mathbb{R}\), \(I\) is a \(2 \times 2\) identity matrix, then \(4(\alpha - \beta)\) is equal to:"),
  opts(r"\(\frac{8}{3}\)", "4", "2", "5"),
  ["B"],
  p(r"\(A = \begin{bmatrix} 1 & 2 \\ -1 & 4 \end{bmatrix}\)",
    r"\(|A - I\lambda| = 0\)",
    r"\(\begin{vmatrix} 1 - \lambda & 2 \\ -1 & 4 - \lambda \end{vmatrix} = 0\)",
    r"\(\lambda^2 - 5\lambda + 6 = 0\)",
    r"\(\Rightarrow A^2 - 5A + 6I = 0\)",
    r"Multiply both side by \(A^{-1}\)",
    r"\(A - 5I + 6A^{-1} = 0\)",
    r"\(A^{-1} = \frac{1}{6}(5I - A) = \frac{5}{6}I - \frac{1}{6}A\) ... (1)",
    r"\(A^{-1} = \alpha I + \beta A\) ... (2)",
    "comparing equation (1) and (2) we get",
    r"\(\alpha = \frac{5}{6},\ \beta = -\frac{1}{6}\)",
    r"\(4(\alpha - \beta) = 4\left(\frac{5}{6} + \frac{1}{6}\right) = 4\)"))

q(8, "Complex Numbers and Quadratic Equations",
  p(r"Let \(C\) be the set of all complex numbers. Let",
    r"\(S_1 = \{z \in C \mid |z - 3 - 2i|^2 = 8\}\),",
    r"\(S_2 = \{z \in C \mid \text{Re}(z) \ge 5\}\) and",
    r"\(S_3 = \{z \in C \mid |z - \bar{z}| \ge 8\}\).",
    r"Then the number of elements in \(S_1 \cap S_2 \cap S_3\) is equal to:"),
  opts("Infinite", "0", "1", "2"),
  ["C"],
  p(r"Let \(z = x + iy\)",
    img(8, 7, (170, 170, 570, 520), "Argand plane with a circle centred at C(3, 2) touching the vertical line x = 5 near the point (3 + 2 root 2, 2) and passing through (5, 4) on the horizontal line y = 4; the region above y = 4 and the region to the right of x = 5 are hatched, overlapping only at (5, 4)"),
    r"\(S_3 \Rightarrow |2iy| \ge 8 \Rightarrow |y| \ge 4\)",
    r"\(S_2 \Rightarrow x \ge 5\)",
    r"\(S_1 \Rightarrow |z - 3 - 2i|^2 = 8 = (x - 3)^2 + (y - 2)^2 = 8\)",
    r"Is a circle with centre \((3, 2)\) and radius \(= 2\sqrt{2}\)",
    r"\(\because\) Circle passes through \((5, 4)\)",
    r"\(\Rightarrow\) There is exactly one point \((5, 4)\) in \(S_1 \cap S_2 \cap S_3\)"))


at(7)

q(9, "Conic Sections",
  p(r"A ray of light through \((2, 1)\) is reflected at a point \(P\) on the \(y\)-axis and then passes through the point \((5, 3)\). If this reflected ray is the directrix of an ellipse with eccentricity \(\frac{1}{3}\) and the distance of the nearer focus from the directrix is \(\frac{8}{\sqrt{53}}\), then the equation of the other directrix can be:"),
  opts(r"\(2x - 7y + 29 = 0\) or \(2x - 7y - 7 = 0\)", r"\(2x - 7y - 39 = 0\) or \(2x - 7y - 7 = 0\)",
       r"\(11x - 7y - 8 = 0\) or \(11x + 7y + 15 = 0\)", r"\(11x + 7y + 8 = 0\) or \(11x + 7y - 15 = 0\)"),
  ["A"],
  p(img(9, 7, (170, 1115, 670, 1390), "Axes with the point P on the y-axis; the incident ray comes from (2, 1) up to P, the reflected ray goes from P to (5, 3); the mirror image (-2, 1) of the source point is marked to the left of the y-axis, and the x-axis is marked at 5"),
    "Equation of reflected ray",
    r"\((y - 3) = \frac{2}{7}(x - 5)\)",
    r"\(7y - 21 = 2x - 10\)",
    r"\(2x - 7y + 11 = 0\)",
    r"Let equation of other directrix be \(2x - 7y + \lambda = 0\)",
    "Distance of directrix from focus",
    r"\(\frac{a}{e} - ae = \frac{8}{\sqrt{53}}\) \(\quad\left[e = \frac{1}{3}\right]\)",
    r"\(3a - \frac{a}{3} = \frac{8}{\sqrt{53}}\)",
    r"\(a = \frac{3}{\sqrt{53}}\)",
    r"Distance between two directrix \(= \frac{2a}{e}\)",
    r"\(= 2 \times 3 \times \frac{3}{\sqrt{53}} = \frac{18}{\sqrt{53}}\)",
    r"\(\left|\frac{\lambda - 11}{\sqrt{53}}\right| = \frac{18}{\sqrt{53}}\)",
    r"\(\lambda = 29, -7\)",
    r"\(2x - 7y - 7 = 0\) or \(2x - 7y + 29 = 0\)"))

at(8)

q(10, "Application of Integrals",
  p(r"If the area of the bounded region \(R = \left\{(x, y) : \max\{0, \log_e x\} \le y \le 2^x,\ \frac{1}{2} \le x \le 2\right\}\) is \(\alpha(\log_e 2)^{-1} + \beta(\log_e 2) + \gamma\), then the value of \((\alpha + \beta - 2\gamma)^2\) is equal to:"),
  opts("8", "1", "2", "4"),
  ["C"],
  p(img(10, 9, (190, 118, 870, 480), "Graphs of y = 2^x (upper curve) and y = ln x (lower curve, crossing the x-axis at 1) for x between 1/2 and 2; vertical lines are drawn at x = 1/2, x = 1 and x = 2, and the region between the curves is the bounded area"),
    r"Area bounded \(= \int_{\frac{1}{2}}^{1} 2^x dx + \int_1^2 (2^x - \ell nx)dx\)",
    r"\(= \int_{\frac{1}{2}}^{2} 2^x dx - \int_1^2 \ell nx\,dx\)",
    r"\(= \left[\frac{2^x}{\ell n2}\right]_{\frac{1}{2}}^{2} - \left[x\ell nx - x\right]_1^2\)",
    r"\(= \left[\frac{4}{\ell n2} - \frac{\sqrt{2}}{\ell n2}\right] - \left[(2\ell n2 - 2) - (-1)\right]\)",
    r"\(= \frac{4 - \sqrt{2}}{\ell n2} - 2\ell n2 + 1\)",
    r"On comparing with \(\frac{\alpha}{\ell n2} + \beta\ell n2 + \gamma\)",
    r"\(\alpha = 4 - \sqrt{2},\ \beta = -2,\ \gamma = 1\)",
    r"So, \((\alpha + \beta - 2\gamma)^2 = 2\)"))

at(9)

q(11, "Binomial Theorem",
  p(r"If the coefficients of \(x^7\) in \(\left(x^2 + \frac{1}{bx}\right)^{11}\) and \(x^{-7}\) in \(\left(x - \frac{1}{bx^2}\right)^{11}\), \(b \ne 0\), are equal then the value of \(b\) is equal to:"),
  opts("1", "2", "-2", "-1"),
  ["A"],
  p(r"\(\left(x^2 + \frac{1}{bx}\right)^{11}\)",
    r"\(T_{r+1} = {}^{11}C_r (x^2)^{11 - r}\left(\frac{1}{bx}\right)^r\)",
    r"\(= {}^{11}C_r x^{22 - 2r - r}\frac{1}{b^r}\)",
    r"\(= {}^{11}C_r x^{22 - 3r} \cdot \frac{1}{b^r}\)",
    r"Coeff of \(x^7 \Rightarrow 22 - 3r = 7\)",
    r"\(15 = 3r \Rightarrow r = 5\)",
    r"Now, \(\left(x - \frac{1}{bx^2}\right)^{11}\)",
    r"\(T_{r+1} = {}^{11}C_r x^{11 - r}\frac{1}{(bx^2)^r}\)",
    r"\(= {}^{11}C_r x^{11 - 3r}\frac{1}{b^r}\)",
    r"Coeff of \(x^{-7} \Rightarrow 11 - 3r = -7\)",
    r"\(18 = 3r \Rightarrow r = 6\)",
    r"\({}^{11}C_5 \frac{1}{b^5} = {}^{11}C_6 \frac{1}{b^6}\)",
    r"\(b^5(b - 1) = 0\)",
    r"\(\Rightarrow b = 1,\ b \ne 0\)"))


at(10)

q(12, "Trigonometric Functions",
  p(r"If \(\sin\theta + \cos\theta = \frac{1}{2}\), then \(16(\sin(2\theta) + \cos(4\theta) + \sin(6\theta))\) is equal to:"),
  opts("27", "23", "-27", "-23"),
  ["D"],
  p(r"\((\sin\theta + \cos\theta)^2 = \frac{1}{4}\)",
    r"\(1 + \sin 2\theta = \frac{1}{4}\)",
    r"\(\sin 2\theta = \frac{-3}{4}\)",
    r"\(16(\sin 2\theta + \cos 4\theta + \sin 6\theta) = 16(\sin 2\theta + 1 - 2\sin^2 2\theta + 3\sin 2\theta - 4\sin^3 2\theta)\)",
    r"\(= 16(4\sin 2\theta + 1 - 2\sin^2 2\theta - 4\sin^3 2\theta) = -23\)"))


at(11)

q(13, "Limits and Derivatives",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be a function such that \(f(2) = 4\) and \(f'(2) = 1\). Then, the value of \(\lim_{x \to 2}\frac{x^2 f(2) - 4f(x)}{x - 2}\) is equal to:"),
  opts("12", "8", "4", "16"),
  ["A"],
  p(r"\(\lim_{x \to 2}\frac{x^2 f(2) - 4f(x)}{x - 2} = \lim_{x \to 2}\frac{2xf(2) - 4f'(x)}{1} = 2 \cdot (2) \cdot f(2) - 4f'(2) = 16 - 4 = 12\)"))

q(14, "Probability",
  p(r"The probability that a randomly selected 2-digit number belongs to the set \(\{n \in \mathbb{N} : (2^n - 2) \text{ is a multiple of } 3\}\) is equal to:"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{2}{3}\)", r"\(\frac{1}{6}\)", r"\(\frac{1}{2}\)"),
  ["D"],
  p(r"Total number of cases \(= {}^{90}C_1 = 90\)",
    r"Now \(2^n - 2 = (3 - 1)^n - 2\)",
    r"\(= {}^nC_0 3^n - {}^nC_1 3^{n-1} + \ldots + (-1)^{n-1}\,{}^nC_{n-1}3 + (-1)^n\,{}^nC_n - 2\)",
    r"\(= 3(3^{n-1} - n \cdot 3^{n-2} + \ldots + (-1)^{n-1} \cdot n) + (-1)^n - 2\)",
    r"So \((2^n - 2)\) is multiple of 3 only when \(n\) is odd",
    r"So number of favourable cases \(= 45\), Hence required probability \(= \frac{45}{90} = \frac{1}{2}\)"))

q(15, "Differential Equations",
  p(r"Let \(y = y(x)\) be solution of the differential equation \(\log_e\left(\frac{dy}{dx}\right) = 3x + 4y\), with \(y(0) = 0\).",
    r"If \(y\left(-\frac{2}{3}\log_e 2\right) = \alpha\log_e 2\), then the value of \(\alpha\) is equal to:"),
  opts("2", r"\(\frac{1}{4}\)", r"\(-\frac{1}{4}\)", r"\(-\frac{1}{2}\)"),
  ["C"],
  p(r"\(\log_e\left(\frac{dy}{dx}\right) = 3x + 4y,\ y(0) = 0\)",
    r"\(\frac{dy}{dx} = e^{3x} \cdot e^{4y}\)",
    r"\(\int e^{-4y}dy = \int e^{3x}dx\)",
    r"\(\frac{e^{-4y}}{-4} = \frac{e^{3x}}{3} + c\)",
    r"\(y(0) = 0\)",
    r"\(-\frac{1}{4} = \frac{1}{3} + C\)",
    r"\(C = -\frac{7}{12}\)",
    r"\(\frac{e^{-4y}}{-4} = \frac{e^{3x}}{3} - \frac{7}{12}\)",
    r"Put \(x = -\frac{2}{3}\log_e 2\)",
    r"\(\frac{e^{-4y}}{-4} = \frac{e^{3 \cdot \left(-\frac{2}{3}\right)\log_e 2}}{3} - \frac{7}{12}\)",
    r"\(= \frac{e^{\log_e \frac{1}{4}}}{3} - \frac{7}{12}\)",
    r"\(\frac{e^{-4y}}{-4} = \frac{1}{12} - \frac{7}{12} = -\frac{1}{2}\)",
    r"\(e^{-4y} = 2\)",
    r"\(-4y = \log_e 2\)",
    r"\(y = -\frac{1}{4}\log_e 2\)",
    r"\(\Rightarrow \alpha = -\frac{1}{4}\)"))


at(12)

q(16, "Integrals",
  p(r"The value of the definite integral \(\int_{-\frac{\pi}{4}}^{\frac{\pi}{4}} \frac{dx}{(1 + e^{x\cos x})(\sin^4 x + \cos^4 x)}\) is equal to:"),
  opts(r"\(-\frac{\pi}{2}\)", r"\(-\frac{\pi}{4}\)", r"\(\frac{\pi}{\sqrt{2}}\)", r"\(\frac{\pi}{2\sqrt{2}}\)"),
  ["D"],
  p(r"\(f(a + b - x) = f(x)\)",
    r"\(I = \int_{-\pi/4}^{\pi/4} \frac{e^{x\cos x}}{(1 + e^{x\cos x})(\sin^4 x + \cos^4 x)}dx\)",
    r"\(2I = \int_{-\pi/4}^{\pi/4} \frac{1}{\sin^4 x + \cos^4 x}dx\)",
    r"\(2I = \int_{-\pi/4}^{\pi/4} \frac{1}{1 - \frac{1}{2}\sin^2 2x}dx\)",
    r"\(2I = \int_{-\pi/4}^{\pi/4} \frac{2\sec^2 2x}{\sec^2 2x + 1}dx\) \(\quad(\text{put } \tan 2x = t)\)",
    r"\(2I = \frac{4}{2}\int_0^\infty \frac{dt}{2 + t^2} = \left(\frac{1}{\sqrt{2}}\tan^{-1}\frac{t}{\sqrt{2}}\right)_0^\infty\)",
    r"\(I = \frac{\pi}{2\sqrt{2}}\)"))


at(13)

q(17, "Conic Sections",
  p(r"Two tangents are drawn from the point \(P(-1, 1)\) to the circle \(x^2 + y^2 - 2x - 6y + 6 = 0\). If these tangents touch the circle at points \(A\) and \(B\), and if \(D\) is a point on the circle such that length of the segments \(AB\) and \(AD\) are equal, then the area of the triangle \(ABD\) is equal to:"),
  opts("4", "2", r"\(3(\sqrt{2} - 1)\)", r"\(3(\sqrt{2} + 2)\)"),
  ["A"],
  p(img(17, 13, (170, 935, 600, 1230), "Circle with centre (1, 3) on x and y axes; the chord BD from B(-1, 3) to D passes through the centre, A(1, 1) is at the bottom of the circle, triangle ABD has AB and AD each marked 2 root 2, and P(-1, 1) lies on the left"),
    r"\(\Delta PAB = \frac{1}{2} \times 4 \times 2 = 4\)"),
  note="The printed working finds the area of triangle PAB (also 4) rather than ABD, and the answer is unaffected, since triangle ABD (right angled at A with AB = AD = 2 root 2) has area 4 as well.")


at(14)

q(18, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta\) be two roots of the equation \(x^2 + (20)^{\frac{1}{4}}x + (5)^{\frac{1}{2}} = 0\). Then \(\alpha^8 + \beta^8\) is equal to:"),
  opts("50", "160", "10", "100"),
  ["A"],
  p(r"\(x^2 + (20)^{1/4}x + 5^{1/2} = 0,\quad \alpha^8 + \beta^8 = ?\)",
    r"\((x^2 + \sqrt{5})^2 = \sqrt{20}x^2\)",
    r"\(x^4 + 5 + 2\sqrt{5}x^2 = \sqrt{20}x^2 = 2\sqrt{5}x^2\)",
    r"\(x^4 = -5\)",
    r"\(x^8 = 25\)",
    r"\(\alpha^8 = 25,\ \beta^8 = 25\)",
    r"\(\alpha^8 + \beta^8 = 50\)"))

q(19, "Three Dimensional Geometry",
  p(r"Let the plane passing through the point \((-1, 0, -2)\) and perpendicular to each of the planes \(2x + y - z = 2\) and \(x - y - z = 3\) be \(ax + by + cz + 8 = 0\). Then the value of \(a + b + c\) is equal to:"),
  opts("5", "8", "4", "3"),
  ["C"],
  p(r"Equation of plane is \(ax + by + cz + 8 = 0\)",
    r"As it passes through \((-1, 0, -2)\)",
    r"so \(-a - 2c + 8 = 0\) ... (1)",
    r"\(ax + by + cz + 8 = 0\) is perpendicular to \(2x + y - z = 2\) and \(x - y - z = 3\)",
    r"so \(2a + b - c = 0\) .... (2)",
    r"\(a - b - c = 0\) ... (3)",
    r"Solving (1), (2) and (3), we get",
    r"\(a = 2,\ b = -1,\ c = 3\)",
    r"so, \(a + b + c = 4\)"))

q(20, "Statistics",
  p(r"If the mean and variance of the following data: 6, 10, 7, 13, \(a\), 12, \(b\), 12 are 9 and \(\frac{37}{4}\) respectively, then \((a - b)^2\) is equal to:"),
  opts("12", "32", "16", "24"),
  ["C"],
  p(r"\(9 = \frac{10 + 13 + 6 + 7 + a + 12 + b + 12}{8}\)",
    r"\(\Rightarrow a + b = 12\) ......... (i)",
    r"\(\sum x_i^2 = 100 + 169 + 36 + 49 + a^2 + 144 + b^2 + 144 = a^2 + b^2 + 642\)",
    r"\(\sigma^2 = \frac{\sum x_i^2}{8} - (\bar{x})^2 = \frac{37}{4}\)",
    r"\(\frac{a^2 + b^2 + 642}{8} - 81 = \frac{37}{4}\)",
    r"\(\Rightarrow a^2 + b^2 = 80 \Rightarrow a^2 + (12 - a)^2 = 80 \Rightarrow a^2 - 12a + 32 = 0\)",
    r"\(\Rightarrow a = 4\) or \(a = 8\)",
    r"\(b = 8\) or \(b = 4\)",
    r"\(\Rightarrow (a - b)^2 = 16\)"))


at(15)

q(21, "Continuity and Differentiability",
  p(r"Let \(f : [0, 3] \to \mathbb{R}\) be defined by \(f(x) = \min\{x - [x],\ 1 + [x] - x\}\)",
    r"Where \([x]\) is the greatest integer less than or equal to \(x\).",
    r"Let \(P\) denote the set containing all \(x \in [0, 3]\) where \(f\) is discontinuous, and \(Q\) denote the set containing all \(x \in (0, 3)\) where \(f\) is not differentiable. Then the sum of number of elements in \(P\) and \(Q\) is equal to ______."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(f(x) = \min\{\{x\},\ 1 - \{x\}\}\)",
    img(21, 16, (170, 115, 400, 262), "Graph of f(x) on [0, 3]: a zigzag of straight lines rising from 0 to height 1/2 at x = 1/2, falling to 0 at x = 1, rising to 1/2 at x = 3/2, falling to 0 at x = 2, rising to 1/2 at x = 5/2 and falling to 0 at x = 3, with a dashed line at height 1/2"),
    r"So, number discontinuous point \(= 0\)",
    r"Number of non-differentiable point \(= 5\)",
    r"\(\left\{\frac{1}{2}, 1, \frac{3}{2}, 2, \frac{5}{2}\right\}\)",
    r"So, \(n(P) = 0,\ n(Q) = 5\)",
    r"\(n(P) + n(Q) = 5\)"))


at(16)

q(22, "Integrals",
  p(r"Let the domain of the function \(f(x) = \log_4(\log_5(\log_3(18x - x^2 - 77)))\) be \((a, b)\). Then the value of the integral \(\int_a^b \frac{\sin^3 x}{\sin^3 x + \sin^3(a + b - x)}dx\) is equal to ______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\log_5\log_3(18x - x^2 - 77) > 0\)",
    r"\(18x - x^2 - 77 > 3\)",
    r"\(x^2 - 18x + 80 \lt 0\)",
    r"\((x - 8)(x - 10) \lt 0\)",
    r"\(x \in (8, 10)\)",
    r"\(\therefore a = 8\) and \(b = 10\)",
    r"\(\therefore I = \int_a^b \frac{\sin^3 x\,dx}{\sin^3 x + \sin^3(a + b - x)} = \int_8^{10} \frac{\sin^3 x\,dx}{\sin^3 x + \sin^3(18 - x)}\)",
    "Using the property",
    r"\(\int_a^b f(x)dx = \int_a^b f(a + b - x)dx\), we get",
    r"\(2I = \int_8^{10} 1\,dx = 2\)",
    r"\(\therefore I = 1\)"))


at(17)

q(23, "Three Dimensional Geometry",
  p(r"Let a plane \(P\) pass through the point \((3, 7, -7)\) and contain the line, \(\frac{x - 2}{-3} = \frac{y - 3}{2} = \frac{z + 2}{1}\). If distance of the plane \(P\) from the origin is \(d\), then \(d^2\) is equal to ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Equation of plane \(a(x - 3) + b(y - 7) + c(z + 7) = 0\) ....... (i)",
    r"Where \(a, b, c\) are the direction ratio of the normal to the plane",
    r"Given line is \(\frac{x - 2}{-3} = \frac{y - 3}{2} = \frac{z + 2}{1}\) ....... (ii)",
    r"If plane (i) contains the given line then",
    r"\(-3a + 2b + c = 0\) .........(iii)",
    r"Also point \((2, 3, -2)\) on line (ii) lies in plane (i)",
    r"\(a(2 - 3) + b(3 - 7) + c(-2 + 7) = 0\)",
    r"\(-a - 4b + 5c = 0\) .........(iv)",
    "Now solving (iii) and (iv)",
    r"We get \(\frac{a}{14} = \frac{b}{14} = \frac{c}{14} = \lambda\) (say)",
    "Substituting the values of a, b, and c in equation (i)",
    r"We get \(x + y + z - 3 = 0\)",
    "This is equation of plane",
    "Now distance of the plane p from the origin",
    r"\(d = \left|\frac{-3}{\sqrt{1 + 1 + 1}}\right| = \frac{3}{\sqrt{3}} = \sqrt{3}\)",
    r"\(d^2 = 3\)"))

q(24, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + \hat{j} + \hat{k}\), \(\vec{b}\) and \(\vec{c} = \hat{j} - \hat{k}\) be three vectors such that \(\vec{a} \times \vec{b} = \vec{c}\) and \(\vec{a} \cdot \vec{b} = 1\). If the length of projection vector of the vector \(\vec{b}\) on the vector \(\vec{a} \times \vec{c}\) is \(l\), then the value of \(3l^2\) is equal to ______."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\vec{a} \times \vec{b} = \vec{c}\)",
    r"Take dot product with \(\vec{c}\)",
    r"\((\vec{a} \times \vec{b}) \cdot \vec{c} = |\vec{c}|^2 = 2\)",
    r"Length of projection of \(\vec{b}\) on \((\vec{a} \times \vec{c})\) is \(\ell\)",
    r"\(\ell = \frac{|\vec{b} \cdot (\vec{a} \times \vec{c})|}{|\vec{a} \times \vec{c}|}\)",
    r"\(\ell = \frac{2}{\sqrt{6}}\)",
    r"\(\ell^2 = \frac{4}{6}\)",
    r"\(3\ell^2 = 2\)"))


at(18)

q(25, "Sequences and Series",
  p(r"If \(\log_3 2, \log_3(2^x - 5), \log_3\left(2^x - \frac{7}{2}\right)\) are in an arithmetic progression, then the value of \(x\) is equal to ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(2\log_3(2^x - 5) = \log_3 2 + \log_3\left(2^x - \frac{7}{2}\right)\)",
    r"\(\Rightarrow \log_3(2^x - 5)^2 = \log_3\left(2\left(2^x - \frac{7}{2}\right)\right)\)",
    r"\(\Rightarrow (2^x)^2 - 10(2^x) + 25 = 2(2^x) - 7\)",
    r"\(\Rightarrow (2^x)^2 - 12(2^x) + 32 = 0\)",
    r"\(\Rightarrow 2^x = 4\) or \(8\)",
    r"\(\Rightarrow x = 2\) or \(3\)",
    r"For \(x = 2\), \(\log(2^x - 5)\) is not defined",
    r"\(\Rightarrow x = 3\)"))

q(26, "Determinants",
  p(r"Let \(f(x) = \begin{vmatrix} \sin^2 x & -2 + \cos^2 x & \cos 2x \\ 2 + \sin^2 x & \cos^2 x & \cos 2x \\ \sin^2 x & \cos^2 x & 1 + \cos 2x \end{vmatrix}\), \(x \in [0, \pi]\)",
    r"Then the maximum value of \(f(x)\) is equal to ______."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(R_1 \to R_1 - R_2\)",
    r"\(R_2 \to R_2 - R_3\)",
    r"\(= \begin{vmatrix} -2 & -2 & 0 \\ 2 & 0 & -1 \\ \sin^2 x & \cos^2 x & 1 + \cos 2x \end{vmatrix}\)",
    r"\(= -2(\cos^2 x) + 2(2 + 2\cos 2x + \sin^2 x)\)",
    r"\(= -2\cos^2 x + 4 + 4\cos 2x + 2\sin^2 x\)",
    r"\(= -2(\cos^2 x - \sin^2 x) + 4\cos 2x + 4\)",
    r"\(= 4 + 2\cos 2x = 2(2 + \cos 2x)\), maximum value of \(f(x) = 6\)"))


at(19)

q(27, "Differential Equations",
  p(r"If \(y = y(x),\ y \in \left[0, \frac{\pi}{2}\right)\) is the solution of the differential equation \(\sec y\frac{dy}{dx} - \sin(x + y) - \sin(x - y) = 0\) with \(y(0) = 0\), then \(5y'\left(\frac{\pi}{2}\right)\) is equal to ______."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\sec y\frac{dy}{dx} = 2\sin(x)\cos(y)\) ..........(1)",
    r"\(\int \sec^2 y\,dy = \int 2\sin x\,dx\)",
    r"\(\tan y = -2\cos x + c\)",
    r"When \(x = 0,\ y = 0 \Rightarrow c = 2\)",
    r"\(\tan y = -2\cos x + 2\) ..........(2)",
    r"\(\because \sec^2 y\frac{dy}{dx} = 2\sin x\)",
    r"\((1 + \tan^2 y)\frac{dy}{dx} = 2\sin x\) ..........(3)",
    "By equation (2) & (3)",
    r"\(\frac{dy}{dx} = \frac{2\sin x}{1 + (2 - 2\cos x)^2}\)",
    r"\(f'\left(\frac{\pi}{2}\right) = \frac{2}{1 + (2)^2} = \frac{2}{5} \Rightarrow 5f'\left(\frac{\pi}{2}\right) = 2\)"))

q(28, "Relations and Functions",
  p(r"Let \(S = \{1, 2, 3, 4, 5, 6, 7\}\). Then the number of possible function \(f : S \to S\) such that \(f(m \cdot n) = f(m) \cdot f(n)\) for every \(m, n \in S\) and \(m \cdot n \in S\) is equal to ______."),
  [],
  {"value": 490, "tolerance": 0},
  p(r"\(S = \{1, 2, 3, 4, 5, 6, 7\}\)",
    r"\(f : S \to S\) such that \(f(m \cdot n) = f(m) \cdot f(n)\ \forall m, n \in S\) and \(m \cdot n \in S\)",
    "Then",
    r"Case I \(m = 1\), then \(f(n) = f(1)f(n)\)",
    r"\(\Rightarrow f(n)(1 - f(1)) = 0\)",
    r"\(\Rightarrow f(1) = 1\)",
    r"When \(m = n = 2 \Rightarrow f(4) = f(2)f(2)\)",
    r"\(= \begin{cases} f(2) = 1 & \Rightarrow f(4) = 1 \\ f(2) = 2 & \Rightarrow f(4) = 4 \\ f(2) = 3 & \Rightarrow f(4) = 9 \notin S \end{cases}\)",
    r"Hence \(f(2)\) can be 1 or 2",
    r"Put \(m = 2,\ n = 3\)",
    r"\(\Rightarrow f(6) = f(2)f(3) = \begin{cases} \text{when } f(2) = 1, & f(3) = 1, 2, 3, \ldots, 7 \\ & f(6) = 1, 2, 3, \ldots, 7 \quad f(4) = 4 \\ f(2) = 2 \quad \text{then} & f(3) = 1, 2, 3 \end{cases}\)",
    r"Also \(f(5)\) & \(f(7)\) may take any value from \(\{1, 2, 3, \ldots, 7\}\)",
    r"So total number of such functions \(= 1 \times 1 \times 7 \times 1 \times 7 \times 7 + 1 \times 1 \times 3 \times 1 \times 7 \times 7\)",
    r"\(= 49(7 + 3) = 490\)"))


at(20)

q(29, "Determinants",
  p(r"For real numbers \(\alpha\) and \(\beta\), consider the following system of linear equations: \(x + y - z = 2,\ x + 2y + \alpha z = 1,\ 2x - y + z = \beta\). If the system has infinite solutions, then \(\alpha + \beta\) is equal to ______."),
  [],
  {"value": 5, "tolerance": 0},
  p("The system has infinite solution",
    r"\(\Delta = \Delta_1 = \Delta_2 = \Delta_3 = 0\)",
    r"\(\Delta = \begin{vmatrix} 1 & 1 & -1 \\ 1 & 2 & \alpha \\ 2 & -1 & 1 \end{vmatrix} = 0\)",
    r"\(1(2 + \alpha) - 1(1 - 2\alpha) - 1(-1 - 4) = 0\)",
    r"\(3\alpha = -6\)",
    r"\(\alpha = -2\)",
    r"\(\Delta_3 = \begin{vmatrix} 1 & 1 & 2 \\ 1 & 2 & 1 \\ 2 & -1 & \beta \end{vmatrix} = 0\)",
    r"\(1(2\beta + 1) - 1(\beta - 2) + 2(-1 - 4) = 0\)",
    r"\(\beta = 7\)",
    r"\(\therefore \alpha + \beta = 5\)"))


at(21)

q(30, "Integrals",
  p(r"Let \(F : [3, 5] \to \mathbb{R}\) be a twice differentiable function on \((3, 5)\) such that \(F(x) = e^{-x}\int_3^x (3t^2 + 2t + 4F'(t))dt\).",
    r"If \(F'(4) = \frac{\alpha e^\beta - 224}{(e^\beta - 4)^2}\), then \(\alpha + \beta\) is equal to ______."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"Put \(x = 3 \Rightarrow F(3) = 0\)",
    r"\(e^{-x}\left[t^3 + t^2 + 4F(t)\right]_3^x = F(x)\)",
    r"\(e^{-x}(x^3 + x^2 + 4F(x) - (27 + 9 + 4F(3))) = F(x)\)",
    r"\(\Rightarrow F(x) = e^{-x}(x^3 + x^2 - 36 + 4F(x))\)",
    r"\(\Rightarrow e^x F(x) = x^3 + x^2 - 36 + 4F(x)\)",
    r"\(F(x) = \frac{x^3 + x^2 - 36}{(e^x - 4)}\)",
    r"\(F'(x) = \frac{(3x^2 + 2x)(e^x - 4) - (e^x)(x^3 + x^2 - 36)}{(e^x - 4)^2}\)",
    r"\(F'(4) = \frac{56(e^4 - 4) - e^4(44)}{(e^4 - 4)^2}\)",
    r"\(F'(4) = \frac{12e^4 - 224}{(e^4 - 4)^2}\)",
    r"Hence \(\alpha = 12\) and \(\beta = 4\)",
    r"\(\alpha + \beta = 16\)"))

paper.save()
