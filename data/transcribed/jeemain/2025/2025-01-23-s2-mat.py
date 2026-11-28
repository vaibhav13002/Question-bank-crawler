"""23 Jan 2025 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-23-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Straight Lines",
  p(r"A rod of length eight units moves such that its ends A and B always lie on the lines \(x - y + 2 = 0\) and \(y + 2 = 0\), respectively. If the locus of the point P, that divides the rod AB internally in the ratio 2 : 1 is \(9(x^2 + \alpha y^2 + \beta xy + \gamma x + 28y) - 76 = 0\), then \(\alpha - \beta - \gamma\) is equal to :"),
  opts("22", "23", "21", "24"),
  ["B"],
  p(img(1, 2, (170, 305, 450, 530), "A(α, α+2) on x − y + 2 = 0, B(β, −2) on y + 2 = 0, and P(h, k) dividing AB in the ratio 2 : 1"),
    r"\(P(h, k) = \left(\frac{2\beta + \alpha}{3}, \frac{-4 + \alpha + 2}{3}\right)\)",
    r"\(\Rightarrow \alpha = 3k + 2 \Rightarrow \alpha + 4 = 3k + 6\) ...(i)",
    r"also \(3h - \alpha = 2\beta\)",
    r"\(\alpha - \beta = \alpha - \frac{(3h - \alpha)}{2} = \frac{3\alpha - 3h}{2} = \frac{9k - 3h + 6}{2}\) ...(ii)",
    r"Given \((\alpha - \beta)^2 + (\alpha + 4)^2 = 64\)",
    "From (i) and (ii)",
    r"\(\frac{(9y - 3x + 6)^2}{4} + (3y + 6)^2 = 64\)",
    r"\(9\left\lbrace (x - 3y - 2)^2 + 4(y + 2)^2 \right\rbrace = 256\)",
    r"\(9(x^2 + 13y^2 - 6xy - 4x + 28y) - 76 = 0\)",
    r"\(\alpha - \beta - \gamma = 13 + 6 + 4 = 23\)."))

q(2, "Integrals",
  p(r"If \(I = \int_0^{\pi/2} \frac{\sin^{3/2} x}{\sin^{3/2} x + \cos^{3/2} x}\,dx\), then \(\int_0^{2I} \frac{x \sin x \cos x}{\sin^4 x + \cos^4 x}\,dx\) equals:"),
  opts(r"\(\frac{\pi^2}{16}\)", r"\(\frac{\pi^2}{4}\)", r"\(\frac{\pi^2}{8}\)", r"\(\frac{\pi^2}{12}\)"),
  ["A"],
  p(r"\(I = \int_0^{\pi/2} \frac{\sin^{3/2} x}{\sin^{3/2} x + \cos^{3/2} x}\,dx\) .........(1)",
    r"\(I = \int_0^{\pi/2} \frac{\cos^{3/2} x}{\cos^{3/2} x + \sin^{3/2} x}\,dx\) .........(2)",
    r"(1) + (2) \(\Rightarrow 2I = \frac{\pi}{2}\)",
    r"\(\alpha = \int_0^{\pi/2} \frac{x \sin x \cos x}{\sin^4 x + \cos^4 x}\,dx\) (Put \(\tan^2 x = t\); \(dt = 2\tan x \sec^2 x\,dx\))",
    r"\(\alpha = \frac{\pi}{2}\int_0^{\pi/2} \frac{\sin x \cos x}{\sin^4 x + \cos^4 x}\,dx - \alpha\)",
    r"\(2\alpha = \frac{\pi}{2}\int_0^{\pi/2} \frac{\tan x \sec^2 x}{(\tan^2 x)^2 + 1}\,dx = \frac{\pi}{4}\int_0^{\infty} \frac{dt}{1 + t^2} = \frac{\pi}{4}\left\lbrace \frac{\pi}{2} - 0 \right\rbrace\)",
    r"\(\alpha = \frac{\pi^2}{16}\)"),
  note="Option 1 is printed as π/16; the solution's value is π²/16 and the other options are all multiples of π², so it is typed as π²/16.")

at(3)

q(3, "Application of Integrals",
  p(r"If the area of the region \(\left\lbrace (x, y) : -1 \le x \le 1, 0 \le y \le a + e^{|x|} - e^{-x}, a > 0 \right\rbrace\) is \(\frac{e^2 + 8e + 1}{e}\), then the value of a is :"),
  opts("7", "5", "8", "6"),
  ["B"],
  p(img(3, 3, (170, 485, 362, 672), "region under y = a for −1 ≤ x ≤ 0 and under the rising curve y = a + e^x − e^(−x) for 0 ≤ x ≤ 1, shaded"),
    r"\(y = \begin{cases} a + e^x - e^{-x} & x > 0 \\ a + e^{-x} - e^{-x} & x \lt 0 \end{cases}\)",
    r"\(\Rightarrow y' = e^x + e^{-x}\), So, \(y \uparrow\)",
    r"\(A = a + \int_0^1 (a + e^x - e^{-x})\,dx = a + \left[ax + e^x + e^{-x}\right]_0^1\)",
    r"\(= a + \left\lbrace a + e + e^{-1} - 2 \right\rbrace = 2a + e + \frac{1}{e} - 2 = e + 8 + \frac{1}{e}\)",
    r"\(\Rightarrow 2a - 2 = 8 \Rightarrow a = 5\)."))

q(4, "Integrals",
  p(r"Let \(\int x^3 \sin x\,dx = g(x) + C\), where C is the constant of integration. If \(8\left(g\left(\frac{\pi}{2}\right) + g'\left(\frac{\pi}{2}\right)\right) = \alpha\pi^3 + \beta\pi^2 + \gamma\), \(\alpha, \beta, \gamma \in \mathbb{Z}\), then \(\alpha + \beta - \gamma\) equals :"),
  opts("55", "47", "62", "48"),
  ["A"],
  p(r"\(I = -x^3 \cos x + 3\int x^2 \cos x\,dx = -x^3 \cos x + 3\left\lbrace x^2 \sin x - \int 2x \sin x\,dx \right\rbrace\)",
    r"\(= -x^3 \cos x + 3x^2 \sin x - 6\left\lbrace -x \cos x + \int \cos x\,dx \right\rbrace\)",
    r"\(= \underbrace{-x^3 \cos x + 3x^2 \sin x + 6x \cos x - 6 \sin x}_{g(x)} + C\)",
    r"\(g\left(\frac{\pi}{2}\right) = \frac{3\pi^2}{4} - 6\). Also \(x^3 \sin x = g'(x) \Rightarrow g'\left(\frac{\pi}{2}\right) = \frac{\pi^3}{8}\)",
    r"\(8\left(g\left(\frac{\pi}{2}\right) + g'\left(\frac{\pi}{2}\right)\right) = 8\left(\frac{3\pi^2}{4} - 6 + \frac{\pi^3}{8}\right) = \pi^3 + 6\pi^2 - 48\)",
    r"So, \(\alpha + \beta - \gamma = 1 + 6 + 48 = 55\)."))

at(4)

q(5, "Trigonometric Functions",
  p(r"Let the range of the function \(f(x) = 6 + 16\cos x \cdot \cos\left(\frac{\pi}{3} - x\right) \cdot \cos\left(\frac{\pi}{3} + x\right) \cdot \sin 3x \cdot \cos 6x\), \(x \in \mathbb{R}\) be \([\alpha, \beta]\). Then the distance of the point \((\alpha, \beta)\) from the line \(3x + 4y + 12 = 0\) is :"),
  opts("9", "11", "10", "8"),
  ["B"],
  p(r"\(f(x) = 6 + 4\cos 3x \cdot \sin 3x \cdot \cos 6x\)",
    r"\(= 6 + \sin 12x\)",
    "Range: [5, 7]",
    r"Perpendicular distance \(= \frac{|15 + 28 + 12|}{5} = 11\)."))

q(6, "Three Dimensional Geometry",
  p(r"If the square of the shortest distance between the lines \(\frac{x - 2}{1} = \frac{y - 1}{2} = \frac{z + 3}{-3}\) and \(\frac{x + 1}{2} = \frac{y + 3}{4} = \frac{z + 5}{-5}\) is \(\frac{m}{n}\), where m, n are co-prime numbers, then m + n is equal to :"),
  opts("6", "14", "21", "9"),
  ["D"],
  p(r"\(A(2, 1, -3)\), \(B(-1, -3, -5)\)",
    r"\(\vec{p} \times \vec{q} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & -3 \\ 2 & 4 & -5 \end{vmatrix} = \hat{i}(-10 + 12) - \hat{j}(-5 + 6) + \hat{k}(0) = 2\hat{i} - \hat{j}\)",
    r"\(\overrightarrow{AB} = -3\hat{i} - 4\hat{j} - 2\hat{k}\)",
    r"S.D. \(= \left|\overrightarrow{AB} \cdot \frac{\vec{p} \times \vec{q}}{|\vec{p} \times \vec{q}|}\right|\)",
    r"\(d = \frac{|-6 + 4|}{\sqrt{5}}\)",
    r"\(d^2 = \frac{4}{5} = \frac{m}{n} \Rightarrow m + n = 9\)."))

q(7, "Application of Derivatives",
  p(r"A spherical chocolate ball has a layer of ice-cream of uniform thickness around it. When the thickness of the ice-cream layer is 1 cm, the ice-cream melts at the rate of 81 cm\(^3\)/min and the thickness of the ice-cream layer decreases at the rate of \(\frac{1}{4\pi}\) cm/min. The surface area (in cm\(^2\)) of the chocolate ball (without the ice-cream layer) is :"),
  opts(r"\(256\pi\)", r"\(128\pi\)", r"\(225\pi\)", r"\(196\pi\)"),
  ["A"],
  p(img(7, 5, (170, 125, 322, 268), "chocolate ball inside a concentric ice-cream layer of thickness 1, outer radius r"),
    r"\(\frac{dv}{dt} = -81\) cm\(^3\)/min",
    r"\(\frac{dr}{dt} = \frac{-1}{4\pi}\) cm/min",
    r"\(v = \frac{4}{3}\pi r^3\)",
    r"\(\frac{dv}{dt} = 4\pi r^2 \frac{dr}{dt}\)",
    r"\(81 = 4\pi r^2 \cdot \frac{1}{4\pi}\)",
    r"\(r = 9\).",
    "Surface area of chocolate ball",
    r"\(= 4\pi(r - 1)^2 = 4\pi(9 - 1)^2 = 64 \times 4\pi = 256\pi\)."))

at(5)

q(8, "Three Dimensional Geometry",
  p(r"The distance of the line \(\frac{x - 2}{2} = \frac{y - 6}{3} = \frac{z - 3}{4}\) from the point \((1, 4, 0)\) along the line \(\frac{x}{1} = \frac{y - 2}{2} = \frac{z + 3}{3}\) is :"),
  opts(r"\(\sqrt{14}\)", r"\(\sqrt{13}\)", r"\(\sqrt{15}\)", r"\(\sqrt{17}\)"),
  ["A"],
  p(img(8, 5, (170, 840, 572, 998), "line through P(1, 4, 0) with direction (1, 2, 3) meeting the given line at Q(λ, 2 + 2λ, −3 + 3λ)"),
    r"Q lies on \(\frac{x - 2}{2} = \frac{y - 6}{3} = \frac{z - 3}{4}\)",
    r"\(\Rightarrow \frac{\lambda - 2}{2} = \frac{2\lambda - 4}{3} = \frac{3\lambda - 6}{4}\)",
    r"\(\Rightarrow 3\lambda - 6 = 4\lambda - 8 \Rightarrow \lambda = 2\)",
    "So, Q(2, 6, 3)",
    r"\(PQ = \sqrt{1 + 4 + 9} = \sqrt{14}\)."))

at(6)

q(9, "Vector Algebra",
  p(r"Let the point A divide the line segment joining the points \(P(-1, -1, 2)\) and \(Q(5, 5, 10)\) internally in the ratio r : 1 (r > 0). If O is the origin and \((\overrightarrow{OQ} \cdot \overrightarrow{OA}) - \frac{1}{5}\left|\overrightarrow{OP} \times \overrightarrow{OA}\right|^2 = 10\), then the value of r is :"),
  opts("7", "3", r"\(\sqrt{7}\)", "14"),
  ["A"],
  p(img(9, 6, (170, 290, 490, 370), "A dividing PQ in the ratio r : 1, with P(−1, −1, 2) and Q(5, 5, 10)"),
    r"\(\overrightarrow{OA} = \frac{r\overrightarrow{OQ} + \overrightarrow{OP}}{r + 1}\)",
    r"\(\overrightarrow{OP} \times \overrightarrow{OA} = r\frac{\overrightarrow{OP} \times \overrightarrow{OQ}}{r + 1}\)",
    r"\(\overrightarrow{PA} = \frac{r}{r + 1}\overrightarrow{PQ}\)",
    r"\(\overrightarrow{PQ} = 6\hat{i} + 6\hat{j} + 8\hat{k}\)",
    r"\(\overrightarrow{OQ} = 5\hat{i} + 5\hat{j} + 10\hat{k}\)",
    r"\(\left|\overrightarrow{OP} \times \overrightarrow{OQ}\right|^2 = |\overrightarrow{OP}|^2|\overrightarrow{OQ}|^2 - (\overrightarrow{OP} \cdot \overrightarrow{OQ})^2 = 6 \times 150 - 100 = 800\)",
    r"\(\overrightarrow{OP} \cdot \overrightarrow{OQ} = 10\)",
    r"\(\overrightarrow{OQ} \cdot \overrightarrow{OA} - \frac{1}{5}|\overrightarrow{OP} \times \overrightarrow{OA}|^2 = \overrightarrow{OP} \cdot \overrightarrow{OQ}\)",
    r"\(\overrightarrow{OQ} \cdot (\overrightarrow{OA} - \overrightarrow{OP}) = \frac{1}{5}|\overrightarrow{OP} \times \overrightarrow{OA}|^2\)",
    r"\(5\,\overrightarrow{OQ} \cdot \overrightarrow{PA} = |\overrightarrow{OP} \times \overrightarrow{OA}|^2\)",
    r"\(5\,\overrightarrow{OQ} \cdot \frac{r}{r + 1}\overrightarrow{PQ} = \frac{r^2}{(r + 1)^2}|\overrightarrow{OP} \times \overrightarrow{OQ}|^2\)",
    r"\(5(30 + 30 + 80) = \frac{r}{r + 1} \times 800\)",
    r"\(5 \times 140 = \frac{r}{r + 1} \times 800\)",
    r"\(7 = \frac{r}{r + 1} \times 8\)",
    r"\(\Rightarrow r = 7\)."))

at(7)

q(10, "Complex Numbers and Quadratic Equations",
  p(r"The number of complex numbers z, satisfying \(|z| = 1\) and \(\left|\frac{z}{\bar{z}} + \frac{\bar{z}}{z}\right| = 1\), is :"),
  opts("4", "10", "8", "6"),
  ["C"],
  p(r"\(|z| = 1 \Rightarrow z\bar{z} = 1\)",
    r"\(\left|\frac{z}{\bar{z}} + \frac{\bar{z}}{z}\right| = 1 \Rightarrow |z^2 + \bar{z}^2| = 1\). Let \(z = x + iy\)",
    r"\(\Rightarrow |x^2 - y^2 + 2ixy + x^2 - y^2 - 2ixy| = 1\)",
    r"\(\Rightarrow 2|x^2 - y^2| = 1\)",
    r"\(x^2 - y^2 = \pm\frac{1}{2}\) & \(x^2 + y^2 = 1\)",
    r"<strong>Case-I:</strong> \(x^2 - y^2 = \frac{1}{2}\), \(x^2 + y^2 = 1\)",
    r"\(2x^2 = \frac{3}{2}\) & \(2y^2 = \frac{1}{2}\)",
    r"\(x = \pm\frac{\sqrt{3}}{2}\), \(y = \pm\frac{1}{2} \Rightarrow\) 4 solutions",
    r"<strong>Case-II:</strong> \(x^2 - y^2 = -\frac{1}{2}\), \(x^2 + y^2 = 1\)",
    r"\(2x^2 = \frac{1}{2}\) & \(2y^2 = \frac{3}{2}\)",
    r"\(x = \pm\frac{1}{2}\), \(y = \pm\frac{\sqrt{3}}{2}\) 4 solutions",
    "Ans. 8"))

q(11, "Probability",
  p("A board has 16 squares as shown in the figure :",
    img(11, 7, (170, 915, 358, 1085), "4 × 4 board of 16 squares"),
    "Out of these 16 squares, two squares are chosen at random. The probability that they have no side in common is :"),
  opts(r"\(\frac{3}{5}\)", r"\(\frac{23}{30}\)", r"\(\frac{4}{5}\)", r"\(\frac{7}{10}\)"),
  ["C"],
  p(r"Probability that side is common \(= \frac{12 + 12}{{}^{16}C_2} = \frac{24 \times 2}{16 \times 15} = \frac{6 \times 2}{24 \times 15} = \frac{1}{5}\)",
    r"Probability that no side common \(= 1 - \frac{1}{5} = \frac{4}{5}\)."))

at(8)

q(12, "Binomial Theorem",
  p(r"If in the expansion of \((1 + x)^p(1 - x)^q\), the coefficients of x and \(x^2\) are 1 and \(-2\), respectively, then \(p^2 + q^2\) is equal to"),
  opts("13", "8", "20", "18"),
  ["A"],
  p(r"\(\left\lbrace 1 + px + \frac{p(p - 1)}{2}x^2 + \ldots \right\rbrace \left\lbrace 1 - qx + \frac{q(q - 1)}{2}x^2 - \ldots \right\rbrace\)",
    r"Coefficient of \(x = p - q = 1\) ......(1)",
    r"Coefficient of \(x^2 = \frac{p(p - 1)}{2} - pq + \frac{q(q - 1)}{2} = -2\) ......(2)",
    r"(2) \(\Rightarrow p^2 + q^2 - 2pq - (p + q) = -4\)",
    r"\((p - q)^2 - (p + q) = -4\)",
    r"\(p + q = 5\) ......(3)",
    "From (1) & (3)",
    r"\(p = 3\), \(q = 2\)",
    r"\(p^2 + q^2 = 9 + 4 = 13\)."))

q(13, "Conic Sections",
  p(r"The length of the chord of the ellipse \(\frac{x^2}{4} + \frac{y^2}{2} = 1\), whose mid-point is \(\left(1, \frac{1}{2}\right)\), is :"),
  opts(r"\(\frac{1}{3}\sqrt{5}\)", r"\(\frac{2}{3}\sqrt{15}\)", r"\(\frac{5}{3}\sqrt{15}\)", r"\(\sqrt{15}\)"),
  ["B"],
  p(r"\(x^2 + 2y^2 = 4\)",
    r"\(T = S_1 \Rightarrow x \cdot 1 + 2y \cdot \frac{1}{2} = 1 + 2 \times \frac{1}{4} \Rightarrow x + y = \frac{3}{2}\)",
    r"\(x_1 + y_1 = \frac{3}{2}\), \(x_2 + y_2 = \frac{3}{2}\)",
    r"\(\Rightarrow x_1 - x_2 + (y_1 - y_2) = 0\)",
    r"\(y_1 - y_2 = -(x_1 - x_2)\)",
    r"\(x^2 + 2\left(\frac{3}{2} - x\right)^2 = 4 \Rightarrow 2x^2 + (3 - 2x)^2 - 8 = 0\)",
    r"\(\Rightarrow 6x^2 - 12x + 1 = 0\)",
    r"\(PQ = \sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2} = \sqrt{2}\sqrt{(x_1 - x_2)^2} = \sqrt{2}\sqrt{(x_1 + x_2)^2 - 4x_1x_2}\)",
    r"\(= \sqrt{2}\sqrt{4 - 4 \times \frac{1}{6}} = \sqrt{2} \cdot 2 \cdot \frac{\sqrt{5}}{\sqrt{3} \cdot \sqrt{2}} = \frac{2}{3}\sqrt{15}\)."))

at(9)

q(14, "Sets",
  p(r"Let \(A = \left\lbrace (x, y) \in \mathbb{R} \times \mathbb{R} : |x + y| \ge 3 \right\rbrace\) and \(B = \left\lbrace (x, y) \in \mathbb{R} \times \mathbb{R} : |x| + |y| \le 3 \right\rbrace\). If \(C = \left\lbrace (x, y) \in A \cap B : x = 0 \text{ or } y = 0 \right\rbrace\), then \(\sum_{(x, y) \in C} |x + y|\) is :"),
  opts("15", "24", "18", "12"),
  ["D"],
  p(r"<strong>Case-I:</strong> If \(x = 0\), \(|y| \ge 3\) & \(|y| \le 3 \Rightarrow y = \pm 3\)",
    r"\((x, y) = (0, 3), (0, -3) \Rightarrow \Sigma|x + y| = 6\)",
    r"<strong>Case-II:</strong> If \(y = 0\), \(|x| \ge 3\) & \(|x| \le 3 \Rightarrow x = \pm 3\)",
    r"\((x, y) = (3, 0), (-3, 0) \Rightarrow \Sigma|x + y| = 6\)",
    r"So, \(\sum_{(x, y) \in C} |x + y| = 6 + 6 = 12\)."))

q(15, "Conic Sections",
  p(r"Let the shortest distance from \((a, 0)\), \(a > 0\), to the parabola \(y^2 = 4x\) be 4. Then the equation of the circle passing through the point \((a, 0)\) and the focus of the parabola and having its centre on the axis of the parabola is :"),
  opts(r"\(x^2 + y^2 - 6x + 5 = 0\)", r"\(x^2 + y^2 - 8x + 7 = 0\)", r"\(x^2 + y^2 - 10x + 9 = 0\)", r"\(x^2 + y^2 - 4x + 3 = 0\)"),
  ["A"],
  p(img(15, 9, (170, 690, 410, 902), "parabola y² = 4x with focus S(1, 0), point A(a, 0) and the foot of the normal P(t², 2t)"),
    "Normal at 'P'",
    r"\(y = -tx + 2t + t^3\)",
    r"\(0 = -ta + 2t + t^3\)",
    r"\(t^2 = a - 2\)",
    r"\(AP = \sqrt{(t^2 - a)^2 + 4t^2} = 4\)",
    r"\(4 + 4(a - 2) = 16\)",
    r"\(a = 5\)",
    "So, SA is diameter",
    r"\((x - 1)(x - 5) + (y - 0)(y - 0) = 0\)",
    r"\(x^2 + y^2 - 6x + 5 = 0\)."))

q(16, "Differential Equations",
  p(r"Let \(x = x(y)\) be the solution of the differential equation \(y = \left(x - y\frac{dx}{dy}\right)\sin\left(\frac{x}{y}\right)\), \(y > 0\) and \(x(1) = \frac{\pi}{2}\). Then \(\cos(x(2))\) is equal to :"),
  opts(r"\(1 - 2(\log_e 2)^2\)", r"\(1 - 2(\log_e 2)\)", r"\(2(\log_e 2) - 1\)", r"\(2(\log_e 2)^2 - 1\)"),
  ["D"],
  p(r"\(1 = \left(\frac{x}{y} - \frac{dx}{dy}\right)\sin\left(\frac{x}{y}\right)\)",
    r"Let \(x = ty\)",
    r"So, \(1 = \left\lbrace t - \left(t + y\frac{dt}{dy}\right) \right\rbrace \sin t\)",
    r"\(-1 = y \sin t \frac{dt}{dy} \Rightarrow \int -\frac{1}{y}\,dy = \int \sin t\,dt\)",
    r"\(-\ln y = -\cos t - c \Rightarrow y = e^c \cdot e^{\cos(x/y)}\)",
    r"\(x(1) = \frac{\pi}{2} \Rightarrow 1 = e^c \cdot e^{\cos(\pi/2)} \Rightarrow e^c = 1\)",
    r"So, \(y = e^{\cos(x/y)}\)",
    r"\(\ln y = \cos\left(\frac{x}{y}\right)\)",
    r"\(\Rightarrow \frac{x}{y} = \cos^{-1}(\ln y) \Rightarrow x = y\cos^{-1}(\ln y)\)",
    r"\(\cos x = \cos(y\cos^{-1}(\ln y))\)",
    r"\(\cos(x(2)) = \cos(2\cos^{-1}\ln 2) = 2(\ln 2)^2 - 1\)."))

at(10)

q(17, "Determinants",
  p("The system of equations",
    r"\(x + y + z = 6,\)", r"\(x + 2y + 5z = 9,\)", r"\(x + 5y + \lambda z = \mu,\)",
    "has no solution if"),
  opts(r"\(\lambda = 17, \mu = 18\)", r"\(\lambda = 17, \mu \ne 18\)", r"\(\lambda = 15, \mu \ne 17\)", r"\(\lambda \ne 17, \mu \ne 18\)"),
  ["B"],
  p(r"\(D = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 5 \\ 1 & 5 & \lambda \end{vmatrix} = \begin{vmatrix} 1 & 0 & 0 \\ 1 & 1 & 4 \\ 1 & 4 & \lambda - 1 \end{vmatrix} = \lambda - 17 = 0 \Rightarrow \lambda = 17\)",
    r"\(D_x = \begin{vmatrix} 6 & 1 & 1 \\ 9 & 2 & 5 \\ \mu & 5 & 17 \end{vmatrix} = \begin{vmatrix} 0 & 1 & 0 \\ -3 & 2 & 3 \\ \mu - 30 & 5 & 12 \end{vmatrix} = (-1)(3)\left\lbrace -12 - \mu + 30 \right\rbrace = 3(\mu - 18)\)",
    r"\(D_y = \begin{vmatrix} 1 & 6 & 1 \\ 1 & 9 & 5 \\ 1 & \mu & 17 \end{vmatrix} = \begin{vmatrix} 1 & 6 & 1 \\ 0 & 3 & 4 \\ 0 & \mu - 9 & 12 \end{vmatrix} = 4\left\lbrace 9 - \mu + 9 \right\rbrace = -4(\mu - 18)\)",
    r"\(D_z = \begin{vmatrix} 1 & 1 & 6 \\ 1 & 2 & 9 \\ 1 & 5 & \mu \end{vmatrix} = \begin{vmatrix} 1 & 1 & 6 \\ 0 & 1 & 3 \\ 0 & 3 & \mu - 9 \end{vmatrix} = \mu - 9 - 9 = (\mu - 18)\)",
    r"So, \(\mu - 18 \ne 0 \Rightarrow \mu \ne 18\)",
    r"i.e. \(\lambda = 17\) & \(\mu \ne 18\)",
    r"If \(\lambda = 17\) & \(\mu = 18\) then system will have infinitely many solutions."))

at(11)

q(18, "Matrices",
  p(r"Let \(A = [a_{ij}]\) be \(3 \times 3\) matrix such that \(A\begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}\), \(A\begin{bmatrix} 4 \\ 1 \\ 3 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}\) and \(A\begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}\), then \(a_{23}\) equals :"),
  opts("1", "2", "−1", "0"),
  ["C"],
  p(r"\(A\begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}\) ......(1)",
    r"\(A\begin{bmatrix} 4 \\ 1 \\ 3 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}\) ......(2)",
    r"\(A\begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}\) ......(3)",
    r"Let (1) + (2) \(\Rightarrow A\begin{bmatrix} 4 \\ 2 \\ 3 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix}\) ......(4)",
    r"Now, (4) \(-\) 2(3) \(\Rightarrow A\begin{bmatrix} 0 \\ 0 \\ -1 \end{bmatrix} = \begin{bmatrix} -2 \\ 1 \\ 1 \end{bmatrix}\)",
    r"\(\begin{bmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{bmatrix}\begin{bmatrix} 0 \\ 0 \\ -1 \end{bmatrix} = \begin{bmatrix} -2 \\ 1 \\ 1 \end{bmatrix}\)",
    r"\(\Rightarrow -a_{13} = -2\), \(-a_{23} = 1\), \(-a_{33} = 1\)",
    r"So, \(a_{23} = -1\)."))

q(19, "Relations and Functions",
  p(r"Let \(X = \mathbb{R} \times \mathbb{R}\). Define a relation R on X as :",
    r"\((a_1, b_1)\,R\,(a_2, b_2) \Leftrightarrow b_1 = b_2\)",
    "<strong>Statement-1:</strong> R is an equivalence relation.",
    r"<strong>Statement-2:</strong> For some \((a, b) \in X\), the set \(S = \left\lbrace (x, y) \in X : (x, y)\,R\,(a, b) \right\rbrace\) represents a line parallel to \(y = x\)",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement-I and Statement-II are false", "Statement-I is false but Statement-II is true",
       "Both Statement-I and Statement-II are true", "Statement-I is true but Statement-II is false"),
  ["D"],
  p("<strong>Statement-I:</strong>",
    r"Ref. : \((a_1, b_1)\,R\,(a_1, b_1) \in R\ \forall\ (a_1, b_1) \in X \Rightarrow b_1 = b_1\). So, ref.",
    r"Sym. : iff \((a_1, b_1)\,R\,(a_2, b_2) \Rightarrow (a_2, b_2)\,R\,(a_1, b_1)\); \(b_1 = b_2 \Rightarrow b_2 = b_1\). So, sym.",
    r"Trans. : iff \((a_1, b_1)\,R\,(a_2, b_2)\) & \((a_2, b_2)\,R\,(a_3, b_3) \Rightarrow (a_1, b_1)\,R\,(a_3, b_3)\); \(b_1 = b_2\) & \(b_2 = b_3 \Rightarrow b_1 = b_3\). So, trans.",
    r"Hence, equivalence \(\Rightarrow\) St. \(-\) 1 is true.",
    r"<strong>Statement-II:</strong> \(S = \left\lbrace (x, y) \in X : (x, y)\,R\,(a, b) \right\rbrace\)",
    r"\(\Rightarrow y = b\) which is line parallel to y-axis not parallel to \(y = x\). So, statement-II is false."),
  note="The working calls y = b a line parallel to the y-axis; it is parallel to the x-axis. Either way it is not parallel to y = x, so the answer is unchanged.")

at(12)

q(20, "Limits and Derivatives",
  p(r"\(\lim_{x \to \infty} \frac{(2x^2 - 3x + 5)(3x - 1)^{x/2}}{(3x^2 + 5x + 4)\sqrt{(3x + 2)^x}}\) is equal to :"),
  opts(r"\(\frac{2}{\sqrt{3e}}\)", r"\(\frac{2e}{\sqrt{3}}\)", r"\(\frac{2e}{3}\)", r"\(\frac{2}{3\sqrt{e}}\)"),
  ["D"],
  p(r"\(\lim_{x \to \infty} \frac{2}{3} \times \left\lbrace \frac{3x - 1}{3x + 2} \right\rbrace^{x/2}\)",
    r"\(\lim_{x \to \infty} \frac{2}{3} e^{\left\lbrace \frac{3x - 1}{3x + 2} - 1 \right\rbrace \cdot \frac{x}{2}}\)",
    r"\(\lim_{x \to \infty} \frac{2}{3} e^{-\frac{3x}{2(3x + 2)}} = \frac{2}{3} \cdot e^{-\frac{3}{2 \times 3}}\)",
    r"\(= \frac{2}{3} \times \frac{1}{\sqrt{e}}\)."))

q(21, "Permutations and Combinations",
  p("The number of ways, 5 boys and 4 girls can sit in a row so that either all the boys sit together or no two boys sit together, is ______"),
  [], {"value": 17280, "tolerance": 0},
  p("All boys sit together + no two boys sit together",
    r"\(= 5! \times 5! + 4!\,{}^5C_5 \cdot 5!\)",
    r"\(= 5!(5! + 4!) = 5!\,4!(5 + 1)\)",
    r"\(= 6!\,4! = 17280\)."))

q(22, "Statistics",
  p(r"The variance of the numbers 8, 21, 34, 47, ......, 320 is ______"),
  [], {"value": 8788, "tolerance": 0},
  p(r"\(8, 8 + 13, 8 + 2 \times 13, \ldots, 8 + 24 \times 13\)",
    r"\(\sigma^2\) of \(1, 2, 3, \ldots, n\) is \(\frac{n^2 - 1}{12}\)",
    r"\(\sigma^2\) of \(1, 2, 3, \ldots, 25\) is 52",
    r"\(\sigma^2\) of \(0, 1, 2, \ldots, 24\) is 52",
    r"\(\sigma^2\) of \(0, 1 \times 13, 2 \times 13, \ldots, 24 \times 13\) is \(13^2 \times 52\)",
    r"\(\sigma^2\) of \(8, 8 + 13, 8 + 2 \times 13, \ldots, 8 + 24 \times 13\) is \(169 \times 52 = 8788\)."))

at(13)

q(23, "Conic Sections",
  p(r"The focus of the parabola \(y^2 = 4x + 16\) is the centre of the circle C of radius 5. If the values of \(\lambda\), for which C passes through the point of intersection of the lines \(3x - y = 0\) and \(x + \lambda y = 4\), are \(\lambda_1\) and \(\lambda_2\), \(\lambda_1 \lt \lambda_2\), then \(12\lambda_1 + 29\lambda_2\) is equal to ______"),
  [], {"value": 15, "tolerance": 0},
  p(r"\(y^2 = 4(x + 4) \Rightarrow\) focus \(S(-3, 0)\)",
    r"\(3x - y = 0\) & \(x + \lambda y = 4\)",
    r"\(\Rightarrow x + 3\lambda x = 4\)",
    r"\(\Rightarrow P\left(\frac{4}{3\lambda + 1}, \frac{12}{3\lambda + 1}\right)\)",
    r"Now, \(SP = 5 \Rightarrow \left\lbrace \frac{4}{3\lambda + 1} + 3 \right\rbrace^2 + \left(\frac{12}{3\lambda + 1}\right)^2 = 25 \Rightarrow \lambda = 1, -\frac{7}{6}\)",
    r"So \(\lambda_1 = -\frac{7}{6}\), \(\lambda_2 = 1\)",
    r"\(\Rightarrow 12\lambda_1 + 29\lambda_2 = -14 + 29 = 15\)."))

q(24, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta\) be the roots of the equation \(x^2 - ax - b = 0\) with \(\text{Im}(\alpha) \lt \text{Im}(\beta)\). Let \(P_n = \alpha^n - \beta^n\). If \(P_3 = -5\sqrt{7}\,i\), \(P_4 = -3\sqrt{7}\,i\), \(P_5 = 11\sqrt{7}\,i\) and \(P_6 = 45\sqrt{7}\,i\), then \(|\alpha^4 + \beta^4|\) is equal to ______"),
  [], {"value": 31, "tolerance": 0},
  p(r"\(P_{n+2} = aP_{n+1} + bP_n\)",
    r"\(n = 3 \Rightarrow P_5 = aP_4 + bP_3 \Rightarrow 11 = -3a - 5b\)",
    r"\(n = 4 \Rightarrow P_6 = aP_5 + bP_4 \Rightarrow 45 = 11a - 3b\)",
    r"\(\Rightarrow a = 3\), \(b = -4\)",
    r"Now \(x^2 - 3x + 4 = 0\)",
    r"So \(\alpha^2 + \beta^2 = 9 - 8 = 1\)",
    r"\(|\alpha^4 + \beta^4| = |(\alpha^2 + \beta^2)^2 - 2\alpha^2\beta^2| = |1 - 2 \times 16| = 31\)."))

q(25, "Sequences and Series",
  p(r"The roots of the quadratic equation \(3x^2 - px + q = 0\) are \(10^{th}\) and \(11^{th}\) terms of an arithmetic progression with common difference \(\frac{3}{2}\). If the sum of the first 11 terms of this arithmetic progression is 88, then \(q - 2p\) is equal to ______"),
  [], {"value": 474, "tolerance": 0},
  p(r"\((a + 9d) + (a + 10d) = p/3\) .......(1)",
    r"\((a + 9d)(a + 10d) = q/3\) .......(2)",
    r"\(S_{11} = \frac{11}{2}[2a + 10d] = 88\) .......(3)",
    r"\(\Rightarrow a + 5d = 8 \Rightarrow a = 8 - \frac{15}{2} = \frac{1}{2}\)",
    r"Now (1) \(\Rightarrow p = 3\left\lbrace 2a + 19d \right\rbrace = 3\left(1 + \frac{19 \times 3}{2}\right) = 3\left(\frac{59}{2}\right)\)",
    r"(2) \(\Rightarrow q = 3\left(\frac{1}{2} + \frac{27}{2}\right)\left(\frac{1}{2} + \frac{30}{2}\right) = 3 \times 14 \times \frac{31}{2} = 3 \times 7 \times 31\)",
    r"So \(q - 2p = 3 \times 7 \times 31 - 3 \times 59 = 3(217 - 59) = 3 \times 158 = 474\)."))


paper.save()
