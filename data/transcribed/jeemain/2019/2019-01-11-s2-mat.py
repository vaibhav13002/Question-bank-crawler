"""11 Jan 2019 Shift 2, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-11-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(24)

q(1, "Differential Equations",
  p(r"The solution of the differential equation, \(\frac{dy}{dx} = (x - y)^2\), when \(y(1) = 1\), is :"),
  opts(r"\(-\log_e\left|\frac{1 + x - y}{1 - x + y}\right| = x + y - 2\)", r"\(\log_e\left|\frac{2 - x}{2 - y}\right| = x - y\)",
       r"\(\log_e\left|\frac{2 - y}{2 - x}\right| = 2(y - 1)\)", r"\(-\log_e\left|\frac{1 - x + y}{1 + x - y}\right| = 2(x - 1)\)"),
  ["D"],
  p(r"\(\frac{dy}{dx} = (x - y)^2\) \(\ldots\)(1)",
    r"Put \(x - y = v\)",
    r"\(\Rightarrow 1 - \frac{dy}{dx} = \frac{dv}{dx}\)",
    r"\(\Rightarrow \frac{dy}{dx} = 1 - \frac{dv}{dx}\)",
    r"Now from (1)",
    r"\(\Rightarrow 1 - \frac{dv}{dx} = v^2\)",
    r"\(\frac{dv}{dx} = 1 - v^2\)",
    r"\(\Rightarrow \frac{dv}{1 - v^2} = dx\)",
    r"\(\displaystyle\int \frac{dv}{1 - v^2} = \int dx\)",
    r"\(\frac{1}{2 \times 1}\log\left|\frac{1 + v}{1 - v}\right| = x + c\)",
    r"\(\because x - y = v\)",
    r"\(\frac{1}{2}\log\left|\frac{1 + x - y}{1 - x + y}\right| = x + c\) \(\ldots\)(i)",
    r"\(y(1) = 1\)",
    r"at \(x = 1, y = 1\)",
    r"\(\frac{1}{2}\log\left|\frac{1}{1}\right| = 1 + C\)",
    r"\(C = -1\)",
    r"From (i)",
    r"\(\frac{1}{2}\log\left|\frac{1 + x - y}{1 - x + y}\right| = x - 1\)",
    r"\(\log\left|\frac{1 + x - y}{1 - x + y}\right| = 2(x - 1)\)",
    r"\(\Rightarrow -\log\left|\frac{1 - x + y}{1 + x - y}\right| = 2(x - 1)\)"))

at(25)

q(2, "Continuity and Differentiability",
  p(r"Let K be the set of all real values of x where the function \(f(x) = \sin|x| - |x| + 2(x - \pi)\cos|x|\) is not differentiable. Then the set K is equal to :"),
  opts(r"\(\{0, \pi\}\)", r"\(\phi\) (an empty set)", r"\(\{\pi\}\)", r"\(\{0\}\)"),
  ["B"],
  p(r"\(f(x) = \sin|x| - |x| + 2(x - \pi)\cos x\)",
    r"\(\because \sin|x| - |x|\) is differentiable function at \(x = 0\)",
    r"\(\therefore k = \phi\)"))

q(3, "Permutations and Combinations",
  p(r"The number of functions f from \(\{1, 2, 3, \ldots, 20\}\) onto \(\{1, 2, 3, \ldots, 20\}\) such that f(k) is a multiple of 3, whenever k is a multiple of 4, is :"),
  opts(r"\(6^5 \times (15)!\)", r"\(5^6 \times 15\)", r"\((15)! \times 6!\)", r"\(5! \times 6!\)"),
  ["C"],
  p(r"\(k = \{4, 8, 12, 16, 20\}\)",
    r"f(k) can take value from set \(\{3, 6, 9, 12, 15, 18\}\); this can be done in \({}^6C_5 \times 5! = 6!\) ways; for the remaining elements \(15!\)",
    r"So total number of onto functions \(= 6! \times 15!\)"))

q(4, "Sequences and Series",
  p(r"If \(19^{th}\) term of a non-zero A.P. is zero, then its (\(49^{th}\) term) : (\(29^{th}\) term) is :"),
  opts("2 : 1", "4 : 1", "1 : 3", "3 : 1"),
  ["D"],
  p(r"If \(a_{19} = 0\)",
    r"\(a + 18d = 0\)",
    r"Then \(\frac{a_{49}}{a_{29}} = \frac{a + 48d}{a + 28d}\)",
    r"\(= \frac{a + 18d + 30d}{a + 18d + 10d}\)",
    r"\(= \frac{0 + 30d}{0 + 10d} = 3 : 1\)"))

at(26)

q(5, "Complex Numbers and Quadratic Equations",
  p(r"Let z be a complex number such that \(|z| + z = 3 + i\) (where \(i = \sqrt{-1}\)). Then \(|z|\) is equal to"),
  opts(r"\(\frac{\sqrt{34}}{3}\)", r"\(\frac{5}{3}\)", r"\(\frac{5}{4}\)", r"\(\frac{\sqrt{41}}{4}\)"),
  ["B"],
  p(r"\(|z| + z = 3 + i\)",
    r"Let \(z = x + iy\)",
    r"\(\Rightarrow \sqrt{x^2 + y^2} + x + iy = 3 + i\)",
    r"\(\Rightarrow (x + \sqrt{x^2 + y^2}) + iy = 3 + i\)",
    r"\(y = 1\), \(x + \sqrt{x^2 + y^2} = 3\)",
    r"\(x + \sqrt{1 + x^2} = 3\)",
    r"\(1 + x^2 = 9 + x^2 - 6x\)",
    r"\(6x = 8\)",
    r"\(x = \frac{4}{3}\)",
    r"\(|z| = \sqrt{x^2 + y^2} = \sqrt{\frac{16}{9} + 1} = \sqrt{\frac{25}{9}} = \frac{5}{3}\)"))

q(6, "Sequences and Series",
  p(r"Let \(\alpha\) and \(\beta\) be the roots of the quadratic equation \(x^2\sin\theta - x(\sin\theta\cos\theta + 1) + \cos\theta = 0\) (\(0 \lt \theta \lt 45^\circ\)), and \(\alpha \lt \beta\). Then \(\displaystyle\sum_{n=0}^{\infty}\left(\alpha^n + \frac{(-1)^n}{\beta^n}\right)\) is equal to :"),
  opts(r"\(\frac{1}{1 + \cos\theta} + \frac{1}{1 - \sin\theta}\)", r"\(\frac{1}{1 - \cos\theta} + \frac{1}{1 + \sin\theta}\)",
       r"\(\frac{1}{1 - \cos\theta} - \frac{1}{1 + \sin\theta}\)", r"\(\frac{1}{1 + \cos\theta} - \frac{1}{1 - \sin\theta}\)"),
  ["B"],
  p(r"\(D = (1 + \sin\theta\cos\theta)^2 - 4\sin\theta\cos\theta = (1 - \sin\theta\cos\theta)^2\)",
    r"roots are \(\beta = \csc\theta\) and \(\alpha = \cos\theta\)",
    r"\(\Rightarrow \displaystyle\sum_{n=0}^{\infty}\left\{\alpha^n + \left(-\frac{1}{\beta}\right)^n\right\} = \sum_{n=0}^{\infty}(\cos\theta)^n + \sum_{n=0}^{\infty}(-\sin\theta)^n\)",
    r"\(= \frac{1}{1 - \cos\theta} + \frac{1}{1 + \sin\theta}\)"))

q(7, "Determinants",
  p(r"If \(\begin{vmatrix} a - b - c & 2a & 2a \\ 2b & b - c - a & 2b \\ 2c & 2c & c - a - b \end{vmatrix} = (a + b + c)(x + a + b + c)^2\), \(x \neq 0\) and \(a + b + c \neq 0\), then x is equal to :"),
  opts(r"\(-2(a + b + c)\)", r"\(2(a + b + c)\)", r"\(abc\)", r"\(-(a + b + c)\)"),
  ["A"],
  p(r"\(R_1 \to R_1 + R_2 + R_3\)",
    r"\(D = \begin{vmatrix} a + b + c & a + b + c & a + b + c \\ 2b & b - c - a & 2b \\ 2c & 2c & c - b - a \end{vmatrix}\)",
    r"\(D = (a + b + c)\begin{vmatrix} 1 & 1 & 1 \\ 2b & b - c - a & 2b \\ 2c & 2c & c - b - a \end{vmatrix}\)",
    r"\(C_2 \to C_2 - C_1\); \(C_3 \to C_3 - C_1\)",
    r"\(D = (a + b + c)\begin{vmatrix} 1 & 0 & 0 \\ 2b & -a - b - c & 0 \\ 2c & 0 & -a - b - c \end{vmatrix}\)",
    r"\(D = (a + b + c)(a + b + c)^2 = (a + b + c)^3\)",
    r"Now, \((a + b + c)(x + a + b + c)^2 = (a + b + c)^3\)",
    r"\((x + a + b + c)^2 = (a + b + c)^2\)",
    r"When \((x + a + b + c) = -(a + b + c)\)",
    r"\(\Rightarrow x = -2(a + b + c)\)"))

at(27)

q(8, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 0}\frac{x\cot(4x)}{\sin^2 x\cot^2(2x)}\) is equal to :"),
  opts("0", "4", "1", "2"),
  ["C"],
  p(r"\(\displaystyle\lim_{x \to 0}\frac{x\cot(4x)}{\sin^2 x\cot^2(2x)}\)",
    r"\(= \displaystyle\lim_{x \to 0}\frac{x\tan^2 2x}{\tan 4x \cdot \sin^2 x}\)",
    r"\(= \displaystyle\lim_{x \to 0}\frac{x\left(\frac{\tan^2 2x}{4x^2}\right)\cdot 4x^2}{\left(\frac{\tan 4x}{4x}\right)4x\left(\frac{\sin^2 x}{x^2}\right)x^2} = 1\)"))

q(9, "Binomial Theorem",
  p(r"Let \((x + 10)^{50} + (x - 10)^{50} = a_0 + a_1 x + a_2 x^2 + \ldots + a_{50}x^{50}\), for all \(x \in R\); then \(\frac{a_2}{a_0}\) is equal to"),
  opts("12.25", "12.75", "12.00", "12.50"),
  ["A"],
  p(r"\((10 + x)^{50} + (10 - x)^{50}\)",
    r"\(\Rightarrow a_2 = 2 \cdot {}^{50}C_2\,10^{48}\)",
    r"and \(a_0 = 2 \cdot 10^{50}\)",
    r"\(\frac{a_2}{a_0} = \frac{{}^{50}C_2}{10} = 12.25\)"))

at(28)

q(10, "Application of Integrals",
  p(r"The area (in sq. units) in the first quadrant bounded by the parabola, \(y = x^2 + 1\), the tangent to it at the point (2, 5) and the coordinate axes is :"),
  opts(r"\(\frac{8}{3}\)", r"\(\frac{14}{3}\)", r"\(\frac{187}{24}\)", r"\(\frac{37}{24}\)"),
  ["D"],
  p(r"tangent",
    r"\(y - 5 = 4(x - 2)\)",
    r"\(y = 4x - 3\)",
    img(10, 28, (185, 650, 440, 900), "parabola y = x squared + 1 with its vertex on the y-axis and the tangent line y = 4x - 3 touching it at the point above x = 2 (dotted vertical line down to x = 2); the tangent crosses the x-axis at 3/4; the region between the parabola, the tangent and the y-axis, from x = 0 to x = 2, is shaded"),
    r"\(\text{Area} = \displaystyle\int_0^2 (x^2 + 1)\,dx - \frac{1}{2} \times 5 \times \left(2 - \frac{3}{4}\right)\)",
    r"\(= \left(\frac{x^3}{3} + x\right)_0^2 - \frac{25}{8}\)",
    r"\(= \frac{8}{3} + 2 - \frac{25}{8}\)",
    r"\(= \frac{14}{3} - \frac{25}{8} = \frac{37}{24}\)"))

q(11, "Three Dimensional Geometry",
  p(r"Two lines \(\frac{x - 3}{1} = \frac{y + 1}{3} = \frac{z - 6}{-1}\) and \(\frac{x + 5}{7} = \frac{y - 2}{-6} = \frac{z - 3}{4}\) intersect at the point R. The reflection of R in the xy-plane has coordinates :"),
  opts(r"\((2, 4, 7)\)", r"\((2, -4, -7)\)", r"\((2, -4, 7)\)", r"\((-2, 4, 7)\)"),
  ["B"],
  p(r"Point on \(L_1(\lambda + 3, 3\lambda - 1, -\lambda + 6)\)",
    r"Point on \(L_2(7\mu - 5, -6\mu + 2, 4\mu + 3)\)",
    r"\(\lambda + 3 = 7\mu - 5\) \(\ldots\)(1)",
    r"\(3\lambda - 1 = -6\mu + 2\) \(\ldots\)(2)",
    r"By (1) and (2)",
    r"\(\lambda = -1, \mu = 1\)",
    r"\(R(2, -4, 7)\)",
    r"Reflection is \((2, -4, -7)\)"))

at(29)

q(12, "Determinants",
  p(r"Let A and B be two invertible matrices of order \(3 \times 3\). If \(\det(ABA^T) = 8\) and \(\det(AB^{-1}) = 8\), then \(\det(BA^{-1}B^T)\) is equal to :"),
  opts(r"\(\frac{1}{4}\)", "16", r"\(\frac{1}{16}\)", "1"),
  ["C"],
  p(r"\(|A||B||A^T| = 8\)",
    r"\(|A|^2|B| = 8\) \(\ldots\)(i)",
    r"\(|A||B^{-1}| = 8\)",
    r"\(|A| = 8|B|\) \(\ldots\)(ii)",
    r"From (i) &amp; (ii)",
    r"\(64|B|^2|B| = 8\)",
    r"\(|B|^3 = \frac{1}{8}\)",
    r"\(|B| = \frac{1}{2}\)",
    r"\(|A| = 4\)",
    r"\(\det(BA^{-1}B^T)\)",
    r"\(= |B|\frac{1}{|A|}|B| = \frac{1}{4} \times \frac{1}{4} = \frac{1}{16}\)"))

q(13, "Integrals",
  p(r"If \(\displaystyle\int \frac{x + 1}{\sqrt{2x - 1}}\,dx = f(x)\sqrt{2x - 1} + C\), where C is a constant of integration, then f(x) is equal to :"),
  opts(r"\(\frac{2}{3}(x - 4)\)", r"\(\frac{1}{3}(x + 4)\)", r"\(\frac{1}{3}(x + 1)\)", r"\(\frac{2}{3}(x + 2)\)"),
  ["B"],
  p(r"\(\displaystyle\int \frac{x + 1}{\sqrt{2x - 1}}\,dx\)",
    r"Let \(\sqrt{2x - 1} = t\)",
    r"\(2x - 1 = t^2\)",
    r"\(2\,dx = 2t\,dt\)",
    r"\(dx = t\,dt\)",
    r"\(\displaystyle\int\left(\frac{t^2 + 1}{2} + 1\right) \times \frac{1}{t} \cdot t\,dt\)",
    r"\(\displaystyle\int\left(\frac{t^2 + 1 + 2}{2}\right)dt\)",
    r"\(\frac{1}{2}\displaystyle\int (t^2 + 3)\,dt\)",
    r"\(\frac{1}{2}\left[\frac{t^3}{3} + 3t\right] + c\)",
    r"\(\frac{t^3}{6} + \frac{3t}{2} + c\)",
    r"\(\frac{1}{6}(2x - 1)^{3/2} + \frac{3}{2}(2x - 1)^{1/2} + c\)",
    r"\(\sqrt{2x - 1}\left[\frac{1}{6}(2x - 1) + \frac{3}{2}\right] + c\)",
    r"\(\sqrt{2x - 1}\left[\frac{2x - 1}{6} + \frac{3}{2}\right] + c\)",
    r"\(\sqrt{2x - 1}\left[\frac{2x - 1 + 9}{6}\right] + c\)",
    r"\(\sqrt{2x - 1}\left[\frac{2x + 8}{6}\right] + c\)",
    r"\(f(x) = \frac{x + 4}{3}\)"))

at(30)

q(14, "Relations and Functions",
  p(r"Let a function \(f : (0, \infty) \to (0, \infty)\) be defined by \(f(x) = \left|1 - \frac{1}{x}\right|\). Then f is :"),
  opts("not injective but it is surjective", "neiter injective nor surjective", "injective only", "both injective as well as surjective"),
  ["A", "B", "C", "D"],
  p(r"\(f(x) = \left|1 - \frac{1}{x}\right| = \frac{|x - 1|}{x}\)",
    img(14, 30, (180, 980, 585, 1250), "graph of f(x): a curve starting high near the y-axis, falling to the point (1, 0) on the x-axis, then rising and flattening towards a horizontal line above the x-axis; axes x and y with origin O, the point (1, 0) marked and the curve labelled f(x)"),
    r"\(f(x) = \frac{|x - 1|}{x} = \begin{cases} \frac{1 - x}{x} ; & 0 \lt x \le 1 \\ \frac{x - 1}{x} ; & x \ge 1 \end{cases}\)",
    r"\(f(x)\) is not injective but range of function is \([0, \infty)\)",
    r"Remark : If co domain is \([0, \infty)\), then \(f(x)\) will be surjective."),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution says f is not injective and its range is [0, infinity), so with the given codomain it is not surjective either)",
  note="The source marks the answer as Bonus; its solution finds f not injective with range [0, ∞), which is not the stated codomain (0, ∞), so none of the options is fully right as printed. Recorded as BONUS with all four options accepted.")

at(31)

q(15, "Sets",
  p(r"Contrapositive of the statement \" If two numbers are not equal, then their squares are not equal.\" is :"),
  opts("If the squares of two numbers are equal, then the numbers are not equal", "If the squares of two numbers are equal, then the numbers are equal",
       "If the squares of two numbers are not equal, then the numbers are equal", "If the squares of two numbers are not equal, then the numbers are not equal"),
  ["B"],
  p(r"Let p : two numbers are not equal",
    r"q : there squares are not equal",
    r"Contrapositive of \(p \to q\) is",
    r"\(\sim q \to \sim p\)",
    r"If the squares of two numbers are equal, then the number are equal."))

q(16, "Application of Derivatives",
  p(r"Let \(f(x) = \frac{x}{\sqrt{a^2 + x^2}} - \frac{d - x}{\sqrt{b^2 + (d - x)^2}}\), \(x \in R\), where a, b and d are non-zero real constants. Then :"),
  opts(r"f is an increasing function of x", r"f is neither increasing nor decreasing function of x",
       r"\(f'\) is not a continuous function of x", r"f is a decreasing function of x"),
  ["A"],
  p(r"\(f'(x) = \frac{\sqrt{x^2 + a^2} - x\cdot\frac{1}{2\sqrt{x^2 + a^2}}2x}{(x^2 + a^2)} - \frac{(-1)\sqrt{b^2 + (d - x)^2} - (d - x)\cdot\frac{2(d - x)(-1)}{2\sqrt{b^2 + (d - x)^2}}}{b^2 + (d - x)^2}\)",
    r"\(f'(x) = \frac{x^2 + a^2 - x^2}{(x^2 + a^2)^{3/2}} - \frac{-(b^2 + (d - x)^2) + (d - x)^2}{(b^2 + (d - x)^2)^{3/2}}\)",
    r"\(f'(x) = \frac{a^2}{(x^2 + a^2)^{3/2}} + \frac{b^2}{(b^2 + (d - x)^2)^{3/2}} \gt 0\ \forall\ x \in R\)",
    r"\(f(x)\) is an increasing function."))

q(17, "Integrals",
  p(r"The integral \(\displaystyle\int_{\pi/6}^{\pi/4}\frac{dx}{\sin 2x(\tan^5 x + \cot^5 x)}\) equals :"),
  opts(r"\(\frac{\pi}{40}\)", r"\(\frac{1}{20}\tan^{-1}\left(\frac{1}{9\sqrt{3}}\right)\)",
       r"\(\frac{1}{10}\left(\frac{\pi}{4} - \tan^{-1}\left(\frac{1}{9\sqrt{3}}\right)\right)\)", r"\(\frac{1}{5}\left(\frac{\pi}{4} - \tan^{-1}\left(\frac{1}{3\sqrt{3}}\right)\right)\)"),
  ["C"],
  p(r"\(\displaystyle\int_{\pi/6}^{\pi/4}\frac{1}{\sin 2x(\tan^5 x + \cot^5 x)}\,dx\)",
    r"\(\displaystyle\int_{\pi/6}^{\pi/4}\frac{(1 + \tan^2 x)}{2\tan x(\tan^5 x + \cot^5 x)}\,dx\)",
    r"Let \(\tan x = t\)",
    r"\(\tan\frac{\pi}{6} = t\), \(t = \tan\frac{\pi}{4}\)",
    r"\(\frac{1}{\sqrt{3}} = t\), \(t = 1\)",
    r"\(\displaystyle\int_{1/\sqrt{3}}^{1}\frac{dt}{2t\left(t^5 + \frac{1}{t^5}\right)}\)",
    r"\(\displaystyle\int_{1/\sqrt{3}}^{1}\frac{t^5\,dt}{2t(t^{10} + 1)} = \int_{1/\sqrt{3}}^{1}\frac{t^4\,dt}{2(1 + t^{10})}\)",
    r"\(t^5 = u\)",
    r"\(5t^4\,dt = du\)",
    r"\(\displaystyle\int_{(1/\sqrt{3})^5}^{1}\frac{du}{5 \cdot 2(1 + u^2)} = \frac{1}{10}\left[\tan^{-1}u\right]_{(1/\sqrt{3})^5}^{1}\)",
    r"\(= \frac{1}{10}\left[\frac{\pi}{4} - \tan^{-1}\frac{1}{(\sqrt{3})^5}\right]\)"))

at(32)

q(18, "Conic Sections",
  p(r"Let the length of the latus rectum of an ellipse with its major axis along x-axis and centre at the origin, be 8. If the distance between the foci of this ellipse is equal to the length of its minor axis, then which one of the following points lies on it ?"),
  opts(r"\((4\sqrt{2}, 2\sqrt{3})\)", r"\((4\sqrt{3}, 2\sqrt{3})\)", r"\((4\sqrt{3}, 2\sqrt{2})\)", r"\((4\sqrt{2}, 2\sqrt{2})\)"),
  ["C"],
  p(r"\(\frac{2b^2}{a} = 8\)",
    r"\(\Rightarrow b^2 = 4a\)",
    r"\(2ae = 2b\)",
    r"\(b = ae\)",
    r"\(b^2 = a^2(1 - e^2)\)",
    r"\(b^2 = a^2 - a^2e^2\)",
    r"\(b^2 = a^2 - b^2\)",
    r"\(2b^2 = a^2\)",
    r"\(2 \times 4a = a^2\)",
    r"\(a = 8\)",
    r"\(a^2 = 64\)",
    r"\(b^2 = 32\)",
    r"\(\frac{x^2}{64} + \frac{y^2}{32} = 1\)"))

at(33)

q(19, "Conic Sections",
  p(r"If a hyperbola has length of its conjugate axis equal to 5 and the distance between its foci is 13, then the eccentricity of the hyperbola is :"),
  opts(r"\(\frac{13}{6}\)", "2", r"\(\frac{13}{12}\)", r"\(\frac{13}{8}\)"),
  ["C"],
  p(r"\(2ae = 13\)",
    r"\(2b = 5\)",
    r"\(\Rightarrow b = \frac{5}{2}\)",
    r"\(\because b^2 = a^2(e^2 - 1)\)",
    r"\(b^2 = a^2e^2 - a^2\)",
    r"\(\frac{25}{4} = \frac{169}{4} - a^2\)",
    r"\(a^2 = \frac{144}{4} = 36\)",
    r"\(a = 6\)",
    r"\(\frac{x^2}{6^2} - \frac{y^2}{\frac{25}{4}} = 1\)",
    r"\(2ae = 13\) \(\because a = 6\)",
    r"\(2 \times 6 \times e = 13\)",
    r"\(e = \frac{13}{12}\)"))

q(20, "Probability",
  p(r"Let \(S = \{1, 2, \ldots, 20\}\). A subset B of S is said to be \"nice\", if the sum of the elements of B is 203. Then the probability that a randomly chosen subset of S is \"nice\" is :"),
  opts(r"\(\frac{5}{2^{20}}\)", r"\(\frac{7}{2^{20}}\)", r"\(\frac{4}{2^{20}}\)", r"\(\frac{6}{2^{20}}\)"),
  ["A"],
  p(r"7",
    r"1, 6",
    r"2, 5",
    r"3, 4",
    r"1, 2, 4",
    r"\(\because p = \frac{5}{2^{20}}\)"))

q(21, "Application of Derivatives",
  p(r"Let x, y be positive real numbers and m, n positive integers. The maximum value of the expression \(\frac{x^m y^n}{(1 + x^{2m})(1 + y^{2n})}\) is :"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{4}\)", r"\(\frac{m + n}{6mn}\)", "1"),
  ["B"],
  p(r"\(\frac{x^m y^n}{(1 + x^{2m})(1 + y^{2n})}\)",
    r"\(= \frac{x^m\, y^n}{x^m\left(\frac{1}{x^m} + x^m\right)y^n\left(\frac{1}{y^n} + y^n\right)}\)",
    r"For max \(\frac{1}{(\min)(\min)}\)",
    r"\(\frac{1}{(2)(2)} = \frac{1}{4}\)"))

at(34)

q(22, "Three Dimensional Geometry",
  p(r"If the point \((2, \alpha, \beta)\) lies on the plane which passes through the points (3, 4, 2) and (7, 0, 6) and is perpendicular to the plane \(2x - 5y = 15\), then \(2\alpha - 3\beta\) is equal to"),
  opts("12", "7", "17", "5"),
  ["B"],
  p(r"Normal vector of plane",
    r"\(\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & -5 & 0 \\ -4 & -4 & 4 \end{vmatrix} = -4(5\hat{i} + 2\hat{j} - 3\hat{k})\)",
    r"equation of plane is",
    r"\(5(x - 7) + 2y - 3(z - 6) = 0\)",
    r"\(5x + 2y - 3z = 17\)",
    r"then \((2\alpha - 3\beta) = 17 - 10 = 7\)"))

q(23, "Binomial Theorem",
  p(r"Let \(S_n = 1 + q + q^2 + \ldots + q^n\) and \(T_n = 1 + \left(\frac{q + 1}{2}\right) + \left(\frac{q + 1}{2}\right)^2 + \ldots + \left(\frac{q + 1}{2}\right)^n\) where q is a real number and \(q \neq 1\). If \({}^{101}C_1 + {}^{101}C_2 \cdot S_1 + \ldots + {}^{101}C_{101} \cdot S_{100} = \alpha T_{100}\) then \(\alpha\) is equal to"),
  opts("202", "200", r"\(2^{100}\)", r"\(2^{99}\)"),
  ["C"],
  p(r"\({}^{101}C_1 + {}^{101}C_2(1 + q) + {}^{101}C_3(1 + q + q^2) + \ldots + {}^{101}C_{101}(1 + q + \ldots + q^{100}) = 2\alpha\left(1 - \left(\frac{1 + q}{2}\right)^{101}\right)\)",
    r"\(\Rightarrow {}^{101}C_1(1 - q) + {}^{101}C_2(1 - q^2) + \ldots + {}^{101}C_{101}(1 - q^{101}) = 2\alpha\left(1 - \left(\frac{1 + q}{2}\right)^{101}\right)\)",
    r"\(\Rightarrow (2^{101} - 1) - ((1 + q)^{101} - 1) = 2\alpha\left(1 - \left(\frac{1 + q}{2}\right)^{101}\right)\)",
    r"\(\Rightarrow 2^{101}\left(1 - \left(\frac{1 + q}{2}\right)^{101}\right) = 2\alpha\left(1 - \left(\frac{1 + q}{2}\right)^{101}\right)\)",
    r"\(2\alpha = 2^{101} \Rightarrow \alpha = 2^{100}\)"))

at(35)

q(24, "Vector Algebra",
  p(r"Let \(\sqrt{3}\,\hat{i} + \hat{j}\), \(\hat{i} + \sqrt{3}\,\hat{j}\) and \(\beta\hat{i} + (1 - \beta)\hat{j}\) respectively be the position vectors of the points A, B and C with respect to the origin O. If the distance of C from the bisector of the acute angle between OA and OB is \(\frac{3}{\sqrt{2}}\), then the sum of all possible values of \(\beta\) is :"),
  opts("4", "1", "2", "3"),
  ["B"],
  p(img(24, 35, (180, 345, 440, 585), "coordinate axes with origin O; the triangle OAB with A(root 3, 1) and B(1, root 3) in the first quadrant, OA and OB drawn from the origin and A joined to B"),
    r"Now, \(\left|\frac{\beta - (1 - \beta)}{\sqrt{2}}\right| = \frac{3}{\sqrt{2}}\)",
    r"\(\Rightarrow 2\beta - 1 = \pm 3\)",
    r"\(\beta = 2, -1\)"))

q(25, "Inverse Trigonometric Functions",
  p(r"All x satisfying the inequality \((\cot^{-1}x)^2 - 7(\cot^{-1}x) + 10 \gt 0\), lie in the interval :"),
  opts(r"\((\cot 2, \infty)\)", r"\((-\infty, \cot 5) \cup (\cot 2, \infty)\)", r"\((\cot 5, \cot 4)\)", r"\((-\infty, \cot 5) \cup (\cot 4, \cot 2)\)"),
  ["A"],
  p(r"\((\cot^{-1}x)^2 - 7\cot^{-1}x + 10 \gt 0\)",
    r"\((\cot^{-1}x)^2 - 5\cot^{-1}x - 2\cot^{-1}x + 10 \gt 0\)",
    r"\((\cot^{-1}x)(\cot^{-1}x - 5) - 2(\cot^{-1}x - 5) \gt 0\)",
    r"\((\cot^{-1}x - 5)(\cot^{-1}x - 2) \gt 0\)",
    r"\(\cot^{-1}x \gt 5\) or \(\cot^{-1}x \lt 2\)",
    r"\(\Rightarrow \cot^{-1}x \lt 2\) (as \(\cot^{-1} \in (0, \pi)\))",
    r"\(\Rightarrow x \in (\cot 2, \infty)\)"))

q(26, "Probability",
  p(r"A bag contains 30 white balls and 10 red balls. 16 balls are drawn one by one randomly from the bag with replacement. If X be the number of white balls drawn, then \(\left(\frac{\text{mean of X}}{\text{standard deviation of X}}\right)\) is equal to :"),
  opts("4", r"\(3\sqrt{2}\)", r"\(\frac{4\sqrt{3}}{3}\)", r"\(4\sqrt{3}\)"),
  ["B"],
  p(r"P(probability of getting white ball) \(= \frac{30}{40}\)",
    r"\(q = \frac{1}{4}\), \(n = 16\)",
    r"mean \(= np = 16 \times \frac{3}{4} = 12\)",
    r"(S.D) \(= \sqrt{npq} = \sqrt{3}\)",
    r"\(\frac{\text{Mean of x}}{\text{(standerd deviation of x)}} = \frac{12}{\sqrt{3}} = 4\sqrt{3}\)"),
  status="NEEDS_REVIEW",
  note="The printed answer is [2] (\\(3\\sqrt{2}\\)), but the printed solution works out \\(\\frac{12}{\\sqrt{3}} = 4\\sqrt{3}\\), which is option 4. The solution is correct (mean 12, S.D. \\(\\sqrt{3}\\)), so the printed answer key looks wrong. Kept as printed.")

at(36)

q(27, "Trigonometric Functions",
  p(r"Given \(\frac{b + c}{11} = \frac{c + a}{12} = \frac{a + b}{13}\) for a \(\Delta\)ABC with usual notation. If \(\frac{\cos A}{\alpha} = \frac{\cos B}{\beta} = \frac{\cos C}{\gamma}\), then the ordered triad \((\alpha, \beta, \gamma)\) has a value"),
  opts(r"\((19, 7, 25)\)", r"\((7, 19, 25)\)", r"\((5, 12, 13)\)", r"\((3, 4, 5)\)"),
  ["A"],
  p(r"\(b + c = 11k\)",
    r"\(a + c = 12k\)",
    r"\(a + b = 13k\)",
    r"\(2(a + b + c) = 36k\)",
    r"\(a + b + c = 18k\)",
    r"\(a = 7k,\ c = 5k,\ b = 6k\)",
    r"\(\cos A = \frac{b^2 + c^2 - a^2}{2bc} = \frac{36k^2 + 25k^2 - 49k^2}{2 \times 6k \times 5k} = \frac{12k^2}{2 \times 6k \times 5k} = \frac{1}{5}\)",
    r"\(\cos B = \frac{c^2 + a^2 - b^2}{2ca} = \frac{25k^2 + 49k^2 - 36k^2}{2 \times 5k \times 7k} = \frac{38k^2}{2 \times 5k \times 7k} = \frac{19}{35}\)",
    r"\(\cos C = \frac{b^2 + a^2 - c^2}{2ab} = \frac{36k^2 + 49k^2 - 25k^2}{2 \times 7k \times 6k} = \frac{60k^2}{2 \times 7k \times 6k} = \frac{60}{12 \times 7} = \frac{5}{7}\)",
    r"\(\frac{1}{5\alpha} = \frac{19}{35\beta} = \frac{5}{7\gamma} = \lambda\)",
    r"\(\alpha = \frac{1}{5\lambda},\ \beta = \frac{19}{35\lambda},\ \gamma = \frac{5}{7\lambda}\)",
    r"\(\alpha : \beta : \gamma\)",
    r"\(\frac{1}{5\lambda} : \frac{19}{35\lambda} : \frac{5}{7\lambda}\)",
    r"\(7 : 19 : 25\)"),
  status="NEEDS_REVIEW",
  note="The printed answer is [1] (19, 7, 25), but the printed solution ends with \\(\\alpha : \\beta : \\gamma = 7 : 19 : 25\\), which is option 2 (7, 19, 25). The working checks out, so the printed answer key looks wrong. Kept as printed.")

q(28, "Conic Sections",
  p(r"A circle cuts a chord of length 4a on the x-axis and passes through a point on the y-axis, distant 2b from the origin. Then the locus of the centre of this circle, is :"),
  opts("an ellipse", "a parabola", "a hyperbola", "a straight line"),
  ["B"],
  p(r"Let the equation of circle is \(x^2 + y^2 + 2gx + 2fy + c = 0\)",
    r"It passes through \((0, 2b)\)",
    r"\(0 + 4b^2 + 2g \times 0 + 4f + c = 0\)",
    r"\(4b^2 + 4f + c = 0\) \(\ldots\)(1)",
    r"\(2\sqrt{g^2 - c} = 4a\) \(\ldots\)(2)",
    r"\(g^2 - c = 4a^2\) \(\therefore c = (g^2 - 4a^2)\)",
    r"Putting in eq. (1)",
    r"\(4b^2 + 4f + g^2 - 4a^2 = 0\)",
    r"\(x^2 + 4y + 4(b^2 - a^2) = 0\)",
    r"It represent a parabola."))

at(37)

q(29, "Straight Lines",
  p(r"If in a parallelogram ABDC, the coordinates of A, B and C are respectively (1, 2), (3, 4) and (2, 5), then the equation of the diagonal AD is :"),
  opts(r"\(5x + 3y - 11 = 0\)", r"\(5x - 3y + 1 = 0\)", r"\(3x - 5y + 7 = 0\)", r"\(3x + 5y - 13 = 0\)"),
  ["B"],
  p(r"Coordinates of point D are \((4, 7)\)",
    r"Equation of line AD is \(5x - 3y + 1 = 0\)"))

q(30, "Conic Sections",
  p(r"If the area of the triangle whose one vertex is at the vertex of the parabola, \(y^2 + 4(x - a^2) = 0\) and the other two vertices are the points of intersection of the parabola and y-axis, is 250 sq. units, then a value of 'a' is"),
  opts(r"\(5\sqrt{5}\)", r"\((10)^{2/3}\)", r"\(5(2^{1/3})\)", "5"),
  ["D"],
  p(r"\(y^2 = -4(x - a^2)\)",
    img(30, 37, (230, 865, 540, 1140), "parabola y squared = -4(x - a squared) opening to the left with vertex V(a squared, 0) on the positive x-axis; it cuts the y-axis at A(0, 2a) above and B(0, -2a) below; the triangle ABV is drawn with A joined to V and B joined to V"),
    r"\(\because\) ar \(\Delta ABV = 250\)",
    r"\(\frac{1}{2} \times 4a \times a^2 = 250\)",
    r"\(a^3 = 125\)",
    r"\(a = 5\)"))

paper.save()
