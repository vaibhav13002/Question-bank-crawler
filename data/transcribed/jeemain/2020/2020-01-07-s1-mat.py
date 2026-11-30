"""7 Jan 2020 Shift 1, Maths (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-07-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(23)

q(1, "Trigonometric Functions",
  p(r"If \(y(\alpha) = \sqrt{2\left(\frac{\tan\alpha + \cot\alpha}{1 + \tan^2\alpha}\right) + \frac{1}{\sin^2\alpha}}\), \(\alpha \in \left(\frac{3\pi}{4}, \pi\right)\), then \(\frac{dy}{d\alpha}\) at \(\alpha = \frac{5\pi}{6}\) is :"),
  opts(r"\(\frac{4}{3}\)", r"\(-\frac{1}{4}\)", r"\(-4\)", r"\(4\)"),
  ["D"],
  p(r"\(y(\alpha) = \sqrt{2\left(\frac{\tan\alpha + \cot\alpha}{1 + \tan^2\alpha}\right) + \frac{1}{\sin^2\alpha}}\)",
    r"\(= \sqrt{2\,\frac{\frac{1}{\sin\alpha\cos\alpha}}{\sec^2\alpha} + \operatorname{cosec}^2\alpha}\)",
    r"\(= \sqrt{2\cot\alpha + \operatorname{cosec}^2\alpha}\)",
    r"\(= |1 + \cot\alpha|, \quad \alpha \in \left(\frac{3\pi}{4}, \pi\right)\)",
    r"\(y = -1 - \cot\alpha\)",
    r"\(\left.\frac{dy}{d\alpha}\right|_{\alpha = \frac{5\pi}{6}} = \operatorname{cosec}^2\alpha = 4\)"))

q(2, "Complex Numbers and Quadratic Equations",
  p(r"If \(\mathrm{Re}\left(\frac{z - 1}{2z + i}\right) = 1\), where \(z = x + iy\), then the point \((x, y)\) lies on a :"),
  opts(r"circle whose diameter is \(\frac{\sqrt{5}}{2}\).", r"circle whose centre is at \(\left(-\frac{1}{2}, -\frac{3}{2}\right)\)",
       r"straight line whose slope is \(-\frac{2}{3}\)", r"straight line whose slope is \(\frac{3}{2}\)"),
  ["A"],
  p(r"\(\mathrm{Re}\left(\frac{z - 1}{2z + i}\right) = 1\)",
    r"put \(z = x + iy\)",
    r"\(\mathrm{Re}\left(\frac{x + iy - 1}{2(x + iy) + i}\right) = 1\)",
    r"\(\Rightarrow \frac{2x(x - 1) + y(2y + 1)}{(2x)^2 + (2y + 1)^2} = 1\)",
    r"\(\Rightarrow\) on solving we get",
    r"\(x^2 + y^2 + x + \frac{3}{2}y + \frac{1}{2} = 0\)",
    r"centre \(= \left(-\frac{1}{2}, -\frac{3}{4}\right)\)",
    r"radius \(= \sqrt{\frac{1}{4} + \frac{9}{16} - \frac{1}{2}} = \frac{\sqrt{5}}{4}\)",
    r"diameter \(= \frac{\sqrt{5}}{2}\)"))

at(24)

q(3, "Conic Sections",
  p(r"If the distance between the foci of an ellipse is 6 and the distance between its directrices is 12, then the length of its latus rectum is"),
  opts(r"\(2\sqrt{3}\)", r"\(\frac{3}{\sqrt{2}}\)", r"\(\sqrt{3}\)", r"\(3\sqrt{2}\)"),
  ["D"],
  p(r"distance between foci \(= 2ae = 6\)",
    r"\(\Rightarrow ae = 3\) .......(i)",
    r"distance between directrices \(= \frac{2a}{e} = 12\)",
    r"\(\frac{a}{e} = 6\) .....(ii)",
    r"from (i) and (ii)",
    r"\(a^2 = 18\)",
    r"also \(a^2e^2 = 9\) (from (i))",
    r"\(18e^2 = 9\)",
    r"\(e^2 = \frac{1}{2} = 1 - \frac{b^2}{a^2}\)",
    r"\(b^2 = 9\)",
    r"\(\therefore\) length of L.R. \(= \frac{2b^2}{a}\)",
    r"\(= \frac{2 \times 9}{\sqrt{18}}\)",
    r"\(\Rightarrow 3\sqrt{2}\)"))

at(25)

q(4, "Permutations and Combinations",
  p(r"Total number of 6-digit numbers in which only and all the five digits 1, 3, 5, 7 and 9 appear, is"),
  opts(r"\(\frac{5}{2}(6!)\)", r"\(\frac{1}{2}(6!)\)", r"\(5^6\)", r"\(6!\)"),
  ["A"],
  p(r"Given digits 1, 3, 5, 7, 9; total six digit numbers with given constraints are",
    r"\(= {}^5C_1 \times \frac{6!}{2!} = 1800\)"))

q(5, "Binomial Theorem",
  p(r"The greatest positive integer k, for which \(49^k + 1\) is a factor of the sum \(49^{125} + 49^{124} + \ldots + 49^2 + 49 + 1\), is :"),
  opts("65", "60", "32", "63"),
  ["D"],
  p(r"\(1 + 49 + 49^2 + \ldots + 49^{125}\)",
    r"sum of G.P. \(= \frac{1 \cdot \left((49)^{126} - 1\right)}{49 - 1}\)",
    r"\(= \frac{\left((49)^{63} + 1\right)\left((49)^{63} - 1\right)}{48}\)",
    r"\(\because (49)^{63} - 1\) is divisible by 48",
    r"\(\therefore k = 63\)"))

q(6, "Trigonometric Functions",
  p(r"Let \(\alpha\) and \(\beta\) be two real roots of the equation \((k + 1)\tan^2 x - \sqrt{2}\,\lambda\tan x = (1 - k)\), where \(k\ (\neq -1)\) and \(\lambda\) are real numbers. If \(\tan^2(\alpha + \beta) = 50\), then a value of \(\lambda\) is :"),
  opts("5", "10", r"\(5\sqrt{2}\)", r"\(10\sqrt{2}\)"),
  ["B"],
  p(r"\((k + 1)\tan^2 x - \sqrt{2}\,\lambda\tan x = (1 - k)\), with roots \(\alpha, \beta\)",
    r"\(\therefore (k + 1)t^2 - \sqrt{2}\,\lambda t = (1 - k)\), with roots \(\tan\alpha, \tan\beta\)",
    r"\(\tan\alpha + \tan\beta = \frac{\sqrt{2}\lambda}{k + 1}\)",
    r"\(\tan\alpha \cdot \tan\beta = \frac{k - 1}{k + 1}\)",
    r"\(\tan^2(\alpha + \beta) = \left[\frac{\tan\alpha + \tan\beta}{1 - \tan\alpha \cdot \tan\beta}\right]^2 = 50\)",
    r"\(= \left[\frac{\frac{\sqrt{2}\lambda}{k + 1}}{1 - \frac{k - 1}{k + 1}}\right]^2 = 50\)",
    r"\(= \frac{\lambda^2}{2} = 50\)",
    r"\(\Rightarrow \lambda = 10\)"))

at(26)

q(7, "Sets",
  p(r"The logical statement \((p \Rightarrow q) \wedge (q \Rightarrow \sim p)\) is equivalent to :"),
  opts(r"\(p\)", r"\(\sim q\)", r"\(q\)", r"\(\sim p\)"),
  ["D"],
  p(r"\((p \Rightarrow q) \wedge (q \Rightarrow \sim p)\)",
    r"Truth table, columns \(p,\ q,\ p \to q,\ \sim p,\ q \to \sim p,\ (p \Rightarrow q) \wedge (q \Rightarrow \sim p)\):",
    r"T, T, T, F, F, F",
    r"T, F, F, F, T, F",
    r"F, T, T, T, T, T",
    r"F, F, T, T, T, T",
    r"\(\therefore (p \to q) \wedge (q \to \sim p) = \sim p\)"),
  note="Chapter 'Mathematical Reasoning' is not in the taxonomy; filed under Sets. The printed truth-table header reads (p ⇒ q) ∧ (p ⇒ ~q) and the working line has the same typo; the table values are those of (p ⇒ q) ∧ (q ⇒ ~p).")

q(8, "Conic Sections",
  p(r"If \(y = mx + 4\) is a tangent to both the parabolas, \(y^2 = 4x\) and \(x^2 = 2by\), then b is equal to"),
  opts("-64", "-128", "-32", "128"),
  ["B"],
  p(r"Given \(y = mx + 4\) is tangent to both the parabolas",
    r"\(\therefore\) Applying condition of tangent",
    r"for \(y^2 = 4x\)",
    r"\(\Rightarrow 4 = \frac{1}{m} \Rightarrow m = \frac{1}{4}\)",
    r"for \(x^2 = 2by\) line \(y = \frac{x}{4} + 4\) is tangent",
    r"\(\therefore\) solve \(x^2 = 2b\left(\frac{x}{4} + 4\right)\)",
    r"\(D = 0\)",
    r"we get \(b^2 + 32 \times 4b = 0\)",
    r"\(b = -128\)"))

q(9, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution of the differential equation, \(e^y\left(\frac{dy}{dx} - 1\right) = e^x\) such that \(y(0) = 0\), then \(y(1)\) is equal to :"),
  opts(r"\(2e\)", r"\(2 + \log_e 2\)", r"\(1 + \log_e 2\)", r"\(\log_e 2\)"),
  ["C"],
  p(r"\(e^y\left(\frac{dy}{dx} - 1\right) = e^x\)",
    r"\(\frac{dy}{dx} - 1 = e^{x - y}\)",
    r"\(x - y = t\)",
    r"\(1 - \frac{dy}{dx} = \frac{dt}{dx}\)",
    r"\(\therefore -\frac{dt}{dx} = e^t\)",
    r"\(-\int e^{-t}\,dt = \int dx\)",
    r"\(e^{-t} = x + c\)",
    r"\(e^{y - x} = x + c\)",
    r"\(f(0) = 0\)",
    r"\(\therefore c = 1\)",
    r"\(\therefore y = x + \ln(x + 1)\)",
    r"\(f(1) = 1 + \ln 2\)"))

at(27)

q(10, "Integrals",
  p(r"If \(f(a + b + 1 - x) = f(x)\), for all x, where a and b are fixed positive real numbers, then \(\frac{1}{a + b}\displaystyle\int_a^b x\left(f(x) + f(x + 1)\right)dx\) is equal to :"),
  opts(r"\(\displaystyle\int_{a+1}^{b+1} f(x)\,dx\)", r"\(\displaystyle\int_{a-1}^{b-1} f(x)\,dx\)",
       r"\(\displaystyle\int_{a+1}^{b+1} f(x + 1)\,dx\)", r"\(\displaystyle\int_{a-1}^{b-1} f(x + 1)\,dx\)"),
  ["D"],
  p(r"\(I = \frac{1}{(a + b)}\displaystyle\int_a^b x\left(f(x) + f(x + 1)\right)dx\) ...(1)",
    r"\(x \to a + b - x\)",
    r"\(I = \frac{1}{(a + b)}\displaystyle\int_a^b (a + b - x)\left(f(a + b - x) + f(a + b - x + 1)\right)dx\)",
    r"\(= \frac{1}{(a + b)}\displaystyle\int_a^b (a + b - x)\left(f(x) + f(x + 1)\right)dx\) ...(2)",
    r"(1) + (2)",
    r"\(2I = \displaystyle\int_a^b \left(f(x) + f(x + 1)\right)dx\)",
    r"\(2I = \displaystyle\int_a^b f(x + 1)\,dx + \int_a^b f(x)\,dx\)",
    r"\(= \displaystyle\int_a^b f(a + b + 1 - x)\,dx + \int_a^b f(x)\,dx\)",
    r"\(I = \displaystyle\int_a^b f(x)\,dx\)",
    r"\(x \to x + 1\)",
    r"\(\therefore I = \displaystyle\int_{a-1}^{b-1} f(x + 1)\,dx\)"))

at(28)

q(11, "Continuity and Differentiability",
  p(r"Let the function, \(f : [-7, 0] \to \mathbb{R}\) be continuous on \([-7, 0]\) and differentiable on \((-7, 0)\). If \(f(-7) = -3\) and \(f'(x) \le 2\), for all \(x \in (-7, 0)\), then for all such functions f, \(f(-1) + f(0)\) lies in the interval :"),
  opts(r"\((-\infty, 20]\)", r"\([-6, 20]\)", r"\([-3, 11]\)", r"\((-\infty, 11]\)"),
  ["A"],
  p(r"Using LMVT on \([-7, 0]\)",
    r"\(\frac{f(0) - f(-7)}{0 - (-7)} \le 2\)",
    r"\(\Rightarrow f(0) \le 11\)",
    r"Using LMVT on \([-7, -1]\)",
    r"\(\frac{f(-1) - f(-7)}{-1 - (-7)} \le 2\)",
    r"\(\Rightarrow f(-1) \le 9\)",
    r"\(\therefore f(0) + f(-1) \le 20\)"))

q(12, "Three Dimensional Geometry",
  p(r"Let P be a plane passing through the points (2, 1, 0), (4, 1, 1) and (5, 0, 1) and R be any point (2, 1, 6). Then the image of R in the plane P is"),
  opts("(4, 3, 2)", "(6, 5, 2)", "(6, 5, -2)", "(3, 4, -2)"),
  ["C"],
  p(r"Equation of plane \(= \begin{vmatrix} x - 2 & y - 1 & z - 0 \\ 4 - 2 & 1 - 1 & 1 - 0 \\ 5 - 2 & 0 - 1 & 1 - 0 \end{vmatrix} = 0\)",
    r"\(= x + y - 2z = 3\)",
    r"\(\therefore\) image of \(R(2, 1, 6)\) in this plane is",
    r"\(\frac{x - 2}{1} = \frac{y - 1}{1} = \frac{z - 6}{-2} = \frac{-2(2 + 1 - 12)}{6}\)",
    r"\(\therefore (x, y, z) = (6, 5, -2)\)"))

q(13, "Relations and Functions",
  p(r"If \(g(x) = x^2 + x - 1\) and \((g \circ f)(x) = 4x^2 - 10x + 5\), then \(f\left(\frac{5}{4}\right)\) is equal to:"),
  opts(r"\(-\frac{3}{2}\)", r"\(-\frac{1}{2}\)", r"\(\frac{3}{2}\)", r"\(\frac{1}{2}\)"),
  ["B"],
  p(r"\(g(f(x)) = f^2(x) + f(x) - 1\) ....(1)",
    r"\(g \circ f\left(\frac{5}{4}\right) = 4\left(\frac{5}{4}\right)^2 - 10 \times \frac{5}{4} + 5\)",
    r"\(= -\frac{5}{4}\) ...(2)",
    r"from (1) & (2)",
    r"\(g \circ f\left(\frac{5}{4}\right) = f^2\left(\frac{5}{4}\right) + f\left(\frac{5}{4}\right) - 1 = -\left(\frac{5}{4}\right)\)",
    r"\(\therefore f\left(\frac{5}{4}\right) = -\frac{1}{2}\)"))

at(29)

q(14, "Matrices",
  p(r"Let \(\alpha\) be a root of the equation \(x^2 + x + 1 = 0\) and the matrix \(A = \frac{1}{\sqrt{3}}\begin{bmatrix} 1 & 1 & 1 \\ 1 & \alpha & \alpha^2 \\ 1 & \alpha^2 & \alpha^4 \end{bmatrix}\), then the matrix \(A^{31}\) is equal to"),
  opts(r"\(I_3\)", r"\(A^3\)", r"\(A^2\)", r"\(A\)"),
  ["B"],
  p(r"\(x^2 + x + 1 = 0 \Rightarrow x = \omega, \omega^2\)",
    r"\(A = \frac{1}{\sqrt{3}}\begin{bmatrix} 1 & 1 & 1 \\ 1 & \alpha & \alpha^2 \\ 1 & \alpha^2 & \alpha^4 \end{bmatrix}\)",
    r"put \(\alpha = \omega\)",
    r"\(\therefore A^2 = A \cdot A = \frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & \omega & \omega^2 \\ 1 & \omega^2 & \omega^4 \end{bmatrix}\begin{bmatrix} 1 & 1 & 1 \\ 1 & \omega & \omega^2 \\ 1 & \omega^2 & \omega^4 \end{bmatrix}\)",
    r"\(A^2 = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}\)",
    r"\(\Rightarrow A^4 = A^2 A^2 = I\)",
    r"\(\therefore A^{31} = A^{28} A^3\)",
    r"\(= A^3\)"))

q(15, "Sequences and Series",
  p(r"Five number are in A.P., whose sum is 25 and product is 2520. If one of these five numbers is \(-\frac{1}{2}\), then the greatest number amongst them is"),
  opts("7", "16", r"\(\frac{21}{2}\)", "27"),
  ["B"],
  p(r"Let numbers are \(a - 2d,\ a - d,\ a,\ (a + d),\ a + 2d\)",
    r"sum \(= 5a = 25 \Rightarrow a = 5\)",
    r"product \((a^2 - 4d^2)(a^2 - d^2) \cdot a = 2520\)",
    r"\((25 - 4d^2)(25 - d^2)\,5 = 2520\)",
    r"\(\Rightarrow 4d^4 - 121d^2 - 4d^2 + 121 = 0\)",
    r"\((d^2 - 1)(4d^2 - 121) = 0\)",
    r"\(d^2 = 1,\ d^2 = \frac{121}{4}\)",
    r"\(d = \pm 1,\ d = \pm\frac{11}{2}\)",
    r"from \(d = \pm 1\) we do not get \(-\frac{1}{2}\) as a term",
    r"\(\therefore d = \frac{11}{2}\) for largest term",
    r"\(\therefore\) largest term \(= 5 + 2d = 5 + 11 = 16\)"))

at(30)

q(16, "Continuity and Differentiability",
  p(r"Let \(x^k + y^k = a^k\), \((a, k > 0)\) and \(\frac{dy}{dx} + \left(\frac{y}{x}\right)^{\frac{1}{3}} = 0\), then k is"),
  opts(r"\(\frac{4}{3}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{2}\)", r"\(\frac{1}{3}\)"),
  ["B"],
  p(r"\(x^k + y^k = a^k\)",
    r"differentiating",
    r"\(k \cdot x^{k-1} + k\,y^{k-1}\frac{dy}{dx} = 0\)",
    r"\(\therefore \frac{dy}{dx} + \left(\frac{x}{y}\right)^{k-1} = 0\)",
    r"on comparing \(\frac{dy}{dx} + \left(\frac{y}{x}\right)^{1/3} = 0\)",
    r"we get \(k - 1 = -\frac{1}{3}\)",
    r"\(k = \frac{2}{3}\)"))

q(17, "Probability",
  p(r"An unbiased coin is tossed 5 times. Suppose that a variable X is assigned the value k when k consecutive heads are obtained for \(k = 3, 4, 5\), otherwise X takes the value \(-1\). Then the expected value of X, is :"),
  opts(r"\(\frac{3}{16}\)", r"\(-\frac{1}{8}\)", r"\(\frac{1}{8}\)", r"\(-\frac{3}{16}\)"),
  ["C"],
  p(r"k : number of consecutive heads, with \(p(k)\):",
    r"\(k = 0:\ \frac{1}{32};\quad k = 1:\ \frac{12}{32};\quad k = 2:\ \frac{11}{32};\quad k = 3:\ \frac{5}{32};\quad k = 4:\ \frac{2}{32};\quad k = 5:\ \frac{1}{32}\)",
    r"Now, Expectation",
    r"\(\Rightarrow (-1) \times \frac{1}{32} + (-1) \times \frac{12}{32} + (-1) \times \frac{11}{32} + 3 \times \frac{5}{32} + 4 \times \frac{2}{32} + 5 \times \frac{1}{32}\)",
    r"\(\Rightarrow \frac{4}{32}\)",
    r"\(\Rightarrow \frac{1}{8}\)"))

q(18, "Application of Integrals",
  p(r"The area of the region, enclosed by the circle \(x^2 + y^2 = 2\) which is not common to the region bounded by the parabola \(y^2 = x\) and the straight line \(y = x\), is :"),
  opts(r"\(\frac{1}{6}(24\pi - 1)\)", r"\(\frac{1}{6}(12\pi - 1)\)", r"\(\frac{1}{3}(12\pi - 1)\)", r"\(\frac{1}{3}(6\pi - 1)\)"),
  ["B"],
  p(img(18, 30, (185, 1210, 425, 1400), "circle x squared plus y squared equals 2 centred at the origin, the parabola y squared equals x opening to the right and the dashed line y equals x, meeting at the origin and at the point with x equal to 1"),
    r"Required area \(=\) Area of circle \(- \displaystyle\int_0^1 (\sqrt{x} - x)\,dx\)",
    r"\(= 2\pi - \displaystyle\int_0^1 (\sqrt{x} - x)\,dx\)",
    r"\(= 2\pi - \left(\frac{2x^{3/2}}{3} - \frac{x^2}{2}\right)_0^1\)",
    r"\(= \frac{12\pi - 1}{6}\)"))

at(31)

q(19, "Determinants",
  p(r"If the system of linear equations",
    r"\(2x + 2ay + az = 0\),",
    r"\(2x + 3by + bz = 0\),",
    r"\(2x + 4cy + cz = 0\)",
    r"where \(a, b, c \in \mathbb{R}\) are non-zero and distinct; has a non-zero solution, then :"),
  opts(r"\(a, b, c\) are in G.P.", r"\(a, b, c\) are in A.P.", r"\(\frac{1}{a}, \frac{1}{b}, \frac{1}{c}\) are in A.P.", r"\(a + b + c = 0\)"),
  ["C"],
  p(r"For non-zero solution",
    r"\(\Delta = \begin{vmatrix} 2 & 2a & a \\ 2 & 3b & b \\ 2 & 4c & c \end{vmatrix} = 0\)",
    r"\(2(3bc - 4bc) - 2a(2c - 2b) + a(8c - 6b) = 0\)",
    r"\(\Rightarrow ab + bc = 2ac\)",
    r"\(\Rightarrow a, b, c \to\) H.P.",
    r"\(\frac{1}{a}, \frac{1}{b}, \frac{1}{c} =\) A.P."))

q(20, "Vector Algebra",
  p(r"A vector \(\vec{a} = \alpha\hat{i} + 2\hat{j} + \beta\hat{k}\) \((\alpha, \beta \in \mathbb{R})\) lies in the plane of the vectors, \(\vec{b} = \hat{i} + \hat{j}\) and \(\vec{c} = \hat{i} - \hat{j} + 4\hat{k}\). If \(\vec{a}\) bisects the angle between \(\vec{b}\) and \(\vec{c}\), then :"),
  opts(r"\(\vec{a} \cdot \hat{i} + 3 = 0\)", r"\(\vec{a} \cdot \hat{i} + 1 = 0\)", r"\(\vec{a} \cdot \hat{k} + 2 = 0\)", r"\(\vec{a} \cdot \hat{k} + 4 = 0\)"),
  ["A", "B", "C", "D"],
  p(r"Angle bisector \(\vec{a} = \lambda(\hat{b} + \hat{c})\) or \(\mu(\hat{b} - \hat{c})\)",
    r"\(\vec{a} = \lambda\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}} + \frac{\hat{i} - \hat{j} + 4\hat{k}}{3\sqrt{2}}\right)\)",
    r"\(= \frac{\lambda}{3\sqrt{2}}\left[4\hat{i} + 2\hat{j} + 4\hat{k}\right]\)",
    r"comparing with \(\vec{a} = \alpha\hat{i} + 2\hat{j} + \beta\hat{k}\)",
    r"\(\frac{2\lambda}{3\sqrt{2}} = 2\)",
    r"\(\Rightarrow \lambda = 3\sqrt{2}\)",
    r"\(\therefore \vec{a} = 4\hat{i} + 2\hat{j} + 4\hat{k}\) (Not satisfies option)"),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution finds that no option is satisfied)",
  note="The source marks the answer as Bonus; its solution gets a = 4i + 2j + 4k, which satisfies none of the options. Recorded as BONUS with all four options accepted.")

at(32)

q(21, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 2} \frac{3^x + 3^{3-x} - 12}{3^{-x/2} - 3^{1-x}}\) is equal to"),
  [],
  {"value": 36, "tolerance": 0},
  p(r"Given \(\displaystyle\lim_{x \to 2} \frac{3^x + 3^{3-x} - 12}{3^{-x/2} - 3^{1-x}}\)",
    r"Let \(3^{x/2} = t\)",
    r"\(\therefore \displaystyle\lim_{t \to 3} \frac{t^2 + \frac{27}{t^2} - 12}{\frac{1}{t} - \frac{3}{t^2}}\)",
    r"\(\displaystyle\lim_{t \to 3} \frac{(t^2 - 9)(t^2 - 3)}{(t - 3)}\)",
    r"\(\displaystyle\lim_{t \to 3} (t + 3)(t^2 - 3)\)",
    r"\(6 \times 6\)",
    r"\(\Rightarrow 36\)"))

q(22, "Straight Lines",
  p(r"Let \(A(1, 0)\), \(B(6, 2)\) and \(C\left(\frac{3}{2}, 6\right)\) be the vertices of a triangle ABC. If P is a point inside the triangle ABC such that the triangles APC, APB and BPC have equal areas, then the length of the line segment PQ, where Q is the point \(\left(-\frac{7}{6}, -\frac{1}{3}\right)\), is"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Areas of triangles APC, BPC, APB are equal",
    img(22, 32, (180, 783, 600, 929), "triangle with vertex A(1, 0) at the top, B(6, 2) at the lower left and C(3/2, 6) at the lower right (the printed labels read C(6, 2) and C(3/2, 6)), with the point P marked inside it"),
    r"therefore P is centroid",
    r"\(p = \left(\frac{1 + 6 + \frac{3}{2}}{3}, \frac{0 + 2 + 6}{3}\right)\)",
    r"\(= \left(\frac{17}{6}, \frac{8}{3}\right)\)",
    r"\(Q = \left(\frac{-7}{6}, \frac{-1}{3}\right)\)",
    r"\(PQ = \sqrt{\left(\frac{24}{6}\right)^2 + \left(\frac{9}{3}\right)^2}\)",
    r"\(= \sqrt{4^2 + 3^2}\)",
    r"\(= 5\)"),
  note="The printed figure labels the vertex B(6, 2) as 'C (6, 2)'.")

at(33)

q(23, "Binomial Theorem",
  p(r"If the sum of the coefficients of all even powers of x in the product \((1 + x + x^2 + \ldots + x^{2n})(1 - x + x^2 - x^3 + \ldots + x^{2n})\) is 61, then n is equal to"),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\((1 + x + x^2 + \ldots + x^{2n})(1 - x + x^2 - x^3 + \ldots + x^{2n}) = a_0 + a_1 x + a_2 x^2 + \ldots\)",
    r"put \(x = 1\)",
    r"\((2n + 1) = a_0 + a_1 + a_2 + \ldots\) ...(1)",
    r"put \(x = -1\)",
    r"\((2n + 1) = a_0 - a_1 + a_2 - \ldots\) ... (2)",
    r"add (1) & (2)",
    r"\(4n + 2 = 2(a_0 + a_2 + \ldots)\)",
    r"\(4n + 2 \Rightarrow 2 \times 61\)",
    r"\(n = 30\)"))

q(24, "Statistics",
  p(r"If the variance of the first n natural numbers is 10 and the variance of the first m even natural numbers is 16, then \(m + n\) is equal to ....."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"variance of \((1, 2, \ldots, n)\)",
    r"\(\Rightarrow 10 = \frac{1^2 + 2^2 + \ldots + n^2}{n} - \left(\frac{1 + 2 + 3 + \ldots + n}{n}\right)^2\)",
    r"on solving we get \(n = 11\)",
    r"Now,",
    r"variance of \(2, 4, 6, \ldots, 2m = 16\)",
    r"\(\Rightarrow \mathrm{var}(1, 2, \ldots, m) = 4\)",
    r"\(\Rightarrow m^2 - 1 = 48 \Rightarrow m = 7\)",
    r"\(\therefore m + n = 18\)"))

q(25, "Continuity and Differentiability",
  p(r"Let S be the set of points where the function, \(f(x) = |2 - |x - 3||\), \(x \in \mathbb{R}\), is not differentiable. Then \(\displaystyle\sum_{x \in S} f(f(x))\) is equal to ...."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Graph of \(y = |2 - |x - 3||\) is",
    img(25, 33, (185, 940, 520, 1150), "graph of y equals the modulus of 2 minus modulus of x minus 3: a line falling to zero at x = 1, a peak above x = 3 (dashed vertical line from the peak), falling to zero at x = 5, then rising steeply for x greater than 5"),
    r"Total points of N.D. are three",
    r"\(\therefore S = 3, 1, 5\)",
    r"\(\therefore f(f(1)) + f(f(3)) + f(f(5))\)",
    r"\(\Rightarrow 1 + 1 + 1\)",
    r"\(\Rightarrow 3\)"))

paper.save()
