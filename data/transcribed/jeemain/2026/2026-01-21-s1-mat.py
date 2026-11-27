"""21 Jan 2026 Shift 1, Maths (Q1-Q25), from Career Point's whole-paper PDF (Maths on pages 1-13)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-21-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Inverse Trigonometric Functions",
  p(r"If the domain of the function \(f(x) = \cos^{-1}\left(\frac{2x - 5}{11 - 3x}\right) + \sin^{-1}\left(2x^2 - 3x + 1\right)\) is the interval \([\alpha, \beta]\), then \(\alpha + 2\beta\) is equal to :"),
  opts("1", "3", "5", "2"),
  ["B"],
  p(r"\(f(x) = \cos^{-1}\left(\frac{2x - 5}{11 - 3x}\right) + \sin^{-1}\left(2x^2 - 3x + 1\right)\)",
    r"\(-1 \le \frac{2x - 5}{11 - 3x} \le 1\)",
    r"\(-1 \le 2x^2 - 3x + 1 \le 1\)",
    r"\(2x^2 - 3x + 2 \ge 0,\ 2x^2 - 3x \le 0\)",
    r"\(x \in \left[0, \frac{3}{2}\right]\) ......(i)",
    r"\(\frac{2x - 5}{11 - 3x} + 1 \ge 0 \Rightarrow \frac{2x - 5 + 11 - 3x}{11 - 3x} \ge 0 \Rightarrow \frac{6 - x}{11 - 3x} \ge 0\)",
    r"\(x \in \left(-\infty, \frac{11}{3}\right) \cup [6, \infty)\)",
    r"\(\frac{2x - 5}{11 - 3x} - 1 \le 0 \Rightarrow \frac{5x - 16}{11 - 3x} \le 0\)",
    r"\(x \in \left(-\infty, \frac{16}{5}\right] \cup \left(\frac{11}{3}, \infty\right)\)",
    "intersection",
    r"\(x \in \left(-\infty, \frac{16}{5}\right] \cup [6, \infty)\) ......(ii)",
    r"Intersection of (i) &amp; (ii) \(x \in \left[0, \frac{3}{2}\right]\)",
    r"\(\alpha = 0, \beta = \frac{3}{2} \Rightarrow \alpha + 2\beta = 3\)"),
  note="The source's sign-scheme number lines are written out as the intervals they give.")

at(2)

q(2, "Application of Integrals",
  p(r"The area of the region, inside the ellipse \(x^2 + 4y^2 = 4\) and outside the region bounded by the curves \(y = |x| - 1\) and \(y = 1 - |x|\), is :"),
  opts(r"\(2(\pi - 1)\)", r"\(2\pi - \frac{1}{2}\)", r"\(3(\pi - 1)\)", r"\(2\pi - 1\)"),
  ["A"],
  p(img(2, 2, (185, 430, 535, 702), "ellipse with the square between y = |x| - 1 and y = 1 - |x| shaded"),
    "Required area = area of ellipse &ndash; shaded area",
    r"\(= \pi \times 2 \times 1 - 4\left(\frac{1}{2} \times 1 \times 1\right) = 2\pi - 2\)"),
  note="In the cropped figure the minus sign of the label (0, −1) is too faint to survive the watermark removal; it reads (0, 1).")

q(3, "Relations and Functions",
  p(r"The number of relations, defined on the set \(\{a, b, c, d\}\), which are both reflexive and symmetric, is equal to:"),
  opts("256", "16", "1024", "64"),
  ["D"],
  p(r"Number of relation which are reflexive and sym. both \(= 1^4 \times 2^6 = 64\)",
    "<table><tr><td>(a, a)</td><td>(a, b)</td><td>(a, c)</td><td>(a, d)</td></tr>"
    "<tr><td>(b, a)</td><td>(b, b)</td><td>(b, c)</td><td>(b, d)</td></tr>"
    "<tr><td>(c, a)</td><td>(c, b)</td><td>(c, c)</td><td>(c, d)</td></tr>"
    "<tr><td>(d, a)</td><td>(d, b)</td><td>(d, c)</td><td>(d, d)</td></tr></table>"))

q(4, "Straight Lines",
  p(r"Let a point A lie between the parallel lines \(L_1\) and \(L_2\) such that its distances from \(L_1\) and \(L_2\) are 6 and 3 units, respectively. Then the area (in sq. units) of the equilateral triangle ABC, where the points B and C lie on the lines \(L_1\) and \(L_2\) respectively, is :"),
  opts(r"\(15\sqrt{6}\)", "27", r"\(21\sqrt{3}\)", r"\(12\sqrt{2}\)"),
  ["C"],
  p(img(4, 2, (470, 1218, 755, 1418), "equilateral triangle ABC of side a between the lines, B on L1, C on L2, A at distances 6 and 3"),
    r"\(\sin\theta = \frac{3}{a}\)",
    r"\(\sin(60^\circ + \theta) = \frac{9}{a}\)",
    r"\(\frac{\sqrt{3}}{2}\cos\theta + \frac{1}{2}\sin\theta = \frac{9}{a}\)",
    r"\(\sqrt{3}\sqrt{1 - \frac{9}{a^2}} + \frac{3}{a} = \frac{18}{a}\)",
    r"\(a = \sqrt{84}\)",
    r"Area of \(\Delta ABC = \frac{\sqrt{3}}{4}a^2 = \frac{\sqrt{3}}{4} \times 84 = 21\sqrt{3}\)"))

at(3)

q(5, "Vector Algebra",
  p(r"Let \(\vec{a} = -\hat{i} + 2\hat{j} + 2\hat{k}\), \(\vec{b} = 8\hat{i} + 7\hat{j} - 3\hat{k}\) and \(\vec{c}\) be a vector such that \(\vec{a} \times \vec{c} = \vec{b}\). If \(\vec{c} \cdot \left(\hat{i} + \hat{j} + \hat{k}\right) = 4\), then \(|\vec{a} + \vec{c}|^2\) is equal to :"),
  opts("33", "30", "35", "27"),
  ["D"],
  p(r"\(\vec{a} = -\hat{i} + 2\hat{j} + 2\hat{k}\), \(\vec{b} = 8\hat{i} + 7\hat{j} - 3\hat{k}\)",
    r"\(\vec{c} = c_1\hat{i} + c_2\hat{j} + c_3\hat{k}\)",
    r"\(\vec{a} \times \vec{c} = \vec{b} \Rightarrow (2c_3 - 2c_2)\hat{i} + (c_3 + 2c_1)\hat{j} - (c_2 + 2c_1)\hat{k} = 8\hat{i} + 7\hat{j} - 3\hat{k}\)",
    r"\(2c_3 - 2c_2 = 8\), \(c_3 + 2c_1 = 7\), \(c_2 + 2c_1 = 3\)",
    r"\(\left(c_1\hat{i} + c_2\hat{j} + c_3\hat{k}\right) \cdot \left(\hat{i} + \hat{j} + \hat{k}\right) = 4\)",
    r"\(\Rightarrow c_1 + c_2 + c_3 = 4\), \(c_1 = 2\), \(c_2 = -1\), \(c_3 = 3\)",
    r"\(|\vec{a} + \vec{c}|^2 = \left|\hat{i} + \hat{j} + 5\hat{k}\right|^2 = 27\)"))

q(6, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots\) be a G.P. of increasing positive terms such that \(a_2 \cdot a_3 \cdot a_4 = 64\) and \(a_1 + a_3 + a_5 = \frac{813}{7}\). Then \(a_3 + a_5 + a_7\) is equal to :"),
  opts("3256", "3252", "3244", "3248"),
  ["B"],
  p(r"\(ar \cdot ar^2 \cdot ar^3 = 64\)",
    r"\(a^3r^6 = 64 \Rightarrow ar^2 = 4\)",
    r"\(a + ar^2 + ar^4 = \frac{813}{7}\)",
    r"\(r^2 = 28\)",
    r"\(ar^2 + ar^4 + ar^6 = ?\)",
    r"\(ar^2\left(1 + r^2 + r^4\right) = 4(1 + 28 + 784) = 3252\)"))

at(4)

q(7, "Conic Sections",
  p(r"Let \(\vec{c}\) and \(\vec{d}\) be vectors such that \(\left|\vec{c} + \vec{d}\right| = \sqrt{29}\) and \(\vec{c} \times \left(2\hat{i} + 3\hat{j} + 4\hat{k}\right) = \left(2\hat{i} + 3\hat{j} + 4\hat{k}\right) \times \vec{d}\). If \(\lambda_1, \lambda_2\ (\lambda_1 > \lambda_2)\) are the possible values of \(\left(\vec{c} + \vec{d}\right) \cdot \left(-7\hat{i} + 2\hat{j} + 3\hat{k}\right)\), then the equation",
    r"\[K^2x^2 + \left(K^2 - 5K + \lambda_1\right)xy + \left(3K + \frac{\lambda_2}{2}\right)y^2 - 8x + 12y + \lambda_2 = 0\]",
    "represents a circle, for K equal to :"),
  opts("4", "1", "&ndash;1", "2"),
  ["B"],
  p(r"\(\left|\vec{c} + \vec{d}\right| = \sqrt{29}\)",
    r"\(\vec{c} + \vec{d} = \lambda\left(2\hat{i} + 3\hat{j} + 4\hat{k}\right)\)",
    r"\(\lambda = \pm 1\)",
    r"\(\lambda(-14 + 6 + 12) = 4\lambda\), \(\lambda_1 = 4\), \(\lambda_2 = -4\)",
    r"\(K^2x^2 + \left(K^2 - 5K + 4\right)xy + (3K - 2)y^2 - 8x + 12y - 4 = 0\) is circle",
    r"\(K^2 - 5K + 4 = 0 \Rightarrow K = 1, 4\)",
    r"\(K^2 = 3K - 2 \Rightarrow K = 1, 2\)",
    r"\(K = 1\)"))

q(8, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution curve of the differential equation \(\left(1 + x^2\right)dy + \left(y - \tan^{-1}x\right)dx = 0\), \(y(0) = 1\). Then the value of \(y(1)\) is :"),
  opts(r"\(\frac{2}{e^{\pi/4}} + \frac{\pi}{4} - 1\)", r"\(\frac{2}{e^{\pi/4}} - \frac{\pi}{4} - 1\)",
       r"\(\frac{4}{e^{\pi/4}} + \frac{\pi}{2} - 1\)", r"\(\frac{4}{e^{\pi/4}} - \frac{\pi}{2} - 1\)"),
  ["A"],
  p(r"\(\frac{dy}{dx} + \frac{y}{x^2 + 1} = \frac{\tan^{-1}x}{x^2 + 1}\)",
    r"I.F. \(= e^{\tan^{-1}x}\)",
    r"\(y \times e^{\tan^{-1}x} = \int e^{\tan^{-1}x} \cdot \frac{\tan^{-1}x}{1 + x^2}\,dx\)",
    r"\(y \times e^{\tan^{-1}x} = \tan^{-1}x\left(e^{\tan^{-1}x}\right) - e^{\tan^{-1}x} + c\)",
    r"\(y(0) = 1 \Rightarrow c = 2\)",
    r"\(y(1) = \frac{2}{e^{\pi/4}} + \frac{\pi}{4} - 1\)"))

q(9, "Permutations and Combinations",
  p(r"The number of strictly increasing functions f from the set \(\{1, 2, 3, 4, 5, 6\}\) to the set \(\{1, 2, 3, \ldots, 9\}\) such that \(f(i) \ne i\) for \(1 \le i \le 6\), is equal to:"),
  opts("21", "27", "22", "28"),
  ["D"],
  p(r"\(f(i) \ne i\), f(x) is strictly increasing function \(f : A \to B\), where \(A = \{1, 2, 3, \ldots, 6\}\), \(B = \{1, 2, 3, \ldots, 9\}\), then number of function \(f : A \to B\) is equal to",
    r"\(f(i) \ne i\) <strong>Case - i</strong> \(f(1) = 2 \Rightarrow {}^7C_5 = 21\)",
    r"<strong>Case- ii</strong> \(f(1) = 3 \Rightarrow {}^6C_5 = 6\)",
    r"<strong>Case- iii</strong> \(f(1) = 4 \Rightarrow {}^5C_5 = 1\)",
    "No. of Strictly increasing function A to B = 21 + 6 + 1 = 28"),
  note="The source's arrow diagram of A = {1..6} and B = {1..9} is left out.")

at(5)

q(10, "Limits and Derivatives",
  p(r"Let \(f : \mathbb{R} \to (0, \infty)\) be a twice differentiable function such that \(f(3) = 18\), \(f'(3) = 0\) and \(f''(3) = 4\). Then \(\lim_{x \to 1}\left(\log_e\left(\frac{f(2 + x)}{f(3)}\right)^{\frac{18}{(x - 1)^2}}\right)\) is equal to :"),
  opts("1", "9", "2", "18"),
  ["C"],
  p(r"Let \(T = \lim_{x \to 1}\left(\frac{f(x + 2)}{f(3)}\right)^{\frac{18}{(x - 1)^2}}\); \(1^\infty\) form",
    r"\(\Rightarrow T = e^{\lim_{x \to 1}\frac{18}{(x - 1)^2}\left(\frac{f(x + 2) - f(3)}{f(3)}\right)}\)",
    r"\(\Rightarrow T = e^{\lim_{x \to 1}\frac{18}{(x - 1)^2}\left(\frac{f(x + 2) - f(3)}{18}\right)}\)",
    r"\(\Rightarrow T = e^{\lim_{x \to 1}\left(\frac{f(x + 2) - f(3)}{(x - 1)^2}\right)}\) \(\frac{0}{0}\) form, apply L' Hospital",
    r"\(\Rightarrow T = e^{\lim_{x \to 1}\frac{f'(x + 2)}{2(x - 1)}}\) \(\frac{0}{0}\) form, apply L' Hospital",
    r"\(\Rightarrow T = e^{\lim_{x \to 1}\frac{f''(x + 2)}{2}} = e^{\frac{4}{2}} = e^2\)",
    r"\(\Rightarrow \log_e(T) = 2\)"))

q(11, "Conic Sections",
  p(r"Let the foci of hyperbola coincide with the foci of the ellipse \(\frac{x^2}{36} + \frac{y^2}{16} = 1\). If the eccentricity of the hyperbola is 5, then the length of its latus rectum is:"),
  opts("12", "16", r"\(\frac{96}{\sqrt{5}}\)", r"\(24\sqrt{5}\)"),
  ["C"],
  p(r"Let \(e_1\) be eccentricity of ellipse",
    r"\(\Rightarrow e_1 = \sqrt{1 - \frac{16}{36}} = \sqrt{1 - \frac{4}{9}} = \frac{\sqrt{5}}{3}\)",
    r"So \(ae_1 = 6 \cdot \frac{\sqrt{5}}{3} = 2\sqrt{5}\)",
    r"Now \(H : \frac{x^2}{p^2} - \frac{y^2}{q^2} = 1\)",
    r"\(p \cdot e = ae_1\)",
    r"\(p \cdot 5 = 2\sqrt{5}\)",
    r"\(p = \frac{2}{\sqrt{5}} \Rightarrow e^2 = 1 + \frac{q^2}{p^2} \Rightarrow 25 = 1 + \frac{5q^2}{4} \Rightarrow q^2 = \frac{96}{5}\)",
    r"So length of LR \(\Rightarrow \frac{2q^2}{p} = \frac{96}{\sqrt{5}}\)"))

at(6)

q(12, "Integrals",
  p(r"The value of \(\int_{-\pi/6}^{\pi/6}\left(\frac{\pi + 4x^{11}}{1 - \sin\left(|x| + \pi/6\right)}\right)dx\) is equal to"),
  opts(r"\(2\pi\)", r"\(4\pi\)", r"\(8\pi\)", r"\(6\pi\)"),
  ["B"],
  p(r"\(= 2\pi\int_0^{\pi/6}\frac{1}{1 - \sin\left(x + \frac{\pi}{6}\right)}dx\) let \(x + \frac{\pi}{6} = t\); \(dx = dt\)",
    r"\(= 2\pi\int_{\pi/6}^{\pi/3}\frac{dt}{1 - \sin t} = 2\pi\int_{\pi/6}^{\pi/3}\frac{1 + \sin t}{\cos^2 t}dt\)",
    r"\(= 2\pi\left[\int_{\pi/6}^{\pi/3}\sec^2 t\,dt + \int_{\pi/6}^{\pi/3}\sec t\tan t\,dt\right]\)",
    r"\(= 2\pi\left[(\tan t)_{\pi/6}^{\pi/3} + (\sec t)_{\pi/6}^{\pi/3}\right]\)",
    r"\(= 2\pi\left[\left(\sqrt{3} - \frac{1}{\sqrt{3}}\right) + \left(2 - \frac{2}{\sqrt{3}}\right)\right]\)",
    r"\(= 2\pi\left[\sqrt{3} + 2 - \sqrt{3}\right] = 4\pi\)"))

q(13, "Probability",
  p(r"Let the mean and variance of 7 observations 2, 4, 10, x, 12, 14, y where \(x > y\), be 8 and 16 respectively. Two numbers are chosen from \(\{1, 2, 3, x - 4, y, 5\}\) one after another without replacement, then the probability, that the smaller number among the two chosen numbers is less than 4, is:"),
  opts(r"\(\frac{3}{5}\)", r"\(\frac{4}{5}\)", r"\(\frac{2}{5}\)", r"\(\frac{1}{3}\)"),
  ["B"],
  p(r"Mean \((\bar{x}) = 8\) (Given)",
    r"\(\Rightarrow \frac{2 + 4 + 10 + x + 12 + 14 + y}{7} = 8\)",
    r"\(\Rightarrow x + y = 14\) ....(1)",
    r"Variance \((\sigma^2) = 16\) (Given)",
    r"\(\Rightarrow 16 = \frac{2^2 + 4^2 + 10^2 + x^2 + 12^2 + 14^2 + y^2}{7} - 8^2\)",
    r"\(\Rightarrow x^2 + y^2 = 100\) ....(2)",
    r"\(\because (x + y)^2 = x^2 + y^2 + 2xy\)",
    r"\(\Rightarrow xy = 48\) (sum is 14 product is 48)",
    r"Since problem states \(x > y\) \(\therefore x = 8\) and \(y = 6\)",
    r"Now set \(X = \{1, 2, 3, 4, 6, 5\}\)",
    r"Now we choose two numbers one after another without replacement total outcomes \(= 6 \times 5 = 30\)",
    "We want the prob. That the smaller number among the two is less than 4",
    r"\(P(\text{smaller} < 4) = 1 - P(\text{smaller} \ge 4) = 1 - \frac{6}{30} = \frac{4}{5}\)"))

at(7)

q(14, "Three Dimensional Geometry",
  p(r"Let \((\alpha, \beta, \gamma)\) be the co-ordinates of the foot of the perpendicular drawn from the point (5, 4, 2) on the line \(\vec{r} = \left(-\hat{i} + 3\hat{j} + \hat{k}\right) + \lambda\left(2\hat{i} + 3\hat{j} - \hat{k}\right)\). Then the length of the projection of the vector \(\alpha\hat{i} + \beta\hat{j} + \gamma\hat{k}\) on the vector \(6\hat{i} + 2\hat{j} + 3\hat{k}\) is :"),
  opts(r"\(\frac{15}{7}\)", "4", r"\(\frac{18}{7}\)", "3"),
  ["C"],
  p(r"\(\vec{r} = \left(-\hat{i} + 3\hat{j} + \hat{k}\right) + \lambda\left(2\hat{i} + 3\hat{j} - \hat{k}\right)\)",
    r"\(\frac{x + 1}{2} = \frac{y - 3}{3} = \frac{z - 1}{-1} = \lambda\)",
    r"Any general point P on the line is \((2\lambda - 1, 3\lambda + 3, -\lambda + 1)\)",
    "Let the given point is A(5, 4, 2)",
    r"\(\overrightarrow{AP} = (2\lambda - 6)\hat{i} + (3\lambda - 1)\hat{j} + (-\lambda - 1)\hat{k}\)",
    r"\(\because \overrightarrow{AP} \perp\) Line (L)",
    r"\(\therefore \overrightarrow{AP} \cdot \left(2\hat{i} + 3\hat{j} - \hat{k}\right) = 0\)",
    r"\(2(2\lambda - 6) + 3(3\lambda - 1) - 1(-\lambda - 1) = 0\)",
    r"\(\Rightarrow \lambda = 1\) \(\therefore \alpha = 1\), \(\beta = 6\), \(\gamma = 0\)",
    r"Let the vector \(\vec{u} = \alpha\hat{i} + \beta\hat{j} + \gamma\hat{k} = \hat{i} + 6\hat{j} + 0\hat{k}\) &amp; \(\vec{w} = 6\hat{i} + 2\hat{j} + 3\hat{k}\)",
    r"So projection \(= \frac{|\vec{u} \cdot \vec{w}|}{|\vec{w}|} = \frac{18}{7}\)"),
  note="The source's sketch of A(5, 4, 2) and the foot (α, β, γ) is left out.")

at(8)

q(15, "Conic Sections",
  p(r"Let PQ and MN be two straight lines touching the circle \(x^2 + y^2 - 4x - 6y - 3 = 0\) at the points A and B respectively. Let O be the centre of the circle and \(\angle AOB = \pi/3\). Then the locus of the point of intersection of the lines PQ and MN is:"),
  opts(r"\(3(x^2 + y^2) - 18x - 12y + 25 = 0\)", r"\(x^2 + y^2 - 12x - 18y - 25 = 0\)",
       r"\(x^2 + y^2 - 18x - 12y - 25 = 0\)", r"\(3(x^2 + y^2) - 12x - 18y - 25 = 0\)"),
  ["D"],
  p("Given circle",
    img(15, 8, (185, 575, 452, 787), "tangents PQ and MN from R(h, k) touching the circle with centre O(2, 3) at A and B"),
    r"\(x^2 + y^2 - 4x - 6y - 3 = 0\)",
    r"\(C(2, 3)\) &amp; \(r = 4\)",
    r"\(\cos 30^\circ = \frac{r}{OR} = \frac{4}{OR}\)",
    r"\(\Rightarrow OR = \frac{8}{\sqrt{3}}\)",
    r"Now \(OR^2 = (h - 2)^2 + (k - 3)^2\)",
    r"\(\Rightarrow 3\left(x^2 + y^2\right) - 12x - 18y - 25 = 0\)"))

q(16, "Binomial Theorem",
  p(r"If the coefficient of x in the expansion of \(\left(ax^2 + bx + c\right)(1 - 2x)^{26}\) is &ndash;56 and the coefficients of \(x^2\) and \(x^3\) are both zero, then \(a + b + c\) is equal to"),
  opts("1300", "1500", "1403", "1483"),
  ["C"],
  p(r"\(\left(ax^2 + bx + c\right)\sum_{r=0}^{26}{}^{26}C_r(-2x)^r\)",
    r"Coeff. of \(x^2\) : \(a \cdot {}^{26}C_0(-2)^0 + b \cdot {}^{26}C_1(-2) + c \cdot {}^{26}C_2(-2)^2 = 0\)",
    r"\(\Rightarrow a - 52b + 1300c = 0\) ....(1)",
    r"Coeff. of \(x^3\) : \(a \cdot {}^{26}C_1(-2) + b \cdot {}^{26}C_2(-2)^2 + c \cdot {}^{26}C_3(-2)^3 = 0\)",
    r"\(\Rightarrow -52a + 1300b - 20800c = 0\) ....(2)",
    r"Coeff. of \(x = -56\)",
    r"\(\Rightarrow b \cdot {}^{26}C_0(-2)^0 + c \cdot {}^{26}C_1(-2)^1 = -56\)",
    r"\(b - 52c = -56\) ....(3)",
    "After solving (1), (2) &amp; (3)",
    r"\(a = 1300\), \(b = 100\), \(c = 3\)",
    r"\(\Rightarrow a + b + c = 1403\)"))

at(9)

q(17, "Complex Numbers and Quadratic Equations",
  p(r"If \(x^2 + x + 1 = 0\), then the value of \(\left(x + \frac{1}{x}\right)^4 + \left(x^2 + \frac{1}{x^2}\right)^4 + \left(x^3 + \frac{1}{x^3}\right)^4 + \ldots + \left(x^{25} + \frac{1}{x^{25}}\right)^4\) is :"),
  opts("128", "162", "175", "145"),
  ["D"],
  p(r"\(x^2 + x + 1 = 0 \Rightarrow x = \omega\) or \(\omega^2\) \(\therefore \alpha = \omega\) &amp; \(\beta = \omega^2\)",
    r"\(= \left(\omega + \omega^2\right)^4 + \left(\omega^2 + \omega^4\right)^4 + \left(\omega^3 + \omega^6\right)^4 + \ldots + \left(\omega^{25} + \omega^{50}\right)^4\)",
    r"\(= \left[\left(\omega + \omega^2\right)^4 + \left(\omega^2 + \omega^4\right)^4 + \left(\omega^4 + \omega^8\right)^4 + \ldots + \left(\omega^{25} + \omega^{50}\right)^4\right] + \left[\left(\omega^3 + \omega^6\right)^4 + \left(\omega^6 + \omega^{12}\right)^4 + \left(\omega^9 + \omega^{18}\right)^4 + \ldots + \left(\omega^{24} + \omega^{48}\right)^4\right]\)",
    r"\(= [1 + 1 + 1 + \ldots + 1]\) (17 times) \(+ \left[(1 + 1)^4 + (1 + 1)^4 + \ldots + (1 + 1)^4\right]\) (8 times)",
    r"\(= 17 + 128 = 145\)"))

q(18, "Trigonometric Functions",
  p(r"The value of \(\csc 10^\circ - \sqrt{3}\sec 10^\circ\) is equal to:"),
  opts("4", "2", "8", "6"),
  ["A"],
  p(r"\(= \frac{1}{\sin 10^\circ} - \frac{\sqrt{3}}{\cos 10^\circ} = \frac{\cos 10^\circ - \sqrt{3}\sin 10^\circ}{\sin 10^\circ\cos 10^\circ}\)",
    r"\(= 4\left[\frac{\frac{1}{2}\cos 10^\circ - \frac{\sqrt{3}}{2}\sin 10^\circ}{2\sin 10^\circ\cos 10^\circ}\right] = 4\left[\frac{\sin(30^\circ - 10^\circ)}{\sin 20^\circ}\right] = 4\)"))

q(19, "Complex Numbers and Quadratic Equations",
  p(r"The sum of all the roots of the equation \((x - 1)^2 - 5|x - 1| + 6 = 0\), is:"),
  opts("4", "3", "1", "5"),
  ["A"],
  p(r"Let \(|x - 1| = t\)",
    r"\(t^2 - 5t + 6 = 0 \Rightarrow t = 2\) &amp; \(t = 3\)",
    r"\(|x - 1| = 2\) &amp; \(|x - 1| = 3\)",
    r"\(x - 1 = \pm 2\) &amp; \(x - 1 = \pm 3\)",
    r"\(x = 1 \pm 2\) &amp; \(x = 1 \pm 3\)",
    r"\(\therefore\) root \(= 3, -1, 4, -2\)",
    r"\(\therefore\) Sum of root \(= 3 + (-1) + 4 + (-2) = 4\)"))

at(10)

q(20, "Conic Sections",
  p(r"Let O be the vertex of the parabola \(x^2 = 4y\) and Q be any point on it. Let the locus of the point P, which divides the line segment OQ internally in the ratio 2 : 3 be the conic C. Then the equation of the chord of C, which is bisected at the point (1, 2), is:"),
  opts(r"\(5x - y - 3 = 0\)", r"\(4x - 5y + 6 = 0\)", r"\(x - 2y + 3 = 0\)", r"\(5x - 4y + 3 = 0\)"),
  ["D"],
  p(r"\(h = \frac{4t}{5}\)",
    img(20, 10, (185, 605, 452, 790), "parabola with Q(2t, t^2) and P(h, k) dividing OQ in ratio 2 : 3"),
    r"\(k = \frac{2t^2}{5} = \frac{2}{5} \cdot \left(\frac{5h}{4}\right)^2\)",
    r"\(8k = 5h^2 \Rightarrow 5x^2 = 8y\)",
    r"\(T = S_1\)",
    r"\(5(xx_1) - 4(y + y_1) = 5x_1^2 - 8y_1\)",
    r"\(5(x) - 4(y + 2) = 5 - 8 \cdot 2\)",
    r"\(5x - 4y + 3 = 0\)"),
  note="The source labels the options (1), (2), (4), (4); the third is taken as (3).")

q(21, "Application of Derivatives",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be a twice differentiable function such that the quadratic equation \(f(x)m^2 - 2f'(x)m + f''(x) = 0\) in m, has two equal roots for every \(x \in \mathbb{R}\). If \(f(0) = 1\), \(f'(0) = 2\) and \((\alpha, \beta)\) is the largest interval in which the function \(f(\log_e x - x)\) is increasing, then \(\alpha + \beta\) is equal to"),
  [], {"value": 1, "tolerance": 0},
  p("Given quadratic equation has equal roots, thus",
    r"\(D = 0 \Rightarrow (f'(x))^2 = f''(x) \cdot f(x)\)",
    r"\(\frac{f'(x)}{f(x)} = \frac{f''(x)}{f'(x)}\)",
    r"Integrate: \(\ln(f(x)) = \ln(f'(x)) + \ln C \Rightarrow f(x) = c f'(x)\)",
    r"Put \(x = 0\): \(1 = c \cdot 2 \Rightarrow c = \frac{1}{2}\)",
    r"Now \(2f(x) = f'(x) \Rightarrow \frac{f'(x)}{f(x)} = 2\)",
    r"Integrate: \(\ln(f(x)) = 2x + d \Rightarrow d = 0\)",
    r"\(\Rightarrow \ln(f(x)) = 2x \Rightarrow f(x) = e^{2x}\)",
    r"Now let \(g(x) = f(\ln x - x) = e^{2(\ln x - x)}\)",
    r"\(\therefore g'(x) = 2e^{2(\ln x - x)}\left(\frac{1}{x} - 1\right) \ge 0\)",
    r"\(\Rightarrow \frac{1 - x}{x} \ge 0 \Rightarrow x \in (0, 1]\)",
    r"\(\Rightarrow \alpha = 0, \beta = 1\)",
    r"\(\alpha + \beta = 1\)"))

at(11)

q(22, "Sequences and Series",
  p(r"Let \(a_1 = 1\) and for \(n \ge 1\), \(a_{n+1} = \frac{1}{2}a_n + \frac{n^2 - 2n - 1}{n^2(n + 1)^2}\). Then \(\left|\sum_{n=1}^{\infty}\left(a_n - \frac{2}{n^2}\right)\right|\) is equal to"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(a_{n+1} - \frac{1}{2}a_n = \frac{n^2 - 2n - 1}{n^2(n + 1)^2} = \frac{2n^2 - (n + 1)^2}{n^2(n + 1)^2}\)",
    r"\(\Rightarrow a_{n+1} - \frac{1}{2}a_n = \frac{2}{(n + 1)^2} - \frac{1}{n^2}\)",
    r"Put \(n = 1\), \(a_2 - \frac{1}{2}a_1 = \frac{2}{2^2} - \frac{1}{1^2}\) \(\quad \because\) multiplying each term by \(2^{n-1}\)",
    r"\(2\left[a_3 - \frac{1}{2}a_2 = \frac{2}{3^2} - \frac{1}{2^2}\right]\)",
    r"\(2^2\left[a_4 - \frac{1}{2}a_3 = \frac{2}{4^2} - \frac{1}{3^2}\right]\)",
    r"\(\vdots\)",
    r"\(2^{n-2}\left[a_n - \frac{1}{2}a_{n-1} = \frac{2}{n^2} - \frac{1}{(n - 1)^2}\right]\)",
    r"\(2^{n-1}\left[a_{n+1} - \frac{1}{2}a_n = \frac{2}{(n + 1)^2} - \frac{1}{n^2}\right]\)",
    r"Adding: \(a_{n+1} = \frac{2}{(n + 1)^2} - \frac{1}{2^n} \Rightarrow a_n = \frac{2}{n^2} - \frac{1}{2^{n-1}}\)",
    r"\(\Rightarrow \left|\sum_{n=1}^{\infty}\left(a_n - \frac{2}{n^2}\right)\right| \Rightarrow \left|\sum_{n=1}^{\infty} -\frac{1}{2^{n-1}}\right| = 2\)"))

at(12)

q(23, "Permutations and Combinations",
  p(r"Let \(S = \{(m, n) : m, n \in \{1, 2, 3, \ldots, 50\}\}\). If the number of elements (m, n) in S such that \(6^m + 9^n\) is a multiple of 5 is p and the number of elements (m, n) in S such that \(m + n\) is a square of a prime number is q, then \(p + q\) is equal to ______"),
  [], {"value": 1333, "tolerance": 0},
  p(r"\(S = \{1, 2, 3, \ldots, 50\}\)",
    r"\(p = \left(6^m + 9^n\right)\) is divisible by 5",
    "No. of ways",
    r"\(6^m = (5\lambda + 1)^m = 5k + 1\)",
    r"\(9^n = (10 - 1)^n = 10\mu - 1\) if n is odd \(\Rightarrow\) n must be odd",
    r"\(10\mu + 1\) if n is even",
    r"\(\Rightarrow\) No. of ways \(= 50 \times 25 = 1250\)",
    r"\(q \Rightarrow (m + n)\) is square of a prime",
    "<table><tr><th></th><th>m + n = 4</th><th>m + n = 9</th><th>m + n = 25</th><th>m + n = 49</th></tr>"
    "<tr><td>No. of ways</td><td>3</td><td>8</td><td>24</td><td>48</td></tr></table>",
    r"\(q = 3 + 8 + 24 + 48 = 83\)",
    r"\(p + q = 1250 + 83 = 1333\)"))

q(24, "Matrices",
  p(r"For some \(\alpha, \beta \in \mathbb{R}\), let \(A = \begin{bmatrix} \alpha & 2 \\ 1 & 2 \end{bmatrix}\) and \(B = \begin{bmatrix} 1 & 1 \\ 1 & \beta \end{bmatrix}\) be such that \(A^2 - 4A + 2I = B^2 - 3B + I = O\). Then \(\left(\det\left(\operatorname{adj}\left(A^3 - B^3\right)\right)\right)^2\) is equal to ______"),
  [], {"value": 225, "tolerance": 0},
  p(r"\(\text{Tr}(A) = 4 \Rightarrow \alpha + 2 = 4 \Rightarrow \alpha = 2\)",
    r"\(\text{Tr}(B) = 3 \Rightarrow \beta + 1 = 3 \Rightarrow \beta = 2\)",
    r"\(A^2 - 4A + 2I = O\)",
    r"\(A^3 = 4A^2 - 2A = 16A - 8I - 2A = 14A - 8I\)",
    r"\(= \begin{bmatrix} 28 & 28 \\ 14 & 28 \end{bmatrix} + \begin{bmatrix} -8 & 0 \\ 0 & -8 \end{bmatrix}\)",
    r"\(A^3 = \begin{bmatrix} 20 & 28 \\ 14 & 20 \end{bmatrix}\)",
    r"\(B^2 - 3B + I = O \Rightarrow B^2 = 3B - I\)",
    r"\(\Rightarrow B^3 = 3B^2 - B = 3(3B - I) - B = 8B - 3I\)",
    r"\(B^3 = \begin{pmatrix} 8 & 8 \\ 8 & 16 \end{pmatrix} + \begin{pmatrix} -3 & 0 \\ 0 & -3 \end{pmatrix} = \begin{pmatrix} 5 & 8 \\ 8 & 13 \end{pmatrix}\)",
    r"\(A^3 - B^3 = \begin{pmatrix} 20 & 28 \\ 14 & 20 \end{pmatrix} - \begin{pmatrix} 5 & 8 \\ 8 & 13 \end{pmatrix} = \begin{pmatrix} 15 & 20 \\ 6 & 7 \end{pmatrix}\)",
    r"\(\Rightarrow \left|A^3 - B^3\right| = 105 - 120 = -15\)",
    r"\(\Rightarrow \left|\operatorname{adj}\left(A^3 - B^3\right)\right| = \left|A^3 - B^3\right| = -15\)",
    r"\(\Rightarrow \left|\operatorname{adj}\left(A^3 - B^3\right)\right|^2 = 225\)"))

q(25, "Integrals",
  p(r"\(6\int_0^{\pi}\left|(\sin 3x + \sin 2x + \sin x)\right|dx\) is equal to ______"),
  [], {"value": 17, "tolerance": 0},
  p(r"\(6\int_0^{\pi}|2\sin 2x\cos x + \sin 2x|\,dx\)",
    r"\(6\int_0^{\pi}\left|4\sin x\cos^2 x + 2\sin x\cos x\right|dx\)",
    r"\(I = 12\int_0^{\pi}\sin x\left|2\cos^2 x + \cos x\right|dx\)",
    r"Put \(\cos x = t\), \(-\sin x\,dx = dt\)",
    r"\(I = -12\int_1^{-1}\left|2t^2 + t\right|dt\)",
    r"\(I = 12\left(\int_{-1}^{-1/2}\left(2t^2 + t\right)dt + \int_{-1/2}^{0} -\left(2t^2 + t\right)dt + \int_0^1\left(2t^2 + t\right)dt\right)\)",
    r"\(I = 17\)"))


paper.save()
