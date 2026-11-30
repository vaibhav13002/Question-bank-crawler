"""4 Sep 2020 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-04-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation, \(xy' - y = x^2(x\cos x + \sin x),\ x \gt 0\). If \(y(\pi) = \pi\), then \(y''\left(\frac{\pi}{2}\right) + y\left(\frac{\pi}{2}\right)\) is equal to :"),
  opts(r"\(1 + \frac{\pi}{2}\)", r"\(1 + \frac{\pi}{2} + \frac{\pi^2}{4}\)", r"\(2 + \frac{\pi}{2} + \frac{\pi^2}{4}\)", r"\(2 + \frac{\pi}{2}\)"),
  ["D"],
  p(r"Given \(x\frac{dy}{dx} - y = x^2(x\cos x + \sin x)\)",
    r"\(\Rightarrow \frac{dy}{dx} - \frac{1}{x}y = x(x\cos x + \sin x)\)",
    r"\(\therefore\) I.F. \(= e^{\int -\frac{1}{x}dx} = e^{-\ln x} = \frac{1}{x}\)",
    r"\(\therefore\) solution is \(y \cdot \frac{1}{x} = \int \frac{1}{x} \cdot x(x\cos x + \sin x)dx + C\)",
    r"\(\frac{y}{x} = \int (x\cos x + \sin x)dx + C\)",
    r"\(\frac{y}{x} = x\sin x + C,\ \frac{\pi}{\pi} = 0 + C \Rightarrow C = 1\)",
    r"\(y = x^2 \sin x + x\)",
    r"\(\frac{dy}{dx} = x^2 \cos x + 2x\sin x + 1\)",
    r"\(\frac{d^2y}{dx^2} = -x^2 \sin x + 2x\cos x + 2x\cos x + 2\sin x = -x^2 \sin x + 4x\cos x + 2\sin x\)",
    r"\(\therefore\ y''\left(\frac{\pi}{2}\right) + y\left(\frac{\pi}{2}\right) = \left(-\frac{\pi^2}{4} + 4 \cdot 0 + 2\right) + \left(\frac{\pi^2}{4} \cdot 1 + \frac{\pi}{2}\right)\)",
    r"\(= -\frac{\pi^2}{4} + 2 + \frac{\pi^2}{4} + \frac{\pi}{2}\)",
    r"\(= \frac{\pi}{2} + 2\)"))

q(2, "Straight Lines",
  p(r"A triangle ABC lying in the first quadrant has two vertices as A(1, 2) and B(3, 1). If \(\angle BAC = 90^\circ\), and \(\text{ar}(\triangle ABC) = 5\sqrt{5}\) sq. units, then the abscissa of the vertex C is :"),
  opts(r"\(1 + \sqrt{5}\)", r"\(2 + \sqrt{5}\)", r"\(1 + 2\sqrt{5}\)", r"\(2\sqrt{5} - 1\)"),
  ["C"],
  p(img(2, 4, (190, 150, 470, 460), "Right-angled triangle with the right angle at A(1, 2). B(3, 1) is the top vertex, A(1, 2) the bottom-left vertex and C(alpha, beta) the bottom-right vertex."),
    r"\(m_{AC} = \frac{\beta - 2}{\alpha - 1}\)",
    r"\(m_{AB} = \frac{2 - 1}{1 - 3} = -\frac{1}{2}\)",
    r"\(AB \perp AC\ \therefore\ \frac{\beta - 2}{\alpha - 1}\left(-\frac{1}{2}\right) = -1\)",
    r"\(\beta = 2\alpha - 2 + 2 \Rightarrow \beta = 2\alpha\)",
    r"Now area of \(\triangle ABC = 5\sqrt{5} = \frac{1}{2}AB \cdot AC\)",
    r"\(\Rightarrow \frac{1}{2}\sqrt{(3 - 1)^2 + (1 - 2)^2} \cdot \sqrt{(\alpha - 1)^2 + (\beta - 2)^2} = 5\sqrt{5}\)",
    r"\(\Rightarrow \sqrt{(\alpha - 1)^2 + (2\alpha - 2)^2} = 10\)",
    r"\(\Rightarrow \sqrt{(\alpha - 1)^2}\sqrt{5} = 10 \Rightarrow |\alpha - 1| = 2\sqrt{5} \Rightarrow \alpha = 1 \pm 2\sqrt{5}\)"))

q(3, "Integrals",
  p(r"Let \(f(x) = |x - 2|\) and \(g(x) = f(f(x)),\ x \in [0, 4]\). Then \(\displaystyle\int_0^3 (g(x) - f(x))\,dx\) is equal to :"),
  opts(r"\(0\)", r"\(\frac{1}{2}\)", r"\(\frac{3}{2}\)", r"\(1\)"),
  ["D"],
  p(r"\(f(x) = |x - 2| = \begin{cases} 2 - x & x \lt 2 \\ x - 2 & x \ge 2 \end{cases}\)",
    r"\(g(x) = f(f(x)) = \begin{cases} 2 - f(x) & f(x) \lt 2 \\ f(x) - 2 & f(x) \ge 2 \end{cases}\)",
    r"\(= \begin{cases} 2 - (2 - x) & 2 - x \lt 2,\ x \lt 2 \\ (2 - x) - 2 & 2 - x \ge 2,\ x \lt 2 \\ 2 - (x - 2) & x - 2 \lt 2,\ x \ge 2 \\ (x - 2) - 2 & x - 2 \ge 2,\ x \ge 2 \end{cases} = \begin{cases} x & 0 \lt x \lt 2 \\ -x & x \le 0 \\ 4 - x & 2 \le x \lt 4 \\ x - 4 & x \ge 4 \end{cases}\)",
    r"\(\int_0^3 (g(x) - f(x))dx = \int_0^2 x\,dx + \int_2^3 (4 - x)dx - \int_0^3 |x - 2|\,dx = 1\)"))

at(5)

q(4, "Integrals",
  p(r"The integral \(\displaystyle\int \left(\frac{x}{x\sin x + \cos x}\right)^2 dx\) is equal to (where \(C\) is a constant of integration) :"),
  opts(r"\(\tan x + \frac{x\sec x}{x\sin x + \cos x} + C\)", r"\(\tan x - \frac{x\sec x}{x\sin x + \cos x} + C\)",
       r"\(\sec x + \frac{x\tan x}{x\sin x + \cos x} + C\)", r"\(\sec x - \frac{x\tan x}{x\sin x + \cos x} + C\)"),
  ["B"],
  p(r"\(\int \frac{x^2\,dx}{(x\sin x + \cos x)^2} = \int \frac{x}{\cos x} \cdot \frac{x\cos x}{(x\sin x + \cos x)^2}dx\)",
    r"\(= \frac{x}{\cos x}\int \frac{x\cos x}{(x\sin x + \cos x)^2}dx - \int \left[\frac{d}{dx}(x\sec x)\int \frac{x\cos x}{(x\sin x + \cos x)^2}dx\right]dx\)",
    r"\(= \frac{x}{\cos x}\left(-\frac{1}{x\sin x + \cos x}\right) + \int \sec^2 x\,dx\)",
    r"\(\left(\because\ \int \frac{x\cos x}{(x\sin x + \cos x)^2}dx = \frac{-1}{x\sin x + \cos x}\right.\) and,",
    r"\(\left.\frac{d}{dx}(x\sec x) = \sec x + x\sec x\tan x = \sec x\left(1 + \frac{x\sin x}{\cos x}\right) = \sec^2 x\,(x\sin x + \cos x)\right)\)",
    r"\(= \frac{-x}{\cos x(x\sin x + \cos x)} + \frac{\sin x}{\cos x} + C = \tan x - \frac{x\sec x}{x\sin x + \cos x} + C\)"))

q(5, "Sequences and Series",
  p(r"If \(1 + (1 - 2^2 \cdot 1) + (1 - 4^2 \cdot 3) + (1 - 6^2 \cdot 5) + \ldots + (1 - 20^2 \cdot 19) = \alpha - 220\beta\) then an ordered pair \((\alpha, \beta)\) is equal to :"),
  opts(r"\((11, 97)\)", r"\((10, 103)\)", r"\((11, 103)\)", r"\((10, 97)\)"),
  ["C"],
  p(r"\(S = 1 + \sum_{r=1}^{10} \left[1 - (2r)^2(2r - 1)\right] = 1 + 10 - \sum_{r=1}^{10}(8r^3 - 4r^2) = 11 - \left[8\left(\frac{10 \times 11}{2}\right)^2 - 4\left(\frac{10 \times 11 \times 21}{6}\right)\right]\)",
    r"\(= 11 - [2(110)^2 - 140 \times 11]\)",
    r"\(= 11 - 22(1100 - 70)\)",
    r"\(= 11 - 220(110 - 7)\)",
    r"\(\therefore\ \alpha - 220\beta = 11 - 220(103)\)",
    r"\(\therefore\ \alpha = 11,\ \beta = 103\)",
    r"\((\alpha, \beta) = (11, 103)\)"))

at(6)

q(6, "Sets",
  p(r"A survey shows that 63% of the people in a city read newspaper A whereas 76% read news paper B. If \(x\)% of the people read both the newspapers, then a possible value of \(x\) can be :"),
  opts("65", "55", "37", "29"),
  ["B"],
  p(r"\(n(A) = 63\%\)",
    r"\(n(B) = 76\%\)",
    r"\(n(A \cap B) = x\%\)",
    r"Let \(n(\cup) = 100\)",
    r"\(n(A) = 63,\ n(B) = 76,\ n(A \cap B) = x\)",
    r"\(n(A \cup B) = n(A) + n(B) - n(A \cap B) \le 100\)",
    r"\(63 + 76 - x \le 100\)",
    r"\(x \ge 39\)",
    r"but \(n(A \cap B) \le n(A)\)",
    r"\(\therefore\ 39 \le x \le 63\)"))

q(7, "Straight Lines",
  p(r"Two vertical poles \(AB = 15\) m and \(CD = 10\) m are standing apart on a horizontal ground with points A and C on the ground. If P is the point of intersection of BC and AD, then the height of P (in m) above the line AC is :"),
  opts(r"\(10/3\)", "6", "5", r"\(20/3\)"),
  ["B"],
  p(img(7, 6, (180, 780, 530, 990), "Two vertical poles AB of height 15 and CD of height 10 stand on the ground line AC. The lines AD and BC cross at P. The perpendicular from P meets AC at Q, with PQ = h, AQ = x and QC = y."),
    r"\(\triangle AQP \sim \triangle ACD \Rightarrow \frac{x}{h} = \frac{x + y}{10}\ \ \ldots\ldots(1)\)",
    r"\(\because\ \triangle CQP \sim \triangle CAB \Rightarrow \frac{y}{h} = \frac{x + y}{15}\ \ \ldots\ldots(2)\)",
    r"\((1) + (2) \rightarrow \frac{x + y}{h} = (x + y)\left(\frac{1}{10} + \frac{1}{15}\right) \Rightarrow h = 6\)"))

q(8, "Conic Sections",
  p(r"Let \(P(3, 3)\) be a point on the hyperbola, \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\). If the normal to it at P intersects the x-axis at \((9, 0)\) and \(e\) is its eccentricity, then the ordered pair \((a^2, e^2)\) is equal to :"),
  opts(r"\(\left(\frac{9}{2}, 3\right)\)", r"\(\left(\frac{3}{2}, 2\right)\)", r"\((9, 3)\)", r"\(\left(\frac{9}{2}, 2\right)\)"),
  ["A"],
  p(r"Hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\)",
    r"\(P(3, 3)\) lies on hyperbola then \(\frac{1}{a^2} - \frac{1}{b^2} = \frac{1}{9}\ \ \ldots\ldots(1)\)",
    r"Normal at \((3, 3)\) is \(\frac{a^2 x}{3} + \frac{b^2 y}{3} = a^2 + b^2\)",
    r"pass through \((9, 0)\)",
    r"\(3a^2 = a^2 + b^2 \Rightarrow 2a^2 = b^2\)",
    r"then \(\frac{1}{a^2} - \frac{1}{2a^2} = \frac{1}{9}\)",
    r"\(2a^2 = 9 \Rightarrow a^2 = \frac{9}{2}\) and \(b^2 = 9\)",
    r"\(e^2 = 1 + \frac{b^2}{a^2} = 1 + 2 = 3\)"))

at(7)

q(9, "Relations and Functions",
  p(r"Let \([t]\) denote the greatest integer \(\le t\). Then the equation in \(x\), \([x]^2 + 2[x + 2] - 7 = 0\) has :"),
  opts("no integral solution", "infinitely many solutions", "exactly two solutions", "exactly four integral solutions"),
  ["B"],
  p(r"\([x]^2 + 2[x + 2] - 7 = 0\)",
    r"\([x]^2 + 2([x] + 2) - 7 = 0\)",
    r"Let \([x] = t\)",
    r"\(t^2 + 2t - 3 = 0\)",
    r"\(t = 1, -3\)",
    r"\([x] = -3, 1\)",
    r"\(x \in [-3, -2) \cup [1, 2)\)",
    r"Hence equation has infinitely many solutions."))

q(10, "Continuity and Differentiability",
  p(r"If \((a + \sqrt{2}\,b\cos x)(a - \sqrt{2}\,b\cos y) = a^2 - b^2\), where \(a \gt b \gt 0\), then \(\frac{dx}{dy}\) at \(\left(\frac{\pi}{4}, \frac{\pi}{4}\right)\) is :"),
  opts(r"\(\frac{2a + b}{2a - b}\)", r"\(\frac{a + b}{a - b}\)", r"\(\frac{a - b}{a + b}\)", r"\(\frac{a - 2b}{a + 2b}\)"),
  ["B"],
  p(r"\((a + \sqrt{2}\,b\cos x)(a - \sqrt{2}\,b\cos y) = a^2 - b^2\)",
    r"\((a - \sqrt{2}\,b\cos y)(-\sqrt{2}\,b\sin x)\frac{dx}{dy} + \sqrt{2}\,b\sin y\,(a + \sqrt{2}\,b\cos x) = 0\)",
    r"\(\frac{dx}{dy} = \frac{\sqrt{2}\,b\sin y\,(a + \sqrt{2}\,b\cos x)}{\sqrt{2}\,b\sin x\,(a - \sqrt{2}\,b\cos y)} = \frac{\sin y\,(a + \sqrt{2}\,b\cos x)}{\sin x\,(a - \sqrt{2}\,b\cos y)}\)",
    r"\(\left.\frac{dx}{dy}\right|_{\left(\frac{\pi}{4}, \frac{\pi}{4}\right)} = \frac{a + b}{a - b}\)"))

at(8)

q(11, "Application of Derivatives",
  p(r"Let \(x_0\) be the point of local maxima of \(f(x) = \vec{a} \cdot (\vec{b} \times \vec{c})\), where \(\vec{a} = x\hat{i} - 2\hat{j} + 3\hat{k}\), \(\vec{b} = -2\hat{i} + x\hat{j} - \hat{k}\) and \(\vec{c} = 7\hat{i} - 2\hat{j} + x\hat{k}\). Then the value of \(\vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{c} + \vec{c} \cdot \vec{a}\) at \(x = x_0\) is :"),
  opts("-22", "14", "-4", "-30"),
  ["A"],
  p(r"\(f(x) = [\vec{a}\ \vec{b}\ \vec{c}] = \begin{vmatrix} x & -2 & 3 \\ -2 & x & -1 \\ 7 & -2 & x \end{vmatrix} = x(x^2 - 2) + 2(-2x + 7) + 3(4 - 7x) = x^3 - 2x - 4x + 14 + 12 - 21x\)",
    r"\(f(x) = x^3 - 27x + 26\)",
    r"\(f'(x) = 3x^2 - 27 = 3(x - 3)(x + 3)\)",
    r"so local maxima point is \(x_0 = -3\)",
    r"Now \(\vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{c} + \vec{c} \cdot \vec{a} = -2x - 2x - 3 - 14 - 2x - x + 7x + 4 + 3x = 3x - 13\)",
    r"at \(x = x_0 = -3\)",
    r"\(\vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{c} + \vec{c} \cdot \vec{a} = -9 - 13 = -22\)"))

q(12, "Integrals",
  p(r"Let \(f(x) = \displaystyle\int \frac{\sqrt{x}}{(1 + x)^2}dx\ (x \ge 0)\). Then \(f(3) - f(1)\) is equal to :"),
  opts(r"\(-\frac{\pi}{6} + \frac{1}{2} + \frac{\sqrt{3}}{4}\)", r"\(-\frac{\pi}{12} + \frac{1}{2} + \frac{\sqrt{3}}{4}\)",
       r"\(\frac{\pi}{12} + \frac{1}{2} - \frac{\sqrt{3}}{4}\)", r"\(\frac{\pi}{6} + \frac{1}{2} - \frac{\sqrt{3}}{4}\)"),
  ["C"],
  p(r"\(f(x) = \int \frac{\sqrt{x}}{(1 + x)^2}dx\)",
    r"Let \(x = \tan^2\theta\)",
    r"\(dx = 2\tan\theta\sec^2\theta\,d\theta\)",
    r"\(f(x) = \int \frac{\tan\theta}{(1 + \tan^2\theta)^2} \cdot 2\tan\theta\sec^2\theta\,d\theta\)",
    r"\(f(x) = \int \frac{\tan\theta}{\sec^4\theta} \cdot 2\tan\theta\sec^2\theta\,d\theta\)",
    r"\(f(x) = \int 2\tan^2\theta \cdot \cos^2\theta\,d\theta\)",
    r"\(f(x) = \int 2\sin^2\theta\,d\theta\)",
    r"\(f(x) = \int (1 - \cos 2\theta)d\theta\)",
    r"\(f(x) = \theta - \frac{\sin 2\theta}{2} + C = \theta - \frac{\tan\theta}{1 + \tan^2\theta} + C\)",
    r"\(f(x) = \tan^{-1}\sqrt{x} - \frac{\sqrt{x}}{1 + x} + C\)",
    r"now \(f(3) - f(1) = \tan^{-1}\sqrt{3} - \frac{\sqrt{3}}{1 + 3} - \tan^{-1}\sqrt{1} + \frac{1}{1 + 1}\)",
    r"\(= \frac{\pi}{3} - \frac{\pi}{4} + \frac{1}{2} - \frac{\sqrt{3}}{4} = \frac{\pi}{12} + \frac{1}{2} - \frac{\sqrt{3}}{4}\)"))

at(9)

q(13, "Statistics",
  p(r"The mean and variance of 8 observations are 10 and 13.5, respectively. If 6 of these observations are 5, 7, 10, 12, 14, 15, then the absolute difference of the remaining two observations is :"),
  opts("9", "5", "3", "7"),
  ["D"],
  p(r"Let remaining two observations are \(a\) and \(b\)",
    r"\(\frac{5 + 7 + 12 + 10 + 15 + 14 + a + b}{8} = 10 \Rightarrow 63 + a + b = 80 \Rightarrow a + b = 17\ \ \ldots\ldots(1)\)",
    r"\(\sigma^2 = \frac{\sum x_i^2}{n} - \left(\frac{\sum x_i}{n}\right)^2\)",
    r"\(\Rightarrow 13.5 = \frac{25 + 49 + 144 + 100 + 225 + 196 + a^2 + b^2}{8} - 100\)",
    r"\(908 = a^2 + b^2 + 739\)",
    r"\(a^2 + b^2 = 169\)",
    r"\((a + b)^2 - 2ab = 169\)",
    r"\(289 - 169 = 2ab \Rightarrow ab = 60\)",
    r"\(\therefore\ |a - b|^2 = (a + b)^2 - 4ab = 289 - 240 = 49\)",
    r"\(\therefore\ |a - b| = 7\)"))

q(14, "Conic Sections",
  p(r"Let \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\ (a \gt b)\) be a given ellipse, length of whose latus rectum is 10. If its eccentricity is the maximum value of the function \(\phi(t) = \frac{5}{12} + t - t^2\) then \(a^2 + b^2\) is equal to :"),
  opts("145", "126", "116", "135"),
  ["B"],
  p(r"\(LR = \frac{2b^2}{a} = 10 \Rightarrow b^2 = 5a\)",
    r"\(\phi(t) = \frac{5}{12} - \left(t^2 - t + \frac{1}{4} - \frac{1}{4}\right) = \frac{5}{12} + \frac{1}{4} - \left(t - \frac{1}{2}\right)^2\)",
    r"\(= \frac{2}{3} - \left(t - \frac{1}{2}\right)^2\)",
    r"\(\max \phi(t) = \frac{2}{3} = e\)",
    r"\(b^2 = a^2(1 - e^2)\)",
    r"\(5a = a^2\left(1 - \frac{4}{9}\right) \Rightarrow 5 = \frac{5}{9}a \Rightarrow a^2 = 81,\ b^2 = 45\)",
    r"\(a^2 + b^2 = 126\)"))

q(15, "Application of Derivatives",
  p(r"Let \(f\) be a twice differentiable function on \((1, 6)\). If \(f(2) = 8,\ f'(2) = 5,\ f'(x) \ge 1\) and \(f''(x) \ge 4\), for all \(x \in (1, 6)\), then :"),
  opts(r"\(f(5) + f'(5) \ge 28\)", r"\(f'(5) + f''(5) \le 20\)", r"\(f(5) \le 10\)", r"\(f(5) + f'(5) \le 26\)"),
  ["A"],
  p(r"Given \(f'(x) \ge 1 \Rightarrow \int_2^5 f'(x)dx \ge \int_2^5 1\,dx\)",
    r"\(\Rightarrow \left(f(x)\right)_2^5 \ge (x)_2^5\ \Rightarrow f(5) - f(2) \ge 3 \Rightarrow f(5) \ge 11\ \ \ldots\ldots(1)\)",
    r"Now \(f''(x) \ge 4 \Rightarrow \int_2^5 f''(x)dx \ge \int_2^5 4\,dx\)",
    r"\(= \left(f'(x)\right)_2^5 \ge (4x)_2^5\)",
    r"\(\Rightarrow f'(5) - f'(2) \ge 12\)",
    r"\(\Rightarrow f'(5) \ge 17\ \ \ldots\ldots\ldots(2)\)",
    r"\((1) + (2) \Rightarrow f(5) + f'(5) \ge 28\)"))

at(10)

q(16, "Complex Numbers and Quadratic Equations",
  p(r"Let \(u = \frac{2z + i}{z - ki}\), \(z = x + iy\) and \(k \gt 0\). If the curve represented by \(\text{Re}(u) + \text{Im}(u) = 1\) intersects the y-axis at points P and Q where \(PQ = 5\) then the value of \(k\) is"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{1}{2}\)", "4", "2"),
  ["D"],
  p(r"\(u = \frac{2(x + iy) + i}{(x + iy) - ki} = \frac{2x + (2y + 1)i}{x + (y - k)i} \times \frac{x - (y - k)i}{x - (y - k)i}\)",
    r"Real part of \(u = \text{Re}(u) = \frac{2x^2 + (2y + 1)(y - k)}{x^2 + (y - k)^2}\)",
    r"Imaginary part of \(u = \text{Im}(u) = \frac{x(2y + 1) - 2x(y - k)}{x^2 + (y - k)^2}\)",
    r"Now \(\text{Re}(u) + \text{Im}(u) = 1\)",
    r"\(\frac{2x^2 + (2y + 1)(y - k) + x(2y + 1) - 2x(y - k)}{x^2 + (y - k)^2} = 1\)",
    r"for y-axis put \(x = 0 \Rightarrow \frac{(2y + 1)(y - k)}{(y - k)^2} = 1\)",
    r"\(\Rightarrow (2y + 1)(y - k) = (y - k)^2\)",
    r"\(\Rightarrow (y - k)(y + (1 + k)) = 0\)",
    r"\(y = k,\ -(1 + k)\)",
    r"Now point \(P(0, k),\ Q(0, -(1 + k))\)",
    r"\(PQ = |2k + 1| = 5\)",
    r"\(2k + 1 = \pm 5\)",
    r"\(2k = 4, -6\)",
    r"\(k = 2, -3\)",
    r"hence \(k = 2\ (k \gt 0)\)"))

q(17, "Matrices",
  p(r"If \(A = \begin{bmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{bmatrix},\ \left(\theta = \frac{\pi}{24}\right)\) and \(A^5 = \begin{bmatrix} a & b \\ c & d \end{bmatrix}\), where \(i = \sqrt{-1}\), then which one of the following is not true ?"),
  opts(r"\(0 \le a^2 + b^2 \le 1\)", r"\(a^2 - d^2 = 0\)", r"\(a^2 - b^2 = \frac{1}{2}\)", r"\(a^2 - c^2 = 1\)"),
  ["C"],
  p(r"\(A^2 = \begin{bmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{bmatrix}\begin{bmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{bmatrix} = \begin{bmatrix} \cos^2\theta - \sin^2\theta & 2i\sin\theta\cos\theta \\ 2i\sin\theta\cos\theta & \cos^2\theta - \sin^2\theta \end{bmatrix} = \begin{bmatrix} \cos 2\theta & i\sin 2\theta \\ i\sin 2\theta & \cos 2\theta \end{bmatrix}\)",
    r"\(A^3 = \begin{bmatrix} \cos 2\theta & i\sin 2\theta \\ i\sin 2\theta & \cos 2\theta \end{bmatrix}\begin{bmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{bmatrix} = \begin{bmatrix} \cos 3\theta & i\sin 3\theta \\ i\sin 3\theta & \cos 3\theta \end{bmatrix}\)",
    r"\(\therefore\ A^5 = \begin{bmatrix} \cos 5\theta & i\sin 5\theta \\ i\sin 5\theta & \cos 5\theta \end{bmatrix} = \begin{bmatrix} a & b \\ c & d \end{bmatrix}\)",
    r"\(a = \cos 5\theta,\ b = i\sin 5\theta,\ c = i\sin 5\theta,\ d = \cos 5\theta\)",
    r"\(a = d,\ b = c\)",
    r"(1) \(a^2 + b^2 = \cos^2 5\theta - \sin^2 5\theta = \cos 10\theta \in (0, 1)\) as \(\theta = \frac{\pi}{24}\)",
    r"(2) \(a^2 - d^2 = 0\)",
    r"(3) \(a^2 - b^2 = \cos^2 5\theta + \sin^2 5\theta = 1\)",
    r"(4) \(a^2 - c^2 = a^2 - b^2 = 1\)"))

at(11)

q(18, "Sequences and Series",
  p(r"Let \(\alpha\) and \(\beta\) be the roots of \(x^2 - 3x + p = 0\) and \(\gamma\) and \(\delta\) be the roots of \(x^2 - 6x + q = 0\). If \(\alpha, \beta, \gamma, \delta\) form a geometric progression. Then ratio \((2q + p) : (2q - p)\) is"),
  opts(r"\(3 : 1\)", r"\(5 : 3\)", r"\(9 : 7\)", r"\(33 : 31\)"),
  ["C"],
  p(r"\(\alpha = a,\ \beta = ar,\ \gamma = ar^2,\ \delta = ar^3\)",
    r"\(\alpha + \beta = 3 \Rightarrow a + ar = 3\ \ \ldots\ldots\ldots\ldots(1)\)",
    r"\(\gamma + \delta = 6 \Rightarrow ar^2 + ar^3 = 6\ \ \ldots\ldots\ldots\ldots(2)\)",
    r"By (1) and (2) \(\Rightarrow \frac{ar^2(1 + r)}{a(1 + r)} = \frac{6}{3} \Rightarrow r^2 = 2\)",
    r"\(\therefore\ \frac{2q + p}{2q - p} = \frac{2\gamma\delta + \alpha\beta}{2\gamma\delta - \alpha\beta} = \frac{2a^2r^5 + a^2r}{2a^2r^5 - a^2r} = \frac{2r^4 + 1}{2r^4 - 1} = \frac{8 + 1}{8 - 1} = \frac{9}{7}\)"))

q(19, "Permutations and Combinations",
  p(r"The value of \(\displaystyle\sum_{r=0}^{20} {}^{50-r}C_6\) is equal to :"),
  opts(r"\({}^{51}C_7 - {}^{30}C_7\)", r"\({}^{51}C_7 + {}^{30}C_7\)", r"\({}^{50}C_7 - {}^{30}C_7\)", r"\({}^{50}C_6 - {}^{30}C_6\)"),
  ["A"],
  p(r"\(\sum_{r=0}^{20} {}^{50-r}C_6 =\)",
    r"\(= {}^{50}C_6 + {}^{49}C_6 + {}^{48}C_6 + \ldots\ldots + {}^{30}C_6 = -{}^{30}C_7 + {}^{30}C_7 + {}^{30}C_6 + {}^{31}C_6 + {}^{32}C_6 + \ldots\ldots + {}^{50}C_6\)",
    r"\(= -{}^{30}C_7 + {}^{31}C_7 + {}^{31}C_6 + {}^{32}C_6 + \ldots\ldots + {}^{50}C_6\)",
    r"\(= -{}^{30}C_7 + {}^{32}C_7 + {}^{32}C_6 + \ldots\ldots + {}^{50}C_6\)",
    r"\(= -{}^{30}C_7 + {}^{51}C_7 = {}^{51}C_7 - {}^{30}C_7\)"))

q(20, "Sets",
  p(r"Given the following two statements :",
    r"\((S_1) : (q \vee p) \rightarrow (p \leftrightarrow \sim q)\) is a tautology.",
    r"\((S_2) : \sim q \wedge (\sim p \leftrightarrow q)\) is a fallacy. Then :"),
  opts(r"only \((S_2)\) is correct.", r"both \((S_1)\) and \((S_2)\) are not correct.", r"both \((S_1)\) and \((S_2)\) are correct.", r"only \((S_1)\) is correct."),
  ["B"],
  p(img(20, 12, (170, 140, 965, 300), "Truth table of p, q, ~p, ~q, q or p, p iff ~q, S1, ~p iff q and S2 for the four rows TT, TF, FT, FF. S1 is F, T, T, T and S2 is F, T, F, F."),
    r"so both \((S_1)\) and \((S_2)\) are not correct."))

at(12)

q(21, "Three Dimensional Geometry",
  p(r"If the equation of a plane P, passing through the intersection of the planes, \(x + 4y - z + 7 = 0\) and \(3x + y + 5z = 8\) is \(ax + by + 6z = 15\) for some \(a, b \in R\), then the distance of the point \((3, 2, -1)\) from the plane P is ……"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Equation of plane of passing through intersection of planes \(x + 4y - z + 7 = 0\)  \(\ldots..(1)\)",
    r"and \(3x + y + 5z - 8 = 0\)  \(\ldots\ldots\ldots(2)\)",
    r"is \(P_1 + \lambda P_2 = 0\)",
    r"\((x + 4y - z + 7) + \lambda(3x + y + 5z - 8) = 0\)",
    r"\((3\lambda + 1)x + (\lambda + 4)y + (5\lambda - 1)z + (7 - 8\lambda) = 0\)  \(\ldots..(3)\)",
    r"\(ax + by + 6z - 15 = 0\)  \(\ldots..(4)\)",
    r"comparing (3) and (4)",
    r"\(\frac{a}{3\lambda + 1} = \frac{b}{\lambda + 4} = \frac{6}{5\lambda - 1} = \frac{-15}{7 - 8\lambda}\)",
    r"\(\therefore\ 42 - 48\lambda = -75\lambda + 15\)",
    r"\(27\lambda = -27\)",
    r"\(\lambda = -1\)",
    r"\(\therefore\ \frac{a}{-2} = \frac{b}{3} = -1 \Rightarrow a = 2,\ b = -3\)",
    r"so plane is \(2x - 3y + 6z - 15 = 0\ldots..(5)\)",
    r"distance of plane (5) from point \((3, 2, -1)\) is \(p = \left|\frac{6 - 6 - 6 - 15}{\sqrt{4 + 9 + 36}}\right| = \left|-\frac{21}{\sqrt{49}}\right| = \left|-\frac{21}{7}\right| = 3\)"))

at(13)

q(22, "Limits and Derivatives",
  p(r"Suppose a differentiable function \(f(x)\) satisfies the identity \(f(x + y) = f(x) + f(y) + xy^2 + x^2 y\), for all real \(x\) and \(y\). If \(\lim_{x \to 0}\frac{f(x)}{x} = 1\), then \(f'(3)\) is equal to :"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(f(x + y) = f(x) + f(y) + xy^2 + x^2 y\)",
    r"\(f'(x + y) = f'(x) + 0 + y^2 + 2xy\)",
    r"put \(y = -x\)",
    r"\(f'(0) = f'(x) + x^2 - 2x^2\)",
    r"\(1 = f'(x) - x^2\)",
    r"\(f'(x) = 1 + x^2\)",
    r"\(f'(3) = 10\)"))

q(23, "Probability",
  p(r"The probability of a man hitting a target is \(\frac{1}{10}\). The least number of shots required, so that the probability of his hitting the target at least once is greater than \(\frac{1}{4}\), is...."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(p = \frac{1}{10},\ q = \frac{9}{10}\)",
    r"\(P\)(not hitting in \(n\) trials) \(= \left(\frac{9}{10}\right)^n\)",
    r"\(\therefore\ P\)(at least one hit) \(= 1 - \left(\frac{9}{10}\right)^n \gt \frac{1}{4}\)",
    r"\(\Rightarrow \left(\frac{9}{10}\right)^n \lt \frac{3}{4}\)",
    r"\((0.9)^n \lt 0.75\)",
    r"\(n = 3 \Rightarrow 0.729 \lt 0.75\) which is true"))

q(24, "Binomial Theorem",
  p(r"Let \((2x^2 + 3x + 4)^{10} = \sum_{r=0}^{20} a_r x^r\). Then \(\frac{a_7}{a_{13}}\) is equal to ……"),
  [],
  {"value": 8, "tolerance": 0},
  p(r"General term \(= \frac{10!}{r_1!\,r_2!\,r_3!}(2x^2)^{r_1} \cdot (3x)^{r_2}\,(4)^{r_3}\)",
    r"\(a_7 = \frac{10!\,2^3 \cdot 3 \cdot 4^6}{3!\,1!\,6!} + \frac{10!\,2^2 \cdot 3^3 \cdot 4^5}{2!\,3!\,5!} + \frac{10!\,2 \cdot 3^5 \cdot 4^4}{1!\,5!\,4!} + \frac{10!\,3^7 \cdot 4^3}{7!\,3!}\)",
    r"\(a_{13} = \frac{10!\,2^6 \cdot 3 \cdot 4^3}{6!\,1!\,3!} + \frac{10!\,2^5 \cdot 3^3 \cdot 4^2}{5!\,3!\,2!} + \frac{10!\,2^4 3^5 \cdot 4^1}{4!\,5!\,1!} + \frac{10!\,2^3 \cdot 3^7 \cdot 4^0}{3!\,7!}\)",
    r"\(\frac{a_7}{a_{13}} = 2^3\left[\dfrac{\frac{10!\,3 \cdot 2^{12}}{3!\,1!\,6!} + \frac{10!\,3^3 \cdot 2^9}{2!\,3!\,5!} + \frac{10!\,3^5 \cdot 2^6}{1!\,5!\,4!} + \frac{10!\,3^7 \cdot 2^3}{7!\,3!}}{\frac{10!\,3 \cdot 2^{12}}{3!\,1!\,6!} + \frac{10!\,3^3 \cdot 2^9}{2!\,3!\,5!} + \frac{10!\,3^5 \cdot 2^6}{1!\,5!\,4!} + \frac{10!\,3^7 \cdot 2^3}{7!\,3!}}\right] = 2^3 = 8\)"))

at(14)

q(25, "Determinants",
  p(r"If the system of equations",
    r"\(x - 2y + 3z = 9\)",
    r"\(2x + y + z = b\)",
    r"\(x - 7y + az = 24\), has infinitely many solutions, then \(a - b\) is equal to :"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"For infinitely many solutions \(D = D_1 = D_2 = D_3 = 0\)",
    r"\(D = \begin{vmatrix} 1 & -2 & 3 \\ 2 & 1 & 1 \\ 1 & -7 & a \end{vmatrix} = 0 \Rightarrow 1(-2 - 3) + 7(1 - 6) + a(1 + 4) = 0\)",
    r"\(\Rightarrow -5 - 35 + 5a = 0 \Rightarrow a = 8\)",
    r"\(D_1 = \begin{vmatrix} 9 & -2 & 3 \\ b & 1 & 1 \\ 24 & -7 & a \end{vmatrix} = 0 \Rightarrow \begin{vmatrix} 9 & -2 & 3 \\ b & 1 & 1 \\ 24 & -7 & 8 \end{vmatrix} = 0\)",
    r"\(\Rightarrow -b(-16 + 21) + 1(72 - 72) - 1(-63 + 48) = 0\)",
    r"\(\Rightarrow -5b + 15 = 0\)",
    r"\(\Rightarrow b = 3\)",
    r"similarly \(D_2 = D_3 = 0\) for \(a = 8,\ b = 3\)",
    r"\(\therefore\ a - b = 8 - 3 = 5\)"))

paper.save()
