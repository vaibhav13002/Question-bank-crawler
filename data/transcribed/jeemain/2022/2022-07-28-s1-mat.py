"""28 Jul 2022 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-28-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Differential Equations",
  p(r"Let the solution curve of the differential equation \(x\,dy = \left(\sqrt{x^2 + y^2} + y\right)dx\), \(x \gt 0\), intersect the line \(x = 1\) at \(y = 0\) and the line \(x = 2\) at \(y = \alpha\). Then the value of \(\alpha\) is :"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{3}{2}\)", r"\(-\frac{3}{2}\)", r"\(\frac{5}{2}\)"),
  ["B"],
  p(r"\(\frac{dy}{dx} = \frac{y}{x} + \sqrt{1 + \left(\frac{y}{x}\right)^2}\) homogeneous differential equation",
    r"put \(y = vx \Rightarrow \frac{dy}{dx} = v + x\frac{dv}{dx}\)",
    r"\(v + x\frac{dv}{dx} = v + \sqrt{1 + v^2}\)",
    r"\(\frac{dv}{\sqrt{1 + v^2}} = \frac{dx}{x}\)",
    r"\(\ell n\left|v + \sqrt{1 + v^2}\right| = \ell nx + \ell nc\)",
    r"\(v + \sqrt{1 + v^2} = cx \Rightarrow y + \sqrt{x^2 + y^2} = cx^2\)",
    r"given \(y(1) = 0 \Rightarrow c = 1\)",
    r"so \(y + \sqrt{x^2 + y^2} = x^2\)",
    r"when \(x = 2\) we have",
    r"\(y + \sqrt{4 + y^2} = 4\)",
    r"\(4 + y^2 = 16 + y^2 - 8y\)",
    r"\(8y = 12 \Rightarrow y = \frac{3}{2}\)"))

q(2, "Inverse Trigonometric Functions",
  p(r"Considering only the principal values of the inverse trigonometric functions, the domain of the function \(f(x) = \cos^{-1}\left(\frac{x^2 - 4x + 2}{x^2 + 3}\right)\) is :"),
  opts(r"\(\left(-\infty, \frac{1}{4}\right]\)", r"\(\left[-\frac{1}{4}, \infty\right)\)", r"\(\left(-\frac{1}{3}, \infty\right)\)", r"\(\left(-\infty, \frac{1}{3}\right]\)"),
  ["B"],
  None)

at(3)

q(3, "Vector Algebra",
  p(r"Let the vectors \(\vec{a} = (1 + t)\hat{i} + (1 - t)\hat{j} + \hat{k}\), \(\vec{b} = (1 - t)\hat{i} + (1 + t)\hat{j} + 2\hat{k}\) and \(\vec{c} = t\hat{i} - t\hat{j} + \hat{k}\), \(t \in \mathbf{R}\) be such that for \(\alpha, \beta, \gamma \in \mathbf{R}\), \(\alpha\vec{a} + \beta\vec{b} + \gamma\vec{c} = \vec{0} \Rightarrow \alpha = \beta = \gamma = 0\). Then, the set of all values of t is :"),
  opts("a non-empty finite set", r"equal to \(\mathbf{N}\)", r"equal to \(\mathbf{R} - \{0\}\)", r"equal to \(\mathbf{R}\)"),
  ["C"],
  None)

q(4, "Inverse Trigonometric Functions",
  p(r"Considering the principal values of the inverse trigonometric functions, the sum of all the solutions of the equation \(\cos^{-1}(x) - 2\sin^{-1}(x) = \cos^{-1}(2x)\) is equal to :"),
  opts("0", "1", r"\(\frac{1}{2}\)", r"\(-\frac{1}{2}\)"),
  ["A"],
  p(r"\(\cos^{-1}x - \cos^{-1}2x = 2\sin^{-1}x\) \(\because -1 \le 2x \le 1\), \(-\frac{1}{2} \le x \le \frac{1}{2}\)",
    r"\(\Rightarrow \cos^{-1}\left[2x^2 - \sqrt{1 - x^2}\sqrt{1 - 4x^2}\right] = 2\sin^{-1}x\)",
    r"\(\Rightarrow \cos^{-1}\left[2x^2 - \sqrt{1 + 4x^4 - 5x^2}\right] = \sin^{-1}\left(2x\sqrt{1 - x^2}\right)\)",
    r"\(\Rightarrow \cos^{-1}\left[2x^2 - \sqrt{1 - 5x^2 + 4x^4}\right] = \cos^{-1}\left(\sqrt{1 - 4x^2(1 - x^2)}\right)\)",
    r"\(\Rightarrow 2x^2 - \sqrt{1 - 5x^2 + 4x^4} = \sqrt{1 - 4x^2 + 4x^4}\)",
    r"\(\Rightarrow 2x^2 - \sqrt{1 - 5x^2 + 4x^4} = \left|2x^2 - 1\right|\)",
    r"\(\Rightarrow 2x^2 - \sqrt{1 - 5x^2 + 4x^4} = 1 - 2x^2\)",
    r"\(\Rightarrow (4x^2 - 1) = \sqrt{1 - 5x^2 + 4x^4}\)",
    r"\(\Rightarrow 16x^4 - 8x^2 + 1 = 1 - 5x^2 + 4x^4\)",
    r"\(\Rightarrow 12x^4 - 3x^2 = 0\)",
    r"\(\Rightarrow 3x^2(4x^2 - 1) = 0\)",
    r"\(\Rightarrow x = 0,\ \pm\frac{1}{2}\)",
    "sum of all solutions = 0"))

at(4)

q(5, "Sets",
  p(r"Let the operations \(*, \odot \in \{\wedge, \vee\}\). If \((p * q) \odot (p \odot \sim q)\) is a tautology, then the ordered pair \((*, \odot)\) is :"),
  opts(r"\((\vee, \wedge)\)", r"\((\vee, \vee)\)", r"\((\wedge, \wedge)\)", r"\((\wedge, \vee)\)"),
  ["B"],
  p(r"(A) \((p \wedge q) \vee (p \vee \sim q)\)",
    r"\(= ((p \wedge q) \vee p) \vee \sim q\)",
    r"\(= p \wedge \sim q\) which is not tautology (\(p \equiv F\) & \(q \equiv T\))",
    r"(B) \((p \vee q) \vee (p \vee \sim q)\)",
    r"\(= p \vee (q \vee \sim q)\)",
    r"\(= p \vee t\)",
    r"\(= t\)",
    r"(C) \((p \vee q) \wedge (p \wedge \sim q)\)",
    r"\(= ((p \vee q) \wedge p) \wedge \sim q\)",
    r"\(= p \wedge \sim q\) not a tautology for (\(p \equiv F\))",
    r"(C) \((p \wedge q) \wedge (p \wedge \sim q)\)",
    r"\(= p \wedge (q \wedge \sim q)\)",
    r"\(= p \wedge c\)",
    r"\(= c\) is contradiction"),
  note="The source's working labels do not follow the option order (its first block is the case of option D, its third and fourth blocks are both labelled (C)); the answer (B) is correct.")

q(6, "Vector Algebra",
  p(r"Let a vector \(\vec{a}\) has magnitude 9. Let a vector \(\vec{b}\) be such that for every \((x, y) \in \mathbf{R} \times \mathbf{R} - \{(0, 0)\}\), the vector \((x\vec{a} + y\vec{b})\) is perpendicular to the vector \((6y\vec{a} - 18x\vec{b})\). Then the value of \(\left|\vec{a} \times \vec{b}\right|\) is equal to :"),
  opts(r"\(9\sqrt{3}\)", r"\(27\sqrt{3}\)", "9", "81"),
  ["B"],
  None)

at(5)

q(7, "Straight Lines",
  p(r"For \(t \in (0, 2\pi)\), if ABC is an equilateral triangle with vertices \(A(\sin t, -\cos t)\), \(B(\cos t, \sin t)\) and \(C(a, b)\) such that its orthocentre lies on a circle with centre \(\left(1, \frac{1}{3}\right)\), then \((a^2 - b^2)\) is equal to :"),
  opts(r"\(\frac{8}{3}\)", "8", r"\(\frac{77}{9}\)", r"\(\frac{80}{9}\)"),
  ["B"],
  None)

q(8, "Relations and Functions",
  p(r"For \(\alpha \in \mathbf{N}\), consider a relation R on \(\mathbf{N}\) given by \(R = \{(x, y) : 3x + \alpha y\) is a multiple of \(7\}\). The relation R is an equivalence relation if and only if :"),
  opts(r"\(\alpha = 14\)", r"\(\alpha\) is a multiple of 4", r"4 is the remainder when \(\alpha\) is divided by 10", r"4 is the remainder when \(\alpha\) is divided by 7"),
  ["D"],
  p(r"As R is reflexive \(\Rightarrow xRx \Rightarrow (3x + \alpha x)\) is multiple of 7",
    r"\(\Rightarrow (3 + \alpha)\) is multiple of 7 \(\forall x \in \mathbf{N}\)",
    r"\(\Rightarrow \alpha = 7k + 4,\ k \in I\)",
    r"Also R is symmetric \(\Rightarrow xRy\) then \(yRx\)",
    r"\(\Rightarrow (3x + \alpha y) = 7\lambda_1\) and \(3y + \alpha x = 7\lambda_2\)",
    r"\(\Rightarrow (3 + \alpha)x + (3 + \alpha)y = 7(\lambda_1 + \lambda_2)\)",
    r"\(\Rightarrow (3 + \alpha)(x + y) = 7(\lambda_1 + \lambda_2)\)",
    r"so \(3 + \alpha\) is multiple of 7",
    r"\(\Rightarrow \alpha = 7\lambda - 3\) or \(\alpha = 7\mu + 4,\ \mu \in I\)",
    r"again R is transitive then",
    r"\(xRy\) & \(yRz \Rightarrow xRz\)",
    r"\(\Rightarrow 3x + \alpha y = 7\lambda\ ;\ 3y + \alpha z = 7\lambda_2\) and \(3x + \alpha z = 7\lambda\)",
    r"\(\Rightarrow 3x + 7\lambda_2 - 3y = 7\lambda\)",
    r"\(\Rightarrow 7\lambda_1 - \alpha y + 7\lambda_2 - 3y = 7\lambda\)",
    r"\(\Rightarrow y(\alpha + 3) = 7k_1\)",
    r"\(\Rightarrow\) for \(y \in \mathbf{N}\), \(\alpha + 3 = 7k - 3\) or \(7k + 4\) for \(k \in I\)"))

at(6)

q(9, "Probability",
  p(r"Out of 60% female and 40% male candidates appearing in an exam, 60% candidates qualify it. The number of females qualifying the exam is twice the number of males qualifying it. A candidate is randomly chosen from the qualified candidates. The probability, that the chosen candidate is a female, is :"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{11}{16}\)", r"\(\frac{23}{32}\)", r"\(\frac{13}{16}\)"),
  ["A", "B", "C", "D"],
  p(r"\(F \to \frac{3x}{5}\ \ m \to \frac{2x}{5}\)",
    r"Qualified \(= \frac{3x}{5}\)",
    r"\(M_Q = y,\ F_Q = 2y\)",
    r"\(y + 2y = \frac{3x}{5} \Rightarrow y = \frac{x}{5}\)",
    r"Required Probability \(= \frac{2y}{3x/5} = \frac{2}{3}\)"),
  status="BONUS",
  key="Bonus on review (NTA answer as quoted by Resonance: option A; Resonance: Bonus)",
  note="No option is correct: qualified = 60% of candidates with females twice males, so qualified females are 40% and males 20% of all candidates, and P(female | qualified) = 40/60 = 2/3, which is not among the options (NTA's 3/4 does not follow from the data).")

q(10, "Differential Equations",
  p(r"If \(y = y(x),\ x \in (0, \pi/2)\) be the solution curve of the differential equation \((\sin^2 2x)\frac{dy}{dx} + (8\sin^2 2x + 2\sin 4x)y = 2e^{-4x}(2\sin 2x + \cos 2x)\), with \(y(\pi/4) = e^{-\pi}\), then \(y(\pi/6)\) is equal to :"),
  opts(r"\(\frac{2}{\sqrt{3}}e^{-2\pi/3}\)", r"\(\frac{2}{\sqrt{3}}e^{2\pi/3}\)", r"\(\frac{1}{\sqrt{3}}e^{-2\pi/3}\)", r"\(\frac{1}{\sqrt{3}}e^{2\pi/3}\)"),
  ["A"],
  None)

at(7)

q(11, "Conic Sections",
  p(r"If the tangents drawn at the points P and Q on the parabola \(y^2 = 2x - 3\) intersect at the point R(0, 1), then the orthocentre of the triangle PQR is :"),
  opts(r"\((0, 1)\)", r"\((2, -1)\)", r"\((6, 3)\)", r"\((2, 1)\)"),
  ["B"],
  None)

q(12, "Conic Sections",
  p(r"Let C be the centre of the circle \(x^2 + y^2 - x + 2y = \frac{11}{4}\) and P be a point on the circle. A line passes through the point C, makes an angle of \(\frac{\pi}{4}\) with the line CP and intersects the circle at the points Q and R. Then the area of the triangle PQR (in unit\(^2\)) is :"),
  opts("2", r"\(2\sqrt{2}\)", r"\(8\sin\left(\frac{\pi}{8}\right)\)", r"\(8\cos\left(\frac{\pi}{8}\right)\)"),
  ["B"],
  p(r"QR (diameter) \(= 2\sqrt{\left(-\frac{1}{2}\right)^2 + (1)^2 + \frac{11}{4}} = 2\sqrt{4} = 4\)",
    img(12, 7, (375, 830, 560, 985), "Circle with centre C and a point P on it; a line through C at 45 degrees to CP meets the circle at Q and R, with the triangle PQR drawn dashed"),
    r"Area of \(\triangle PQR\)",
    r"\(= \frac{1}{2}(2)(2)(\sin 45^\circ) + \frac{1}{2}(2)(2)\sin 135^\circ = \frac{2}{\sqrt{2}} + \frac{2}{\sqrt{2}} = 2\sqrt{2}\)"),
  note="The source prints the last step as 2/√2 + 2/2 = 2√2; it is typed as 2/√2 + 2/√2 so that it adds up.")

q(13, "Binomial Theorem",
  p(r"The remainder when \(7^{2022} + 3^{2022}\) is divided by 5 is :"),
  opts("0", "2", "3", "4"),
  ["C"],
  p(r"\(7^{2022} + 3^{2022} = (5 + 2)^{2022} + (5 - 2)^{2022}\)",
    r"Remainder \(= 2^{2022} + (-2)^{2022} = 2\cdot(2^{2022})\)",
    r"\(= 2\cdot 4^{1011} = 2(5 - 1)^{1011}\)",
    r"\(R = 2(-1)^{1011} = -2\)",
    "Remainder 3"))

at(8)

q(14, "Matrices",
  p(r"Let the matrix \(A = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix}\) and the matrix \(B_0 = A^{49} + 2A^{98}\). If \(B_n = \mathrm{Adj}(B_{n-1})\) for all \(n \ge 1\), then \(\det(B_4)\) is equal to :"),
  opts(r"\(3^{28}\)", r"\(3^{30}\)", r"\(3^{32}\)", r"\(3^{36}\)"),
  ["C"],
  p(r"\(A^2 = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} = I\)",
    r"\(B_0 = (A^2)^{49} + 2(A^2)^{24}A \Rightarrow B_0 = 2A + I\)",
    r"\(B_0 = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 3 \end{bmatrix} \Rightarrow |B_0| = -9\)",
    r"\(B_4 = \mathrm{adj}\,B_3 = \mathrm{adj}(\mathrm{adj}\,B_2) = \mathrm{adj}(\mathrm{adj}(\mathrm{adj}\,B_1)) = \mathrm{adj}(\mathrm{adj}(\mathrm{adj}(\mathrm{adj}\,B_0)))\)",
    r"\(|B_4| = |B_0|^{(3-1)^4} = |B_0|^{16} = (-9)^{16} = 3^{32}\)"))

q(15, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S_1 = \{z_1 \in \mathbf{C} : |z_1 - 3| = \frac{1}{2}\}\) and \(S_2 = \{z_2 \in \mathbf{C} : |z_2 - |z_2 + 1|| = |z_2 + |z_2 - 1||\}\). Then, for \(z_1 \in S_1\) and \(z_2 \in S_2\), the least value of \(|z_2 - z_1|\) is :"),
  opts("0", r"\(\frac{1}{2}\)", r"\(\frac{3}{2}\)", r"\(\frac{5}{2}\)"),
  ["C"],
  p(r"\(\because |z_2 + |z_2 - 1||^2 = |z_2 - |z_2 + 1||^2\)",
    r"\(\Rightarrow (z_2 + |z_2 - 1|)(\bar{z}_2 + |z_2 - 1|)\)",
    r"\(= (z_2 - |z_2 + 1|)(\bar{z}_2 + |z_2 - 1|)\)",
    r"\(\Rightarrow |z_2 - 1|\,(z_2 + \bar{z}_2) + |z_2 - 1|^2 = -(z_2 + \bar{z}_2)\,|z_2 + 1| + |z_2 + 1|^2\)",
    r"\(\Rightarrow |z_2 - 1| \cdot 2x + (x - 1)^2 + y^2 = -2x\,|z_2 + 1| + (x + 1)^2 + y^2\)",
    r"\(\Rightarrow 2x\,|z_2 - 1| - 2x = -2x\,|z_2 + 1| + 2x\)",
    r"\(\Rightarrow x = 0\) or \(|z_2 + 1| + |z_2 - 1| = 2\)",
    r"\(\Rightarrow\) x lies on y-axis or the line segment joining \((1, 0)\) & \((-1, 0)\)",
    img(15, 9, (300, 115, 660, 325), "Axes with points B (-1) and A (1) on the x-axis, and a circle with centre (3, 0) that meets the x-axis at P (5/2, 0)"),
    r"Least value of \(|z_1 - z_2| = AP = \frac{3}{2}\)"))

at(9)

q(16, "Three Dimensional Geometry",
  p(r"The foot of the perpendicular from a point on the circle \(x^2 + y^2 = 1,\ z = 0\) to the plane \(2x + 3y + z = 6\) lies on which one of the following curves ?"),
  opts(r"\((6x + 5y - 12)^2 + 4(3x + 7y - 8)^2 = 1,\ z = 6 - 2x - 3y\)",
       r"\((5x + 6y - 12)^2 + 4(3x + 5y - 9)^2 = 1,\ z = 6 - 2x - 3y\)",
       r"\((6x + 5y - 14)^2 + 9(3x + 5y - 7)^2 = 1,\ z = 6 - 2x - 3y\)",
       r"\((5x + 6y - 14)^2 + 9(3x + 7y - 8)^2 = 1,\ z = 6 - 2x - 3y\)"),
  ["B"],
  None)

q(17, "Application of Derivatives",
  p(r"If the minimum value of \(f(x) = \frac{5x^2}{2} + \frac{\alpha}{x^5}\), \(x \gt 0\), is 14, then the value of \(\alpha\) is equal to :"),
  opts("32", "64", "128", "256"),
  ["C"],
  p(r"\(f(x) = \frac{5x^2}{2} + \frac{\alpha}{x^5}\)",
    r"\(f'(x) = 5x - \frac{5\alpha}{x^6}\)",
    r"where \(f'(x) = 0 \Rightarrow \frac{x^7 - \alpha}{x^6} = 0 \Rightarrow x = (\alpha)^{1/7}\)",
    r"Sign of \(f'(x)\): negative for \(0 \lt x \lt \alpha^{1/7}\), positive for \(x \gt \alpha^{1/7}\)",
    r"\(f(x)\) is minimum at \(x = \alpha^{1/7}\)",
    r"\(f(\alpha^{1/7}) = \frac{5x^7 + 2\alpha}{2 \times 5} = \frac{7\alpha}{2(\alpha)^{5/7}} = 14\)",
    r"\(\Rightarrow \alpha^{2/7} = 4 \Rightarrow \alpha = 2^7 = 128\)"))

at(10)

q(18, "Relations and Functions",
  p(r"Let \(\alpha, \beta\) and \(\gamma\) be three positive real numbers. Let \(f(x) = \alpha x^5 + \beta x^3 + \gamma x,\ x \in \mathbf{R}\) and \(g : \mathbf{R} \to \mathbf{R}\) be such that \(g(f(x)) = x\) for all \(x \in \mathbf{R}\). If \(a_1, a_2, a_3, \ldots, a_n\) be in arithmetic progression with mean zero, then the value of \(f\left(g\left(\frac{1}{n}\sum_{i=1}^{n} f(a_i)\right)\right)\) is equal to :"),
  opts("0", "3", "9", "27"),
  ["A"],
  None,
  note="The printed question is cut off at the right edge of the page (\"g : R→\" and \"arithmetic progression wit\"); the missing words are completed.")

q(19, "Sequences and Series",
  p(r"Consider the sequence \(a_1, a_2, a_3, \ldots\) such that \(a_1 = 1,\ a_2 = 2\) and \(a_{n+2} = \frac{2}{a_{n+1}} + a_n\) for \(n = 1, 2, 3, \ldots\). If \(\left(\frac{a_1 + \frac{1}{a_2}}{a_3}\right)\cdot\left(\frac{a_2 + \frac{1}{a_3}}{a_4}\right)\cdot\left(\frac{a_3 + \frac{1}{a_4}}{a_5}\right)\cdots\left(\frac{a_{30} + \frac{1}{a_{31}}}{a_{32}}\right) = 2^{\alpha}\left({}^{61}C_{31}\right)\), then \(\alpha\) is equal to :"),
  opts(r"\(-30\)", r"\(-31\)", r"\(-60\)", r"\(-61\)"),
  ["C"],
  p(r"\(\because a_{n+2} = \frac{2}{a_{n+1}} + a_n \Rightarrow a_n a_{n+1} + 1 = a_{n+1}a_{n+2} - 1\)",
    r"\(\Rightarrow a_{n+2}a_{n+1} - a_n a_{n+1} = 2\)",
    r"put \(n = 1, 2, 3, \ldots\) we have",
    r"\(a_3a_2 - a_2a_1 = 2\)",
    r"\(a_4a_3 - a_3a_2 = 2\)",
    r"\(a_5a_4 - a_4a_3 = 2\)",
    r"\(\vdots\)",
    r"\(a_{n+2}a_{n+1} - a_{n+1}a_n = 2\)",
    "by adding we have",
    r"\(a_{n+2}a_{n+1} = 2n + a_1a_2\)",
    r"\(\Rightarrow a_{n+2}a_{n+1} = 2n + 2 = 2(n + 1)\) ........(1)",
    r"Now \(\frac{(a_1a_2 + 1)}{a_2a_3}\cdot\frac{(a_2a_3 + 1)}{a_3a_4}\cdot\frac{(a_3a_4 + 1)}{a_4a_5}\cdots\frac{(a_{30}a_{31} + 1)}{a_{31}a_{32}}\)",
    r"\(= \frac{3}{4}\cdot\frac{5}{6}\cdot\frac{7}{8}\cdots\frac{61}{62}\)",
    r"\(= 2\,\frac{61!}{(2\cdot 4\cdot 6\cdots 60)(2\cdot 4\cdot 6\cdots 62)} = \frac{2\cdot 61!}{2^{30}\cdot 30!\cdot 2^{31}\cdot 31!} = 2^{-60}\,{}^{61}C_{31}\)"))

at(11)

q(20, "Integrals",
  p(r"The minimum value of the twice differentiable function \(f(x) = \int_0^x e^{x-t}f'(t)\,dt - (x^2 - x + 1)e^x\), \(x \in \mathbf{R}\), is :"),
  opts(r"\(-\frac{2}{\sqrt{e}}\)", r"\(-2\sqrt{e}\)", r"\(-\sqrt{e}\)", r"\(\frac{2}{\sqrt{e}}\)"),
  ["A"],
  None)

q(21, "Permutations and Combinations",
  p(r"Let S be the set of all passwords which are six to eight characters long, where each character is either an alphabet from {A, B, C, D, E} or a number from {1, 2, 3, 4, 5} with the repetition of characters allowed. If the number of passwords in S whose at least one character is a number from {1, 2, 3, 4, 5} is \(\alpha \times 5^6\), then \(\alpha\) is equal to __________."),
  [],
  {"value": 7073, "tolerance": 0},
  p(r"Total number of password \(= 10^6 + 10^7 + 10^8\)",
    r"password having no element from set \(B = 5^6 + 5^7 + 5^8\)",
    r"Required number of password \(= 10^6 + 10^7 + 10^8 - 5^6 - 5^7 - 5^8\)"))

q(22, "Three Dimensional Geometry",
  p(r"Let \(P(-2, -1, 1)\) and \(Q\left(\frac{56}{17}, \frac{43}{17}, \frac{111}{17}\right)\) be the vertices of the rhombus PRQS. If the direction ratios of the diagonal RS are \(\alpha, -1, \beta\), where both \(\alpha\) and \(\beta\) are integers of minimum absolute values, then \(\alpha^2 + \beta^2\) is equal to __________."),
  [],
  {"value": 450, "tolerance": 0},
  None)

q(23, "Continuity and Differentiability",
  p(r"Let \(f : [0, 1] \to \mathbf{R}\) be a twice differentiable function in \((0, 1)\) such that \(f(0) = 3\) and \(f(1) = 5\). If the line \(y = 2x + 3\) intersects the graph of f at only two distinct points in \((0, 1)\), then the least number of points \(x \in (0, 1)\), at which \(f''(x) = 0\), is __________."),
  [],
  {"value": 2, "tolerance": 0},
  None)

q(24, "Integrals",
  p(r"If \(\int_0^{\sqrt{3}} \frac{15x^3}{\sqrt{1 + x^2 + \sqrt{(1 + x^2)^3}}}\,dx = \alpha\sqrt{2} + \beta\sqrt{3}\), where \(\alpha, \beta\) are integers, then \(\alpha + \beta\) is equal to __________."),
  [],
  {"value": 10, "tolerance": 0},
  None)

at(12)

q(25, "Matrices",
  p(r"Let \(A = \begin{bmatrix} 1 & -1 \\ 2 & \alpha \end{bmatrix}\) and \(B = \begin{bmatrix} \beta & 1 \\ 1 & 0 \end{bmatrix}\), \(\alpha, \beta \in \mathbf{R}\). Let \(\alpha_1\) be the value of \(\alpha\) which satisfies \((A + B)^2 = A^2 + \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix}\) and \(\alpha_2\) be the value of \(\alpha\) which satisfies \((A + B)^2 = B^2\). Then \(|\alpha_1 - \alpha_2|\) is equal to __________."),
  [],
  {"value": 2, "tolerance": 0},
  None)

q(26, "Sequences and Series",
  p(r"For \(p, q \in \mathbf{R}\), consider the real valued function \(f(x) = (x - p)^2 - q,\ x \in \mathbf{R}\) and \(q \gt 0\). Let \(a_1, a_2, a_3\) and \(a_4\) be in an arithmetic progression with mean p and positive common difference. If \(|f(a_i)| = 500\) for all \(i = 1, 2, 3, 4\), then the absolute difference between the roots of \(f(x) = 0\) is __________."),
  [],
  {"value": 50, "tolerance": 0},
  None)

q(27, "Conic Sections",
  p(r"For the hyperbola \(H : x^2 - y^2 = 1\) and the ellipse \(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1,\ a \gt b \gt 0\), let the",
    r"(1) eccentricity of E be reciprocal of the eccentricity of H, and",
    r"(2) the line \(y = \sqrt{\frac{5}{2}}\,x + K\) be a common tangent of E and H.",
    r"Then \(4(a^2 + b^2)\) is equal to __________."),
  [],
  {"value": 3, "tolerance": 0},
  None)

q(28, "Statistics",
  p(r"Let \(x_1, x_2, x_3, \ldots, x_{20}\) be in geometric progression with \(x_1 = 3\) and the common ratio \(\frac{1}{2}\). A new data is constructed replacing each \(x_i\) by \((x_i - i)^2\). If \(\bar{x}\) is the mean of new data, then the greatest integer less than or equal to \(\bar{x}\) is __________."),
  [],
  {"value": 142, "tolerance": 0},
  None)

q(29, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 0}\left(\frac{(x + 2\cos x)^3 + 2(x + 2\cos x)^2 + 3\sin(x + 2\cos x)}{(x + 2)^3 + 2(x + 2)^2 + 3\sin(x + 2)}\right)^{\frac{100}{x}}\) is equal to __________."),
  [],
  {"value": 1, "tolerance": 0},
  None)

q(30, "Complex Numbers and Quadratic Equations",
  p(r"The sum of all real values of \(x\) for which \(\frac{3x^2 - 9x + 17}{x^2 + 3x + 10} = \frac{5x^2 - 7x + 19}{3x^2 + 5x + 12}\) is equal to __________."),
  [],
  {"value": 6, "tolerance": 0},
  None)

paper.save()
