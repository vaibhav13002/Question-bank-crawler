"""16 Mar 2021 Shift 1, Maths, from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-16-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Conic Sections",
  p(r"The locus of the midpoints of the chord of the circle, \(x^2 + y^2 = 25\) which is tangent to the hyperbola \(\frac{x^2}{9} - \frac{y^2}{16} = 1\) is :"),
  opts(r"\((x^2 + y^2)^2 - 16x^2 + 9y^2 = 0\)", r"\((x^2 + y^2)^2 - 9x^2 + 16y^2 = 0\)",
       r"\((x^2 + y^2)^2 - 9x^2 + 144y^2 = 0\)", r"\((x^2 + y^2)^2 - 9x^2 - 16y^2 = 0\)"),
  ["B"],
  p(r"Let mid-point be \((h, k)\)",
    r"Equation of chord of circle \(\Rightarrow T = S_1\),",
    r"\(\Rightarrow hx + ky = h^2 + k^2\)",
    r"\(\Rightarrow y = \left(-\frac{h}{k}\right)x + \left(\frac{h^2 + k^2}{k}\right)\)",
    "This is also a tangent to hyperbola",
    r"So, \(\left(\frac{h^2 + k^2}{k}\right)^2 = 9\left(\frac{-h}{k}\right)^2 - 16\)",
    r"\(\Rightarrow \frac{(h^2 + k^2)^2}{k^2} = \frac{9h^2 - 16k^2}{k^2}\)",
    r"\(\Rightarrow (h^2 + k^2)^2 = 9h^2 - 16k^2\)",
    r"Locus of \((h, k)\) is \((x^2 + y^2)^2 = 9x^2 - 16y^2\)"))

q(2, "Binomial Theorem",
  p(r"Let \([x]\) denote greatest integer less than or equal to x. If for \(n \in N\), \((1 - x + x^3)^n = \sum_{j=0}^{3n} a_j x^j\), then \(\sum_{j=0}^{\left[\frac{3n}{2}\right]} a_{2j} + 4\sum_{j=0}^{\left[\frac{3n-1}{2}\right]} a_{2j+1}\) is equal to :"),
  opts("2", "n", "1", r"\(2^{n-1}\)"),
  ["C"],
  p(r"\(\because (1 - x + x^3)^n = a_0x^0 + a_1x^1 + a_2x^2 + \ldots + a_{3n}x^{3n}\) ........(1)",
    r"Put \(x = 1\), we get",
    r"\(a_0 + a_1 + a_2 + a_3 + \ldots + a_{3n-1} + a_{3n} = 1\) ........(2)",
    r"put \(x = -1\), in (1) we get",
    r"\(a_0 - a_1 + a_2 - a_3 + \ldots + a_{3n}(-1)^{3n} = 1\) ........(3)",
    r"(2) + (3), we get",
    r"\(2[a_0 + a_2 + a_4 + \ldots] = 2\)",
    r"\(\therefore a_0 + a_2 + a_4 + \ldots + a_{2\left[\frac{3n}{2}\right]} = 1\)",
    r"\(\Rightarrow \sum_{j=0}^{\left[\frac{3n}{2}\right]} a_{2j} = 1\)",
    "now (2) - (3), we get",
    r"\(2[a_1 + a_3 + a_5 + \ldots] = 0\)",
    r"\(\Rightarrow a_1 + a_3 + a_5 + \ldots a_{\left[\frac{3n-1}{2}\right]} = 0\)",
    r"\(\Rightarrow \sum_{j=0}^{\left[\frac{3n-1}{2}\right]} a_{2j+1} = 0\)",
    r"\(\therefore \sum_{j=0}^{\left[\frac{3n}{2}\right]} a_{2j} + 4\sum_{j=0}^{\left[\frac{3n-1}{2}\right]} a_{2j+1} = 1 + 4(0) = 1\)"))

at(3)

q(3, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution of the differential equation, \(\frac{dy}{dx} + 2y\tan x = \sin x\), \(y\left(\frac{\pi}{3}\right) = 0\), then the maximum value of the function \(y(x)\) over R is equal to :"),
  opts(r"\(-\frac{15}{4}\)", r"\(\frac{1}{8}\)", r"\(\frac{1}{2}\)", "8"),
  ["B"],
  p(r"\(\frac{dy}{dx} + 2y\tan x = \sin x\)",
    r"I.F. \(= e^{\int 2\tan x\,dx} = e^{2\ln\sec x} = \sec^2 x\)",
    r"\(y(\sec^2 x) = \int \frac{\sin x}{\cos^2 x}dx\)",
    r"put \(\cos x = t\)",
    r"\(\therefore -\sin x\,dx = dt\)",
    r"\(y(\sec^2 x) = -\int \frac{dt}{t^2} = \frac{1}{t} + c = \frac{1}{\cos x} + c\)",
    r"\(y = \cos x + c\cos^2 x \Rightarrow 0 = \frac{1}{2} + c\left(\frac{1}{4}\right)\)",
    r"\(c = -2\)",
    r"\(y = \cos x - 2\cos^2 x = -2\left[\left(\cos x - \frac{1}{4}\right)^2\right] + \frac{1}{8} = \frac{1}{8} - 2\left(\cos x - \frac{1}{4}\right)^2\)",
    r"\(\therefore y_{max} = \frac{1}{8}\)"))

q(4, "Determinants",
  p(r"Let \(A = \begin{bmatrix} i & -i \\ -i & i \end{bmatrix}\), \(i = \sqrt{-1}\). Then, the system of linear equations \(A^8\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 8 \\ 64 \end{bmatrix}\) has :"),
  opts("Infinitely many solutions", "A unique solution", "Exactly two solutions", "No solution"),
  ["D"],
  p(r"\(A^2 = \begin{bmatrix} i & -i \\ -i & i \end{bmatrix}\begin{bmatrix} i & -i \\ -i & i \end{bmatrix} = \begin{bmatrix} -1-1 & 1+1 \\ 1+1 & -1-1 \end{bmatrix} = \begin{bmatrix} -2 & 2 \\ 2 & -2 \end{bmatrix} = 2\begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}\)",
    r"\(A^4 = 4\begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix} = 4\begin{bmatrix} 2 & -2 \\ -2 & 2 \end{bmatrix} = 8\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}\)",
    r"\(A^8 = 64\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = 64\begin{bmatrix} 2 & -2 \\ -2 & 2 \end{bmatrix} = 128\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}\)",
    r"Given, \(A^8\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 8 \\ 64 \end{bmatrix}\)",
    r"\(\Rightarrow 128\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 8 \\ 64 \end{bmatrix} \Rightarrow 128\begin{bmatrix} x - y \\ -x + y \end{bmatrix} = \begin{bmatrix} 8 \\ 64 \end{bmatrix}\)",
    r"So, \(x - y = 8/128\) and \(x - y = -64/128 \Rightarrow (x, y)\) has no Solution."))

at(4)

q(5, "Application of Derivatives",
  p(r"The range of \(a \in R\) for which the function \(f(x) = (4a - 3)(x + \log_e 5) + 2(a - 7)\cot\left(\frac{x}{2}\right)\sin^2\left(\frac{x}{2}\right)\), \(x \ne 2n\pi\), \(n \in N\) has critical points, is"),
  opts(r"\((-3, 1)\)", r"\([1, \infty)\)", r"\((-\infty, -1]\)", r"\(\left[-\frac{4}{3}, 2\right)\)"),
  ["D"],
  p(r"\(f(x) = (4a - 3)(x + \log_e 5) + 2(a - 7)\frac{\cos\left(\frac{x}{2}\right)}{\sin\left(\frac{x}{2}\right)}\sin^2\left(\frac{x}{2}\right)\)",
    r"\(f(x) = (4a - 3)(x + \ell n5) + (a - 7)\sin x\)",
    r"\(f'(x) = (4a - 3) + (a - 7)\cos x = 0\)",
    r"\(\cos x = \frac{-(4a - 3)}{a - 7}\)",
    r"\(\Rightarrow -1 \le \frac{3 - 4a}{a - 7} \lt 1\)",
    r"\(\frac{3 - 4a}{a - 7} \ge -1\) and \(\frac{3 - 4a}{a - 7} - 1 \lt 0\)",
    r"\(\frac{3 - 4a + a - 7}{a - 7} \ge 0\) and \(\frac{3 - 4a - a + 7}{a - 7} \lt 0\)",
    r"\(\frac{3a + 4}{a - 7} \le 0\) and \(\frac{5a - 10}{a - 7} \gt 0\)",
    r"\(a \in \left[-\frac{4}{3}, 7\right)\) and \(a \in (-\infty, 2) \cup (7, \infty)\)",
    r"\(\therefore a \in \left[-\frac{4}{3}, 2\right)\)"))

at(5)

q(6, "Continuity and Differentiability",
  p(r"Let the functions \(f : R \to R\) and \(g : R \to R\) be defined as :",
    r"\(f(x) = \begin{cases} x + 2, & x \lt 0 \\ x^2, & x \ge 0 \end{cases}\) and \(g(x) = \begin{cases} x^3 & x \lt 1 \\ 3x - 2 & x \ge 1 \end{cases}\)",
    r"Then the number of points in R where \((fog)(x)\) is NOT differentiable is equal to"),
  opts("3", "2", "0", "1"),
  ["D"],
  p(r"\(\because f(g(x)) = \begin{cases} g(x) + 2 & ; g(x) \lt 0 \\ (g(x))^2 & ; g(x) \ge 0 \end{cases}\)",
    r"\(fog(x) = \begin{cases} x^3 + 2, & x \lt 0 \\ x^6, & 0 \le x \lt 1 \\ (3x - 2)^2, & x \ge 1 \end{cases}\)",
    r"\(\because fog(x)\) is discontinuous at \(x = 0\) then non-differentiable at \(x = 0\)",
    r"at \(x = 1\)",
    r"RHD \(= \lim_{h \to 0}\frac{f(1 + h) - f(1)}{h} = \lim_{h \to 0}\frac{(3(1 + h) - 2)^2 - 1}{h} = 6\)",
    r"LHD \(= \lim_{h \to 0}\frac{f(1 - h) - f(1)}{-h} = \lim_{h \to 0}\frac{(1 - h)^6 - 1}{-h} = 6\)",
    "number of points of non-differentiability = 1"))

q(7, "Trigonometric Functions",
  p(r"If for \(x \in \left(0, \frac{\pi}{2}\right)\), \(\log_{10}\sin x + \log_{10}\cos x = -1\) and \(\log_{10}(\sin x + \cos x) = \frac{1}{2}(\log_{10}n - 1)\), \(n \gt 0\), then the value of n is equal to :"),
  opts("20", "16", "9", "12"),
  ["D"],
  p(r"\(\log_{10}\sin x + \log_{10}\cos x = -1\) .......(1)",
    r"\(\log_{10}(\sin x + \cos x) = \frac{1}{2}(\log_{10}n - 1)\) .......(2)",
    "from (1),",
    r"\(\log_{10}(\sin x \cdot \cos x) = -1 \Rightarrow \sin x \cdot \cos x = \frac{1}{10}\)",
    "from (2),",
    r"\(\log_{10}(\sin x + \cos x) = \frac{1}{2}(\log_{10}n - \log_{10}10)\)",
    r"\(\Rightarrow \log_{10}(\sin x + \cos x)^2 = \log_{10}\frac{n}{10} \Rightarrow 1 + 2\sin x \cdot \cos x = \frac{n}{10}\)",
    r"\(\Rightarrow \frac{12}{10} = \frac{n}{10} \Rightarrow n = 12\)"))

at(6)

q(8, "Conic Sections",
  p(r"If the three normals drawn to the parabola, \(y^2 = 2x\) pass through the point \((a, 0)\) \(a \ne 0\), then 'a' must be greater than :"),
  opts(r"\(\frac{1}{2}\)", "1", "-1", r"\(-\frac{1}{2}\)"),
  ["B"],
  p("Using standard result",
    r"\(h \gt 2a\)",
    r"\(\Rightarrow a \gt 2\left(\frac{1}{2}\right) \Rightarrow a \gt 1\)"))

q(9, "Probability",
  p("A pack of cards has one card missing. Two cards are drawn randomly and are found to be spades. The probability that the missing card is not a spade, is :"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{22}{425}\)", r"\(\frac{52}{867}\)", r"\(\frac{39}{50}\)"),
  ["D"],
  p(r"Missing card spade + Missing card not spade",
    r"\(= \frac{{}^{13}C_1}{{}^{52}C_1} \cdot \frac{{}^{12}C_2}{{}^{51}C_2} + \frac{{}^{39}C_1}{{}^{52}C_1} \cdot \frac{{}^{13}C_2}{{}^{51}C_2}\)",
    r"Required Probability \(= \dfrac{\frac{39}{52} \times \frac{{}^{13}C_2}{{}^{51}C_2}}{\frac{13}{52} \cdot \frac{{}^{12}C_2}{{}^{51}C_2} + \frac{39}{52} \cdot \frac{{}^{13}C_2}{{}^{51}C_2}}\)",
    r"\(= \frac{39 \times 13 \times 12}{13 \times 12 \times 11 + 39 \times 13 \times 12} = \frac{39}{11 + 39} = \frac{39}{50}\)"))

q(10, "Vector Algebra",
  p(r"Let a vector \(\alpha\hat{i} + \beta\hat{j}\) be obtained by rotating the vector \(\sqrt{3}\,\hat{i} + \hat{j}\) by an angle \(45^\circ\) about the origin in counterclockwise direction in the first quadrant. Then the area of triangle having vertices \((\alpha, \beta)\), \((0, \beta)\) and \((0, 0)\) is equal to :"),
  opts("1", r"\(\frac{1}{2}\)", r"\(2\sqrt{2}\)", r"\(\frac{1}{\sqrt{2}}\)"),
  ["B"],
  p(img(10, 7, (150, 115, 430, 320), "Argand-type plane with Im and Real axes: the point (root 3, 1) at distance r = 2 and angle 30 degrees from the Real axis, the rotated point (alpha, beta) at a further 45 degrees, and the point (0, beta) on the Im axis"),
    r"\((\alpha, \beta) \equiv (2\cos75^\circ, 2\sin75^\circ)\)",
    r"area \(= \frac{1}{2} \times 2\cos75^\circ \times 2\sin75^\circ = \sin(150^\circ) = \frac{1}{2}\)"))

at(7)

q(11, "Inverse Trigonometric Functions",
  p(r"Let \(S_k = \sum_{r=1}^{k}\tan^{-1}\left(\frac{6^r}{2^{2r+1} + 3^{2r+1}}\right)\). Then \(\lim_{k \to \infty} S_k\) is equal to"),
  opts(r"\(\cot^{-1}\left(\frac{3}{2}\right)\)", r"\(\frac{\pi}{2}\)", r"\(\tan^{-1}\left(\frac{3}{2}\right)\)", r"\(\tan^{-1}(3)\)"),
  ["A"],
  p(r"\(S_n = \sum_{r=1}^{n}\tan^{-1}\left(\frac{\frac{3^r}{2^{r+1}}}{1 + \left(\frac{3}{2}\right)^{2r+1}}\right) = \sum_{r=1}^{n}\tan^{-1}\left(\frac{\left(\frac{3}{2}\right)^{r+1} - \left(\frac{3}{2}\right)^r}{1 + \left(\frac{3}{2}\right)^{r+1} \cdot \left(\frac{3}{2}\right)^r}\right) = \sum_{r=1}^{n}\left[\tan^{-1}\left(\frac{3}{2}\right)^{r+1} - \tan^{-1}\left(\frac{3}{2}\right)^r\right]\)",
    r"\(= \left[\tan^{-1}\left(\frac{3}{2}\right)^2 - \tan^{-1}\frac{3}{2}\right] + \left[\tan^{-1}\left(\frac{3}{2}\right)^3 - \tan^{-1}\left(\frac{3}{2}\right)^2\right] + \ldots + \left[\tan^{-1}\left(\frac{3}{2}\right)^{n+1} - \tan^{-1}\left(\frac{3}{2}\right)^n\right]\)",
    r"\(= \tan^{-1}\left(\frac{3}{2}\right)^{n+1} - \tan^{-1}\frac{3}{2} \Rightarrow \lim_{n \to \infty}\frac{\pi}{2} - \tan^{-1}\frac{3}{2} = \cot^{-1}\left(\frac{3}{2}\right)\)"))

q(12, "Binomial Theorem",
  p(r"If n is the number of irrational terms in the expansion of \(\left(3^{1/4} + 5^{1/8}\right)^{60}\), then \((n - 1)\) is divisible by :"),
  opts("26", "7", "30", "8"),
  ["A"],
  p(r"\(T_{r+1} = {}^{60}C_r\left(3^{1/4}\right)^{60-r}\left(5^{1/8}\right)^r\)",
    r"\(= {}^{60}C_r\,3^{\frac{60-r}{4}}\,5^{\frac{r}{8}}\)",
    r"for rational term \(r = 0, 8, 16, \ldots\ldots 56\)",
    "Number of rational terms = 8",
    r"Irrational terms \(= 61 - 8 = 53 = n\)",
    r"So, \(n - 1 = 52\) is divisible by 26"))

at(8)

q(13, "Three Dimensional Geometry",
  p(r"If for \(a \gt 0\), the feet of perpendiculars from the point \(A(a, -2a, 3)\) and \(B(0, 4, 5)\) on the plane \(\ell x + my + nz = 0\) are points \(C(0, -a, -1)\) and D respectively, then the length of line segment CD is equal to :"),
  opts(r"\(\sqrt{66}\)", r"\(\sqrt{31}\)", r"\(\sqrt{55}\)", r"\(\sqrt{41}\)"),
  ["A"],
  p(img(13, 8, (170, 385, 620, 642), "Plane ℓx + my + nz = 0 drawn as a parallelogram, with point A(a, -2a, 3) above it and a vertical perpendicular from A meeting the plane at the foot C(0, -a, -1)"),
    r"\(\because\) direction ratios of AC (i.e. normal) are \(a, -a, 4\)",
    r"\(\therefore \ell = a,\ m = -a,\ n = 4\)",
    r"\(\because C(0, -a, -1)\) lies on the plane \(\ell x + my + nz = 0\)",
    r"\(\Rightarrow -am - n = 0\)",
    r"\(\Rightarrow -a(-a) - 4 = 0 \Rightarrow a^2 = 4 \Rightarrow a = 2\) (as \(a \gt 0\))",
    r"\(\therefore \ell = 2,\ m = -2,\ n = 4\) and \(C(0, -2, -1)\)",
    r"\(\therefore\) equation of plane : \(2x - 2y + 4z = 0\)",
    r"\(\Rightarrow x - y + 2z = 0\)",
    r"Let \(D(\alpha, \beta, \gamma)\)",
    r"\(\therefore \frac{\alpha - 0}{1} = \frac{\beta - 4}{-1} = \frac{\gamma - 5}{2} = -\left(\frac{0 - 4 + 10}{1 + 1 + 4}\right)\)",
    r"\(\Rightarrow \frac{\alpha}{1} = \frac{\beta - 4}{-1} = \frac{\gamma - 5}{2} = -1\)",
    r"\(\therefore \alpha = -1,\ \beta = 5,\ \gamma = 3\)",
    r"\(\therefore D(-1, 5, 3)\) and \(C(0, -2, -1)\)",
    r"\(\therefore CD = \sqrt{1 + 49 + 16} = \sqrt{66}\)"))

q(14, "Complex Numbers and Quadratic Equations",
  p(r"Let a complex number z, \(|z| \ne 1\), satisfy \(\log_{\frac{1}{\sqrt{2}}}\left(\frac{|z| + 11}{(|z| - 1)^2}\right) \le 2\). Then the largest value of \(|z|\) is equal to"),
  opts("5", "8", "6", "7"),
  ["D"],
  p(r"\(\log_{\frac{1}{\sqrt{2}}}\frac{|z| + 11}{(|z| - 1)^2} \le 2\)",
    r"\(\Rightarrow \frac{|z| + 11}{(|z| - 1)^2} \le \frac{1}{2}\)",
    r"\(\Rightarrow 2|z| + 22 \le |z|^2 - 2|z| + 1\)",
    r"\(\Rightarrow 0 \le |z|^2 - 4|z| - 21\)",
    r"\(\Rightarrow 0 \le (|z| - 7)(|z| + 3)\)",
    r"\(\Rightarrow 0 \le (|z| - 7)\)",
    r"\(\therefore |z| \ge 0\)",
    r"So, \(|z|_{min} = 7\)"),
  note="The printed working reverses the inequality when removing the logarithm of base 1/sqrt(2), and ends with '|z| min = 7' although the question asks for the largest value. The keyed answer (4) is 7, which is the correct largest value.")

at(9)

q(15, "Complex Numbers and Quadratic Equations",
  p(r"The number of elements in the set \(\{x \in R : (|x| - 3)\,|x + 4| = 6\}\) is equal to :"),
  opts("2", "1", "3", "4"),
  ["A"],
  p(r"<b>Case-I :</b> \(x \lt -4\)",
    r"\((3 + x)(x + 4) = -6\)",
    r"\(\Rightarrow 3x + x^2 + 12 + 4x = -6 \Rightarrow x^2 + 7x + 18 = 0\)",
    r"\(\because D \lt 0\)",
    r"\(\therefore\) no solution",
    r"<b>Case-II :</b> \(-4 \le x \lt 0\)",
    r"\((3 + x)(x + 4) = 6\)",
    r"\(\Rightarrow 3x + x^2 + 12 + 4x = 6 \Rightarrow x^2 + 7x + 6 = 0\)",
    r"\(\Rightarrow (x + 1)(x + 6) = 0\)",
    r"\(x = -1,\ x = -6\) (rejected)",
    r"<b>Case-III :</b> \(x \ge 0\)",
    r"\((3 - x)(x + 4) = 6\)",
    r"\(\Rightarrow 3x - x^2 + 12 - 4x = 6\)",
    r"\(\Rightarrow x^2 + x - 6 = 0\)",
    r"\(\Rightarrow (x + 3)(x - 2) = 0\)",
    r"\(x = 2,\ x = -3\) (rejected)",
    r"\(\therefore\) Total number of solutions are 2"))

q(16, "Vector Algebra",
  p(r"Let the position vectors of two points P and Q be \(3\hat{i} - \hat{j} + 2\hat{k}\) and \(\hat{i} + 2\hat{j} - 4\hat{k}\), respectively. Let R and S be two points such that the direction ratios of lines PR and QS are \((4, -1, 2)\) and \((-2, 1, -2)\), respectively. Let lines PR and QS intersect at T. If the vector \(\overrightarrow{TA}\) is perpendicular to both \(\overrightarrow{PR}\) and \(\overrightarrow{QS}\) and the length of vector \(\overrightarrow{TA}\) is \(\sqrt{5}\) units, then the modulus of a position vector of A is"),
  opts(r"\(\sqrt{482}\)", r"\(\sqrt{227}\)", r"\(\sqrt{5}\)", r"\(\sqrt{171}\)"),
  ["D"],
  p(img(16, 10, (170, 120, 570, 320), "Two lines crossing at T, one through P(3, -1, 2) and R, the other through Q(1, 2, -4) and S"),
    r"\(\because\) equation of line PR : \(\vec{r} = (3\hat{i} - \hat{j} + 2\hat{k}) + \lambda(4\hat{i} - \hat{j} + 2\hat{k})\)",
    r"and equation of line QS : \(\vec{r} = (\hat{i} + 2\hat{j} - 4\hat{k}) + \mu(-2\hat{i} + \hat{j} - 2\hat{k})\)",
    "now for the point of intersection of PR and QS",
    r"\(3 + 4\lambda = 1 - 2\mu\) ; \(-1 - \lambda = 2 + \mu\) ; \(2 + 2\lambda = -4 - 2\mu\)",
    r"\(4\lambda + 2\mu + 2 = 0\) ...(1) \(\quad \lambda + \mu + 3 = 0\) ...(2) \(\quad \lambda + \mu + 3 = 0\) ...... (3)",
    "solving (1) and (2) we get",
    r"\(\lambda = 2\) ; \(\mu = -5\)",
    r"\(\therefore T(11, -3, 6)\) (obtained by substituting \(\lambda = 2\) in PR)",
    r"\(\because\) dr's of PR are : \(4, -1, 2\) \(\therefore\) a vector parallel to PR is \(\vec{b} = (4\hat{i} - \hat{j} + 2\hat{k})\)",
    r"\(\because\) dr's of QS are : \(-2, 1, -2\) \(\therefore\) a vector parallel to QS \(\vec{a} = (-2\hat{i} + \hat{j} - 2\hat{k})\)",
    r"\(\because \overrightarrow{TA} \cdot \overrightarrow{PR} = 0\) and \(\overrightarrow{TA} \cdot \overrightarrow{QS} = 0\)",
    r"\(\Rightarrow \overrightarrow{TA} \parallel (\overrightarrow{PR} \times \overrightarrow{QS})\) \(\because \vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 4 & -1 & 2 \\ -2 & 1 & -2 \end{vmatrix} \Rightarrow \hat{i}(0) - \hat{j}(-4) + \hat{k}(2) = 4\hat{j} + 2\hat{k}\)",
    r"\(\therefore\) Let \(\overrightarrow{TA} = \lambda(4\hat{j} + 2\hat{k})\)",
    r"\(\because |\overrightarrow{TA}| = |\lambda|\sqrt{16 + 4} = \sqrt{5}\)",
    r"\(\Rightarrow |\lambda|\,2\sqrt{5} = \sqrt{5} \Rightarrow |\lambda| = \frac{1}{2}\)",
    r"\(\therefore \overrightarrow{TA} = \pm(2\hat{j} + \hat{k})\)",
    r"\(\because \overrightarrow{TA} = (\text{p.v. of A}) - (\text{p.v. of T})\)",
    r"\(\pm(2\hat{j} + \hat{k}) = \vec{p} - (11\hat{i} - 3\hat{j} + 6\hat{k}) \Rightarrow \vec{p} = 11\hat{i} - \hat{j} + 7\hat{k}\) or \(\vec{p} = 11\hat{i} - 5\hat{j} + 5\hat{k}\)",
    r"\(= \vec{p}\) (p.v. of A)",
    r"\(\therefore |\vec{p}| = \sqrt{121 + 1 + 49} = \sqrt{171}\)"))

q(17, "Trigonometric Functions",
  p(r"The number of roots of the equation, \((81)^{\sin^2 x} + (81)^{\cos^2 x} = 30\) in the interval \([0, \pi]\) is equal to :"),
  opts("8", "3", "2", "4"),
  ["D"],
  p(r"\(81^{\sin^2 x} + 81^{\cos^2 x} = 30\)",
    r"Let \(81^{\sin^2 x} = y\)",
    r"\(\therefore y + \frac{81}{y} = 30\)",
    r"\(\Rightarrow y^2 + 81 = 30y\)",
    r"\(y^2 - 30y + 81 = 0\)",
    r"\(y = 3,\ y = 27\)",
    r"\(81^{\sin^2 x} = 3,\ 27\)",
    r"\(3^{4\sin^2 x} = 3^1,\ 3^3\)",
    r"\(\therefore \sin^2 x = \frac{1}{4},\ \frac{3}{4}\)",
    r"\(\therefore \sin x = \frac{1}{2},\ \frac{\sqrt{3}}{2}\)",
    "4 solutions."))

at(10)

q(18, "Sets",
  p("Which of the following Boolean expression is a tautology ?"),
  opts(r"\((p \wedge q) \wedge (p \to q)\)", r"\((p \wedge q) \vee (p \vee q)\)",
       r"\((p \wedge q) \to (p \to q)\)", r"\((p \wedge q) \vee (p \to q)\)"),
  ["C"],
  p("Using truth table diagram,",
    r"""<table><tr><th>p</th><th>q</th><th>\(p \vee q\)</th><th>\(p \wedge q\)</th><th>\(p \to q\)</th><th>Option(1)</th><th>Option(2)</th><th>Option(3)</th><th>Option(4)</th></tr>
<tr><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>
<tr><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td></tr>
<tr><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td></tr>
<tr><td>F</td><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>F</td></tr></table>"""))

q(19, "Statistics",
  p(r"Consider three observations a, b and c such that \(b = a + c\). If the standard deviation of \(a + 2,\ b + 2,\ c + 2\) is d, then which of the following is true ?"),
  opts(r"\(b^2 = 3(a^2 + c^2 + d^2)\)", r"\(b^2 = 3(a^2 + c^2) - 9d^2\)", r"\(b^2 = a^2 + c^2 + 3d^2\)", r"\(b^2 = 3(a^2 + c^2) + 9d^2\)"),
  ["B"],
  p(r"\(\sigma^2 = \frac{a^2 + b^2 + c^2}{3} - \left(\frac{a + b + c}{3}\right)^2\)",
    r"\(d^2 = \frac{a^2 + b^2 + c^2}{3} - \left(\frac{2b}{3}\right)^2\)",
    r"\(d^2 = \frac{a^2 + b^2 + c^2}{3} - \frac{4b^2}{9}\)",
    r"\(d^2 = \frac{3(a^2 + b^2 + c^2) - 4b^2}{9}\)",
    r"\(9d^2 = 3(a^2 + c^2) - b^2\)",
    r"\(b^2 = 3(a^2 + c^2) - 9d^2\)"))

at(11)

q(20, "Three Dimensional Geometry",
  p(r"Let P be a plane \(\ell x + my + nz = 0\) containing the line \(\frac{1 - x}{1} = \frac{y + 4}{2} = \frac{z + 2}{3}\). If plane P divides the line segment AB joining points \(A(-3, -6, 1)\) and \(B(2, 4, -3)\) in ratio \(k : 1\) then the value of k is equal to :"),
  opts("2", "1.5", "4", "3"),
  ["A"],
  p(r"\(\frac{x - 1}{-1} = \frac{y + 4}{2} = \frac{z + 2}{3}\) ......(1)",
    r"\(\ell x + my + nz = 0\) ......(2)",
    r"\(\because\) line (1) lies in the plane",
    r"\(\Rightarrow \ell - 4m - 2n = 0\) (as \((1, -4, -2)\) lies on plane (2))",
    r"and \(-\ell + 2m + 3n = 0\) (as line is perpendicular to plane)",
    r"\(\therefore \frac{\ell}{12 + 4} = \frac{m}{2 - 3} = \frac{n}{2 - 4}\)",
    r"\(\Rightarrow \frac{\ell}{-8} = \frac{m}{-1} = \frac{n}{-2} \Rightarrow \frac{\ell}{8} = \frac{m}{1} = \frac{n}{2}\)",
    r"\(\therefore\) Equation of plane is \(8x + y + 2z = 0\) : P",
    r"A and B are \((-3, -6, 1)\) and \((2, 4, -3)\); the plane meets AB at R, dividing it in the ratio \(k : 1\).",
    r"\(\therefore R\left(\frac{2k - 3}{k + 1},\ \frac{4k - 6}{k + 1},\ \frac{-3k + 1}{k + 1}\right)\) lies on the plane P",
    r"\(\therefore \frac{8(2k - 3)}{k + 1} + \frac{4k - 6}{k + 1} + \frac{2(-3k + 1)}{k + 1} = 0\)",
    r"\(\Rightarrow 16k - 24 + 4k - 6 + (-6k) + 2 = 0\)",
    r"\(\Rightarrow 14k = 28 \Rightarrow k = 2\)",
    "Ans. 1"))

q(21, "Integrals",
  p(r"Let \(f : (0, 2) \to R\) be defined as \(f(x) = \log_2\left(1 + \tan\left(\frac{\pi x}{4}\right)\right)\). Then, \(\lim_{n \to \infty}\frac{2}{n}\left(f\left(\frac{1}{n}\right) + f\left(\frac{2}{n}\right) + \ldots + f(1)\right)\) is equal to"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\lim_{n \to \infty}\frac{2}{n}\sum_{r=1}^{n} f(r/n)\)",
    r"\(\lim_{n \to \infty}\frac{2}{n}\sum_{r=1}^{n}\log_2\left(1 + \tan\left(\frac{\pi}{4} \cdot \frac{r}{n}\right)\right)\)",
    r"\(I = 2\int_0^1 \log_2\left(1 + \tan\left(\frac{\pi}{4}x\right)\right)dx\) \quad Let \(\frac{\pi}{4}x = t \Rightarrow dx = \frac{4}{\pi}dt\)",
    r"\(I = \frac{8}{\pi}\int_0^{\pi/4}\log_2(1 + \tan t)\,dt\) ......(1) \quad \(t \to \frac{\pi}{4} - t\)",
    r"\(I = \frac{8}{\pi}\int_0^{\pi/4}\log_2\left(1 + \tan\left(\frac{\pi}{4} - t\right)\right)dt\)",
    r"\(I = \frac{8}{\pi}\int_0^{\pi/4}\log_2\left(1 + \frac{1 - \tan t}{1 + \tan t}\right)dt\)",
    r"\(I = \frac{8}{\pi}\int_0^{\pi/4}\log_2\left(\frac{2}{1 + \tan t}\right)dt\)",
    r"\(I = \frac{8}{\pi}\int_0^{\pi/4}\log_2(2)\,dt - \frac{8}{\pi}\int_0^{\pi/4}\log_2(1 + \tan t)\,dt\) ......(2)",
    "(1) and (2) equation",
    r"\(2I = \frac{8}{\pi}\int_0^{\pi/4}1\,dt = \frac{8}{\pi} \times \frac{\pi}{4} \Rightarrow I = 1\)"))

at(12)

q(22, "Conic Sections",
  p(r"Let ABCD be a square of side of unit length. Let a circle \(C_1\) centred at A with unit radius is drawn. Another circle \(C_2\) which touches \(C_1\) and the lines AD and AB are tangent to it, is also drawn. Let a tangent line from the point C to the circle \(C_2\) meet the side AB at E. If the length of EB is \(\alpha + \sqrt{3}\beta\), where \(\alpha, \beta\) are integers, then \(\alpha + \beta\) is equal to"),
  [],
  {"value": 1, "tolerance": 0},
  p(img(22, 14, (190, 205, 650, 520), "Coordinate axes with square ABCD, A at the origin, B(1, 0), C(1, 1), D(0, 1); dashed circle C1 centred at A with unit radius; circle C2 with centre T and radius r inside the square touching AB, AD and C1 at P; a tangent from C to C2 touching it at Q and meeting AB at E"),
    r"T : centre of circle \(C_2\)",
    r"r : radius of circle \(C_2\)",
    r"Let \(\angle ACE = \theta\)",
    r"\(\therefore \angle ECB = \frac{\pi}{4} - \theta\) as \(\angle ACB = \frac{\pi}{4}\)",
    r"\(AP = AT + TP\)",
    r"\(1 = r\sqrt{2} + r \Rightarrow r = \sqrt{2} - 1\)",
    r"\(\because\) In \(\triangle CQT\), \(\sin\theta = \frac{TQ}{CT} = \frac{r}{CT}\)",
    r"\(\because CT = AC - AT\)",
    r"\(\therefore CT = \sqrt{2} - r\sqrt{2} = \sqrt{2} - \sqrt{2}(\sqrt{2} - 1) = 2\sqrt{2} - 2 = 2(\sqrt{2} - 1)\)",
    r"\(\therefore \sin\theta = \frac{r}{CT} = \frac{\sqrt{2} - 1}{2(\sqrt{2} - 1)} = \frac{1}{2}\)",
    r"\(\therefore \theta = 30^\circ\)",
    r"\(\therefore \angle ECB = \frac{\pi}{4} - \frac{\pi}{6} = \frac{\pi}{12}\)",
    r"\(\because\) In \(\triangle CBE\), \(\tan\frac{\pi}{12} = \frac{EB}{BC} = EB\)",
    r"\(\therefore EB = 2 - \sqrt{3}\)",
    r"\(\therefore \alpha = 2,\ \beta = -1\)",
    r"\(\therefore \alpha + \beta = 1\)"),
  note="The PDF prints this question's number as 2 (a misprint; it follows question 21 in the numerical section). Numbered 22 here.")

at(14)

q(23, "Determinants",
  p(r"Let \(P = \begin{bmatrix} -30 & 20 & 56 \\ 90 & 140 & 112 \\ 120 & 60 & 14 \end{bmatrix}\) and \(A = \begin{bmatrix} 2 & 7 & \omega^2 \\ -1 & -\omega & 1 \\ 0 & -\omega & -\omega + 1 \end{bmatrix}\) where \(\omega = \frac{-1 + i\sqrt{3}}{2}\) and \(I_3\) be the identity matrix of order 3. If the determinant of the matrix \((P^{-1}AP - I_3)^2\) is \(\alpha\omega^2\), then the value of \(\alpha\) is equal to"),
  [],
  {"value": 36, "tolerance": 0},
  p(r"\(P = \begin{bmatrix} -30 & 20 & 56 \\ 90 & 140 & 112 \\ 120 & 60 & 14 \end{bmatrix}\) and \(A = \begin{bmatrix} 2 & 7 & \omega^2 \\ -1 & -\omega & 1 \\ 0 & -\omega & -\omega + 1 \end{bmatrix}\)",
    r"\(\because |(P^{-1}AP - I)^2| = |P^{-1}AP - I|^2\) \quad \(\because I = P^{-1}P\)",
    r"\(= |P^{-1}AP - P^{-1}P|^2\)",
    r"\(= |P^{-1}(AP - P)|^2 = (|P^{-1}||AP - P|)^2\)",
    r"\(= |P^{-1}|^2|(A - I)||P|^2\)",
    r"\(= \frac{1}{|P|^2}|A - I|^2|P|^2 = |A - I|^2\)",
    r"\(\because A - I = \begin{bmatrix} 1 & 7 & \omega^2 \\ -1 & -\omega - 1 & 1 \\ 0 & -\omega & -\omega \end{bmatrix}\)",
    r"\(\therefore |A - I| = \begin{vmatrix} 1 & 7 & \omega^2 \\ -1 & -\omega - 1 & 1 \\ 0 & -\omega & -\omega \end{vmatrix}\) \quad apply \(R_2 \to R_2 + R_1\)",
    r"\(= \begin{vmatrix} 1 & 7 & \omega^2 \\ 0 & -\omega + 6 & 1 + \omega^2 \\ 0 & -\omega & -\omega \end{vmatrix}\)",
    r"\(= 1(\omega^2 - 6\omega + \omega + \omega^3)\) \quad \(\because 1 + \omega + \omega^2 = 0\) and \(\omega^3 = 1\)",
    r"\(= (-6\omega)\)",
    r"\(\therefore |A - I|^2 = (-6\omega)^2 = 36\omega^2\)",
    r"\(\therefore \alpha = 36\)"),
  note="The PDF prints this question's number as 3 (a misprint; it follows question 21 in the numerical section). Numbered 23 here.")

at(15)

q(24, "Application of Integrals",
  p(r"Let the curve \(y = y(x)\) be the solution of the differential equation \(\frac{dy}{dx} = 2(x + 1)\). If the numerical value of area bounded by the curve \(y = y(x)\) and x-axis is \(\frac{4\sqrt{8}}{3}\), then the value of \(y(1)\) is equal to"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\frac{dy}{dx} = 2(x + 1)\)",
    r"\(\Rightarrow y = x^2 + 2x + c\)",
    img(24, 16, (170, 500, 400, 660), "Upward parabola crossing the x-axis at A and D, with the region between the parabola and the x-axis shaded; a dashed rectangle ABCD is drawn with B and C below A and D at the level of the vertex"),
    r"Area of shaded region \(= \frac{2}{3} \times\) area of rectangle \(ABCD = \frac{2}{3}(AD \times AB)\)",
    r"\(AD\) = Difference of root \(= \frac{\sqrt{D}}{|1|} = \sqrt{D}\)",
    r"\(AB = -\frac{D}{4 \times 1} = -\frac{D}{4}\) \quad D is discriminant of \(y(x)\).",
    r"\(\Rightarrow\) Area of shaded region \(= \left|\frac{2}{3} \times -\frac{D}{4}\sqrt{D}\right| = \frac{4\sqrt{8}}{3}\)",
    r"\(\Rightarrow D = 8\), \(\Rightarrow (2)^2 - 4c = 8\)",
    r"\(\Rightarrow c = -1\).",
    r"\(\Rightarrow y(x) = x^2 + 2x - 1\)",
    r"So, \(y(1) = 2\)."),
  note="The PDF prints this question's number as 4 (a misprint; it follows question 21 in the numerical section). Numbered 24 here.")

at(17)

q(25, "Matrices",
  p(r"The total number of \(3 \times 3\) matrices A having entries from the set \(\{0, 1, 2, 3\}\) such that the sum of all the diagonal entries of \(AA^T\) is 9, is equal to :"),
  [],
  {"value": 766, "tolerance": 0},
  p(r"Let A be \(\begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix}\)",
    r"Sum of diagonal elements of \(AA^T = 9\)",
    r"Then \(a^2 + b^2 + c^2 + d^2 + e^2 + f^2 + g^2 + h^2 + i^2 = 9\)",
    "from 0, 1, 2, 3 is squares will be 0, 1, 4, 9",
    r"<b>Case-1 :</b> One 9 eight 0 \(\to\) 9 matrix = 9",
    r"<b>Case-2</b> Nine 1 \(\to\) 1 matrix = 1",
    r"Two 4 one 1 six 0 \(\to {}^9C_2 \cdot {}^7C_1 = 252\)",
    r"One 4 five 1 Three 0 \(\to {}^9C_1 \cdot {}^8C_5 = 504\)",
    "Then total matrix will be 766."),
  note="The PDF prints this question's number as 5 (a misprint; it follows question 21 in the numerical section). Numbered 25 here.")

q(26, "Sequences and Series",
  p("Consider an arithmetic series and a geometric series having four initial terms from the set {11, 8, 21, 16, 26, 32, 4}. If the last terms of these series are the maximum possible four digit numbers, then the number of common terms in these two series is equal to"),
  [],
  {"value": 3, "tolerance": 0},
  p("A.P. 11, 16, 21, 26, ..........., 9996",
    "G.P. 4, 8, 16, 32, ..........., 8192",
    r"\(\because\) General term of an A.P. is \(T_n = 5n + 6,\ n \in N\)",
    r"and General term of G.P. is \(T_m = 2^{m+1},\ m \in N\)",
    r"For common terms \(2^{m+1} = 5n + 6\)",
    r"\(\Rightarrow 5n = 2^{m+1} - 6\)",
    r"\(\therefore\) unit's digit in \(2^{m+1}\) must be equal to 6",
    r"\(\therefore 2^{m+1} = 16,\ 256,\ 4096\)",
    r"\(\therefore\) Only 3 terms will be common is both series"),
  note="The PDF prints this question's number as 6 (a misprint; it follows question 21 in the numerical section). Numbered 26 here.")

q(27, "Limits and Derivatives",
  p(r"If \(\lim_{x \to 0}\frac{ae^x - b\cos x + ce^{-x}}{x\sin x} = 2\), then \(a + b + c\) is equal to"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\lim_{x \to 0}\dfrac{a\left(1 + x + \frac{x^2}{2!} + \ldots\right) - b\left(1 - \frac{x^2}{2!} + \frac{x^4}{4!} \ldots\right) + c\left(1 - x + \frac{x^2}{2!} + \ldots\right)}{x^2\left(\frac{\sin x}{x}\right)} = 2\)",
    r"\(\Rightarrow \lim_{x \to 0}\dfrac{(a - b + c) + (a - c)x + \left(\frac{a}{2} + \frac{b}{2} + \frac{c}{2}\right)x^2 + \ldots}{x^2\left(\frac{\sin x}{x}\right)} = 2\)",
    r"\(\Rightarrow a - b + c = 0\) &amp; \(a - c = 0\) &amp; \(\frac{a + b + c}{2} = 2\) \(\Rightarrow a + b + c = 4\)"),
  note="The PDF prints this question's number as 7 (a misprint; it follows question 21 in the numerical section). Numbered 27 here.")

at(18)

q(28, "Application of Derivatives",
  p(r"If the normal to the curve \(y(x) = \int_0^x (2t^2 - 15t + 10)\,dt\) at a point \((a, b)\) is parallel to the line \(x + 3y = -5\), \(a \gt 1\), then the value of \(|a + 6b|\) is equal to"),
  [],
  {"value": 406, "tolerance": 0},
  p(r"\(f(x) = \int_0^x (2t^2 - 15t + 10)\,dt\)",
    r"\(f(x) = \frac{2x^3}{3} - \frac{15x^2}{2} + 10x\)",
    r"\(f'(x) = 2x^2 - 15x + 10\)",
    r"\(f'(x)|_a = 2a^2 - 15a + 10\)",
    r"Since slope of normal at \((a, b) = \frac{-1}{f'(x)|_a}\)",
    r"\(\Rightarrow \frac{-1}{(2a^2 - 15a + 10)} = \frac{-1}{3} \Rightarrow 2a^2 - 15a + 10 = 3\)",
    r"\(\Rightarrow 2a^2 - 14a - a + 7 = 0 \Rightarrow (2a - 1)(a - 7) = 0\)",
    r"\(\Rightarrow a = 7,\ a = \frac{1}{2}\) (Rejected) \(\Rightarrow a = 7\)",
    r"So, \(b = \frac{2 \times 7^3}{3} - \frac{15 \times 7^2}{2} + 10 \times 7\)",
    r"\(b = -\frac{413}{6} \Rightarrow |a + 6b| = |7 - 413| = 406\)"),
  note="The PDF prints this question's number as 8 (a misprint; it follows question 21 in the numerical section). Numbered 28 here.")

q(29, "Complex Numbers and Quadratic Equations",
  p(r"Let z and \(\omega\) be two complex numbers such that \(\omega = z\bar{z} - 2z + 2\), \(\left|\frac{z + i}{z - 3i}\right| = 1\) and \(\mathrm{Re}(\omega)\) has minimum value. Then the minimum value of \(n \in N\) for which \(\omega^n\) is real, is equal to"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\omega = z\bar{z} - 2z + 2\) and \(\left|\frac{z + i}{z - 3i}\right| = 1\)",
    r"\(\Rightarrow |z + i| = |z - 3i|\)",
    r"\(\Rightarrow\) locus of z is perpendicular bisector of line segment joining \((0, -1)\) and \((0, 3)\) i.e. locus of z is \(y = 1\)",
    r"\(\therefore\) Let \(z = x + i,\ x \in R\)",
    r"\(\therefore \omega = (x + i)(x - i) - 2(x + i) + 2\)",
    r"\(\Rightarrow \omega = x^2 + 1 - 2x - 2i + 2\)",
    r"\(\Rightarrow \omega = (x^2 - 2x + 3) - 2i\)",
    r"\(\Rightarrow \omega = ((x - 1)^2 + 2) - 2i\) \quad \(\therefore \mathrm{Re}(\omega) = (x - 1)^2 + 2\)",
    r"\(\because \mathrm{Re}(\omega)\) has minimum value \(\Rightarrow x = 1\)",
    r"\(\therefore \omega = 2 - 2i = 2(1 - i)\)",
    r"\(\therefore \omega = 2\sqrt{2}\,e^{-i\left(\frac{\pi}{4}\right)}\)",
    r"\(\therefore \omega^n = (2\sqrt{2})^n e^{-i\left(\frac{n\pi}{4}\right)}\)",
    r"\(\therefore\) Least natural value of n, for which \(\omega^n\) is real is = 4"),
  note="The PDF prints this question's number as 9 (a misprint; it follows question 21 in the numerical section). Numbered 29 here.")

at(19)

q(30, "Integrals",
  p(r"Let \(f : R \to R\) be a continuous function such that \(f(x) + f(x + 1) = 2\) for all \(x \in R\). If \(I_1 = \int_0^8 f(x)\,dx\) and \(I_2 = \int_{-1}^3 f(x)\,dx\), then the value of \(I_1 + 2I_2\) is equal to"),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(f(x) + f(x + 1) = 2\) .....(i)",
    r"\(x \to x + 1\)",
    r"\(f(x + 1) + f(x + 2) = 2\) .....(ii)",
    "equation (i) - (ii)",
    r"\(f(x) = f(x + 2)\)",
    r"\(f(x)\) is periodic with period 2",
    r"\(I_1 = 2 \cdot \int_0^2 f(x)\,dx,\quad I_2 = 4 \cdot \int_0^2 f(x)\,dx\)",
    r"\(I_2 = 2 \cdot I_1\)",
    r"\(I_1 = 2\left[\int_0^1 f(x)\,dx + \int_1^2 f(x)\,dx\right] = 2\left[\int_0^1 f(x)\,dx + \int_0^1 f(x + 1)\,dx\right] = 2\left[\int_0^1 f(x)\,dx + \int_0^1 (2 - f(x))\,dx\right]\)",
    r"\(= 2\left[\int_0^1 f(x)\,dx + \int_0^1 2\,dx - \int_0^1 f(x)\,dx\right] = 4\)",
    r"\(\Rightarrow I_1 + 2I_2 = 2I_1 + 2I_1 = 4I_1 = 16.\)"),
  note="The PDF prints this question's number as 10 (a misprint; it follows question 21 in the numerical section). Numbered 30 here.")

paper.save()
