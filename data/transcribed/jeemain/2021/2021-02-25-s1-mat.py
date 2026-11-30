"""25 Feb 2021 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-25-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Three Dimensional Geometry",
  p(r"Let \(\alpha\) be the angle between the lines whose direction cosines satisfy the equations \(l + m - n = 0\) and \(l^2 + m^2 - n^2 = 0\). Then the value of \(\sin^4\alpha + \cos^4\alpha\) is :"),
  opts(r"\(\frac{3}{8}\)", r"\(\frac{3}{4}\)", r"\(\frac{5}{8}\)", r"\(\frac{1}{2}\)"),
  ["C"],
  p(r"\(\ell + m = n\) ....... (i)",
    r"\(\ell^2 + m^2 = n^2\) ....... (ii), put \(n = (\ell + m)\) in (ii)",
    r"\(\ell^2 + m^2 = (\ell + m)^2\)",
    r"\(\Rightarrow \ell m = 0\)",
    r"Case \(\ell = 0\): \(m = n\). Since \(\ell^2 + m^2 + n^2 = 1\), \(0 + m^2 + n^2 = 1\), so \(m = \pm\frac{1}{\sqrt{2}}\). Direction cosines are \(0, \frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\) and \(0, \frac{-1}{\sqrt{2}}, \frac{-1}{\sqrt{2}}\).",
    r"Case \(m = 0\): \(n = \ell\). Since \(\ell^2 + m^2 + n^2 = 1\), \(\ell^2 + 0 + \ell^2 = 1\), so \(\ell = \pm\frac{1}{\sqrt{2}}\). Direction cosines are \(\frac{1}{\sqrt{2}}, 0, \frac{1}{\sqrt{2}}\) and \(\frac{-1}{\sqrt{2}}, 0, \frac{-1}{\sqrt{2}}\).",
    r"Now if we take direction cosines of the lines as \(0, \frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\) and \(\frac{1}{\sqrt{2}}, 0, \frac{1}{\sqrt{2}}\)",
    r"\(\therefore \cos\alpha = \left|0 + 0 + \frac{1}{2}\right| = \frac{1}{2}\)",
    r"\(\therefore \sin^4\alpha + \cos^4\alpha = \left(\frac{\sqrt{3}}{2}\right)^4 + \left(\frac{1}{2}\right)^4 = \frac{9}{16} + \frac{1}{16} = \frac{10}{16} = \frac{5}{8}\)"))

q(2, "Application of Derivatives",
  p(r"If Rolle's theorem holds for the function \(f(x) = x^3 - ax^2 + bx - 4\), \(x \in [1, 2]\) with \(f'\left(\frac{4}{3}\right) = 0\), then ordered pair \((a, b)\) is equal to :"),
  opts(r"\((5, 8)\)", r"\((-5, 8)\)", r"\((5, -8)\)", r"\((-5, -8)\)"),
  ["A"],
  p(r"\(f(1) = f(2)\)",
    r"\(\Rightarrow 1 - a + b - 4 = 8 - 4a + 2b - 4\)",
    r"\(3a - b = 7\)",
    r"\(f'(x) = 3x^2 - 2ax + b\) \(\Rightarrow\) \(f'\left(\frac{4}{3}\right) = 0 \Rightarrow 3 \times \frac{16}{9} - \frac{8}{3}a + b = 0\)",
    r"\(\Rightarrow -8a + 3b = -16\) ............. (2)",
    r"\(a = 5,\ b = 8\)"))

at(3)

q(3, "Probability",
  p(r"The coefficients \(a\), \(b\) and \(c\) of the quadratic equation, \(ax^2 + bx + c = 0\) are obtained by throwing a dice three times. The probability that this equation has equal roots is :"),
  opts(r"\(\frac{1}{36}\)", r"\(\frac{1}{72}\)", r"\(\frac{1}{54}\)", r"\(\frac{5}{216}\)"),
  ["D"],
  p(r"\(\because ax^2 + bx + c = 0\)",
    r"For equal roots \(\Delta = 0\)",
    r"\(\Rightarrow b^2 - 4ac = 0\)",
    r"\(\Rightarrow b^2 = 4ac\)",
    r"\(\therefore\) possible value of \(ac\) is 1, 4 or 9",
    r"Case I: if \(ac = 1 \Rightarrow b = 2\). \(\therefore (a, b, c) \equiv (1, 2, 1)\): 1 way",
    r"Case II: if \(ac = 4 \Rightarrow b = 4\). \((a, c)\) can be \((4, 1)\), \((1, 4)\) or \((2, 2)\). \(\therefore\) 3 ways",
    r"Case III: if \(ac = 9 \Rightarrow b = 6\). \((a, c) = (3, 3)\). \(\therefore\) one possible way",
    r"\(\therefore\) total possible ways \(= 1 + 3 + 1 = 5\)",
    r"\(\therefore\) Required probability \(= \frac{5}{6 \times 6 \times 6} = \frac{5}{216}\)"))

at(4)

q(4, "Conic Sections",
  p(r"A tangent is drawn to the parabola \(y^2 = 6x\) which is perpendicular to the line \(2x + y = 1\). Which of the following points does NOT lie on it ?"),
  opts(r"\((-6, 0)\)", r"\((0, 3)\)", r"\((4, 5)\)", r"\((5, 4)\)"),
  ["D"],
  p(r"Equation of tangent : \(y = mx + \frac{3}{2m}\)",
    r"\(m_T = \frac{1}{2}\) (\(\because\) perpendicular to line \(2x + y = 1\))",
    r"\(\therefore\) tangent is \(y = \frac{x}{2} + 3 \Rightarrow x - 2y + 6 = 0\)",
    r"clearly \((5, 4)\) does not satisfy the above equation"))

q(5, "Trigonometric Functions",
  p(r"All possible values of \(\theta \in [0, 2\pi]\) for which \(\sin 2\theta + \tan 2\theta \gt 0\) lie in :"),
  opts(r"\(\left(0, \frac{\pi}{2}\right) \cup \left(\frac{\pi}{2}, \frac{3\pi}{4}\right) \cup \left(\pi, \frac{7\pi}{6}\right)\)",
       r"\(\left(0, \frac{\pi}{4}\right) \cup \left(\frac{\pi}{2}, \frac{3\pi}{4}\right) \cup \left(\frac{3\pi}{2}, \frac{11\pi}{6}\right)\)",
       r"\(\left(0, \frac{\pi}{2}\right) \cup \left(\pi, \frac{3\pi}{2}\right)\)",
       r"\(\left(0, \frac{\pi}{4}\right) \cup \left(\frac{\pi}{2}, \frac{3\pi}{4}\right) \cup \left(\pi, \frac{5\pi}{4}\right) \cup \left(\frac{3\pi}{2}, \frac{7\pi}{4}\right)\)"),
  ["D"],
  p(r"\(\sin 2\theta + \tan 2\theta \gt 0\)",
    r"\(\frac{2\tan\theta}{1 + \tan^2\theta} + \frac{2\tan\theta}{1 - \tan^2\theta} \gt 0\)",
    r"\(\tan\theta = t\)",
    r"\(\frac{2t}{1 + t^2} + \frac{2t}{1 - t^2} \gt 0\)",
    r"\(\frac{2t - 2t^3 + 2t + 2t^3}{(1 - t^2)(1 + t^2)} \gt 0\)",
    r"\(\frac{4t}{(1 - t^2)(1 + t^2)} \gt 0\)",
    r"\(\frac{t}{(t^2 - 1)(t^2 + 1)} \lt 0\)",
    r"\(\Rightarrow \frac{t}{(t - 1)(t + 1)} \lt 0\)",
    img(5, 4, (390, 1225, 800, 1305), "Sign chart of t over (t - 1)(t + 1) on the number line with points -1, 0 and 1 marked; the expression is positive to the right of 1 and between -1 and 0, negative between 0 and 1 and to the left of -1"),
    r"\(t \in (-\infty, -1) \cup (0, 1)\)",
    r"\(\Rightarrow \tan\theta \in (-\infty, -1) \cup (0, 1)\)",
    img(5, 5, (400, 170, 790, 440), "Graph of tan theta on [0, 2 pi] with the horizontal lines at 1 and -1 drawn dashed and the parts of the curve with tan theta in (-infinity, -1) or (0, 1) hatched"),
    r"\(\theta \in \left(0, \frac{\pi}{4}\right) \cup \left(\frac{\pi}{2}, \frac{3\pi}{4}\right) \cup \left(\pi, \frac{5\pi}{4}\right) \cup \left(\frac{3\pi}{2}, \frac{7\pi}{4}\right)\)"))

at(5)

q(6, "Sets",
  p(r"The statement \(A \to (B \to A)\) is equivalent to :"),
  opts(r"\(A \to (A \wedge B)\)", r"\(A \to (A \vee B)\)", r"\(A \to (A \to B)\)", r"\(A \to (A \leftrightarrow B)\)"),
  ["B"],
  p(r"\(A \to (B \to A) \equiv {\sim}A \vee (B \to A)\)",
    r"\(\equiv {\sim}A \vee ({\sim}B \vee A) \equiv {\sim}A \vee (A \vee {\sim}B) \equiv ({\sim}A \vee A) \vee {\sim}B \equiv t \vee {\sim}B \equiv t\)",
    "option (2)",
    r"\(A \to (A \vee B) \equiv {\sim}A \vee (A \vee B) \equiv ({\sim}A \vee A) \vee B \equiv t \vee B \equiv t\)"))

q(7, "Relations and Functions",
  p(r"Let \(f, g : N \to N\) such that \(f(n + 1) = f(n) + f(1)\ \forall n \in N\) and \(g\) be any arbitrary function. Which of the following statements is NOT true ?"),
  opts(r"If \(f\) is onto, then \(f(n) = n\ \forall n \in N\)",
       r"If \(g\) is onto, then \(f \circ g\) is one-one",
       r"\(f\) is one-one",
       r"If \(f \circ g\) is one-one, then \(g\) is one-one"),
  ["B"],
  p(r"\(f(2) = 2f(1)\)",
    r"\(f(3) = 3f(1)\)",
    r"\(f(x) = xf(1)\)",
    r"\(f(g(x)) = g(x) \cdot f(1)\)  \(\because f \circ g(x)\) is one-one",
    r"\(\therefore g(x)\) will also be one-one"))

q(8, "Integrals",
  p(r"The value of \(\int_{-1}^{1} x^2 e^{[x^3]}\,dx\), where \([t]\) denotes the greatest integer \(\le t\), is :"),
  opts(r"\(\frac{e - 1}{3e}\)", r"\(\frac{e + 1}{3e}\)", r"\(\frac{1}{3e}\)", r"\(\frac{e + 1}{3}\)"),
  ["B"],
  p(r"\(I = \int_{-1}^{1} x^2 e^{[x^3]}\,dx\)",
    r"Let \(x^3 = t\)",
    r"\(I = \frac{1}{3}\int_{-1}^{1} e^{[t]}\,dt\)",
    r"\(= \frac{1}{3}\left(\int_{-1}^{0} e^{-1}\,dx + \int_0^1 e^0\,dx\right)\)",
    r"\(= \frac{1}{3e} + \frac{1}{3} = \frac{1 + e}{3e}\)"))

at(6)

q(9, "Complex Numbers and Quadratic Equations",
  p(r"The integer \(k\), for which the inequality \(x^2 - 2(3k - 1)x + 8k^2 - 7 \gt 0\) is valid for every \(x\) in \(R\), is :"),
  opts("4", "2", "0", "3"),
  ["D"],
  p(r"Discriminant \(D \lt 0\) \([\because a \gt 0]\)",
    r"\(4(3k - 1)^2 - 4(8k^2 - 7) \lt 0\)",
    r"\(\Rightarrow 9k^2 + 1 - 6k - 8k^2 + 7 \lt 0\)",
    r"\(\Rightarrow k^2 - 6k + 8 \lt 0\)",
    r"\(\Rightarrow (k - 2)(k - 4) \lt 0\)",
    r"\(\Rightarrow k \in (2, 4)\)  \(\therefore\) integral value of \(k\) is 3"))

q(10, "Integrals",
  p(r"The value of the integral",
    r"\[\int \frac{\sin\theta \cdot \sin 2\theta\,(\sin^6\theta + \sin^4\theta + \sin^2\theta)\sqrt{2\sin^4\theta + 3\sin^2\theta + 6}}{1 - \cos 2\theta}\,d\theta\]",
    r"is : (where \(c\) is a constant of integration)"),
  opts(r"\(\frac{1}{18}\left[11 - 18\sin^2\theta + 9\sin^4\theta - 2\sin^6\theta\right]^{\frac{3}{2}} + c\)",
       r"\(\frac{1}{18}\left[11 - 18\cos^2\theta + 9\cos^4\theta - 2\cos^6\theta\right]^{\frac{3}{2}} + c\)",
       r"\(\frac{1}{18}\left[9 - 2\sin^6\theta + 3\sin^4\theta - 6\sin^2\theta\right]^{\frac{3}{2}} + c\)",
       r"\(\frac{1}{18}\left[9 - 2\cos^6\theta - 3\cos^4\theta - 6\cos^2\theta\right]^{\frac{3}{2}} + c\)"),
  ["B"],
  p(r"\(\int \frac{\sin\theta\,(2\sin\theta\cos\theta)(\sin^6\theta + \sin^4\theta + \sin^2\theta)\sqrt{2\sin^4\theta + 3\sin^2\theta + 6}}{2\sin^2\theta}\,d\theta\)",
    r"Let \(\sin\theta = t\), \(\cos\theta \cdot d\theta = dt\)",
    r"\(\Rightarrow \int (t^6 + t^4 + t^2)\sqrt{2t^4 + 3t^2 + 6}\,dt\)",
    r"\(\Rightarrow \int (t^5 + t^3 + t)\sqrt{2t^6 + 3t^4 + 6t^2}\,dt\)",
    r"Let \(2t^6 + 3t^4 + 6t^2 = z\)",
    r"\(\Rightarrow 12(t^5 + t^3 + t)\,dt = dz\)",
    r"\(\Rightarrow \int \frac{z^{1/2}}{12}\,dz\)",
    r"\(\Rightarrow \frac{z^{3/2}}{18} + c\)",
    r"\(\Rightarrow \frac{(2t^6 + 3t^4 + 6t^2)^{3/2}}{18} + c \Rightarrow \frac{(2\sin^6\theta + 3\sin^4\theta + 6\sin^2\theta)^{3/2}}{18} + c\)",
    r"\(\frac{\left(2(1 - \cos^2\theta)^3 + 3(1 - \cos^2\theta)^2 + 6(1 - \cos^2\theta)\right)^{3/2}}{18} + c\)",
    r"\(\frac{\left(2(1 - \cos^6\theta - 3\cos^2\theta + 3\cos^4\theta) + 3(1 + \cos^4\theta - 2\cos^2\theta) + 6(1 - \cos^2\theta)\right)^{3/2}}{18} + c\)",
    r"\(\frac{\left(-2\cos^6\theta + 9\cos^4\theta - 18\cos^2\theta + 11\right)^{3/2}}{18} + c\)"))

at(7)

q(11, "Application of Derivatives",
  p(r"A man is observing, from the top of a tower, a boat speeding towards the tower from a certain point A, with uniform speed. At that point, angle of depression of the boat with the man's eye is \(30^\circ\) (Ignore man's height). After sailing for 20 seconds, towards the base of the tower (which is at the level of water), the boat has reached a point B, where the angle of depression is \(45^\circ\). Then the time taken (in seconds) by the boat from B to reach the base of the tower is :"),
  opts(r"\(10\sqrt{3}\)", r"\(10(\sqrt{3} + 1)\)", "10", r"\(10(\sqrt{3} - 1)\)"),
  ["B"],
  p(img(11, 7, (172, 995, 450, 1275), "The man at the top P of a tower of height h above its base C. The boat is at A at time 0 and at B at 20 s, with A, B, C in a line on the water. The angles of depression from P are 30 degrees at A and 45 degrees at B. AB is marked y and BC is marked h."),
    "Let speed of boat is \\(v\\) m/s",
    r"Let height of tower \(= h\) m",
    r"\(\therefore BC = h\)",
    r"\(\therefore y = h\cot 30^\circ - h\cot 45^\circ\)",
    r"\(y = h(\sqrt{3} - 1)\)",
    r"\(\therefore v = \frac{y}{20} = \frac{h(\sqrt{3} - 1)}{20}\) m/s",
    r"\(\therefore\) Time taken from B to C",
    r"\(t' = \frac{h}{v} = \frac{h}{\frac{h(\sqrt{3} - 1)}{20}} = 10(\sqrt{3} + 1)\) sec"))

at(8)

q(12, "Complex Numbers and Quadratic Equations",
  p(r"Let the lines \((2 - i)z = (2 + i)\bar{z}\) and \((2 + i)z + (i - 2)\bar{z} - 4i = 0\), (here \(i^2 = -1\)) be normal to a circle \(C\). If the line \(iz + \bar{z} + 1 + i = 0\) is tangent to this circle \(C\), then its radius is :"),
  opts(r"\(\frac{1}{2\sqrt{2}}\)", r"\(\frac{3}{2\sqrt{2}}\)", r"\(3\sqrt{2}\)", r"\(\frac{3}{\sqrt{2}}\)"),
  ["B"],
  p(r"\(2(x + iy) - i(x + iy) = (2 + i)(x - iy)\)",
    r"\(2x + y + i(2y - x) = 2x - 2iy + ix + y\)",
    r"\(2i(2y - x) = 0\), \(y = \frac{x}{2}\) ............... (1)",
    r"\((2 + i)(x + iy) + (i - 2)(x - iy) - 4i = 0\)",
    r"\(2x + 2iy + ix - y + ix + y - 2x + 2iy - 4i = 0\)",
    r"\(i(2y + x + x + 2y - 4) = 0\)",
    r"\(\Rightarrow 4y + 2x = 4 \Rightarrow 2y + x = 2\) ................... (2)",
    r"from (1) and (2), \(x = 1,\ y = \frac{1}{2}\)",
    r"\((x + iy)i + x - iy + 1 + i = 0 \Rightarrow ix - y + x - iy + 1 + i = 0\)",
    r"\(\Rightarrow i(x - y + 1) + (x - y + 1) = 0 \Rightarrow x - y + 1 = 0\)",
    r"\(\therefore\) radius \(= \frac{\left|1 - \frac{1}{2} + 1\right|}{\sqrt{2}} = \frac{3}{2\sqrt{2}}\)"))

q(13, "Conic Sections",
  p(r"If the curves, \(\frac{x^2}{a} + \frac{y^2}{b} = 1\) and \(\frac{x^2}{c} + \frac{y^2}{d} = 1\) intersect each other at an angle of \(90^\circ\), then which of the following relations is TRUE ?"),
  opts(r"\(a - c = b + d\)", r"\(ab = \frac{c + d}{a + b}\)", r"\(a + b = c + d\)", r"\(a - b = c - d\)"),
  ["D"],
  p(r"\(\frac{x^2}{a} + \frac{y^2}{b} = 1\) ....... (i) Ellipse",
    r"\(\frac{x^2}{c} - \frac{y^2}{(-d)} = 1\) ....... (ii) Hyperbola",
    r"\(\therefore\) (i) and (ii) are orthogonal",
    r"\(\therefore\) these will be confocal",
    r"\(\sqrt{a - b} = \sqrt{c + (-d)}\)",
    r"\(\Rightarrow (a - b) = c - d\)"))

at(9)

q(14, "Differential Equations",
  p(r"If a curve passes through the origin and the slope of the tangent to it at any point \((x, y)\) is \(\frac{x^2 - 4x + y + 8}{x - 2}\), then this curve also passes through the point :"),
  opts(r"\((4, 4)\)", r"\((5, 5)\)", r"\((5, 4)\)", r"\((4, 5)\)"),
  ["B"],
  p(r"Let \((y + 4) = t(x - 2)\)",
    r"\(\therefore \frac{dy}{dx} = \frac{dt}{dx}(x - 2) + t\)",
    r"\(\therefore\) given differential equation becomes",
    r"\(\frac{dt}{dx}(x - 2) + t = \frac{(x - 2)^2 + (x - 2)t}{(x - 2)}\)",
    r"\(\frac{dt}{dx}(x - 2) + t = (x - 2) + t\)",
    r"\(\therefore \frac{dt}{dx} = 1\)",
    r"\(\Rightarrow t = x + c\)  \(\because t = \frac{y + 4}{x - 2}\)",
    r"\(\Rightarrow \frac{y + 4}{x - 2} = x + c\)  \(\because\) it passes through \((0, 0)\)",
    r"\(\therefore -2 = 0 + c\)  \(\therefore c = -2\)",
    r"\(\therefore \frac{y + 4}{x - 2} = x - 2\)",
    r"\(y + 4 = (x - 2)^2\)",
    r"\(\therefore\) clearly it will pass through \((2, -4)\)",
    r"Check the option: the curve also passes through the point \((5, 5)\)"))

at(10)

q(15, "Limits and Derivatives",
  p(r"\(\lim_{n \to \infty}\left(1 + \frac{1 + \frac{1}{2} + \cdots + \frac{1}{n}}{n^2}\right)^n\) is equal to :"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{e}\)", "0", "1"),
  ["D"],
  p(r"Let limit be \(L\)",
    r"So, \(L = e^{\lim_{n \to \infty}\left(\frac{1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n}}{n}\right)} = e^k\) (say)",
    r"Now assume \(n = 2^p + \lambda\), \(\lambda \in \{0, 1, 2, \ldots, 2^p - 1\}\)",
    r"Now assume \(1 + \left(\frac{1}{2} + \frac{1}{3}\right) + \left(\frac{1}{4} + \frac{1}{5} + \frac{1}{6} + \frac{1}{7}\right) + \cdots + \left(\frac{1}{2^{p-1}} + \frac{1}{2^{p-1} + 1} + \cdots + \frac{1}{2^p - 1}\right) + \left(\frac{1}{2^p} + \frac{1}{2^p + 1} + \cdots + \frac{1}{2^p + \lambda}\right) = S\)",
    r"So, \(S \lt 1 + \left(\frac{1}{2} + \frac{1}{2}\right) + \left(\frac{1}{4} + \frac{1}{4} + \frac{1}{4} + \frac{1}{4}\right) + \cdots + \left(\frac{1}{2^p} + \frac{1}{2^p} + \cdots + \frac{1}{2^p}\right)\) (the last bracket has \((\lambda + 1)\) times)",
    r"\(\Rightarrow S \lt \underbrace{1 + 1 + 1 + \cdots}_{p\text{ times}} + \frac{\lambda + 1}{2^p} \lt p + 1\)",
    r"Hence \(k \le \lim_{n \to \infty}\frac{p + 1}{2^p + \lambda} = 0\)",
    r"Also, \(S \gt \underbrace{\left(\frac{1}{n} + \frac{1}{n} + \frac{1}{n} + \cdots + \frac{1}{n}\right)}_{n\text{ times}} = 1\)",
    r"Hence \(k \ge \lim_{n \to \infty}\frac{1}{n} = 0\)",
    r"So, \(L = 1\)"))

q(16, "Sequences and Series",
  p(r"If \(0 \lt \theta, \phi \lt \frac{\pi}{2}\), \(x = \sum_{n=0}^{\infty}\cos^{2n}\theta\), \(y = \sum_{n=0}^{\infty}\sin^{2n}\phi\) and \(z = \sum_{n=0}^{\infty}\cos^{2n}\theta \cdot \sin^{2n}\phi\) then :"),
  opts(r"\(xy - z = (x + y)z\)", r"\(xy + yz + zx = z\)", r"\(xyz = 4\)", r"\(xy + z = (x + y)z\)"),
  ["D"],
  p(r"\(x = 1 + \cos^2\theta + \cos^4\theta + \cdots\)",
    r"\(x = \frac{1}{1 - \cos^2\theta}\)",
    r"\(\cos^2\theta = \frac{x - 1}{x}\)",
    r"\(y = \frac{1}{1 - \sin^2\phi}\)",
    r"\(\sin^2\phi = \frac{y - 1}{y}\)",
    r"\(z = \frac{1}{1 - \sin^2\phi\cos^2\theta}\)",
    r"\(z = \frac{1}{1 - \frac{(y - 1)}{y} \times \frac{(x - 1)}{x}} \Rightarrow z = \frac{xy}{x + y - 1}\)",
    r"\(z(x + y) = xy + z\)"))

at(11)

q(17, "Straight Lines",
  p(r"The image of the point \((3, 5)\) in the line \(x - y + 1 = 0\), lies on :"),
  opts(r"\((x - 2)^2 + (y - 2)^2 = 12\)", r"\((x - 4)^2 + (y - 4)^2 = 8\)",
       r"\((x - 4)^2 + (y + 2)^2 = 16\)", r"\((x - 2)^2 + (y - 4)^2 = 4\)"),
  ["D"],
  p(r"Let \(P(3, 5)\) be the point and \(P'(x, y)\) its image in the line \(x - y + 1 = 0\), with \(PP'\) perpendicular to the line.",
    r"\(\therefore \frac{x - 3}{1} = \frac{y - 5}{-1} = -2\left(\frac{3 - 5 + 1}{1 + 1}\right)\)",
    r"\(\Rightarrow \frac{x - 3}{1} = \frac{y - 5}{-1} = 1\)",
    r"\(\therefore x = 4,\ y = 4\)",
    r"\(\therefore P'(4, 4)\) which satisfies \((x - 2)^2 + (y - 4)^2 = 4\)"))
q(18, "Three Dimensional Geometry",
  p(r"The equation of the line through the point \((0, 1, 2)\) and perpendicular to the line \(\frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z - 1}{-2}\) is :"),
  opts(r"\(\frac{x}{3} = \frac{y - 1}{-4} = \frac{z - 2}{3}\)", r"\(\frac{x}{3} = \frac{y - 1}{4} = \frac{z - 2}{3}\)",
       r"\(\frac{x}{-3} = \frac{y - 1}{4} = \frac{z - 2}{3}\)", r"\(\frac{x}{3} = \frac{y - 1}{4} = \frac{z - 2}{-3}\)"),
  ["C"],
  p(r"Let \(AB\) be the required line, with \(A(0, 1, 2)\) and \(B\) the foot of the perpendicular on the given line.",
    r"\(\frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z - 1}{-2} = r\)",
    r"\(\because B(2r + 1,\ 3r - 1,\ -2r + 1)\)",
    r"\(\therefore\) direction ratios of \(AB\) are : \(2r + 1,\ 3r - 2,\ -2r - 1\)",
    r"\(\because AB\) is perpendicular to given line",
    r"\(\therefore (2r + 1)(2) + (3r - 2)(3) + (-2r - 1)(-2) = 0\)",
    r"\(4r + 2 + 9r - 6 + 4r + 2 = 0\)",
    r"\(17r - 2 = 0\)  \(\therefore r = \frac{2}{17}\)",
    r"\(\therefore\) Direction ratios of \(AB\) : \(\frac{21}{17}, \frac{-28}{17}, \frac{-21}{17}\)",
    r"Simplified direction ratios of \(AB\): \(3, -4, -3\) OR \(-3, 4, 3\)",
    r"\(\therefore\) equation of \(AB\) : \(\frac{x - 0}{-3} = \frac{y - 1}{4} = \frac{z - 2}{3}\)"))

at(12)

q(19, "Probability",
  p(r"When a missile is fired from a ship, the probability that it is intercepted is \(\frac{1}{3}\) and the probability that the missile hits the target, given that it is not intercepted, is \(\frac{3}{4}\). If three missiles are fired independently from the ship, then the probability that all three hit the target, is :"),
  opts(r"\(\frac{1}{8}\)", r"\(\frac{3}{4}\)", r"\(\frac{3}{8}\)", r"\(\frac{1}{27}\)"),
  ["A"],
  p(r"Required probability \(= \frac{2}{3} \times \frac{3}{4} \times \frac{2}{3} \times \frac{3}{4} \times \frac{2}{3} \times \frac{3}{4} = \frac{1}{8}\)"))

q(20, "Permutations and Combinations",
  p(r"The total number of positive integral solutions \((x, y, z)\) such that \(xyz = 24\) is :"),
  opts("36", "24", "30", "45"),
  ["C"],
  p(r"\(\because xyz = 24\)",
    r"\(\Rightarrow xyz = 2^3 \times 3\)",
    r"\(\therefore\) Number of positive integral solutions \(= {}^{3+3-1}C_{3-1} \times {}^{1+3-1}C_{3-1}\)",
    r"\(= {}^5C_2 \times {}^3C_2 = 10 \times 3 = 30\)"))

at(13)

q(21, "Permutations and Combinations",
  p(r"The total number of numbers, lying between 100 and 1000 that can be formed with the digits 1, 2, 3, 4, 5, if the repetition of digits is not allowed and numbers are divisible by either 3 or 5, is ________."),
  [],
  {"value": 32, "tolerance": 0},
  p(r"Case-1: 1, 2, 3 \(\therefore 3! = 6\)",
    r"Case-2: 1, 3, 5 \(\therefore 3! = 6\); 2, 3, 4 \(\therefore 3! = 6\)",
    r"Case-3: 3, 4, 5 \(\therefore 3! = 6\)",
    "Total divisible by 3 = 24",
    "Three digit number divisible by 5: ending in 5, so \\(4 \\times 3 \\times 1 = 12\\)",
    "Common numbers: 1, 3, 5; 3, 1, 5; 3, 4, 5; 4, 3, 5",
    r"So total number \(= 24 + 12 - 4 = 32\)"))

q(22, "Continuity and Differentiability",
  p(r"The number of points, at which the function \(f(x) = |2x + 1| - 3|x + 2| + |x^2 + x - 2|\), \(x \in R\) is not differentiable, is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(f(x) = \begin{cases} x^2 + 2x + 3, & x \lt -2 \\ -x^2 - 6x - 5, & -2 \le x \le \frac{-1}{2} \\ -x^2 - 2x - 3, & \frac{-1}{2} \le x \le 1 \\ x^2 - 7, & x \gt 1 \end{cases}\)",
    r"\(f'(x) = \begin{cases} 2x + 2, & x \lt -2 \\ -2x - 6, & -2 \le x \le \frac{-1}{2} \\ -2x - 2, & \frac{-1}{2} \lt x \le 1 \\ 2x, & x \gt 1 \end{cases}\)",
    r"at \(x = -2\): \(f'(x) = \begin{cases} 2x + 2, & x \lt -2 \\ -2x - 6, & -2 \lt x \lt \frac{-1}{2} \end{cases} = \begin{cases} -2, & x \lt -2 \\ +4 - 6 = -2, & -2 \lt x \lt \frac{-1}{2} \end{cases}\)",
    r"at \(x = -2\), \(f(x)\) is differentiable",
    r"at \(x = \frac{-1}{2}\): \(f'(x) = \begin{cases} -2x - 6, & -2 \lt x \lt \frac{-1}{2} \\ -2x - 2, & \frac{-1}{2} \lt x \lt 1 \end{cases} = \begin{cases} 1 - 6 = -5, & -2 \lt x \lt \frac{-1}{2} \\ 1 - 2 = -1, & \frac{-1}{2} \lt x \lt 1 \end{cases}\)",
    r"at \(x = \frac{-1}{2}\), \(f(x)\) is not differentiable",
    r"at \(x = 1\): \(f'(x) = \begin{cases} -4, & \frac{-1}{2} \lt x \lt 1 \\ 2, & x \gt 1 \end{cases}\)",
    r"\(\therefore f(x)\) is not differentiable at \(x = 1\)",
    r"\(\therefore f(x)\) is not differentiable at two points \(x = -\frac{1}{2}\) and \(x = 1\)"))

at(14)

q(23, "Matrices",
  p(r"If \(A = \begin{bmatrix} 0 & -\tan\left(\frac{\theta}{2}\right) \\ \tan\left(\frac{\theta}{2}\right) & 0 \end{bmatrix}\) and \((I_2 + A)(I_2 - A)^{-1} = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}\), then \(13(a^2 + b^2)\) is equal to ________."),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\(\begin{bmatrix} 1 & -\tan\frac{\theta}{2} \\ \tan\frac{\theta}{2} & 1 \end{bmatrix}\begin{bmatrix} 1 & \tan\frac{\theta}{2} \\ -\tan\frac{\theta}{2} & 1 \end{bmatrix}^{-1}\)",
    r"\(\Rightarrow \frac{1}{1 + \tan^2\frac{\theta}{2}}\begin{bmatrix} 1 & -\tan\frac{\theta}{2} \\ \tan\frac{\theta}{2} & 1 \end{bmatrix}\begin{bmatrix} 1 & -\tan\frac{\theta}{2} \\ \tan\frac{\theta}{2} & 1 \end{bmatrix}\)",
    r"\(\Rightarrow \frac{1}{\sec^2\frac{\theta}{2}}\begin{bmatrix} 1 - \tan^2\frac{\theta}{2} & -2\tan\frac{\theta}{2} \\ 2\tan\frac{\theta}{2} & -\tan^2\frac{\theta}{2} + 1 \end{bmatrix}\)",
    r"so \(a = \frac{1 - \tan^2\frac{\theta}{2}}{\sec^2\frac{\theta}{2}}\) and \(b = \frac{2\tan\frac{\theta}{2}}{\sec^2\frac{\theta}{2}}\)",
    r"\(13(a^2 + b^2) = \frac{13}{\sec^4\frac{\theta}{2}}\left(\left(1 - \tan^2\frac{\theta}{2}\right)^2 + 4\tan^2\frac{\theta}{2}\right) = 13\)"))

at(15)

q(24, "Application of Integrals",
  p(r"The graphs of sine and cosine functions, intersect each other at a number of points and between two consecutive points of intersection, the two graphs enclose the same area \(A\). The \(A^4\) is equal to ________."),
  [],
  {"value": 64, "tolerance": 0},
  p(img(24, 15, (170, 300, 525, 480), "Graphs of sin x and cos x for x from 0; the region between two consecutive points of intersection, where sin x is above cos x, is hatched"),
    r"\(A = \int_{\pi/4}^{5\pi/4}(\sin x - \cos x)\,dx = \left(-\cos x - \sin x\right)\Big|_{\pi/4}^{5\pi/4}\)",
    r"\(= \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}}\)",
    r"\(A = 2\sqrt{2}\)",
    r"\(A^4 = 64\)"))

q(25, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + 2\hat{j} - \hat{k}\), \(\vec{b} = \hat{i} - \hat{j}\) and \(\vec{c} = \hat{i} - \hat{j} - \hat{k}\) be three given vectors. If \(\vec{r}\) is a vector such that \(\vec{r} \times \vec{a} = \vec{c} \times \vec{a}\) and \(\vec{r} \cdot \vec{b} = 0\), then \(\vec{r} \cdot \vec{a}\) is equal to ________."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\vec{r} \times \vec{a} = \vec{c} \times \vec{a}\)",
    r"\((\vec{r} - \vec{c}) \times \vec{a} = 0\)",
    r"\(\vec{r} - \vec{c} = \lambda\vec{a}\)",
    r"\(\vec{r} \cdot \vec{b} = (\vec{c} \cdot \vec{b}) + \lambda(\vec{a} \cdot \vec{b})\)",
    r"\(\Rightarrow 0 = 2 + \lambda(-1)\)",
    r"\(\Rightarrow \lambda = 2\)",
    r"\(\therefore \vec{r} = 2\vec{a} + \vec{c}\)",
    r"\(\vec{r} = 2\hat{i} + 4\hat{j} - 2\hat{k} + \hat{i} - \hat{j} - \hat{k}\)",
    r"\(\vec{r} = 3\hat{i} + 3\hat{j} - 3\hat{k}\)",
    r"\(\vec{r} \cdot \vec{a} = 3 + 6 + 3 = 12\)"))

at(16)

q(26, "Determinants",
  p("If the system of equations",
    r"\(kx + y + 2z = 1\)",
    r"\(3x - y - 2z = 2\)",
    r"\(-2x - 2y - 4z = 3\)",
    r"has infinitely many solutions, then \(k\) is equal to ________."),
  [],
  {"value": 21, "tolerance": 0},
  p(r"\(kx + y + 2z = 1\) ...... (1)",
    r"\(3x - y - 2z = 2\) ...... (2)",
    r"\(2x + 2y + 4z = -3\) ...... (3)",
    r"\(5(2) + 3(3)\), we get",
    r"\(21x + y + 2z = 1\) ...... (4)",
    r"Now for getting infinite solution (1) and (4) should be identical",
    r"\(\therefore k = 21\)"))

q(27, "Determinants",
  p(r"Let \(A = \begin{bmatrix} x & y & z \\ y & z & x \\ z & x & y \end{bmatrix}\), where \(x\), \(y\) and \(z\) are real numbers such that \(x + y + z \gt 0\) and \(xyz = 2\). If \(A^2 = I_3\) then the value of \(x^3 + y^3 + z^3\) is ________."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(A^2 = I_3\)",
    "take determinant both sides",
    r"\(|A|^2 = 1 \Rightarrow |A| = -1\) (\(|A| \ne 1\) as \(|A| = -(x^3 + y^3 + z^3 - 3xyz) \lt 0\))",
    r"\(\Rightarrow 3xyz - x^3 - y^3 - z^3 = -1\)",
    r"\(\Rightarrow x^3 + y^3 + z^3 = 7\)"))

q(28, "Sequences and Series",
  p(r"Let \(A_1, A_2, A_3, \ldots\) be squares such that for each \(n \ge 1\), the length of the side of \(A_n\) equals the length of diagonal of \(A_{n+1}\). If the length of \(A_1\) is 12 cm, then the smallest value of \(n\) for which area of \(A_n\) is less than one, is ________."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"Let \(a_1, a_2, a_3, \ldots, a_n\) be the side length of square \(A_1, A_2, A_3, \ldots, A_n\) respectively",
    r"\(a_1 = 12,\ a_2 = \frac{12}{\sqrt{2}},\ a_3 = \frac{12}{(\sqrt{2})^2},\ a_4 = \frac{12}{(\sqrt{2})^3}\)",
    r"similarly \(a_n = \frac{12}{(\sqrt{2})^{n-1}}\)",
    r"area of \(A_n = \left(\frac{12}{(\sqrt{2})^{n-1}}\right)^2 = \frac{144}{2^{n-1}} \lt 1\) (Given)",
    r"\(2^{n-1} \gt 144 \Rightarrow n - 1 \gt 7 \Rightarrow n \gt 8\)",
    r"\(\therefore\) smallest value of \(n\) is 9"))

at(17)

q(29, "Application of Derivatives",
  p(r"Let \(f(x)\) be a polynomial of degree 6 in \(x\), in which the coefficient of \(x^6\) is unity and it has extrema at \(x = -1\) and \(x = 1\). If \(\lim_{x \to 0}\frac{f(x)}{x^3} = 1\), then \(5f(2)\) is equal to ________."),
  [],
  {"value": 144, "tolerance": 0},
  p(r"Let \(f(x) = x^6 + bx^5 + cx^4 + dx^3 + ex^2 + fx + g\)",
    r"\(\because \lim_{x \to 0}\frac{f(x)}{x^3} = 1 \Rightarrow d = 1;\ e = f = g = 0\)",
    r"\(\therefore f(x) = x^6 + bx^5 + cx^4 + x^3\)",
    r"\(\because f(x)\) has extremum values at \(x = -1\) and \(x = 1\)",
    r"\(\Rightarrow f'(-1) = f'(1) = 0\)",
    r"\(\because f'(x) = 6x^5 + 5bx^4 + 4cx^3 + 3x^2\)",
    r"\(\therefore f'(1) = 0 \Rightarrow 6 + 5b + 4c + 3 = 0 \Rightarrow 5b + 4c + 9 = 0\) .... (1)",
    r"\(\because f'(-1) = 0 \Rightarrow -6 + 5b - 4c + 3 = 0 \Rightarrow 5b - 4c - 3 = 0\) .... (2)",
    r"Solving (1) and (2), we get",
    r"\(b = -\frac{3}{5}\) and \(c = -\frac{3}{2}\)",
    r"\(\therefore f(x) = x^6 - \frac{3}{5}x^5 - \frac{3}{2}x^4 + x^3\)",
    r"\(\therefore f(2) = 64 - \frac{96}{5} - 24 + 8 = 48 - \frac{96}{5} = \frac{144}{5}\)",
    r"\(\therefore 5f(2) = 144\)"))

q(30, "Conic Sections",
  p(r"The locus of the point of intersection of the lines \((\sqrt{3})kx + ky - 4\sqrt{3} = 0\) and \(\sqrt{3}x - y - 4(\sqrt{3})k = 0\) is a conic, whose eccentricity is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(k = \frac{4\sqrt{3}}{y + \sqrt{3}x} = \frac{\sqrt{3}x - y}{4\sqrt{3}}\)  \(\Rightarrow 3x^2 - y^2 = 48\)",
    r"\(\Rightarrow \frac{x^2}{16} - \frac{y^2}{48} = 1\); it is a hyperbola  \(\Rightarrow e = \sqrt{1 + \frac{48}{16}} = 2\)"))

paper.save()
