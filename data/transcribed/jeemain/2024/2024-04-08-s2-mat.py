"""8 Apr 2024 Shift 2, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-08-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(21)

q(61, "Straight Lines",
  p(r"If the image of the point \((-4, 5)\) in the line \(x + 2y = 2\) lies on the circle \((x + 4)^2 + (y - 3)^2 = r^2\), then r is equal to:"),
  opts("1", "2", "75", "3"),
  ["B"],
  p(r"Image of point \((-4, 5)\)",
    r"\(\dfrac{x - x_1}{a} = \dfrac{y - y_1}{b} = -2\left(\dfrac{ax_1 + by_1 + c}{a^2 + b^2}\right)\)",
    r"Line : \(x + 2y - 2 = 0\)",
    r"\(\dfrac{x + 4}{1} = \dfrac{y - 5}{2} = -2\left(\dfrac{-4 + 10 - 2}{1^2 + 2^2}\right) = \dfrac{-8}{5}\)",
    r"\(x = -4 - \dfrac{8}{5} = -\dfrac{28}{5}\)",
    r"\(y = -\dfrac{16}{5} + 5 = \dfrac{9}{5}\)",
    r"Point lies on circle \((x + 4)^2 + (y - 3)^2 = r^2\)",
    r"\(\dfrac{64}{25} + \left(\dfrac{9}{5} - 3\right)^2 = r^2\)",
    r"\(\dfrac{100}{25} = r^2,\ r = 2\)"))

at(22)

q(62, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + 2\hat{j} + 3\hat{k}\), \(\vec{b} = 2\hat{i} + 3\hat{j} - 5\hat{k}\) and \(\vec{c} = 3\hat{i} - \hat{j} + \lambda\hat{k}\) be three vectors. Let \(\vec{r}\) be a unit vector along \(\vec{b} + \vec{c}\). If \(\vec{r} \cdot \vec{a} = 3\), then \(3\lambda\) is equal to :"),
  opts("27", "25", "28", "21"),
  ["B"],
  p(r"\(\vec{r} = k(\vec{b} + \vec{c})\)",
    r"\(\vec{r} \cdot \vec{a} = 3\)",
    r"\(\vec{r} \cdot \vec{a} = k(\vec{b} \cdot \vec{a} + \vec{c} \cdot \vec{a})\)",
    r"\(3 = k(2 + 6 - 15 + 3 - 2 + 3\lambda)\)",
    r"\(3 = k(-6 + 3\lambda)\) \(\quad \ldots(1)\)",
    r"\(\vec{r} = k(5\hat{i} + 2\hat{j} - (5 - \lambda)\hat{k})\)",
    r"\(|\vec{r}| = k\sqrt{25 + 4 + 25 + \lambda^2 - 10\lambda} = 1\) \(\quad \ldots(2)\)",
    r"\(k = \dfrac{3}{-6 + 3\lambda} = \dfrac{1}{-2 + \lambda}\) put in (2)",
    r"\(4 + \lambda^2 - 4\lambda = 54 + \lambda^2 - 10\lambda\)",
    r"\(6\lambda = 50\)",
    r"\(3\lambda = 25\)"))

q(63, "Determinants",
  p(r"If \(\alpha \ne a,\ \beta \ne b,\ \gamma \ne c\) and \(\begin{vmatrix} \alpha & b & c \\ a & \beta & c \\ a & b & \gamma \end{vmatrix} = 0\), then \(\dfrac{a}{\alpha - a} + \dfrac{b}{\beta - b} + \dfrac{\gamma}{\gamma - c}\) is equal to :"),
  opts("2", "3", "0", "1"),
  ["C"],
  p(r"\(R_1 \to R_1 - R_2,\ R_2 \to R_2 - R_3\)",
    r"\(\begin{vmatrix} \alpha - a & b - \beta & 0 \\ 0 & \beta - b & c - \gamma \\ a & b & \gamma \end{vmatrix} = 0\)",
    r"\((\alpha - a)(\gamma(\beta - b) - b(c - \gamma)) - (b - \beta)(-a(c - \gamma)) = 0\)",
    r"\(\gamma(\alpha - a)(\beta - b) - b(\alpha - a)(c - \gamma) + a(b - \beta)(c - \gamma)\)",
    r"\(\dfrac{\gamma}{\gamma - c} + \dfrac{b}{\beta - b} + \dfrac{a}{\alpha - a} = 0\)"))

q(64, "Sequences and Series",
  p(r"In an increasing geometric progression of positive terms, the sum of the second and sixth terms is \(\dfrac{70}{3}\) and the product of the third and fifth terms is 49. Then the sum of the \(4^{\text{th}}\), \(6^{\text{th}}\) and \(8^{\text{th}}\) terms is :"),
  opts("96", "78", "91", "84"),
  ["C"],
  p(r"\(T_2 + T_6 = \dfrac{70}{3}\)",
    r"\(ar + ar^5 = \dfrac{70}{3}\)",
    r"\(T_3 \cdot T_5 = 49\)",
    r"\(ar^2 \cdot ar^4 = 49\)",
    r"\(a^2r^6 = 49\)",
    r"\(ar^3 = +7,\ a = \dfrac{7}{r^3}\)",
    r"\(ar(1 + r^4) = \dfrac{70}{3}\)",
    r"\(\dfrac{7}{r^2}(1 + r^4) = \dfrac{70}{3},\ r^2 = t\)",
    r"\(\dfrac{1}{t}(1 + t^2) = \dfrac{10}{3}\)",
    r"\(3t^2 - 10t + 3 = 0\)",
    r"\(t = 3,\ \dfrac{1}{3}\)",
    r"Increasing G.P. \(r^2 = 3,\ r = \sqrt{3}\)",
    r"\(T_4 + T_6 + T_8\)",
    r"\(= ar^3 + ar^5 + ar^7\)",
    r"\(= ar^3(1 + r^2 + r^4)\)",
    r"\(= 7(1 + 3 + 9) = 91\)"))

at(23)

q(65, "Permutations and Combinations",
  p(r"The number of ways five alphabets can be chosen from the alphabets of the word MATHEMATICS, where the chosen alphabets are not necessarily distinct, is equal to :"),
  opts("175", "181", "177", "179"),
  ["D"],
  p(r"AA, MM, TT, H, I, C, S, E",
    r"(1) All distinct",
    r"\({}^8C_5 \to 56\)",
    r"(2) 2 same, 3 different",
    r"\({}^3C_1 \times {}^7C_3 \to 105\)",
    r"(3) 2 same \(1^{\text{st}}\) kind, 2 same \(2^{\text{nd}}\) kind, 1 different",
    r"\({}^3C_2 \times {}^6C_1 \to 18\)",
    r"Total \(\to 179\)"))

q(66, "Complex Numbers and Quadratic Equations",
  p(r"The sum of all possible values of \(\theta \in [-\pi, 2\pi]\), for which \(\dfrac{1 + i\cos\theta}{1 - 2i\cos\theta}\) is purely imaginary, is equal to :"),
  opts(r"\(2\pi\)", r"\(3\pi\)", r"\(5\pi\)", r"\(4\pi\)"),
  ["B"],
  p(r"\(Z = \dfrac{1 + i\cos\theta}{1 - 2i\cos\theta}\)",
    r"\(Z = -\bar{Z} \Rightarrow \dfrac{1 + i\cos\theta}{1 - 2i\cos\theta} = -\left(\overline{\dfrac{1 + i\cos\theta}{1 - 2i\cos\theta}}\right)\)",
    r"\((1 + i\cos\theta)\,\overline{(1 - 2i\cos\theta)} = -(1 - 2i\cos\theta)\,\overline{(1 + i\cos\theta)}\)",
    r"\((1 + i\cos\theta)(1 + 2i\cos\theta) = -(1 - 2i\cos\theta)(1 - i\cos\theta)\)",
    r"\(1 + 3i\cos\theta - 2\cos^2\theta = -(1 - 3i\cos\theta - 2\cos^2\theta)\)",
    r"\(2 - 4\cos^2\theta = 0\)",
    r"\(\Rightarrow \cos^2\theta = \dfrac{1}{2} \Rightarrow \theta = -\dfrac{\pi}{4}, -\dfrac{3\pi}{4}, \dfrac{\pi}{4}, \dfrac{3\pi}{4}, \dfrac{5\pi}{4}, \dfrac{7\pi}{4}\)",
    r"sum \(= 3\pi\)"))

at(24)

q(67, "Determinants",
  p(r"If the system of equations \(x + 4y - z = \lambda\), \(7x + 9y + \mu z = -3\), \(5x + y + 2z = -1\) has infinitely many solutions, then \((2\mu + 3\lambda)\) is equal to :"),
  opts("2", r"\(-3\)", "3", r"\(-2\)"),
  ["B"],
  p(r"\(\Delta = \begin{vmatrix} 1 & 4 & -1 \\ 7 & 9 & \mu \\ 5 & 1 & 2 \end{vmatrix} = 0\)",
    r"\(\Rightarrow (18 - \mu) - 4(14 - 5\mu) - (7 - 45) = 0 \Rightarrow \mu = 0\)",
    r"\(\Delta = \Delta_x = \Delta_y = \Delta_z = 0\) (For infinite solution)",
    r"\(\Delta_x = \begin{vmatrix} \lambda & 4 & -1 \\ -3 & 9 & \mu \\ -1 & 1 & 2 \end{vmatrix} = 0\)",
    r"\(\lambda(18 - \mu) - 4(-6 + \mu) - 1(-3 + 9) = 0\)",
    r"\(18\lambda + 24 - 6 = 0 \Rightarrow \lambda = -1\)"))

q(68, "Three Dimensional Geometry",
  p(r"If the shortest distance between the lines \(\dfrac{x - \lambda}{2} = \dfrac{y - 4}{3} = \dfrac{z - 3}{4}\) and \(\dfrac{x - 2}{4} = \dfrac{y - 4}{6} = \dfrac{z - 7}{8}\) is \(\dfrac{13}{\sqrt{29}}\), then a value of \(\lambda\) is :"),
  opts(r"\(-\dfrac{13}{25}\)", r"\(\dfrac{13}{25}\)", "1", r"\(-1\)"),
  ["C"],
  p(r"\(\vec{r}_1 = (\lambda\hat{i} + 4\hat{j} + 3\hat{k}) + \alpha(2\hat{i} + 3\hat{j} + 4\hat{k})\)",
    r"\(\vec{r}_2 = (2\hat{i} + 4\hat{j} + 7\hat{k}) + \beta(2\hat{i} + 3\hat{j} + 4\hat{k})\)",
    r"\(\vec{b} = 2\hat{i} + 3\hat{j} + 4\hat{k},\ \vec{a}_1 = \lambda\hat{i} + 4\hat{j} + 3\hat{k},\ \vec{a}_2 = 2\hat{i} + 4\hat{j} + 7\hat{k}\)",
    r"Shortest dist. \(= \dfrac{|\vec{b} \times (\vec{a}_2 - \vec{a}_1)|}{|\vec{b}|} = \dfrac{13}{\sqrt{29}}\)",
    r"\(\dfrac{|(2\hat{i} + 3\hat{j} + 4\hat{k}) \times ((2 - \lambda)\hat{i} + 4\hat{k})|}{\sqrt{29}} = \dfrac{13}{\sqrt{29}}\)",
    r"\(|-8\hat{j} - 3(2 - \lambda)\hat{k} + 12\hat{i} + 4(2 - \lambda)\hat{j}| = 13\)",
    r"\(|12\hat{i} - 4\lambda\hat{j} + (3\lambda - 6)\hat{k}| = 13\)",
    r"\(144 + 16\lambda^2 + (3\lambda - 6)^2 = 169\)",
    r"\(16\lambda^2 + (3\lambda - 6)^2 = 25 \Rightarrow \lambda = 1\)"))

q(69, "Trigonometric Functions",
  p(r"If the value of \(\dfrac{3\cos 36^\circ + 5\sin 18^\circ}{5\cos 36^\circ - 3\sin 18^\circ}\) is \(\dfrac{a\sqrt{5} - b}{c}\), where a, b, c are natural numbers and gcd(a, c) = 1, then a + b + c is equal to :"),
  opts("50", "40", "52", "54"),
  ["C"],
  p(r"\(\dfrac{\dfrac{3(\sqrt{5} + 1)}{4} + 5\left(\dfrac{\sqrt{5} - 1}{4}\right)}{5\left(\dfrac{\sqrt{5} + 1}{4}\right) - 3\left(\dfrac{\sqrt{5} - 1}{4}\right)} = \dfrac{8\sqrt{5} - 2}{2\sqrt{5} + 8} = \dfrac{4\sqrt{5} - 1}{\sqrt{5} + 4} \times \dfrac{\sqrt{5} - 4}{\sqrt{5} - 4} = \dfrac{20 - 16\sqrt{5} - \sqrt{5} + 4}{-11} = \dfrac{17\sqrt{5} - 24}{11}\)",
    r"\(\Rightarrow a = 17,\ b = 27,\ c = 11\)",
    r"\(a + b + c = 52\)"),
  note="The solution prints b = 27, but its own working gives (17√5 − 24)/11, so b = 24 and a + b + c = 17 + 24 + 11 = 52. The answer (option 3) is unaffected.")

at(25)

q(70, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution curve of the differential equation \(\sec y\,\dfrac{dy}{dx} + 2x\sin y = x^3\cos y\), \(y(1) = 0\). Then \(y(\sqrt{3})\) is equal to :"),
  opts(r"\(\dfrac{\pi}{3}\)", r"\(\dfrac{\pi}{6}\)", r"\(\dfrac{\pi}{4}\)", r"\(\dfrac{\pi}{12}\)"),
  ["C"],
  p(r"\(\sec^2 y\,\dfrac{dy}{dx} + 2x\sin y\sec y = x^3\cos y\sec y\)",
    r"\(\sec^2 y\,\dfrac{dy}{dx} + 2x\tan y = x^3\)",
    r"\(\tan y = t \Rightarrow \sec^2 y\,\dfrac{dy}{dx} = \dfrac{dt}{dx}\)",
    r"\(\dfrac{dt}{dx} + 2xt = x^3,\ \text{I.F.} = e^{\int 2x\,dx} = e^{x^2}\)",
    r"\(te^{x^2} = \int x^3 \cdot e^{x^2}\,dx + c\)",
    r"\(x^2 = Z \Rightarrow t \cdot e^Z = \dfrac{1}{2}\int e^Z \cdot Z\,dZ = \dfrac{1}{2}\left[e^Z \cdot Z - e^Z\right] + c\)",
    r"\(2\tan y = (x^2 - 1) + 2ce^{-x^2}\)",
    r"\(y(1) = 0 \Rightarrow c = 0 \Rightarrow y(\sqrt{3}) = \dfrac{\pi}{4}\)"))

q(71, "Application of Integrals",
  p(r"The area of the region in the first quadrant inside the circle \(x^2 + y^2 = 8\) and outside the parabola \(y^2 = 2x\) is equal to :"),
  opts(r"\(\dfrac{\pi}{2} - \dfrac{1}{3}\)", r"\(\pi - \dfrac{2}{3}\)", r"\(\dfrac{\pi}{2} - \dfrac{2}{3}\)", r"\(\pi - \dfrac{1}{3}\)"),
  ["B"],
  p(img(71, 25, (260, 905, 500, 1105), "Circle x squared plus y squared equals 8 centred at the origin and the parabola y squared equals 2x opening to the right, meeting the vertical dashed line x = 2 on the circle in the first quadrant; the region inside the circle and above the parabola for x from 0 to 2 is shaded, and the circle meets the x-axis at (2 root 2, 0)"),
    r"Required area \(=\) Ar(circle from 0 to 2) \(-\) ar(para from 0 to 2)",
    r"\(= \displaystyle\int_0^2 \sqrt{8 - x^2}\,dx - \int_0^2 \sqrt{2x}\,dx\)",
    r"\(= \left[\dfrac{x}{2}\sqrt{8 - x^2} + \dfrac{8}{2}\sin^{-1}\dfrac{x}{2\sqrt{2}}\right]_0^2 - \sqrt{2}\left[\dfrac{x\sqrt{x}}{3/2}\right]_0^2\)",
    r"\(= \dfrac{2}{2}\sqrt{8 - 4} + \dfrac{8}{2}\sin^{-1}\dfrac{2}{2\sqrt{2}} - \dfrac{2\sqrt{2}}{3}(2\sqrt{2} - 0)\)",
    r"\(\Rightarrow 2 + 4 \cdot \dfrac{\pi}{4} - \dfrac{8}{3} = \pi - \dfrac{2}{3}\)"))

at(26)

q(72, "Straight Lines",
  p(r"If the line segment joining the points \((5, 2)\) and \((2, a)\) subtends an angle \(\dfrac{\pi}{4}\) at the origin, then the absolute value of the product of all possible values of a is :"),
  opts("6", "8", "2", "4"),
  ["D"],
  p(img(72, 26, (185, 280, 435, 520), "Coordinate axes with origin O, point A(5, 2) in the first quadrant and point B(2, a) below the x-axis, joined to O by line segments; the angle between OA and OB is marked pi/4, and A and B are joined by a dashed line"),
    r"\(m_{OA} = \dfrac{2}{5}\)",
    r"\(m_{OB} = \dfrac{a}{2}\)",
    r"\(\tan\dfrac{\pi}{4} = \left|\dfrac{\frac{2}{5} - \frac{a}{2}}{1 + \frac{2}{5} \cdot \frac{a}{2}}\right|\)",
    r"\(1 = \left|\dfrac{4 - 5a}{10 + 2a}\right|\)",
    r"\(4 - 5a = \pm(10 + 2a)\)",
    r"\(4 - 5a = 10 + 2a \Rightarrow 7a + 6 = 0 \Rightarrow a = -\dfrac{6}{7}\)",
    r"\(4 - 5a = -10 - 2a \Rightarrow 3a = 14 \Rightarrow a = +\dfrac{14}{3}\)",
    r"\(-\dfrac{6}{7} \times \dfrac{14}{3} = -4\)"),
  note="The printed solution omits the denominator 1 + m1·m2 in the tan formula (its working jumps to 1 = |(4 − 5a)/(10 + 2a)|); the result is unaffected.")

q(73, "Vector Algebra",
  p(r"Let \(\vec{a} = 4\hat{i} - \hat{j} + \hat{k}\), \(\vec{b} = 11\hat{i} - \hat{j} + \hat{k}\) and \(\vec{c}\) be a vector such that \((\vec{a} + \vec{b}) \times \vec{c} = \vec{c} \times (-2\vec{a} + 3\vec{b})\). If \((2\vec{a} + 3\vec{b}) \cdot \vec{c} = 1670\), then \(|\vec{c}|^2\) is equal to :"),
  opts("1627", "1618", "1600", "1609"),
  ["B"],
  p(r"\((\vec{a} + \vec{b}) \times \vec{c} - \vec{c} \times (-2\vec{a} + 3\vec{b}) = 0\)",
    r"\((\vec{a} + \vec{b}) \times \vec{c} + (-2\vec{a} + 3\vec{b}) \times \vec{c} = 0\)",
    r"\(\Rightarrow (\vec{a} + \vec{b} - 2\vec{a} + 3\vec{b}) \times \vec{c} = 0\)",
    r"\(\Rightarrow \vec{c} = \lambda(4\vec{b} - \vec{a})\)",
    r"\(\Rightarrow \vec{c} = \lambda(44\hat{i} - 4\hat{j} + 4\hat{k} - 4\hat{i} + \hat{j} - \hat{k})\)",
    r"\(= \lambda(40\hat{i} - 3\hat{j} + 3\hat{k})\)",
    r"Now",
    r"\((8\hat{i} - 2\hat{j} + 2\hat{k} + 33\hat{i} - 3\hat{j} + 3\hat{k}) \cdot \lambda(40\hat{i} - 3\hat{j} + 3\hat{k}) = 1670\)",
    r"\(\Rightarrow (41\hat{i} - 5\hat{j} + 5\hat{k}) \cdot (40\hat{i} - 3\hat{j} + 3\hat{k})\lambda = 1670\)",
    r"\(\Rightarrow (1640 + 15 + 15)\lambda = 1670 \Rightarrow \lambda = 1\)",
    r"so \(\vec{c} = 40\hat{i} - 3\hat{j} + 3\hat{k}\)",
    r"\(\Rightarrow |\vec{c}|^2 = 1600 + 9 + 9 = 1618\)"))

at(27)

q(74, "Application of Derivatives",
  p(r"If the function \(f(x) = 2x^3 - 9ax^2 + 12a^2x + 1\), \(a \gt 0\) has a local maximum at \(x = \alpha\) and a local minimum at \(x = \alpha^2\), then \(\alpha\) and \(\alpha^2\) are the roots of the equation :"),
  opts(r"\(x^2 - 6x + 8 = 0\)", r"\(8x^2 + 6x - 8 = 0\)", r"\(8x^2 - 6x + 1 = 0\)", r"\(x^2 + 6x + 8 = 0\)"),
  ["A"],
  p(r"\(f'(x) = 6x^2 - 18ax + 12a^2 = 0\), with roots \(\alpha\) and \(\alpha^2\)",
    r"\(\alpha + \alpha^2 = 3a\ \&\ \alpha \times \alpha^2 = 2a^2\)",
    r"\((\alpha + \alpha^2)^3 = 27a^3\)",
    r"\(\Rightarrow 2a^2 + 4a^4 + 3(3a)(2a^2) = 27a^3\)",
    r"\(\Rightarrow 2 + 4a^2 + 18a = 27a\)",
    r"\(\Rightarrow 4a^2 - 9a + 2 = 0\)",
    r"\(\Rightarrow 4a^2 - 8a - a + 2 = 0\)",
    r"\(\Rightarrow (4a - 1)(a - 2) = 0 \Rightarrow a = 2\)",
    r"so \(6x^2 - 36x + 48 = 0\)",
    r"\(\Rightarrow x^2 - 6x + 8 = 0\) \(\quad\) (1)",
    r"If we take \(a = \dfrac{1}{4}\), \(\alpha = \dfrac{1}{2}\) which is not possible"))

q(75, "Probability",
  p(r"There are three bags X, Y and Z. Bag X contains 5 one-rupee coins and 4 five-rupee coins; Bag Y contains 4 one-rupee coins and 5 five-rupee coins and Bag Z contains 3 one-rupee coins and 6 five-rupee coins. A bag is selected at random and a coin drawn from it at random is found to be a one-rupee coin. Then the probability, that it came from bag Y, is :"),
  opts(r"\(\dfrac{1}{3}\)", r"\(\dfrac{1}{2}\)", r"\(\dfrac{1}{4}\)", r"\(\dfrac{5}{12}\)"),
  ["A"],
  p(r"X: 5 one &amp; 4 five; Y: 4 one &amp; 5 five; Z: 3 one &amp; 6 five",
    r"\(P = \dfrac{4/9}{5/9 + 4/9 + 3/9} = \dfrac{4}{12} = \dfrac{1}{3}\)"))

at(27)

q(76, "Integrals",
  p(r"Let \(\displaystyle\int_\alpha^{\log_e 4} \dfrac{dx}{\sqrt{e^x - 1}} = \dfrac{\pi}{6}\). Then \(e^\alpha\) and \(e^{-\alpha}\) are the roots of the equation :"),
  opts(r"\(2x^2 - 5x + 2 = 0\)", r"\(x^2 - 2x - 8 = 0\)", r"\(2x^2 - 5x - 2 = 0\)", r"\(x^2 + 2x - 8 = 0\)"),
  ["A"],
  p(r"\(\displaystyle\int_\alpha^{\log_e 4} \dfrac{dx}{\sqrt{e^x - 1}} = \dfrac{\pi}{6}\)",
    r"Let \(e^x - 1 = t^2\)",
    r"\(e^x\,dx = 2t\,dt\)",
    r"\(= \displaystyle\int \dfrac{2\,dt}{t^2 + 1}\)",
    r"\(= 2\tan^{-1}t\)",
    r"\(= 2\tan^{-1}(\sqrt{e^x - 1})\Big|_\alpha^{\log_e 4}\)",
    r"\(= 2\left[\tan^{-1}\sqrt{3} - \tan^{-1}\sqrt{e^\alpha - 1}\right] = \dfrac{\pi}{6}\)",
    r"\(= \dfrac{\pi}{3} - \tan^{-1}\sqrt{e^\alpha - 1} = \dfrac{\pi}{12}\)",
    r"\(\Rightarrow \tan^{-1}\sqrt{e^\alpha - 1} = \dfrac{\pi}{4}\)",
    r"\(e^\alpha = 2 \qquad e^{-\alpha} = \dfrac{1}{2}\)",
    r"\(x^2 - \left(2 + \dfrac{1}{2}\right)x + 1 = 0\)",
    r"\(2x^2 - 5x + 2 = 0\)"))

at(28)

q(77, "Relations and Functions",
  p(r"Let \(f(x) = \begin{cases} -a & \text{if } -a \le x \le 0 \\ x + a & \text{if } 0 \lt x \le a \end{cases}\)",
    r"where \(a \gt 0\) and \(g(x) = (f(|x|) - |f(x)|)/2\). Then the function \(g : [-a, a] \to [-a, a]\) is :"),
  opts("neither one-one nor onto.", "both one-one and onto.", "one-one.", "onto"),
  ["A"],
  p(r"\(y = f(x)\)",
    img(77, 28, (190, 1010, 430, 1235), "Graph of y = f(x): a horizontal segment at height -a from x = -a to x = 0, and a rising line segment from an open circle at (0, a) to a filled point at (a, 2a), with a dashed line marking the height 2a"),
    r"\(y = f|x|\)",
    img(77, 28, (190, 1255, 410, 1405), "Graph of y = f(|x|): a V shape with an open circle at (0, a), a line falling from a filled point at (-a, 2a) and a line rising to a filled point at (a, 2a), with dashed lines marking the height 2a and the points -a and a"),
    r"\(y = |f(x)|\)",
    img(77, 29, (185, 133, 405, 285), "Graph of y = |f(x)|: a horizontal segment at height a from x = -a to x = 0, then a rising line segment from (0, a) to (a, 2a), with dashed lines marking the height 2a and the points -a and a"),
    r"\(g(x) = \dfrac{f(|x|) - |f(x)|}{2}\)",
    img(77, 29, (185, 335, 420, 500), "Graph of g(x): a line falling from a filled point at (-a, a/2) to an open circle at the origin, and a horizontal segment along the x-axis from the origin to a filled point at (a, 0)")))

at(29)

q(78, "Relations and Functions",
  p(r"Let \(A = \{2, 3, 6, 8, 9, 11\}\) and \(B = \{1, 4, 5, 10, 15\}\). Let R be a relation on \(A \times B\) defined by \((a, b)\,R\,(c, d)\) if and only if \(3ad - 7bc\) is an even integer. Then the relation R is :"),
  opts("reflexive but not symmetric.", "transitive but not symmetric.", "reflexive and symmetric but not transitive.", "an equivalence relation."),
  ["C"],
  p(r"\(A = \{2, 3, 6, 8, 9, 11\}\) \(\quad (a, b)\,R\,(c, d)\)",
    r"\(B = \{1, 4, 5, 10, 15\}\) \(\quad 3ad - 7bc\)",
    r"Reflexive : \((a, b)\,R\,(a, b)\)",
    r"\(\Rightarrow 3ab - 7ba = -4ab\) always even so it is reflexive.",
    r"Symmetric : If \(3ad - 7bc\) = Even",
    r"Case-I : odd, odd",
    r"Case-II : even, even",
    r"\((c, d)\,R\,(a, b) \Rightarrow 3bc - 3ab\)",
    r"Case-I : odd, odd",
    r"Case-II : even, even",
    r"so symmetric relation",
    r"Transitive :",
    r"Set \((3, 4)\,R\,(6, 4)\) Satisfy relation",
    r"Set \((6, 4)\,R\,(3, 1)\) Satisfy relation",
    r"but \((3, 4)\,R\,(3, 1)\) does not satisfy relation",
    r"so not transitive."))

q(79, "Continuity and Differentiability",
  p(r"For \(a, b \gt 0\), let",
    r"\(f(x) = \begin{cases} \dfrac{\tan((a + 1)x) + b\tan x}{x}, & x \lt 0 \\ 3, & x = 0 \\ \dfrac{\sqrt{ax + b^2x^2} - \sqrt{ax}}{b\sqrt{a}\,x\sqrt{x}}, & x \gt 0 \end{cases}\)",
    r"be a continuous function at \(x = 0\). Then \(\dfrac{b}{a}\) is equal to :"),
  opts("5", "4", "8", "6"),
  ["D"],
  p(r"\(\displaystyle\lim_{x \to 0} f(x) = f(0) = 3\)",
    r"\(\displaystyle\lim_{x \to 0^+} \dfrac{\sqrt{ax + b^2x^2} - \sqrt{ax}}{b\sqrt{a}\,x\sqrt{x}} = 3\)",
    r"\(\displaystyle\lim_{x \to 0^+} \dfrac{ax + b^2x^2 - ax}{b\sqrt{a}\,x^{3/2}\left(\sqrt{ax + b^2x^2} + \sqrt{ax}\right)}\)",
    r"\(\displaystyle\lim_{x \to 0^+} \dfrac{b^2}{b\sqrt{a}\left(\sqrt{a + b^2x} + \sqrt{a}\right)}\)",
    r"\(\dfrac{b}{\sqrt{a} \cdot 2\sqrt{a}} \Rightarrow \dfrac{b}{2a} = 3 \Rightarrow \dfrac{b}{a} = 6\)"))

at(30)

q(80, "Binomial Theorem",
  p(r"If the term independent of x in the expansion of \(\left(\sqrt{a}\,x^2 + \dfrac{1}{2x^3}\right)^{10}\) is 105, then \(a^2\) is equal to :"),
  opts("4", "9", "6", "2"),
  ["A"],
  p(r"\(\left(\sqrt{a}\,x^2 + \dfrac{1}{2x^3}\right)^{10}\)",
    r"General term \(= {}^{10}C_r\,(\sqrt{a}\,x^2)^{10 - r}\left(\dfrac{1}{2x^3}\right)^r\)",
    r"\(20 - 2r - 3r = 0\)",
    r"\(r = 4\)",
    r"\({}^{10}C_4\,a^3 \cdot \dfrac{1}{16} = 105\)",
    r"\(a^3 = 8\)",
    r"\(a^2 = 4\)"))

q(81, "Application of Derivatives",
  p(r"Let A be the region enclosed by the parabola \(y^2 = 2x\) and the line \(x = 24\). Then the maximum area of the rectangle inscribed in the region A is ________ ."),
  [],
  {"value": 128, "tolerance": 0},
  p(img(81, 30, (205, 1015, 400, 1245), "Parabola y squared equals 2x opening to the right, cut by the vertical line x = 24; a rectangle symmetric about the x-axis is inscribed with its right side on x = 24 and its left corners on the parabola at (b squared over 2, b); the upper right corner is labelled (24, b)"),
    r"\(A = 2\left(24 - \dfrac{b^2}{2}\right)b\)",
    r"\(\dfrac{dA}{db} = 0 \Rightarrow b = 4\)",
    r"\(A = 2(24 - 8)\,4 = 128\)"))

at(31)

q(82, "Limits and Derivatives",
  p(r"If \(\alpha = \displaystyle\lim_{x \to 0^+}\left(\dfrac{e^{\sqrt{\tan x}} - e^{\sqrt{x}}}{\sqrt{\tan x} - \sqrt{x}}\right)\) and \(\beta = \displaystyle\lim_{x \to 0}(1 + \sin x)^{\frac{1}{2}\cot x}\) are the roots of the quadratic equation \(ax^2 + bx - \sqrt{e} = 0\), then \(12\log_e(a + b)\) is equal to ________ ."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\alpha = \displaystyle\lim_{x \to 0^+} e^{\sqrt{x}}\,\dfrac{\left(e^{\sqrt{\tan x} - \sqrt{x}} - 1\right)}{\sqrt{\tan x} - \sqrt{x}} = 1\)",
    r"\(\beta = \displaystyle\lim_{x \to 0}(1 + \sin x)^{\frac{1}{2}\cot x} = e^{1/2}\)",
    r"\(x^2 - (1 + \sqrt{e})x + \sqrt{e} = 0\)",
    r"\(ax^2 + bx - \sqrt{e} = 0\)",
    r"On comparing",
    r"\(a = -1,\ b = \sqrt{e} + 1\)",
    r"\(12\ln(a + b) = 12 \times \dfrac{1}{2} = 6\)"))

q(83, "Conic Sections",
  p(r"Let S be the focus of the hyperbola \(\dfrac{x^2}{3} - \dfrac{y^2}{5} = 1\), on the positive x-axis. Let C be the circle with its centre at \(A(\sqrt{6}, \sqrt{5})\) and passing through the point S. If O is the origin and SAB is a diameter of C then the square of the area of the triangle OSB is equal to ________ ."),
  [],
  {"value": 40, "tolerance": 0},
  p(img(83, 31, (195, 780, 490, 985), "Circle with centre A(root 6, root 5) passing through S(root 8, 0) on the x-axis; the diameter from S through A ends at B at the top of the circle, labelled B(2 root 8 minus root 6, 2 root 5) in the source; O is the origin on the left, with segments OS along the x-axis and OB joining O to B, and a vertical dropped from B to the x-axis with a right-angle mark"),
    r"Area \(= \dfrac{1}{2}(OS)\,h = \dfrac{1}{2}\sqrt{8} \cdot 2\sqrt{5} = \sqrt{40}\)"),
  note="The figure labels B as (2√8 − √6, 2√5); from A the midpoint of SB it should be (2√6 − √8, 2√5). Only the label is wrong; the area and the answer 40 are unaffected.")

q(84, "Three Dimensional Geometry",
  p(r"Let \(P(\alpha, \beta, \gamma)\) be the image of the point \(Q(1, 6, 4)\) in the line \(\dfrac{x}{1} = \dfrac{y - 1}{2} = \dfrac{z - 2}{3}\). Then \(2\alpha + \beta + \gamma\) is equal to ________ ."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"Foot of the perpendicular from \(Q(1, 6, 4)\) is \(A\left(\dfrac{17}{14}, \dfrac{48}{14}, \dfrac{79}{14}\right)\), the midpoint of QP; the line has direction \(\vec{b} = \hat{i} + 2\hat{j} + 3\hat{k}\)",
    r"\(A(t,\ 2t + 1,\ 3t + 2)\)",
    r"\(\overrightarrow{QA} = (t - 1)\hat{i} + (2t - 5)\hat{j} + (3t - 2)\hat{k}\)",
    r"\(\overrightarrow{QA} \cdot \vec{b} = 0\)",
    r"\((t - 1) + 2(2t - 5) + 3(3t - 2) = 0\)",
    r"\(14t = 17\)",
    r"\(\alpha = \dfrac{20}{14}\) \(\quad \beta = \dfrac{12}{14}\) \(\quad \gamma = \dfrac{102}{14}\)",
    r"\(2\alpha + \beta + \gamma = \dfrac{154}{14} = 11\)"))

at(32)

q(85, "Sequences and Series",
  p("An arithmetic progression is written in the following way",
    img(85, 32, (185, 440, 560, 548), "Triangular arrangement of an arithmetic progression, row by row: 2; 5, 8; 11, 14, 17; 20, 23, 26, 29; continuing below"),
    "The sum of all the terms of the 10th row is ______ ."),
  [],
  {"value": 1505, "tolerance": 0},
  p(r"\(2, 5, 11, 20, \ldots\)",
    r"General term \(= \dfrac{3n^2 - 3n + 4}{2}\)",
    r"\(T_{10} = \dfrac{3(100) - 3(10) + 4}{2} = 137\)",
    r"10 terms with c.d. \(= 3\)",
    r"sum \(= \dfrac{10}{2}(2(137) + 9(3)) = 1505\)"))

q(86, "Complex Numbers and Quadratic Equations",
  p(r"The number of distinct real roots of the equation \(|x + 1||x + 3| - 4|x + 2| + 5 = 0\), is ________ ."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(|x + 1||x + 3| - 4|x + 2| + 5 = 0\)",
    r"case-1",
    r"\(x \le -3\)",
    r"\((x + 1)(x + 3) + 4(x + 2) + 5 = 0\)",
    r"\(x^2 + 4x + 3 + 4x + 8 + 5 = 0\)",
    r"\(x^2 + 8x + 16 = 0\)",
    r"\((x + 4)^2 = 0\)",
    r"\(x = -4\)",
    r"case-2",
    r"\(-3 \le x \le -2\)",
    r"\(-x^2 - 4x - 3 + 4x + 8 + 5 = 0\)",
    r"\(-x^2 + 10 = 0\)",
    r"\(x = \pm\sqrt{10}\)",
    r"case-3",
    r"\(-2 \le x \le -1\)",
    r"\(-x^2 - 4x - 3 - 4x - 8 + 5 = 0\)",
    r"\(-x^2 - 8x - 6 = 0\)",
    r"\(x^2 + 8x + 6 = 0\)",
    r"\(x = \dfrac{-8 \pm 2\sqrt{10}}{2} = -4 \pm \sqrt{10}\)",
    r"case-4",
    r"\(x \ge -1\)",
    r"\(x^2 + 4x + 3 - 4x - 8 + 5 = 0\)",
    r"\(x^2 = 0\)",
    r"\(x = 0\)",
    r"No. of solution \(= 2\)"))

at(33)

q(87, "Straight Lines",
  p(r"Let a ray of light passing through the point \((3, 10)\) reflects on the line \(2x + y = 6\) and the reflected ray passes through the point \((7, 2)\). If the equation of the incident ray is \(ax + by + 1 = 0\), then \(a^2 + b^2 + 3ab\) is equal to."),
  [],
  {"value": 1, "tolerance": 0},
  p(img(87, 33, (260, 660, 615, 845), "A ray from A(3, 10) strikes the line 2x + y - 6 = 0 and reflects to B(7, 2); the incident ray is labelled ax + by + 1 = 0, and its extension beyond the line (dashed) reaches B', the image of B, directly below B"),
    r"For B' \(\quad \dfrac{x - 7}{2} = \dfrac{y - 2}{1} = -2\left(\dfrac{14 + 2 - 6}{5}\right)\)",
    r"\(\dfrac{x - 7}{2} = \dfrac{y - 2}{1} = -4\)",
    r"\(x = -1 \quad y = -2 \quad B'(-1, -2)\)",
    r"incident ray AB'",
    r"\(M_{AB'} = 3\)",
    r"\(y + 2 = 3(x + 1)\)",
    r"\(3x - y + 1 = 0\)",
    r"\(a = 3,\ b = -1\)",
    r"\(a^2 + b^2 + 3ab = 9 + 1 - 9 = 1\)"))

q(88, "Statistics",
  p(r"Let \(a, b, c \in N\) and \(a \lt b \lt c\). Let the mean, the mean deviation about the mean and the variance of the 5 observations 9, 25, a, b, c be 18, 4 and \(\dfrac{136}{5}\), respectively. Then \(2a + b - c\) is equal to ________ ."),
  [],
  {"value": 33, "tolerance": 0},
  p(r"\(a, b, c \in N \qquad a \lt b \lt c\)",
    r"\(\bar{x} = \) mean \(= \dfrac{9 + 25 + a + b + c}{5} = 18\)",
    r"\(a + b + c = 56\)",
    r"Mean deviation \(= \dfrac{\Sigma|x_i - \bar{x}|}{n} = 4\)",
    r"\(= 9 + 7 + |18 - a| + |18 - b| + |18 - c| = 20\)",
    r"\(= |18 - a| + |18 - b| + |18 - c| = 4\)",
    r"Variance \(= \dfrac{\Sigma|x_i - \bar{x}|^2}{n} = \dfrac{136}{5}\)",
    r"\(= 81 + 49 + |18 - a|^2 + |18 - b|^2 + |18 - c|^2 = 136\)",
    r"\(= (18 - a)^2 + (18 - b)^2 + (18 - c)^2 = 6\)",
    r"Possible values \((18 - a)^2 = 1,\ (18 - b)^2 = 1,\ (18 - c)^2 = 4\)",
    r"\(a \lt b \lt c\)",
    r"so \(18 - a = 1 \quad 18 - b = -1 \quad 18 - c = -2\)",
    r"\(a = 17 \quad b = 19 \quad c = 20\)",
    r"\(a + b + c = 56\)",
    r"\(2a + b - c = 34 + 19 - 20 = 33\)"))

at(34)

q(89, "Differential Equations",
  p(r"Let \(\alpha|x| = |y|e^{xy - \beta}\), \(\alpha, \beta \in N\) be the solution of the differential equation \(x\,dy - y\,dx + xy(x\,dy + y\,dx) = 0\), \(y(1) = 2\). Then \(\alpha + \beta\) is equal to ______"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(a|x| = |y|e^{yx - \beta},\ a, b \in N\)",
    r"\(x\,dy - y\,dx + xy(x\,dy + y\,dx) = 0\)",
    r"\(\dfrac{dy}{y} - \dfrac{dx}{x} + (x\,dy + y\,dx) = 0\)",
    r"\(\ln|y| - \ln|x| + xy = c\)",
    r"\(y(1) = 2\)",
    r"\(\ln|2| - 0 + 2 = c\)",
    r"\(c = 2 + \ln 2\)",
    r"\(\ln|y| - \ln|x| + xy = 2 + \ln 2\)",
    r"\(\ln|x| = \ln\left|\dfrac{y}{2}\right| - 2 + xy\)",
    r"\(|x| = \left|\dfrac{y}{2}\right|e^{xy - 2}\)",
    r"\(2|x| = |y|e^{xy - 2}\)",
    r"\(\alpha = 2 \qquad \beta = 2 \qquad \alpha + \beta = 4\)"))

q(90, "Integrals",
  p(r"If \(\displaystyle\int \dfrac{1}{\sqrt[5]{(x - 1)^4(x + 3)^6}}\,dx = A\left(\dfrac{\alpha x - 1}{\beta x + 3}\right)^B + C\), where C is the constant of integration, then the value of \(\alpha + \beta + 20AB\) is ________ ."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(\displaystyle\int \dfrac{1}{\sqrt[5]{(x - 1)^4(x + 3)^6}}\,dx = A\left(\dfrac{\alpha x - 1}{\beta x + 3}\right)^B + C\)",
    r"\(I = \displaystyle\int \dfrac{1}{(x - 1)^{4/5}(x + 3)^{6/5}}\,dx\)",
    r"\(I = \displaystyle\int \dfrac{1}{\left(\dfrac{x - 1}{x + 3}\right)^{4/5}(x + 3)^2}\,dx\)",
    r"\(\left(\dfrac{x - 1}{x + 3}\right) = t \quad \Rightarrow \quad \dfrac{4}{(x + 3)^2}\,dx = dt\)",
    r"\(I = \dfrac{1}{4}\displaystyle\int \dfrac{1}{t^{4/5}}\,dt = \dfrac{1}{4}\,\dfrac{t^{1/5}}{1/5} + c\)",
    r"\(I = \dfrac{5}{4}\left(\dfrac{x - 1}{x + 3}\right)^{1/5} + C\)",
    r"\(A = \dfrac{5}{4} \qquad \alpha = \beta = 1 \qquad B = \dfrac{1}{5}\)",
    r"\(\alpha + \beta + 20AB = 2 + 20 \times \dfrac{5}{4} \times \dfrac{1}{5} = 7\)"))

paper.save()
