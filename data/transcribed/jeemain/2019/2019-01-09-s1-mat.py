"""9 Jan 2019 Shift 1, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-09-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(28)

q(1, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{y \to 0} \frac{\sqrt{1 + \sqrt{1 + y^4}} - \sqrt{2}}{y^4}\)"),
  opts(r"exists and equals \(\frac{1}{2\sqrt{2}}\)", r"exists and equals \(\frac{1}{4\sqrt{2}}\)",
       r"exists and equals \(\frac{1}{2\sqrt{2}(\sqrt{2} + 1)}\)", r"does not exist"),
  ["B"],
  p(r"\(\displaystyle\lim_{y \to 0} \frac{\sqrt{1 + \sqrt{1 + y^4}} - \sqrt{2}}{y^4}\)",
    r"Rationalise",
    r"\(= \displaystyle\lim_{y \to 0} \frac{\sqrt{1 + \sqrt{1 + y^4}} - \sqrt{2}}{y^4} \times \frac{\sqrt{1 + \sqrt{1 + y^4}} + \sqrt{2}}{\sqrt{1 + \sqrt{1 + y^4}} + \sqrt{2}}\)",
    r"\(= \displaystyle\lim_{y \to 0} \frac{1 + \sqrt{1 + y^4} - 2}{\left(\sqrt{1 + \sqrt{1 + y^4}} + \sqrt{2}\right) y^4}\)",
    r"\(= \displaystyle\lim_{y \to 0} \frac{\sqrt{1 + y^4} - 1}{2\sqrt{2}\, y^4}\)",
    r"\(= \displaystyle\frac{1}{2\sqrt{2}} \lim_{y \to 0} \frac{\left(\sqrt{1 + y^4} - 1\right)\left(\sqrt{1 + y^4} + 1\right)}{\left(\sqrt{1 + y^4} + 1\right) \cdot y^4}\)",
    r"\(= \displaystyle\frac{1}{2\sqrt{2}} \lim_{y \to 0} \frac{1 + y^4 - 1}{y^4\left(\sqrt{1 + y^4} + 1\right)}\)",
    r"\(= \displaystyle\frac{1}{2\sqrt{2}} \times \frac{1}{2} = \frac{1}{4\sqrt{2}}\)"))

at(29)

q(2, "Sequences and Series",
  p(r"If a, b and c be three distinct real numbers in G.P. and \(a + b + c = xb\), then x cannot be :"),
  opts(r"\(-2\)", r"\(2\)", r"\(-3\)", r"\(4\)"),
  ["B"],
  p(r"Let 3 distinct numbers are \(a, ar, ar^2\)",
    r"given \(a + b + c = xb\)",
    r"\(a + ar + ar^2 = xar\)",
    r"\(1 + r + r^2 = xr\)",
    r"\(r^2 + r(1 - x) + 1 = 0\)",
    r"\(D \ge 0\)",
    r"\((1 - x)^2 - 4 \ge 0\)",
    r"\(((1 - x) - 2)(1 - x + 2) \ge 0\)",
    r"\((x + 1)(x - 3) \ge 0\)",
    r"\(x \le -1\) or \(x \ge 3\)"))

q(3, "Application of Derivatives",
  p(r"The maximum volume (in cu.m) of the right circular cone having slant height 3 m is :"),
  opts(r"\(6\pi\)", r"\(\frac{4}{3}\pi\)", r"\(2\sqrt{3}\pi\)", r"\(3\sqrt{3}\pi\)"),
  ["C"],
  p(img(3, 29, (180, 668, 310, 822), "a right circular cone with height h marked inside it, base radius r and slant height 3 marked along the slant side"),
    r"\(V = \frac{1}{3}\pi r^2 h\)",
    r"(Given \(h^2 + r^2 = 9\))",
    r"\(V = \frac{1}{3}\pi(9 - h^2)h\)",
    r"\(\frac{dV}{dh} = \frac{1}{3}\pi\left[9 - 3h^2\right]\)",
    r"For maximum & minimum \(\frac{dV}{dh} = 0\)",
    r"\(9 = 3h^2\)",
    r"\(h^2 = 3\)",
    r"\(\frac{d^2V}{dh^2} = \frac{1}{3}\pi(-6h) < 0\)",
    r"Maximum at \(h = \sqrt{3}\)",
    r"\(r^2 = 9 - h^2\)",
    r"\(r^2 = 9 - 3\)",
    r"\(r^2 = 6\)",
    r"\(V_{\max} = \frac{1}{3}\pi \times 6 \times \sqrt{3} = 2\sqrt{3}\,\pi\)"))

at(30)

q(4, "Determinants",
  p(r"The system of linear equations",
    r"\(x + y + z = 2\)",
    r"\(2x + 3y + 2z = 5\)",
    r"\(2x + 3y + (a^2 - 1)z = a + 1\)"),
  opts(r"has infinitely many solutions for \(a = 4\)", r"has a unique solution for \(|a| = \sqrt{3}\)",
       r"is inconsistent when \(|a| = \sqrt{3}\)", r"is inconsistent when \(a = 4\)"),
  ["C"],
  p(r"\(\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 2 & 3 & 2 \\ 2 & 3 & a^2 - 1 \end{vmatrix}\)",
    r"\(= 3(a^2 - 1) - 6 - 2(a^2 - 1) + 4 + 0\)",
    r"\(= a^2 - 3\)",
    r"For unique solution \(\Delta \ne 0\)",
    r"\(a \ne \pm\sqrt{3}\)",
    r"\(\therefore\) For inconsistent \(|a| = \sqrt{3}\)"))

q(5, "Continuity and Differentiability",
  p(r"Let \(f : R \to R\) be a function defined as",
    r"\(f(x) = \begin{cases} 5, & \text{if } x \le 1 \\ a + bx, & \text{if } 1 \lt x \lt 3 \\ b + 5x, & \text{if } 3 \le x \lt 5 \\ 30, & \text{if } x \ge 5 \end{cases}\)",
    r"Then, f is"),
  opts(r"continuous if \(a = 0\) and \(b = 5\)", r"continuous if \(a = -5\) and \(b = 10\)",
       r"continuous if \(a = 5\) and \(b = 5\)", r"not continuous for any values of a and b"),
  ["D"],
  p(r"For f to be continuous at \(x = 1\)",
    r"\(f(1^-) = f(1^+)\)",
    r"\(5 = a + b\) \(\ldots(1)\)",
    r"For f to be continuous at \(x = 3\)",
    r"\(f(3^-) = f(3^+)\)",
    r"\(a + 3b = b + 15\)",
    r"\(a + 2b = 15\) \(\ldots(2)\)",
    r"From (1) & (2)",
    r"\(5 + b = 15\)",
    r"\(\Rightarrow b = 10\) & \(a = -5\)",
    r"For f to be continuous at \(x = 5\)",
    r"\(f(5^-) = f(5^+)\)",
    r"\(b + 25 = 30\)",
    r"\(b = 5\)",
    r"not continuous"))

at(31)

q(6, "Conic Sections",
  p(r"Axis of a parabola lies along x-axis. If its vertex and focus are at distances 2 and 4 respectively from the origin, on the positive x-axis then which of the following points does not lie on it ?"),
  opts(r"\((8, 6)\)", r"\((4, -4)\)", r"\((6, 4\sqrt{2})\)", r"\((5, 2\sqrt{6})\)"),
  ["A"],
  p(img(6, 31, (185, 235, 395, 408), "a parabola opening to the right along the x-axis with vertex at (2, 0) and focus S at (4, 0), the distance between them marked a"),
    r"Equation of parabola is",
    r"\((y - 0)^2 = 4a(x - 2)\)",
    r"\(y^2 = 4 \cdot 2(x - 2)\)",
    r"\(y^2 = 8(x - 2)\)",
    r"check option (1) is correct"))

q(7, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha\) and \(\beta\) be two roots of the equation \(x^2 + 2x + 2 = 0\), then \(\alpha^{15} + \beta^{15}\) is equal to :"),
  opts(r"\(-256\)", r"\(512\)", r"\(-512\)", r"\(256\)"),
  ["A"],
  p(r"Equation \(x^2 + 2x + 2 = 0\) has roots \(\alpha, \beta\)",
    r"\((x + 1)^2 + 1 = 0\)",
    r"\(x + 1 = \pm i\)",
    r"\(x = -1 \pm i\)",
    r"Let \(\alpha = -1 + i\), \(\beta = -1 - i\)",
    r"\(\alpha = \sqrt{2}\, e^{i3\pi/4}\), \(\beta = \sqrt{2}\, e^{i5\pi/4}\)",
    r"\(\therefore \alpha^{15} + \beta^{15} = \left(\sqrt{2}\, e^{i3\pi/4}\right)^{15} + \left(\sqrt{2}\, e^{i5\pi/4}\right)^{15}\)",
    r"\(= (\sqrt{2})^{15}\left[\cos\frac{45\pi}{4} + i\sin\frac{45\pi}{4} + \cos\frac{75\pi}{4} + i\sin\frac{75\pi}{4}\right]\)",
    r"\(= 2^{15/2}\left[\frac{-1}{\sqrt{2}} - \frac{i}{\sqrt{2}} - \frac{1}{\sqrt{2}} + \frac{i}{\sqrt{2}}\right]\)",
    r"\(= -2^8\)",
    r"\(= -256\)"))

q(8, "Sets",
  p(r"If the Boolean expression \((p \oplus q) \wedge (\sim p \odot q)\) is equivalent to \(p \wedge q\), where \(\oplus, \odot \in \{\wedge, \vee\}\), then the ordered pair \((\oplus, \odot)\) is"),
  opts(r"\((\vee, \vee)\)", r"\((\wedge, \wedge)\)", r"\((\wedge, \vee)\)", r"\((\vee, \wedge)\)"),
  ["C"],
  p(r"\((p \oplus q) \wedge (\sim p \odot q) = p \wedge q\)",
    r"\(\oplus, \odot \in \{\wedge, \vee\}\)",
    r"option (3) satisfy",
    r"\((p \wedge q) \wedge (\sim p \vee q)\)",
    img(8, 31, (188, 1220, 620, 1354), "truth table with columns p, q, p and q, not p, (not p) or q, (p and q) and ((not p) or q), and p and q; the last two columns are identical on all four rows: T, F, F, F"),
    r"same"))

at(32)

q(9, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} - \hat{j}\), \(\vec{b} = \hat{i} + \hat{j} + \hat{k}\) and \(\vec{c}\) be a vector such that \(\vec{a} \times \vec{c} + \vec{b} = \vec{0}\) and \(\vec{a} \cdot \vec{c} = 4\), then \(|\vec{c}|^2\) is equal to :"),
  opts(r"\(\frac{19}{2}\)", r"\(8\)", r"\(\frac{17}{2}\)", r"\(9\)"),
  ["A"],
  p(r"Given \(\vec{a} = \hat{i} - \hat{j}\) \(\ldots(1)\)",
    r"\(\vec{b} = \hat{i} + \hat{j} + \hat{k}\) \(\ldots(2)\)",
    r"\(\vec{a} \cdot \vec{c} = 4\) \(\ldots(3)\)",
    r"\(|\vec{a}||\vec{c}|\cos\theta = 4\)",
    r"\(\cos\theta = \frac{2\sqrt{2}}{|\vec{c}|}\)",
    r"Also \(\vec{a} \times \vec{c} + \vec{b} = 0\)",
    r"\(\vec{a} \times \vec{c} = -\vec{b}\)",
    r"\(|\vec{a} \times \vec{c}| = |\vec{b}|\)",
    r"\(|\vec{a}||\vec{c}|\sin\theta = |\vec{b}|\)",
    r"\(\sqrt{2} \times |\vec{c}|\sin\theta = \sqrt{3}\)",
    r"\(\sqrt{2}\,|\vec{c}|\sqrt{1 - \cos^2\theta} = \sqrt{3}\)",
    r"Squaring",
    r"\(2|\vec{c}|^2\left(1 - \frac{8}{|\vec{c}|^2}\right) = 3\)",
    r"\(2|\vec{c}|^2 - 16 = 3\)",
    r"\(|\vec{c}|^2 = \frac{19}{2}\)"))

q(10, "Statistics",
  p(r"5 students of a class have an average height 150 cm and variance 18 cm\(^2\). A new student, whose height is 156 cm, joined them. The variance (in cm\(^2\)) of the height of these six students is :"),
  opts(r"\(20\)", r"\(18\)", r"\(16\)", r"\(22\)"),
  ["A"],
  p(r"\(\frac{x_1 + x_2 + x_3 + x_4 + x_5}{5} = 150\) cm",
    r"\(\Rightarrow x_1 + x_2 + x_3 + x_4 + x_5 = 150 \times 5 = 750\)",
    r"\(\sigma = \frac{1}{5}\sum_{i=1}^{5} x_i^2 - (\bar{x})^2\) \(\ldots(1)\)",
    r"\(\Rightarrow 18 = \frac{1}{5}\left(x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2\right) - (150)^2\)",
    r"\(\Rightarrow 18 + (150)^2 = \frac{1}{5}\left(\sum_{i=1}^{5} x_i^2\right)\)",
    r"\(\Rightarrow 112590 = \sum_{i=1}^{5} x_i^2\) from (1)",
    r"Now new student of height 156 cm",
    r"\(\sigma = \frac{1}{6}\sum_{i=1}^{6} x_i^2 - (\bar{x})^2\)",
    r"\(= \frac{1}{6}\left[x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 + x_6^2\right] - \left(\frac{x_1 + x_2 + x_3 + x_4 + x_5 + x_6}{6}\right)^2\)",
    r"\(= \frac{1}{6}\left[x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 + x_6^2\right] - \left(\frac{750 + 156}{6}\right)^2\) \(\ldots(2)\)",
    r"Now (2) \(\frac{1}{6}\left[112590 + (156)^2\right] - \left(\frac{750 + 156}{6}\right)^2\)",
    r"\(= 22821 - (151)^2\)",
    r"\(= 22821 - 22801\)",
    r"\(= 20\)"))

at(33)

q(11, "Relations and Functions",
  p(r"For \(x \in R - \{0, 1\}\), let \(f_1(x) = \frac{1}{x}\), \(f_2(x) = 1 - x\) and \(f_3(x) = \frac{1}{1 - x}\) be three given functions. If a function, \(J(x)\) satisfies \((f_2 \circ J \circ f_1)(x) = f_3(x)\) then \(J(x)\) is equal to :"),
  opts(r"\(\frac{1}{x}f_3(x)\)", r"\(f_2(x)\)", r"\(f_3(x)\)", r"\(f_1(x)\)"),
  ["C"],
  p(r"Given \(f_1(x) = \frac{1}{x}\), \(f_2(x) = 1 - x\), \(f_3(x) = \frac{1}{1 - x}\)",
    r"\(f_2(J(f_1(x))) = f_3(x)\)",
    r"\(f_2\left(J\left(\frac{1}{x}\right)\right) = \frac{1}{1 - x}\)",
    r"\(1 - J\left(\frac{1}{x}\right) = \frac{1}{1 - x}\)",
    r"\(J\left(\frac{1}{x}\right) = 1 - \frac{1}{1 - x}\)",
    r"\(J\left(\frac{1}{x}\right) = \frac{-x}{1 - x}\)",
    r"\(J\left(\frac{1}{x}\right) = \frac{x}{x - 1}\)",
    r"Let \(t = \frac{1}{x}\)",
    r"\(J(t) = \frac{1/t}{1/t - 1}\)",
    r"\(J(t) = \frac{1}{1 - t}\)",
    r"\(\therefore J(x) = \frac{1}{1 - x} = f_3(x)\)"))

at(34)

q(12, "Complex Numbers and Quadratic Equations",
  p(r"Let \(A = \left\{\theta \in \left(-\frac{\pi}{2}, \pi\right) : \frac{3 + 2i\sin\theta}{1 - 2i\sin\theta} \text{ is purely imaginary}\right\}\). Then the sum of the elements in A is :"),
  opts(r"\(\frac{5\pi}{6}\)", r"\(\frac{3\pi}{4}\)", r"\(\frac{2\pi}{3}\)", r"\(\pi\)"),
  ["C"],
  p(r"Given \(\theta \in \left(-\frac{\pi}{2}, \pi\right)\)",
    r"Let \(f(\theta) = \frac{3 + 2i\sin\theta}{1 - 2i\sin\theta}\)",
    r"\(= \frac{(3 + 2i\sin\theta)(1 + 2i\sin\theta)}{(1 - 2i\sin\theta)(1 + 2i\sin\theta)}\)",
    r"\(f(\theta) = \frac{3 + 6i\sin\theta + 2i\sin\theta - 4\sin^2\theta}{1 + 4\sin^2\theta}\)",
    r"\(= \frac{(3 - 4\sin^2\theta) + 8i\sin\theta}{1 + 4\sin^2\theta}\)",
    r"\(\therefore f(\theta)\) is purely imaginary",
    r"\(\therefore 3 - 4\sin^2\theta = 0\)",
    r"\(\sin^2\theta = \frac{3}{4}\)",
    r"\(\sin\theta = \pm\frac{\sqrt{3}}{2}\)",
    r"\(\therefore \theta = \frac{-\pi}{3}, \frac{\pi}{3}, \frac{2\pi}{3}\)"))

q(13, "Permutations and Combinations",
  p(r"Consider a class of 5 girls and 7 boys. The number of different teams consisting of 2 girls and 3 boys that can be formed from this class, if there are two specific boys A and B, who refuse to be the members of the same team, is :"),
  opts(r"\(300\)", r"\(500\)", r"\(200\)", r"\(350\)"),
  ["A"],
  p(r"2 girls 3 boys",
    r"Boys A (included), B (excluded): \(^5C_2 \times {}^5C_2 = 10 \times 10\)",
    r"Boys A (excluded), B (included): \(^5C_2 \times {}^5C_2 = 10 \times 10\)",
    r"Boys A (excluded), B (excluded): \(^5C_3 \times {}^5C_2 = 10 \times 10\)",
    r"Total \(= 300\)"))

at(35)

q(14, "Trigonometric Functions",
  p(r"For any \(\theta \in \left(\frac{\pi}{4}, \frac{\pi}{2}\right)\), the expression \(3(\sin\theta - \cos\theta)^4 + 6(\sin\theta + \cos\theta)^2 + 4\sin^6\theta\) equals :"),
  opts(r"\(13 - 4\cos^4\theta + 2\sin^2\theta\cos^2\theta\)", r"\(13 - 4\cos^2\theta + 6\sin^2\theta\cos^2\theta\)",
       r"\(13 - 4\cos^2\theta + 6\cos^4\theta\)", r"\(13 - 4\cos^6\theta\)"),
  ["D"],
  p(r"\(3(\sin\theta - \cos\theta)^4 + 6(\sin\theta + \cos\theta)^2 + 4\sin^6\theta\)",
    r"\(3(1 - 2\sin\theta\cos\theta)^2 + 6(1 + 2\sin\theta\cos\theta) + 4(1 - \cos^2\theta)^3\)",
    r"\(= 3(1 + 4\sin^2\theta\cos^2\theta - 4\sin\theta\cos\theta) + 6 + 12\sin\theta\cos\theta + 4(1 - \cos^6\theta - 3\cos^2\theta + 3\cos^4\theta)\)",
    r"\(= 13 + 12\sin^2\theta\cos^2\theta - 4\cos^6\theta - 12\cos^2\theta + 12\cos^4\theta\)",
    r"\(= 13 + 12(1 - \cos^2\theta)\cos^2\theta - 4\cos^6\theta - 12\cos^2\theta + 12\cos^4\theta\)",
    r"\(= 13 - 4\cos^6\theta\)"))

q(15, "Conic Sections",
  p(r"Equation of a common tangent to the circle \(x^2 + y^2 - 6x = 0\) and the parabola, \(y^2 = 4x\), is :"),
  opts(r"\(\sqrt{3}y = x + 3\)", r"\(\sqrt{3}y = 3x + 1\)", r"\(2\sqrt{3}y = -x - 12\)", r"\(2\sqrt{3}y = 12x + 1\)"),
  ["A"],
  p(r"\(y^2 = 4x\)",
    r"\(y = mx + \frac{1}{m}\) is tangent to \(x^2 + y^2 = 6x\)",
    r"\(x^2 + \left(mx + \frac{1}{m}\right)^2 = 6x\)",
    r"\(x^2 + m^2x^2 + \frac{1}{m^2} + 2mx \cdot \frac{1}{m} = 6x\)",
    r"\(x^2(1 + m^2) - 4x + \frac{1}{m^2} = 0\)",
    r"\(D = 0\)",
    r"\(16 = 4(1 + m^2) \cdot \frac{1}{m^2}\)",
    r"\(4m^2 = 1 + m^2\)",
    r"\(3m^2 = 1\)",
    r"\(m = \pm\frac{1}{\sqrt{3}}\)",
    r"if \(m = +\frac{1}{\sqrt{3}}\) then equation of tangent is",
    r"\(y = \frac{1}{\sqrt{3}}x + \sqrt{3}\)",
    r"\(\sqrt{3}y = x + 3\)"))

at(36)

q(16, "Sequences and Series",
  p(r"Let \(a_1, a_2, \ldots, a_{30}\) be an A.P., \(S = \sum_{i=1}^{30} a_i\) and \(T = \sum_{i=1}^{15} a_{(2i-1)}\). If \(a_5 = 27\) and \(S - 2T = 75\), then \(a_{10}\) is equal to :"),
  opts(r"\(47\)", r"\(42\)", r"\(52\)", r"\(57\)"),
  ["C"],
  p(r"\(S = a_1 + a_2 + \ldots + a_{30}\) \(\Rightarrow\) \(S = \frac{30}{2}(a_1 + a_{30})\)",
    r"\(T = a_1 + a_3 + a_5 + \ldots + a_{29}\) \(\Rightarrow\) \(T = \frac{15}{2}\left[a_1 + a_{29}\right]\)",
    r"\(\Rightarrow 2T = 15(a_1 + a_{29})\)",
    r"\(S - 2T = 75\)",
    r"\(15(a_1 + a_{30}) - 15(a_1 + a_{29}) = 75\)",
    r"\(a_{30} - a_{29} = 5\)",
    r"\(d = 5\)",
    r"\(a_5 = 27\)",
    r"\(a_1 + 4d = 27\)",
    r"\(a_1 + 20 = 27\)",
    r"\(a_1 = 7\)",
    r"\(a_{10} = a_1 + 9d = 7 + 9(5) = 7 + 45 = 52\)"))

q(17, "Integrals",
  p(r"For \(x^2 \ne n\pi + 1\), \(n \in N\) (the set of natural numbers), the integral \(\displaystyle\int x\sqrt{\frac{2\sin(x^2 - 1) - \sin 2(x^2 - 1)}{2\sin(x^2 - 1) + \sin 2(x^2 - 1)}}\,dx\) is equal to :",
    r"(where c is a constant of integration)"),
  opts(r"\(\log_e\left|\sec\left(\frac{x^2 - 1}{2}\right)\right| + c\)", r"\(\log_e\left|\frac{1}{2}\sec^2(x^2 - 1)\right| + c\)",
       r"\(\frac{1}{2}\log_e\left|\sec^2\left(\frac{x^2 - 1}{2}\right)\right| + c\)", r"\(\frac{1}{2}\log_e\left|\sec(x^2 - 1)\right| + c\)"),
  ["A"],
  p(r"\(\displaystyle\int x\sqrt{\frac{2\sin(x^2 - 1) - \sin 2(x^2 - 1)}{2\sin(x^2 - 1) + \sin 2(x^2 - 1)}}\,dx\)",
    r"\(= \displaystyle\int x\sqrt{\frac{2\sin(x^2 - 1) - 2\sin(x^2 - 1)\cos(x^2 - 1)}{2\sin(x^2 - 1) + 2\sin(x^2 - 1)\cos(x^2 - 1)}}\,dx\)",
    r"\(= \displaystyle\int x\sqrt{\frac{1 - \cos(x^2 - 1)}{1 + \cos(x^2 - 1)}}\,dx\)",
    r"\(= \displaystyle\int x\sqrt{\frac{2\sin^2\left(\frac{x^2 - 1}{2}\right)}{2\cos^2\left(\frac{x^2 - 1}{2}\right)}}\,dx\)",
    r"\(= \displaystyle\int x\tan\left(\frac{x^2 - 1}{2}\right)dx\)",
    r"put \(\frac{x^2 - 1}{2} = t\)",
    r"\(\Rightarrow x^2 - 1 = 2t\)",
    r"\(\Rightarrow 2x\,dx = 2\,dt\)",
    r"\(\therefore \displaystyle\int \tan(t)\,dt = \ln|\sec t| + c\)",
    r"\(= \ln\left|\sec\left(\frac{x^2 - 1}{2}\right)\right| + c\)"))

at(37)

q(18, "Conic Sections",
  p(r"Three circles of radii a, b, c (\(a \lt b \lt c\)) touch each other externally. If they have x-axis as a common tangent, then :"),
  opts(r"\(\frac{1}{\sqrt{b}} = \frac{1}{\sqrt{a}} + \frac{1}{\sqrt{c}}\)", r"a, b, c are in A.P.",
       r"\(\sqrt{a}\), \(\sqrt{b}\), \(\sqrt{c}\) are in A.P.", r"\(\frac{1}{\sqrt{a}} = \frac{1}{\sqrt{b}} + \frac{1}{\sqrt{c}}\)"),
  ["D"],
  p(img(18, 37, (185, 876, 490, 985), "three circles touching one another externally and resting on the x-axis: a large circle with centre A, a small circle with centre C between them, and another large circle with centre B; the radii from A and B to the x-axis are drawn and the x-axis is labelled"),
    r"\(AB = AC + CB\)",
    r"\(\sqrt{(b + c)^2 - (b - c)^2} = \sqrt{(b + a)^2 - (b - a)^2} + \sqrt{(a + c)^2 - (a - c)^2}\)",
    r"Solve \(\frac{1}{\sqrt{a}} = \frac{1}{\sqrt{b}} + \frac{1}{\sqrt{c}}\)"))

q(19, "Matrices",
  p(r"If \(A = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}\), then the matrix \(A^{-50}\) when \(\theta = \frac{\pi}{12}\), is equal to :"),
  opts(r"\(\begin{bmatrix} \frac{1}{2} & \frac{\sqrt{3}}{2} \\ -\frac{\sqrt{3}}{2} & \frac{1}{2} \end{bmatrix}\)",
       r"\(\begin{bmatrix} \frac{1}{2} & -\frac{\sqrt{3}}{2} \\ \frac{\sqrt{3}}{2} & \frac{1}{2} \end{bmatrix}\)",
       r"\(\begin{bmatrix} \frac{\sqrt{3}}{2} & \frac{1}{2} \\ -\frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix}\)",
       r"\(\begin{bmatrix} \frac{\sqrt{3}}{2} & -\frac{1}{2} \\ \frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix}\)"),
  ["C"],
  p(r"\(A = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}\)",
    r"\(A^{50} = \begin{bmatrix} \cos 50\theta & -\sin 50\theta \\ \sin 50\theta & \cos 50\theta \end{bmatrix}\)",
    r"\((A^{-1})^{50} = \begin{bmatrix} \cos 50\theta & \sin 50\theta \\ -\sin 50\theta & \cos 50\theta \end{bmatrix}\)",
    r"At \(\theta = \frac{\pi}{12}\)",
    r"\((A^{-1})^{50} = \begin{bmatrix} \cos\frac{50\pi}{12} & \sin\frac{50\pi}{12} \\ -\sin\frac{50\pi}{12} & \cos\frac{50\pi}{12} \end{bmatrix}\)",
    r"\(= \begin{bmatrix} \frac{\sqrt{3}}{2} & \frac{1}{2} \\ -\frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix}\)"))

at(38)

q(20, "Inverse Trigonometric Functions",
  p(r"If \(\cos^{-1}\left(\frac{2}{3x}\right) + \cos^{-1}\left(\frac{3}{4x}\right) = \frac{\pi}{2}\) \(\left(x > \frac{3}{4}\right)\), then x is equal to"),
  opts(r"\(\frac{\sqrt{145}}{10}\)", r"\(\frac{\sqrt{145}}{11}\)", r"\(\frac{\sqrt{145}}{12}\)", r"\(\frac{\sqrt{146}}{12}\)"),
  ["C"],
  p(r"\(\cos^{-1}\left(\frac{2}{3x}\right) + \cos^{-1}\left(\frac{3}{4x}\right) = \frac{\pi}{2}\)",
    r"\(\Rightarrow \cos^{-1}\left(\frac{2}{3x} \cdot \frac{3}{4x} - \sqrt{1 - \frac{4}{9x^2}}\sqrt{1 - \frac{9}{16x^2}}\right) = \frac{\pi}{2}\)",
    r"\(\Rightarrow \frac{1}{2x^2} = \sqrt{1 - \frac{4}{9x^2}}\sqrt{1 - \frac{9}{16x^2}}\)",
    r"Square",
    r"\(\Rightarrow \frac{1}{4x^4} = \left(1 - \frac{4}{9x^2}\right)\left(1 - \frac{9}{16x^2}\right)\)",
    r"\(\Rightarrow \frac{1}{4x^4} = 1 - \frac{9}{16x^2} - \frac{4}{9x^2} + \frac{1}{4x^4}\)",
    r"\(\Rightarrow \frac{9}{16x^2} + \frac{4}{9x^2} = 1\)",
    r"\(\Rightarrow \frac{1}{x^2}\left(\frac{9}{16} + \frac{4}{9}\right) = 1\)",
    r"\(\Rightarrow \frac{81 + 64}{16 \times 9} = x^2\)",
    r"\(\Rightarrow \frac{145}{16 \times 9} = x^2\)",
    r"\(\Rightarrow x = \frac{\sqrt{145}}{12}\)"))

at(39)

q(21, "Binomial Theorem",
  p(r"If the fractional part of the number \(\frac{2^{403}}{15}\) is \(\frac{k}{15}\), then k is equal to :"),
  opts(r"\(8\)", r"\(14\)", r"\(6\)", r"\(4\)"),
  ["A"],
  p(r"\(\frac{2^{403}}{15} = 2^3 \cdot \frac{2^{400}}{15} = \frac{2^3 \cdot (2^4)^{100}}{15}\)",
    r"\(= \frac{8\left[1 + 15\right]^{100}}{15}\)",
    r"\(= \frac{8\left[{}^{100}C_0(1) + \left({}^{100}C_1 \cdot 15 + 1 \ldots\ldots + {}^{100}C_{100}(15)^{100}\right)\right]}{15}\)",
    r"The bracketed part \({}^{100}C_1 \cdot 15 + \ldots + {}^{100}C_{100}(15)^{100}\) is divisible by 15",
    r"\(= \left\{\frac{8 \cdot 1}{15}\right\}\)",
    r"\(\therefore k = 8\)"))

q(22, "Straight Lines",
  p(r"Consider the set of all lines \(px + qy + r = 0\) such that \(3p + 2q + 4r = 0\). Which one of the following statements is true ?"),
  opts(r"The lines are not concurrent", r"The lines are concurrent at the point \(\left(\frac{3}{4}, \frac{1}{2}\right)\)",
       r"The lines are all parallel", r"Each line passes through the origin"),
  ["B"],
  p(r"Given lines are \(px + qy + r = 0\) \(\ldots(1)\)",
    r"& \(3p + 2q + 4r = 0\) \(\ldots(2)\)",
    r"\(\therefore\) (2) can be written as",
    r"\(\frac{3}{4}p + \frac{q}{2} + r = 0\) \(\ldots(3)\)",
    r"from (1) & (3)",
    r"\(x = \frac{3}{4},\ y = \frac{1}{2}\)"))

q(23, "Probability",
  p(r"Two cards are drawn successively with replacement from a well-shuffled deck of 52 cards. Let X denote the random variable of number of aces obtained in the two drawn cards. Then \(P(X = 1) + P(X = 2)\) equals :"),
  opts(r"\(25/169\)", r"\(24/169\)", r"\(49/169\)", r"\(52/169\)"),
  ["A"],
  p(r"\(P(X = 1) + P(X = 2)\)",
    r"\(= \frac{4}{52} \times \frac{48}{52} \times 2 + \frac{4}{52} \times \frac{4}{52}\)",
    r"\(= 2 \times \frac{12}{(13)^2} + \left(\frac{1}{13}\right)^2\)",
    r"\(= \frac{25}{169}\)"))

at(40)

q(24, "Three Dimensional Geometry",
  p(r"The equation of the line passing through \((-4, 3, 1)\), parallel to the plane \(x + 2y - z - 5 = 0\) and intersecting the line \(\frac{x + 1}{-3} = \frac{y - 3}{2} = \frac{z - 2}{-1}\) is :"),
  opts(r"\(\frac{x + 4}{3} = \frac{y - 3}{-1} = \frac{z - 1}{1}\)", r"\(\frac{x + 4}{1} = \frac{y - 3}{1} = \frac{z - 1}{3}\)",
       r"\(\frac{x + 4}{-1} = \frac{y - 3}{1} = \frac{z - 1}{1}\)", r"\(\frac{x - 4}{2} = \frac{y + 3}{1} = \frac{z + 1}{4}\)"),
  ["A"],
  p(r"The equation of required line passing through \((-4, 3, 1)\) is",
    r"\(\frac{x + 4}{a} = \frac{y - 3}{b} = \frac{z - 1}{c}\)",
    r"given line is \(\frac{x + 1}{-3} = \frac{y - 3}{2} = \frac{z - 2}{-1}\)",
    r"Now the required line is parallel to plane \(x + 2y - z - 5 = 0\)",
    r"\(\therefore\) given lines are coplanar",
    r"\(\because \begin{vmatrix} -3 & 0 & 1 \\ a & b & c \\ -3 & 2 & -1 \end{vmatrix} = 0\)",
    r"\(3(-b + 2c) + 0 + 2a + 3b = 0\)",
    r"\(-2a + 6c = 0\)",
    r"\(a = 3c\) \(\ldots(1)\)",
    r"Also \(a + 2b - c = 0\)",
    r"\(3c + 2b - c = 0\) [use (1)]",
    r"\(2c + 2b = 0\)",
    r"\(b = -c\)",
    r"\(\therefore\) Required line is",
    r"\(\frac{x + 4}{3c} = \frac{y - 3}{-c} = \frac{z - 1}{c}\)",
    r"\(\frac{x + 4}{3} = \frac{y - 3}{-1} = \frac{z - 1}{1}\)"))

at(41)

q(25, "Three Dimensional Geometry",
  p(r"The plane through the intersection of the planes \(x + y + z = 1\) and \(2x + 3y - z + 4 = 0\) and parallel to y-axis also passes through the point :"),
  opts(r"\((-3, 1, 1)\)", r"\((-3, 0, -1)\)", r"\((3, 3, -1)\)", r"\((3, 2, 1)\)"),
  ["D"],
  p(r"Plane passes through",
    r"\((x + y + z - 1) + \lambda(2x + 3y - z + 4) = 0\) & parallel to y-axis is",
    r"\(x(1 + 2\lambda) + y(1 + 3\lambda) + z(1 - \lambda) + (4\lambda - 1) = 0\)",
    r"parallel to y axis \(3\lambda = -1\)",
    r"\(\lambda = \frac{-1}{3}\)",
    r"\(x\left(1 - \frac{2}{3}\right) + z\left(1 + \frac{1}{3}\right) + \left(-\frac{4}{3} - 1\right) = 0\)",
    r"\(x\left(\frac{1}{3}\right) + z\left(\frac{4}{3}\right) - \frac{7}{3} = 0\)",
    r"\(x + 4z - 7 = 0\)",
    r"option check",
    r"\((-3, 1, 1)\): \(-3 + 4 - 7 \ne 0\)",
    r"\((-3, 0, -1)\): \(-3 - 4 - 7 \ne 0\)",
    r"\((3, 3, -1)\): \(3 - 4 - 7 \ne 0\)",
    r"\((3, 2, 1)\): \(3 + 4 - 7 = 0\)"))

q(26, "Application of Derivatives",
  p(r"If \(\theta\) denotes the acute angle between the curves, \(y = 10 - x^2\) and \(y = 2 + x^2\) at a point of their intersection, then \(|\tan\theta|\) is equal to :"),
  opts(r"\(\frac{4}{9}\)", r"\(\frac{7}{17}\)", r"\(\frac{8}{17}\)", r"\(\frac{8}{15}\)"),
  ["D"],
  p(r"\(y = 10 - x^2\), \(y = 2 + x^2\)",
    r"\(10 - x^2 = 2 + x^2\)",
    r"\(8 = 2x^2\)",
    r"\(x^2 = 4\)",
    r"\(x = 2, -2\)",
    r"points are \((2, 6), (-2, 6)\)",
    r"\(\left(\frac{dy}{dx}\right)_{(2,6)} = 2x = 4\)",
    r"\(\left(\frac{dy}{dx}\right)_{(-2,6)} = -2x = -4\)",
    r"\(\tan\theta = \left|\frac{4 - (-4)}{1 + 4(-4)}\right| = \left|\frac{8}{1 - 16}\right| = \frac{8}{15}\)"))

at(42)

q(27, "Integrals",
  p(r"The value of \(\displaystyle\int_0^{\pi} |\cos x|^3\,dx\) is :"),
  opts(r"\(-\frac{4}{3}\)", r"\(0\)", r"\(\frac{4}{3}\)", r"\(\frac{2}{3}\)"),
  ["C"],
  p(r"\(I = \displaystyle\int_0^{\pi} |\cos x|^3\,dx\)",
    r"\(I = 2\displaystyle\int_0^{\pi/2} |\cos x|^3\,dx\)",
    r"\(I = 2\displaystyle\int_0^{\pi/2} \cos^3 x\,dx\)",
    r"\(I = 2\displaystyle\int_0^{\pi/2} \left(\frac{\cos 3x + 3\cos x}{4}\right)dx\)",
    r"\(I = \frac{1}{2}\left[\frac{\sin 3x}{3} + 3\sin x\right]_0^{\pi/2}\)",
    r"\(I = \frac{1}{2}\left[\frac{1}{3}\sin 3\cdot\frac{\pi}{2} + 3\cdot 1\right]\)",
    r"\(I = \frac{1}{2}\left[\frac{-1}{3} + 3\right]\)",
    r"\(= \frac{1}{2}\left(\frac{8}{3}\right) = \frac{4}{3}\)"))

q(28, "Application of Integrals",
  p(r"The area (in sq. units) bounded by the parabola \(y = x^2 - 1\), the tangent at the point \((2, 3)\) to it and the y-axis is :"),
  opts(r"\(\frac{56}{3}\)", r"\(\frac{32}{3}\)", r"\(\frac{8}{3}\)", r"\(\frac{14}{3}\)"),
  ["C"],
  p(r"\(y = x^2 - 1\)",
    r"\((y + 1) = x^2\) \(\frac{dy}{dx} = 2x\)",
    r"\(\left(\frac{dy}{dx}\right)_{(2,3)} = 4\)",
    r"\((y - 3) = 4(x - 2)\)",
    r"\(y - 3 = 4x - 8\)",
    r"\(y = 4x - 5\)",
    img(28, 43, (185, 100, 600, 570), "the parabola y = x squared minus 1 with vertex (0, -1), the point (2, 3) on it with dashed line to (0, 3) on the y-axis and a vertical line down to (2, 0) on the x-axis, and the tangent at (2, 3) cutting the y-axis at (0, -5); the region between the parabola, the tangent and the y-axis, from (0, -5) up to (2, 3), is shaded"),
    r"\(\displaystyle\int_{-5}^{3}\left(\frac{y + 5}{4}\right)dy - \int_{-1}^{3}\sqrt{y + 1}\,dy\)",
    r"\(= \frac{1}{4}\left[\frac{y^2}{2} + 5y\right]_{-5}^{3} - \left[2\frac{(y + 1)^{3/2}}{3}\right]_{-1}^{3}\)",
    r"\(= \frac{1}{4}\left[\left(\frac{9}{2} + 15\right) - \left(\frac{25}{2} - 25\right)\right] - \frac{2}{3}\left[(4)^{3/2}\right]\)",
    r"\(= \frac{1}{4}\left[\frac{39}{2} + \frac{25}{2}\right] - \frac{2}{3}[8]\)",
    r"\(= \frac{1}{4} \times \frac{64}{2} - \frac{16}{3}\)",
    r"\(= 8 - \frac{16}{3} = \frac{8}{3}\)"))

at(43)

q(29, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution of the differential equation, \(x\dfrac{dy}{dx} + 2y = x^2\) satisfying \(y(1) = 1\), then \(y\left(\frac{1}{2}\right)\) is equal to :"),
  opts(r"\(\frac{7}{64}\)", r"\(\frac{49}{16}\)", r"\(\frac{1}{4}\)", r"\(\frac{13}{16}\)"),
  ["B"],
  p(r"\(x\dfrac{dy}{dx} + 2y = x^2\)",
    r"\(\dfrac{dy}{dx} + \dfrac{2y}{x} = x\)",
    r"I.F. \(= e^{\int \frac{2}{x}dx} = e^{2\ln x} = x^2\)",
    r"\(y \cdot x^2 = \displaystyle\int x \cdot x^2\,dx + c\)",
    r"\(yx^2 = \frac{x^4}{4} + c\)",
    r"\(y(1) = 1\)",
    r"\(1 \cdot 1 = \frac{1}{4} + c \Rightarrow c = 1 - \frac{1}{4} \Rightarrow c = \frac{3}{4}\)",
    r"\(yx^2 = \frac{x^4}{4} + \frac{3}{4}\)",
    r"\(y \cdot \frac{1}{4} = \frac{1}{4} \cdot \frac{1}{16} + \frac{3}{4}\)",
    r"\(y = \frac{1}{16} + 3\)",
    r"\(y = \frac{49}{16}\)"))

at(44)

q(30, "Conic Sections",
  p(r"Let \(0 \lt \theta \lt \frac{\pi}{2}\). If the eccentricity of the hyperbola \(\frac{x^2}{\cos^2\theta} - \frac{y^2}{\sin^2\theta} = 1\) is greater than 2, then the length of its latus rectum lies in the interval :"),
  opts(r"\((3, \infty)\)", r"\((1, 3/2]\)", r"\((3/2, 2]\)", r"\((2, 3]\)"),
  ["A"],
  p(r"\(\sin^2\theta = \cos^2\theta\,(e^2 - 1)\)",
    r"\(\tan^2\theta = e^2 - 1\)",
    r"\(1 + \tan^2\theta = e^2\)",
    r"\(\sec^2\theta = e^2\)",
    r"\(\theta \in \left(0, \frac{\pi}{2}\right) \Rightarrow\)",
    img(30, 44, (330, 1065, 470, 1195), "graph of e equals secant theta for theta from 0 to pi over 2: the curve starts at 1 on the vertical axis and rises steeply towards the vertical line at pi over 2, passing the level 2 at theta equal to pi over 3"),
    r"\(e = \sqrt{\sec^2\theta}\)",
    r"\(e = \sec\theta\)",
    r"\(\sec\theta > 2 \Rightarrow \frac{1}{\cos\theta} > 2\)",
    r"\(\theta \in \left(\frac{\pi}{3}, \frac{\pi}{2}\right)\) \(0 \lt \cos\theta \lt \frac{1}{2}\)",
    r"length of LR \(= \frac{2b^2}{a} = \frac{2 \cdot \sin^2\theta}{\cos\theta}\)",
    r"\(= \frac{2(1 - \cos^2\theta)}{\cos\theta}\)",
    r"\(\left(\frac{\pi}{3}, \frac{\pi}{2}\right)\) \(\uparrow\) function",
    r"min exist at \(\theta = \frac{\pi}{3}\)",
    r"max exist at \(\theta = \frac{\pi}{2}\) \(\Rightarrow (3, \infty)\)"))

paper.save()
