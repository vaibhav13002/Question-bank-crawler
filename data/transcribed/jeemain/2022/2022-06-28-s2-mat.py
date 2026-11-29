"""28 Jun 2022 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-28-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Relations and Functions",
  p(r"Let \(R_1 = \{(a, b) \in \mathbb{N} \times \mathbb{N} : |a - b| \le 13\}\) and \(R_2 = \{(a, b) \in \mathbb{N} \times \mathbb{N} : |a - b| \ne 13\}\). Then on \(\mathbb{N}\):"),
  opts(r"Both \(R_1\) and \(R_2\) are equivalence relations",
       r"Neither \(R_1\) nor \(R_2\) is an equivalence relation",
       r"\(R_1\) is an equivalence relation but \(R_2\) is not",
       r"\(R_2\) is an equivalence relation but \(R_1\) is not"),
  ["B"], None)

q(2, "Complex Numbers and Quadratic Equations",
  p(r"Let \(f(x)\) be a quadratic polynomial such that \(f(-2) + f(3) = 0\). If one of the roots of \(f(x) = 0\) is \(-1\), then the sum of the roots of \(f(x) = 0\) is equal to:"),
  opts(r"\(\frac{11}{3}\)", r"\(\frac{7}{3}\)", r"\(\frac{13}{3}\)", r"\(\frac{14}{3}\)"),
  ["A"],
  p(r"Let \(f(x) = ax^2 + bx + c = a(x + 1)(x - \alpha)\)",
    r"\(f(-2) = a(-1)(-2 - \alpha) = a(2 + \alpha)\)",
    r"\(f(3) = a(4)(3 - \alpha) = 4a(3 - \alpha)\)",
    r"\(f(-2) + f(3) = 0 \Rightarrow a(2 + \alpha + 12 - 4\alpha) = 0\)",
    r"\(\Rightarrow a \ne 0,\ -3\alpha + 14 = 0 \Rightarrow \alpha = \frac{14}{3}\)",
    r"roots are \(-1,\ \frac{14}{3}\)",
    r"sum of roots \(= -1 + \frac{14}{3} = \frac{11}{3}\)"))

q(3, "Permutations and Combinations",
  p(r"The number of ways to distribute 30 identical candies among four children \(C_1, C_2, C_3\) and \(C_4\) so that \(C_2\) receives atleast 4 and atmost 7 candies, \(C_3\) receives atleast 2 and atmost 6 candies, is equal to:"),
  opts("205", "615", "510", "430"),
  ["D"], None)

at(3)

q(4, "Binomial Theorem",
  p(r"The term independent of \(x\) in the expansion of \((1 - x^2 + 3x^3)\left(\frac{5}{2}x^3 - \frac{1}{5x^2}\right)^{11}\), \(x \ne 0\) is:"),
  opts(r"\(\frac{7}{40}\)", r"\(\frac{33}{200}\)", r"\(\frac{39}{200}\)", r"\(\frac{11}{50}\)"),
  ["B"],
  p(r"\((1 - x^2 + 3x^3)\left({}^{11}C_r\left(\frac{5}{2}x^3\right)^{11-r}\left(-\frac{1}{5x^2}\right)^r\right)\)",
    r"\((1 - x^2 + 3x^3)\left({}^{11}C_r\left(\frac{5}{2}\right)^{11-r}\left(-\frac{1}{5}\right)^r (x)^{33-5r}\right)\)",
    r"\(33 - 5r \ne 0\)",
    r"\(33 - 5r = -2\)",
    r"\(r = 7\)",
    r"\(33 - 5r \ne -3\)",
    r"term independent of \(x\) is \(= -\,{}^{11}C_7\left(\frac{5}{2}\right)^4\left(\frac{-1}{5}\right)^7\)",
    r"\(= \frac{11 \times 10 \times 9 \times 8}{24} \times \frac{5^4}{16} \times \frac{1}{5^7}\)",
    r"\(= \frac{33}{200}\)"))

q(5, "Sequences and Series",
  p(r"If \(n\) arithmetic means are inserted between \(a\) and 100 such that the ratio of the first mean to the last mean is \(1 : 7\) and \(a + n = 33\), then the value of \(n\) is:"),
  opts("21", "22", "23", "24"),
  ["C"],
  p(r"If \(d\) is common difference then \(100 = a + (n + 1)d\)",
    r"\(d = \frac{100 - a}{n + 1}\)",
    r"\(\frac{A_1}{A_n} = \frac{a + d}{100 - d} = \frac{1}{7}\)",
    r"\(\Rightarrow \frac{a + \frac{100 - a}{n + 1}}{100 - \frac{100 - a}{n + 1}} = \frac{1}{7}\)",
    r"\(\Rightarrow \frac{an + 100}{100n + a} = \frac{1}{7}\)",
    r"\(\Rightarrow 7an + 700 = 100n + a\)",
    r"\(\Rightarrow 7(33 - n)n + 700 = 100n + 33 - n\)",
    r"\(\Rightarrow 7n^2 - 132n - 667 = 0\)",
    r"\(\Rightarrow n = 23\)"))

q(6, "Continuity and Differentiability",
  p(r"Let \(f, g : \mathbb{R} \to \mathbb{R}\) be functions defined by",
    r"\(f(x) = \begin{cases} [x], & x \lt 0 \\ |1 - x|, & x \ge 0 \end{cases}\) and \(g(x) = \begin{cases} e^x - x, & x \lt 0 \\ (x - 1)^2 - 1, & x \ge 0 \end{cases}\)",
    r"where \([x]\) denote the greatest integer less than or equal to \(x\). Then, the function \(f \circ g\) is discontinuous at exactly:"),
  opts("one point", "two points", "three points", "four points"),
  ["B"], None)

q(7, "Integrals",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be a differentiable function such that \(f\left(\frac{\pi}{4}\right) = \sqrt{2},\ f\left(\frac{\pi}{2}\right) = 0\) and \(f'\left(\frac{\pi}{2}\right) = 1\) and let \(g(x) = \int_x^{\pi/4}\left(f'(t)\sec t + \tan t \sec t\, f(t)\right)dt\) for \(x \in \left[\frac{\pi}{4}, \frac{\pi}{2}\right)\). Then \(\lim_{x \to \left(\frac{\pi}{2}\right)^-} g(x)\) is equal to:"),
  opts("2", "3", "4", "-3"),
  ["B"],
  p(r"\(g(x) = \int_x^{\pi/4} d(f(t)\sec t) = \left(f(t)\sec t\right)_x^{\pi/4}\)",
    r"\(= f\left(\frac{\pi}{4}\right)\sec\frac{\pi}{4} - f(x)\sec x\)",
    r"\(= 2 - \frac{f(x)}{\cos x}\)",
    r"\(\lim_{x \to \frac{\pi}{2}^-} g(x) = \lim_{x \to \frac{\pi}{2}^-}\left(2 - \frac{f(x)}{\cos x}\right) = 2 - \lim_{x \to \frac{\pi}{2}^-}\frac{f(x)}{\cos x}\ \ \left(\frac{0}{0}\text{ form}\right)\)",
    r"\(= 2 - \lim_{x \to \frac{\pi}{2}^-}\frac{f'(x)}{-\sin x} = 2 + \frac{f'\left(\frac{\pi}{2}\right)}{\sin\frac{\pi}{2}}\)",
    r"\(= 2 + 1 = 3\)"))

at(4)

q(8, "Integrals",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be a continuous function satisfying \(f(x) + f(x + k) = n\), for all \(x \in \mathbb{R}\) where \(k \gt 0\) and \(n\) is a positive integer. If \(I_1 = \int_0^{4nk} f(x)dx\) and \(I_2 = \int_{-k}^{3k} f(x)dx\), then:"),
  opts(r"\(I_1 + 2I_2 = 4nk\)", r"\(I_1 + 2I_2 = 2nk\)", r"\(I_1 + nI_2 = 4n^2k\)", r"\(I_1 + nI_2 = 6n^2k\)"),
  ["C"],
  p(r"\(f(x) + f(x + k) = n\) ...(1)",
    r"put \(x \to x + k\)",
    r"\(f(x + k) + f(x + 2k) = n\) ...(2)",
    r"subtract \(f(x) - f(x + 2k) = 0\)",
    r"period is \(2k\)",
    r"Now, \(I_1 = \int_0^{4nk} f(x)dx\)",
    r"\(= 2n\int_0^{2k} f(x)dx\)",
    r"\(I_2 = \int_{-k}^{3k} f(x)dx = 2\int_0^{2k} f(x)dx\)",
    r"\(I_1 + I_2 = (2n + 2)\int_0^{2k} f(x)dx\)",
    r"\(= (2n + 2)\left[\int_0^k f(x)dx + \int_k^{2k} f(x)dx\right]\)",
    r"\(= (2n + 2)\left[\int_0^k f(x)dx + \int_0^k f(x + k)dx\right]\)",
    r"\(= (2n + 2)\left[\int_0^k \left(f(x) + f(x + k)\right)dx\right]\)",
    r"\(= (2n + 2)nk\)",
    r"Similarly for \(I_1 + 2I_2 = (2n + 4)nk\)",
    r"\(I_1 + nI_2 = 4n^2k\)"))

at(6)

q(9, "Application of Integrals",
  p(r"The area of the bounded region enclosed by the curve \(y = 3 - \left|x - \frac{1}{2}\right| - |x + 1|\) and the x-axis is:"),
  opts(r"\(\frac{9}{4}\)", r"\(\frac{45}{16}\)", r"\(\frac{27}{8}\)", r"\(\frac{63}{16}\)"),
  ["C"],
  p(r"\(y = 3 - |x + 1| - \left|x - \frac{1}{2}\right|\)",
    r"\(y = \begin{cases} 3 + x + 1 + x - \frac{1}{2}, & x \lt -1 \\ 3 - x - 1 + x - \frac{1}{2}, & -1 \le x \le \frac{1}{2} \\ 3 - x - 1 - x + \frac{1}{2}, & x \ge \frac{1}{2} \end{cases}\)",
    r"\(y = \begin{cases} 2x + \frac{7}{2}, & x \lt -1 \\ \frac{3}{2}, & -1 \le x \le \frac{1}{2} \\ -2x + \frac{5}{2}, & x \ge \frac{1}{2} \end{cases}\)",
    img(9, 6, (300, 928, 790, 1135), "Graph of the region: a rectangle between x = -1 and x = 1/2 with height 3/2, with a sloping line from D(-7/4, 0) up to (-1, 3/2) on the left and a sloping line from (1/2, 3/2) down to (5/4, 0) on the right, both meeting the x-axis"),
    r"Required area \(= \frac{3}{2} \times \frac{3}{2} + \frac{1}{2}\left(\frac{3}{2} \times \frac{3}{4}\right) + \frac{1}{2}\left(\frac{3}{2} \times \frac{3}{4}\right)\)",
    r"\(= \frac{9}{4} + \frac{1}{2}\cdot\frac{9}{8} + \frac{1}{2}\cdot\frac{9}{8}\)",
    r"\(= \frac{9}{4} + \frac{9}{16} + \frac{9}{16} = \frac{27}{8}\)"))

at(7)

q(10, "Differential Equations",
  p(r"Let \(x = x(y)\) be the solution of the differential equation \(2y\,e^{x/y^2}dx + \left(y^2 - 4xe^{x/y^2}\right)dy = 0\) such that \(x(1) = 0\). Then, \(x(e)\) is equal to:"),
  opts(r"\(e\log_e(2)\)", r"\(-e\log_e(2)\)", r"\(e^2\log_e(2)\)", r"\(-e^2\log_e(2)\)"),
  ["D"], None)

q(11, "Differential Equations",
  p(r"Let the slope of the tangent to a curve \(y = f(x)\) at \((x, y)\) be given by \(2\tan x(\cos x - y)\). If the curve passes through the point \(\left(\frac{\pi}{4}, 0\right)\), then the value of \(\int_0^{\pi/2} y\,dx\) is equal to:"),
  opts(r"\((2 - \sqrt{2}) + \frac{\pi}{\sqrt{2}}\)", r"\(2 - \frac{\pi}{\sqrt{2}}\)", r"\((2 + \sqrt{2}) + \frac{\pi}{\sqrt{2}}\)", r"\(2 + \frac{\pi}{\sqrt{2}}\)"),
  ["B"],
  p(r"Slope of tangent \(\Rightarrow \frac{dy}{dx} = 2\tan x(\cos x - y)\)",
    r"\(\Rightarrow \frac{dy}{dx} + 2\tan x \cdot y = 2\sin x\)",
    r"I.F. \(= e^{\int 2\tan x\,dx} = e^{2\ln\sec x} = e^{\ln\sec^2 x} = \sec^2 x\)",
    "solution of equation",
    r"\(y\sec^2 x = \int \sec^2 x \cdot 2\sin x\,dx + C\)",
    r"\(\Rightarrow y\sec^2 x = 2\int \sec x\tan x\,dx + C\)",
    r"\(\Rightarrow y\sec^2 x = 2\sec x + C\)",
    r"\(\because\) curve passes through \(\left(\frac{\pi}{4}, 0\right)\)",
    r"\(0 = 2\sec\frac{\pi}{4} + C\)",
    r"\(C = -2\sqrt{2}\)",
    r"\(\Rightarrow\) curve \(y\sec^2 x = 2\sec x - 2\sqrt{2}\)",
    r"\(\Rightarrow y = 2\cos x - 2\sqrt{2}\cos^2 x = 2\cos x - \sqrt{2}(1 + \cos 2x)\)",
    r"\(\int_0^{\pi/2} f(x)dx = \int_0^{\pi/2}\left(2\cos x - \sqrt{2} - \sqrt{2}\cos 2x\right)dx = \left(2\sin x - \sqrt{2}x - \frac{\sin 2x}{\sqrt{2}}\right)_0^{\pi/2}\)",
    r"\(\Rightarrow \left(2(1) - \sqrt{2}\cdot\frac{\pi}{2} - 0\right) - (0 - 0 - 0) = 2 - \frac{\pi}{\sqrt{2}}\)"))

q(12, "Straight Lines",
  p(r"Let a triangle be bounded by the lines \(L_1: 2x + 5y = 10\); \(L_2: -4x + 3y = 12\) and the line \(L_3\), which passes through the point \(P(2, 3)\), intersects \(L_2\) at \(A\) and \(L_1\) at \(B\). If the point \(P\) divides the line-segment \(AB\), internally in the ratio \(1 : 3\), then the area of the triangle is equal to:"),
  opts(r"\(\frac{110}{13}\)", r"\(\frac{132}{13}\)", r"\(\frac{142}{13}\)", r"\(\frac{151}{13}\)"),
  ["B"], None)

q(13, "Conic Sections",
  p(r"Let \(a \gt 0,\ b \gt 0\). Let \(e\) and \(l\) respectively be the eccentricity and length of the latus rectum of the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\). Let \(e'\) and \(l'\) respectively be the eccentricity and length of the latus rectum of its conjugate hyperbola. If \(e^2 = \frac{11}{14}l\) and \((e')^2 = \frac{11}{8}l'\), then the value of \(77a + 44b\) is equal to:"),
  opts("100", "110", "120", "130"),
  ["D"],
  p(r"\(e^2 = \frac{11}{14}\ell \Rightarrow 1 + \frac{b^2}{a^2} = \frac{11}{14}\cdot\frac{2b^2}{a}\)",
    r"\(= a^2 + b^2 = \frac{11b^2 a}{7}\)",
    r"\(\Rightarrow 7a^2 + 7b^2 = 11ab^2\) .........(1)",
    r"\(\because (e')^2 = \frac{11}{8}\ell' \Rightarrow 1 + \frac{a^2}{b^2} = \frac{11}{8}\cdot\frac{2a^2}{b}\)",
    r"\(\Rightarrow a^2 + b^2 = \frac{11}{4}a^2 b\)",
    r"\(\Rightarrow 4a^2 + 4b^2 = 11a^2 b\) .........(2)",
    "equation (1) and (2)",
    r"\(\frac{7}{4} = \frac{b}{a}\)",
    r"\(\because 1 + \frac{b^2}{a^2} = \frac{11 b^2}{7 a} \Rightarrow 1 + \frac{49}{16} = \frac{11}{7} \times \frac{7}{4} \times b\)",
    r"\(\Rightarrow b = \frac{65}{44} \Rightarrow 44b = 65\)",
    r"\(\because 1 + \frac{a^2}{b^2} = 1 + \frac{16}{49} = \frac{11}{4} \times \frac{4}{7} \times a\)",
    r"\(\Rightarrow 65 = 77a\)",
    r"\(77a + 44b = 130\)"))

at(8)

q(14, "Vector Algebra",
  p(r"Let \(\vec{a} = \alpha\hat{i} + 2\hat{j} - \hat{k}\) and \(\vec{b} = -2\hat{i} + \alpha\hat{j} + \hat{k}\), where \(\alpha \in \mathbb{R}\). If the area of the parallelogram whose adjacent sides are represented by the vectors \(\vec{a}\) and \(\vec{b}\) is \(\sqrt{15(\alpha^2 + 4)}\), then the value of \(2|\vec{a}|^2 + (\vec{a} \cdot \vec{b})|\vec{b}|^2\) is equal to:"),
  opts("10", "7", "9", "14"),
  ["D"], None)

q(15, "Conic Sections",
  p(r"If vertex of a parabola is \((2, -1)\) and the equation of its directrix is \(4x - 3y = 21\), then the length of its latus rectum is:"),
  opts("2", "8", "12", "16"),
  ["B"],
  p(r"Distance between directrix and vertex is \(a = \left|\frac{8 + 3 - 21}{5}\right| = 2\)",
    r"Now length of latus rectum \(= 4a = 8\)"))

at(9)

q(16, "Three Dimensional Geometry",
  p(r"Let the plane \(ax + by + cz = d\) pass through \((2, 3, -5)\) and is perpendicular to the planes \(2x + y - 5z = 10\) and \(3x + 5y - 7z = 12\). If \(a, b, c, d\) are integers \(d \gt 0\) and \(\gcd(|a|, |b|, |c|, d) = 1\), then the value of \(a + 7b + c + 20d\) is equal to:"),
  opts("18", "20", "24", "22"),
  ["D"], None)

q(17, "Probability",
  p(r"The probability that a randomly chosen one-one function from the set \(\{a, b, c, d\}\) to the set \(\{1, 2, 3, 4, 5\}\) satisfies \(f(a) + 2f(b) - f(c) = f(d)\) is:"),
  opts(r"\(\frac{1}{24}\)", r"\(\frac{1}{40}\)", r"\(\frac{1}{30}\)", r"\(\frac{1}{20}\)"),
  ["D"], None)

q(18, "Inverse Trigonometric Functions",
  p(r"The value of \(\lim_{n \to \infty} 6\tan\left\{\sum_{r=1}^{n}\tan^{-1}\left(\frac{1}{r^2 + 3r + 3}\right)\right\}\) is equal to:"),
  opts("1", "2", "3", "6"),
  ["C"],
  p(r"\(\sum_{r=1}^{n}\tan^{-1}\left(\frac{1}{r^2 + 3r + 3}\right) = \sum_{r=1}^{n}\tan^{-1}\left(\frac{(r + 2) - (r + 1)}{1 + (r + 1)(r + 2)}\right)\)",
    r"\(= \sum_{r=1}^{n}\left(\tan^{-1}(r + 2) - \tan^{-1}(r + 1)\right)\)",
    r"\(= (\tan^{-1}(3) - \tan^{-1}(2)) + (\tan^{-1}(4) - \tan^{-1}(3)) + \cdots + (\tan^{-1}(n + 2) - \tan^{-1}(n + 1))\)",
    r"\(= \tan^{-1}(n + 2) - \tan^{-1}(2) = \tan^{-1}\left(\frac{(n + 2) - 2}{1 + 2(n + 2)}\right)\)",
    r"\(= \tan^{-1}\left(\frac{n}{2n + 5}\right)\)",
    r"\(\lim_{n \to \infty} 6\tan\left(\tan^{-1}\frac{n}{2n + 5}\right) = \lim_{n \to \infty}\frac{6n}{2n + 5} = 6 \times \frac{1}{2} = 3\)"))

at(10)

q(19, "Vector Algebra",
  p(r"Let \(\vec{a}\) be a vector which is perpendicular to the vector \(3\hat{i} + \frac{1}{2}\hat{j} + 2\hat{k}\). If \(\vec{a} \times (2\hat{j} + \hat{k}) = 2\hat{i} - 13\hat{j} - 4\hat{k}\), then the projection of the vector \(\vec{a}\) on the vector \(2\hat{i} + 2\hat{j} + \hat{k}\) is:"),
  opts(r"\(\frac{1}{3}\)", "1", r"\(\frac{5}{3}\)", r"\(\frac{7}{3}\)"),
  ["C"], None)

q(20, "Trigonometric Functions",
  p(r"If \(\cot\alpha = 1\) and \(\sec\beta = -\frac{5}{3}\), where \(\pi \lt \alpha \lt \frac{3\pi}{2}\) and \(\frac{\pi}{2} \lt \beta \lt \pi\), then the value of \(\tan(\alpha + \beta)\) and the quadrant in which \(\alpha + \beta\) lies, respectively are:"),
  opts(r"\(-\frac{1}{7}\) and IV\(^{\text{th}}\) quadrant", r"7 and I\(^{\text{st}}\) quadrant",
       r"\(-7\) and IV\(^{\text{th}}\) quadrant", r"\(\frac{1}{7}\) and I\(^{\text{st}}\) quadrant"),
  ["A"],
  p(r"\(\cot\alpha = 1 \Rightarrow \tan\alpha = 1\)",
    r"\(\sec\beta = \frac{-5}{3} \Rightarrow \tan\beta = \frac{-4}{3}\)",
    r"Now \(\tan(\alpha + \beta) = \frac{\tan\alpha + \tan\beta}{1 - \tan\alpha\tan\beta}\)",
    r"\(= \frac{1 - \frac{4}{3}}{1 - 1 \times \left(\frac{-4}{3}\right)} = \frac{-1}{7}\)",
    r"also \(\pi \lt \alpha \lt \frac{3\pi}{2}\)",
    r"\(\frac{\pi}{2} \lt \beta \lt \pi\)",
    r"\(\frac{3\pi}{2} \lt \alpha + \beta \lt \frac{5\pi}{2}\)",
    r"Since \(\tan(\alpha + \beta)\) is negative so \(\alpha + \beta\) lies in IV quadrant"))

at(11)

q(21, "Three Dimensional Geometry",
  p(r"Let the image of the point \(P(1, 2, 3)\) in the line \(L: \frac{x - 6}{3} = \frac{y - 1}{2} = \frac{z - 2}{3}\) be \(Q\). Let \(R(\alpha, \beta, \gamma)\) be a point that divides internally the line segment \(PQ\) in the ratio \(1 : 3\). Then the value of \(22(\alpha + \beta + \gamma)\) is equal to ________."),
  [], {"value": 125, "tolerance": 0}, None)

q(22, "Statistics",
  p(r"Suppose a class has 7 students. The average marks of these students in the mathematics examination is 62, and their variance is 20. A student fails in the examination if he/she gets less than 50 marks, then in worst case, the number of students can fail is ________."),
  [], {"value": 0, "tolerance": 0}, None)

q(23, "Conic Sections",
  p(r"If one of the diameters of the circle \(x^2 + y^2 - 2\sqrt{2}x - 6\sqrt{2}y + 14 = 0\) is a chord of the circle \((x - 2\sqrt{2})^2 + (y - 2\sqrt{2})^2 = r^2\), then the value of \(r^2\) is equal to ________."),
  [], {"value": 10, "tolerance": 0}, None)

at(12)

q(24, "Limits and Derivatives",
  p(r"If \(\lim_{x \to 1}\frac{\sin(3x^2 - 4x + 1) - x^2 + 1}{2x^3 - 7x^2 + ax + b} = -2\), then the value of \((a - b)\) is equal to ________."),
  [], {"value": 11, "tolerance": 0}, None)

q(25, "Sequences and Series",
  p(r"Let for \(n = 1, 2, \ldots, 50\), \(S_n\) be the sum of the infinite geometric progression whose first term is \(n^2\) and whose common ratio is \(\frac{1}{(n + 1)^2}\). Then the value of \(\frac{1}{26} + \sum_{n=1}^{50}\left(S_n + \frac{2}{n + 1} - n - 1\right)\) is equal to ________."),
  [], {"value": 41651, "tolerance": 0}, None)

q(26, "Determinants",
  p(r"If the system of linear equations",
    r"\(2x - 3y = \gamma + 5\),",
    r"\(\alpha x + 5y = \beta + 1\), where \(\alpha, \beta, \gamma \in \mathbb{R}\) has infinitely many solutions, then the value of \(|9\alpha + 3\beta + 5\gamma|\) is equal to ________."),
  [], {"value": 58, "tolerance": 0}, None)

q(27, "Matrices",
  p(r"Let \(A = \begin{pmatrix} 1 + i & 1 \\ -i & 0 \end{pmatrix}\) where \(i = \sqrt{-1}\). Then, the number of elements in the set \(\{n \in \{1, 2, \ldots, 100\} : A^n = A\}\) is ________."),
  [], {"value": 25, "tolerance": 0}, None)

q(28, "Complex Numbers and Quadratic Equations",
  p(r"Sum of squares of modulus of all the complex number \(z\) satisfying \(\bar{z} = iz^2 + z^2 - z\) is equal to ________."),
  [], {"value": 2, "tolerance": 0}, None)

at(13)

q(29, "Relations and Functions",
  p(r"Let \(S = \{1, 2, 3, 4\}\). Then the number of elements in the set \(\{f : S \times S \to S : f \text{ is onto and } f(a, b) = f(b, a) \ge a\ \forall\ (a, b) \in S \times S\}\) is ________."),
  [], {"value": 37, "tolerance": 0}, None)

q(30, "Sets",
  p(r"The maximum number of compound propositions, out of \(p \vee r \vee s\), \(p \vee r \vee \sim s\), \(p \vee \sim q \vee s\), \(\sim p \vee \sim r \vee s\), \(\sim p \vee r \vee \sim s\), \(\sim p \vee q \vee \sim s\), \(q \vee r \vee s\), \(q \vee \sim r \vee \sim s\), \(\sim p \vee \sim q \vee \sim s\) that can be made simultaneously true by an assignment of the truth values to \(p, q, r\) and \(s\), is equal to ________."),
  [], {"value": 9, "tolerance": 0}, None)

paper.save()
