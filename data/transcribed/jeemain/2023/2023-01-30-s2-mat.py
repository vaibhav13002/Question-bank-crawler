"""30 Jan 2023 Shift 2, Maths (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-30-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Binomial Theorem",
  p(r"Let \(x = \left(8\sqrt{3} + 13\right)^{13}\) and \(y = \left(7\sqrt{2} + 9\right)^9\). If [t] denotes the greatest integer \(\le t\), then"),
  opts(r"[x] is even but [y] is odd", r"[x] + [y] is even", r"[x] and [y] are both odd", r"[x] is odd but [y] is even"),
  ["B"],
  p(r"\(I + f = x = \left(8\sqrt{3} + 13\right)^{13} = {}^{13}C_0\left(8\sqrt{3}\right)^{13} + {}^{13}C_1\left(8\sqrt{3}\right)^{12} \cdot 13 + \ldots + {}^{13}C_{13} 13^{13}\)",
    r"\(\therefore \left(8\sqrt{3} - 13\right)^{13} \in (0, 1)\)",
    r"So let \(f' = \left(8\sqrt{3} - 13\right)^{13} = {}^{13}C_0\left(8\sqrt{3}\right)^{13} - {}^{13}C_1\left(8\sqrt{3}\right)^{12}(13)^1 + \ldots - {}^{13}C_{13}(13)^{13}\)",
    r"Now \(I + f - f' = 2\) (positive integer)",
    r"\(\therefore 0 \lt f \lt 1\), \(0 \lt f' \lt 1\)",
    r"\(\Rightarrow -1 \lt f - f' \lt 1\)",
    r"\(\Rightarrow f - f' = 0\) as L.H.S. is also an integer",
    r"\(\Rightarrow I = \text{even integer} = [x]\)",
    r"Similarly",
    r"\(y = I + f = \left(7\sqrt{2} + 9\right)^9 = {}^9C_0\left(7\sqrt{2}\right)^9 + {}^9C_1\left(7\sqrt{2}\right)^8 \cdot 9 + \ldots + {}^9C_9 9^9\)",
    r"Let \(f' = \left(7\sqrt{2} - 9\right)^9 = {}^9C_0\left(7\sqrt{2}\right)^9 - {}^9C_1\left(7\sqrt{2}\right)^8 \cdot 9 + \ldots - {}^9C_9 9^9\)",
    r"\(\Rightarrow I + f - f' = 2\) (positive integer)",
    r"\(\therefore -1 \lt f - f' \lt 1 \Rightarrow f - f' = 0\)",
    r"\(\Rightarrow I = [y] = \text{even integer}\)",
    r"\(\Rightarrow [x] + [y]\) is even"))

q(62, "Vector Algebra",
  p(r"A vector \(\vec{v}\) in the first octant is inclined to the x-axis at \(60^\circ\), to the y-axis at \(45^\circ\) and to the z-axis at an acute angle. If a plane passing through the points \(\left(\sqrt{2}, -1, 1\right)\) and (a, b, c) is normal to \(\vec{v}\), then"),
  opts(r"\(\sqrt{2}a - b + c = 1\)", r"\(a + \sqrt{2}b + c = 1\)", r"\(\sqrt{2}a + b + c = 1\)", r"\(a + b + \sqrt{2}c = 1\)"),
  ["B"],
  p(r"Let \(\vec{v} = l\hat{i} + m\hat{j} + n\hat{k}\)",
    r"\(\therefore l = \cos 60^\circ = \frac{1}{2}\)",
    r"\(m = \cos 45^\circ = \frac{1}{\sqrt{2}}\)",
    r"\(\therefore l^2 + m^2 + n^2 = 1 \Rightarrow n^2 = \frac{1}{4}\)",
    r"\(\Rightarrow n = \frac{1}{2}, -\frac{1}{2}\); reject \(-\frac{1}{2}\) as \(\vec{v}\) is in first octant",
    r"\(\Rightarrow \hat{n} = \frac{1}{2}\left(\hat{i} + \sqrt{2}\hat{j} + \hat{k}\right)\)",
    r"So, dr's of normal to the plane can be taken as \(1, \sqrt{2}, 1\)",
    r"Hence \(1\left(a - \sqrt{2}\right) + \sqrt{2}(b + 1) + 1(c - 1) = 0 \Rightarrow a + \sqrt{2}b + c = 1\)"),
  key='Verified on review (NTA and Resonance: option 2)',
  note='The source prints options 2 and 4 as a + sqrt2 a + c = 1 and a + b + sqrt2 a = 1; restored to a + sqrt2 b + c = 1 and a + b + sqrt2 c = 1. The normal has direction ratios 1, sqrt2, 1, so the plane is a + sqrt2 b + c = 1, option 2.')

at(3)

q(63, "Matrices",
  p(r"If P is a \(3 \times 3\) real matrix such that \(P^T = aP + (a - 1)I\), where \(a \gt 1\), then"),
  opts(r"\(|\text{Adj } P| \gt 1\)", r"\(|\text{Adj } P| = \frac{1}{2}\)", r"P is a singular matrix", r"\(|\text{Adj } P| = 1\)"),
  ["D"],
  p(r"\((P^T)^T = (aP + (a - 1)I)^T\)",
    r"\(\Rightarrow P = aP^T + (a - 1)I\)",
    r"\(\Rightarrow P = a(aP + (a - 1)I) + (a - 1)I\)",
    r"\(\Rightarrow P = a^2 P + a(a - 1)I + (a - 1)I\)",
    r"\(\Rightarrow P = a^2 P + (a^2 - 1)I\)",
    r"\(\Rightarrow (a^2 - 1)P + (a^2 - 1)I = 0\)",
    r"\(\Rightarrow (a^2 - 1)(P + I) = 0\)",
    r"\(\because a \gt 1 \Rightarrow P + I = 0 \Rightarrow P = -I\)",
    r"\(\text{adj } P = \text{adj}(-I)\)",
    r"\(\Rightarrow |\text{adj } P| = |\text{adj}(-I)| = |-I|^2\)",
    r"\(\Rightarrow |\text{adj } P| = 1\)"))

q(64, "Application of Integrals",
  p(r"Let q be the maximum integral value of p in [0, 10] for which the roots of the equation \(x^2 - px + \frac{5}{4}p = 0\) are rational. Then the area of the region \(\lbrace(x, y) : 0 \le y \le (x - q)^2, 0 \le x \le q\rbrace\) is"),
  opts("164", "243", r"\(\frac{125}{3}\)", "25"),
  ["B"],
  p(r"\(D = p^2 - 5p\) = perfect square of a rational number",
    r"\(\Rightarrow D = p(p - 5)\)",
    r"Now put values in reverse order as q is maximum value of p",
    r"\(p = 10\) reject",
    r"\(p = 9\) select",
    r"\(\Rightarrow q = 9\)",
    img(64, 3, (715, 880, 1050, 1160), "Parabola y = (x - 9)^2 with vertex (9, 0), the region between it and the axes from x = 0 to x = 9"),
    r"So area of shaded region \(= \int_0^9 (x - 9)^2\,dx\)",
    r"\(= \left[\frac{(x - 9)^3}{3}\right]_0^9\)",
    r"\(\Rightarrow 243\) sq. unit"))

at(4)

q(65, "Limits and Derivatives",
  p(r"Let f, g and h be the real valued function defined on \(\mathbb{R}\) as",
    r"\(f(x) = \begin{cases} \frac{x}{|x|}, & x \ne 0 \\ 1, & x = 0 \end{cases}\), \(g(x) = \begin{cases} \frac{\sin(x + 1)}{x + 1}, & x \ne -1 \\ 1, & x = -1 \end{cases}\)",
    r"and \(h(x) = 2[x] - f(x)\); where [.] is the greatest integer \(\le x\). Then the value of \(\lim_{x \to 1} g(h(x - 1))\) is"),
  opts("1", "0", r"\(\sin(1)\)", "-1"),
  ["A"],
  p(r"L.H.L : \(\lim_{h \to 0^+} g(h(1 - h - 1))\)",
    r"\(= \lim_{h \to 0^+} g\left(2[-h] - \frac{-h}{|-h|}\right)\)",
    r"\(= \lim_{h \to 0^+} g(2(-1) + 1)\)",
    r"\(= \lim_{h \to 0^+} g(-1) = 1\)",
    r"R.H.L : \(\lim_{h \to 0^+} g(h(1 + h - 1))\)",
    r"\(= \lim_{h \to 0^+} g(2[h] - f(h))\)",
    r"\(= \lim_{h \to 0^+} g(0 - 1)\)",
    r"\(= \lim_{h \to 0^+} 1 = 1\)"))

q(66, "Inverse Trigonometric Functions",
  p(r"Let \(a_1 = 1, a_2, a_3, a_4, \ldots\) be consecutive natural number, then \(\tan^{-1}\left(\frac{1}{1 + a_1 a_2}\right) + \tan^{-1}\left(\frac{1}{1 + a_2 a_3}\right) + \ldots + \tan^{-1}\left(\frac{1}{1 + a_{2021} a_{2022}}\right)\) is equal to"),
  opts(r"\(\cot^{-1}(2022) - \frac{\pi}{4}\)", r"\(\frac{\pi}{4} - \cot^{-1}(2022)\)", r"\(\tan^{-1}(2022) - \frac{\pi}{4}\)", r"\(\frac{\pi}{4} - \tan^{-1}(2022)\)"),
  ["B", "C"],
  p(r"\(a_1, a_2, a_3, \ldots\) are consecutive natural number",
    r"\(\therefore \tan^{-1}\left(\frac{a_2 - a_1}{1 + a_1 a_2}\right) + \tan^{-1}\left(\frac{a_3 - a_2}{1 + a_2 a_3}\right) + \ldots + \tan^{-1}\left(\frac{a_{2022} - a_{2021}}{1 + a_{2021} a_{2022}}\right)\)",
    r"\(= \tan^{-1} a_2 - \tan^{-1} a_1 + \tan^{-1} a_3 - \tan^{-1} a_2 + \ldots + \tan^{-1} a_{2022} - \tan^{-1} a_{2021}\)",
    r"\(= \tan^{-1} a_{2022} - \tan^{-1} 1\)",
    r"\(= \tan^{-1} 2022 - \frac{\pi}{4}\)",
    r"\(= \frac{\pi}{2} - \cot^{-1} 2022 - \frac{\pi}{4} = \frac{\pi}{4} - \cot^{-1} 2022\)"),
  key='Verified on review (NTA key as quoted by Resonance: option 2; Resonance: options 2 and 3)',
  note='The sum telescopes to tan^-1(2022) - pi/4 (option 3), which equals pi/4 - cot^-1(2022) (option 2), so both are accepted.')

at(5)

q(67, "Three Dimensional Geometry",
  p(r"If a plane passes through the point \((-1, k, 0)\), \((2, k, -1)\), \((1, 1, 2)\) and is parallel to the line \(\frac{x - 1}{1} = \frac{2y + 1}{2} = \frac{z + 1}{-1}\), then the value of \(\frac{k^2 + 1}{(k - 1)(k - 2)}\) is"),
  opts(r"\(\frac{13}{6}\)", r"\(\frac{5}{17}\)", r"\(\frac{17}{5}\)", r"\(\frac{6}{13}\)"),
  ["A"],
  p(r"Line is parallel to the vector \(\hat{i} + \hat{j} - \hat{k}\)",
    r"Let \(A(-1, k, 0)\), \(B(2, k, -1)\), \(C(1, 1, 2)\)",
    r"So \(\vec{n} = \overrightarrow{AB} \times \overrightarrow{AC} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 0 & -1 \\ 2 & 1 - k & 2 \end{vmatrix}\)",
    r"\(\Rightarrow \vec{n} = (1 - k)\hat{i} - 8\hat{j} + (3 - 3k)\hat{k}\)",
    r"\(\therefore \vec{n} \cdot (\hat{i} + \hat{j} - \hat{k}) = 0\)",
    r"\(\Rightarrow 1 - k - 8 - 3 + 3k = 0\)",
    r"\(\Rightarrow k = 5\)",
    r"hence \(\frac{k^2 + 1}{(k - 1)(k - 2)} = \frac{26}{(4)(3)} = \frac{13}{6}\)"))

q(68, "Application of Derivatives",
  p(r"If the function \(f(x) = \frac{x^3}{3} + 2bx + \frac{ax^2}{2}\) and \(g(x) = \frac{x^3}{3} + ax + bx^2\), \(a \ne 2b\) have a common extreme point, then \(a + 2b + 7\) is equal to:"),
  opts(r"\(\frac{3}{2}\)", "3", "6", "4"),
  ["C"],
  p(r"\(f'(x) = 0\) and \(g'(x) = 0\) have a common root",
    r"\(x^2 + ax + 2b = 0\)",
    r"\(x^2 + 2bx + a = 0\)",
    r"\(\Rightarrow \frac{x^2}{a^2 - 4b^2} = \frac{x}{2b - a} = \frac{1}{2b - a}\)",
    r"\(\Rightarrow x = 1\) or \(-x = a + 2b\)",
    r"\(\Rightarrow a + 2b = -1\)",
    r"\(\Rightarrow a + 2b + 7 = 6\)"))

at(6)

q(69, "Sequences and Series",
  p(r"The parabolas : \(ax^2 + 2bx + cy = 0\) and \(dx^2 + 2ex + fy = 0\) intersect on the line \(y = 1\). If a, b, c, d, e, f are positive real numbers and a, b, c are in G.P., then"),
  opts(r"\(\frac{d}{a}, \frac{e}{b}, \frac{f}{c}\) are in G.P.", "d, e, f are in A.P.", "d, e, f are in G.P.", r"\(\frac{d}{a}, \frac{e}{b}, \frac{f}{c}\) are in A.P."),
  ["D"],
  p(r"\(y = 1\) is common to both",
    r"\(\Rightarrow ax^2 + 2bx + c = 0\) and \(dx^2 + 2ex + f = 0\)",
    r"\(\because b^2 = ac\)",
    r"\(\Rightarrow ax^2 + 2\sqrt{a}\sqrt{c}\,x + c = 0\)",
    r"\(\Rightarrow \left(\sqrt{a}\,x + \sqrt{c}\right)^2 = 0\)",
    r"\(\Rightarrow x = -\sqrt{\frac{c}{a}}\)",
    r"Put this value in second equation",
    r"\(d\left(\frac{c}{a}\right) - 2e\sqrt{\frac{c}{a}} + f = 0\)",
    r"\(\Rightarrow \frac{cd}{a} + f = 2e\frac{\sqrt{c}}{\sqrt{a}}\)",
    r"\(\Rightarrow cd + af = 2e\sqrt{ac}\)",
    r"\(\Rightarrow cd + af = 2eb\)",
    r"divide by ac",
    r"\(\frac{d}{a} + \frac{f}{c} = \frac{2e}{b}\)",
    r"\(\Rightarrow \frac{d}{a}, \frac{e}{b}, \frac{f}{c}\) are in A.P."))

q(70, "Vector Algebra",
  p(r"Let \(\vec{a}\) and \(\vec{b}\) be two vectors. Let \(|\vec{a}| = 1\); \(|\vec{b}| = 4\) and \(\vec{a} \cdot \vec{b} = 2\). If \(\vec{c} = (2\vec{a} \times \vec{b}) - 3\vec{b}\), then the value of \(\vec{b} \cdot \vec{c}\) is"),
  opts("-60", "-48", "-84", "-24"),
  ["B"],
  p(r"\(\vec{c} = (2\vec{a} \times \vec{b}) - 3\vec{b}\) ..........(1)",
    r"\(\vec{b} \cdot (1)\)",
    r"\(\Rightarrow \vec{b} \cdot \vec{c} = 0 - 3\vec{b} \cdot \vec{b} = -48\)"))

q(71, "Integrals",
  p(r"\(\lim_{n \to \infty} \frac{3}{n}\left[4 + \left(2 + \frac{1}{n}\right)^2 + \left(2 + \frac{2}{n}\right)^2 + \ldots + \left(3 - \frac{1}{n}\right)^2\right]\) is equal to"),
  opts(r"\(\frac{19}{3}\)", "12", "0", "19"),
  ["D"],
  p(r"\(\lim_{n \to \infty} \frac{3}{n}\left[4 + \left(2 + \frac{1}{n}\right)^2 + \left(2 + \frac{2}{n}\right)^2 + \ldots + \left(3 - \frac{1}{n}\right)^2\right]\)",
    r"\(\lim_{n \to \infty} \frac{3}{n}\left[\left(2 + \frac{0}{n}\right)^2 + \left(2 + \frac{1}{n}\right)^2 + \left(2 + \frac{2}{n}\right)^2 + \ldots + \left(2 + \frac{n - 1}{n}\right)^2\right]\)",
    r"\(\lim_{n \to \infty} \sum_{r=0}^{n-1} \frac{3}{n}\left(2 + \frac{r}{n}\right)^2\)",
    r"Let \(\frac{r}{n} = x\)",
    r"\(\therefore \frac{1}{n} = dx\)",
    r"\(= 3\int_0^1 (2 + x)^2\,dx\)",
    r"\(= 3\left[\frac{(2 + x)^3}{3}\right]_0^1\)",
    r"\(= 3^3 - 2^3\)",
    r"\(= 27 - 8 = 19\)"))

at(7)

q(72, "Sequences and Series",
  p(r"Let a, b, c > 1, \(a^3, b^3\) and \(c^3\) be in A.P and \(\log_a b\), \(\log_c a\) and \(\log_b c\) be in G.P. If the sum of first 20 terms of an A.P., whose first terms is \(\frac{a + 4b + c}{3}\) and the common difference is \(\frac{a - 8b + c}{10}\) is \(-444\), then abc is equal to:"),
  opts("343", "216", r"\(\frac{343}{8}\)", r"\(\frac{125}{8}\)"),
  ["B"],
  p(r"\(2b^3 = a^3 + c^3\)",
    r"\(\left(\frac{\log a}{\log c}\right)^2 = \frac{\log b}{\log a} \cdot \frac{\log c}{\log b}\)",
    r"\(\Rightarrow (\log a)^3 = (\log c)^3\)",
    r"\(\Rightarrow a = c\)",
    r"\(\Rightarrow 2b^3 = 2c^3 \Rightarrow b = c\)",
    r"\(\Rightarrow a = b = c\)",
    r"\(T_1 = 2a\), \(d = -\frac{3a}{5}\)",
    r"\(\therefore -444 = 10\left(4a - \frac{57a}{5}\right)\)",
    r"\(-444 = -\frac{370a}{5} \Rightarrow a = \frac{444}{74}\)",
    r"\(\Rightarrow a = 6\)",
    r"\(\Rightarrow abc = 6 \cdot 6 \cdot 6 = 216\)"))

at(8)

q(73, "Application of Derivatives",
  p(r"The range of the function \(f(x) = \sqrt{3 - x} + \sqrt{2 + x}\) is :"),
  opts(r"\(\left[2\sqrt{2}, \sqrt{11}\right]\)", r"\(\left[\sqrt{5}, \sqrt{10}\right]\)", r"\(\left[\sqrt{5}, \sqrt{13}\right]\)", r"\(\left[\sqrt{2}, \sqrt{7}\right]\)"),
  ["B"],
  p(r"\(f'(x) = \frac{1}{2\sqrt{2 + x}} - \frac{1}{2\sqrt{3 - x}}\)",
    r"\(\Rightarrow f'(x) = \frac{\sqrt{3 - x} - \sqrt{2 + x}}{2\sqrt{2 + x}\sqrt{3 - x}} = 0\)",
    r"\(\Rightarrow x = \frac{1}{2}\) (domain is \(-2 \le x \le 3\))",
    r"\(f'(x)\) is positive on \(\left(-2, \frac{1}{2}\right)\) and negative on \(\left(\frac{1}{2}, 3\right)\)",
    r"So at \(x = \frac{1}{2}\), maxima",
    r"\(f(-2) = \sqrt{5}\), \(f\left(\frac{1}{2}\right) = \sqrt{10}\), \(f(3) = \sqrt{5}\)",
    r"range \(\in \left[\sqrt{5}, \sqrt{10}\right]\)"))

q(74, "Statistics",
  p(r"Let S be the set of all value of \(a_1\) for which the mean deviation about the mean of 100 consecutive positive integers \(a_1, a_2, a_3, \ldots, a_{100}\) is 25. Then S is"),
  opts(r"\(\lbrace 99 \rbrace\)", r"\(\phi\)", r"\(\mathbb{N}\)", r"\(\lbrace 9 \rbrace\)"),
  ["C"],
  p(r"\(X : a_1, a_1 + 1, a_1 + 2, \ldots, a_1 + 99\)",
    r"\(\bar{x} = \frac{a_1 + (a_1 + 1) + \ldots + (a_1 + 99)}{100}\)",
    r"\(\bar{x} = a_1 + 49.5\)",
    r"\(\therefore \text{M.D.} = \frac{\sum |x_i - \bar{x}|}{n} = 25\)",
    r"\(\Rightarrow 2(49.5 + 48.5 + \ldots + 0.5) = 2500\)",
    r"\(\Rightarrow 2500 = 2500\)",
    r"\(\Rightarrow\) It is true for all \(a_1 \in \mathbb{N}\)"))

q(75, "Conic Sections",
  p(r"Let A be a point on the x-axis. Common tangents are drawn from A to the curves \(x^2 + y^2 = 8\) and \(y^2 = 16x\). If one of these tangents touches the two curves at Q and R, then \((QR)^2\) is equal to"),
  opts("76", "81", "72", "64"),
  ["C"],
  p(r"Any tangent for \(y^2 = 16x\) is \(y = mx + \frac{4}{m}\)",
    img(75, 9, (740, 130, 900, 325), "Circle centred at the origin and a parabola opening to the right, with a common tangent touching the circle at Q and the parabola at R"),
    r"it is also a tangent to \(x^2 + y^2 = 8\)",
    r"if \(\left(\frac{4}{m}\right)^2 = 8(1 + m^2)\)",
    r"\(\frac{16}{m^2} = 8(1 + m^2)\)",
    r"\(\Rightarrow m^4 + m^2 - 2 = 0 \Rightarrow (m^2 + 2)(m^2 - 1) = 0 \Rightarrow m = \pm 1\)",
    r"\(\therefore\) common tangent is \(y = x + 4\)",
    r"\(\Rightarrow x - y + 4 = 0\)",
    r"tangent to \(x^2 + y^2 = 8\) is \(xx_1 + yy_1 - 8 = 0\)",
    r"\(\therefore \frac{x_1}{1} = \frac{y_1}{-1} = \frac{-8}{4}\) \(\therefore Q(-2, 2)\)",
    r"tangent to \(y^2 = 16x\) is \(yy_1 = 8(x + x_1)\)",
    r"\(8x - yy_1 + 8x_1 = 0\)",
    r"\(\frac{8}{1} = \frac{-y_1}{-1} = \frac{8x_1}{4}\)",
    r"\(y_1 = 8\), \(x_1 = 4\),",
    r"\(\therefore R(4, 8)\)",
    r"\(\therefore\) distance \(QR = \sqrt{(4 + 2)^2 + (8 - 2)^2} = \sqrt{36 + 36} = 6\sqrt{2}\)",
    r"\(\therefore QR^2 = 72\)"))

at(9)

q(76, "Sets",
  p(r"Consider the following statements:",
    r"P : I have fever",
    r"Q : I will not take medicine",
    r"R : I will take rest.",
    r"The statement \"If I have fever, then I will take medicine and I will take rest\" is equivalent to :"),
  opts(r"\((P \vee Q) \vee ((\sim P) \vee R)\)", r"\((P \vee \sim Q) \wedge (P \vee \sim R)\)", r"\((\sim P) \vee \sim Q \wedge ((\sim P) \vee \sim R)\)", r"\(((\sim P) \vee (\sim Q)) \wedge ((\sim P) \vee R)\)"),
  ["D"],
  p(r"Given \(P \rightarrow (\sim Q \wedge R)\)",
    r"\(= \sim P \vee (\sim Q \wedge R)\)",
    r"\(= ((\sim P) \vee \sim Q) \wedge (\sim P \vee R)\)"))

at(10)

q(77, "Permutations and Combinations",
  p(r"The number of ways of selecting two numbers a and b, \(a \in \lbrace 2, 4, 6, \ldots, 100 \rbrace\) and \(b \in \lbrace 1, 3, 5, \ldots, 99 \rbrace\) such that 2 is the remainder when \(a + b\) is divided by 23 is"),
  opts("54", "108", "268", "186"),
  ["B"],
  p(r"Clearly \(\frac{a + b}{23} = \lambda + \frac{2}{23}\), \(\lambda \in \mathbb{N}\)",
    r"\(\Rightarrow a + b = 23\lambda + 2\)",
    r"\(\Rightarrow a + b\) can be 25, 71, 117, 163",
    r"When \(a + b = 25 \Rightarrow\) Number of ways = 12",
    r"When \(a + b = 71 \Rightarrow\) Number of ways = 35",
    r"When \(a + b = 117 \Rightarrow\) Number of ways = 42",
    r"When \(a + b = 163 \Rightarrow\) Number of ways = 19",
    r"So total number of ways = 108"))

q(78, "Differential Equations",
  p(r"The solution of the differential equation \(\frac{dy}{dx} = -\left(\frac{x^2 + 3y^2}{3x^2 + y^2}\right)\), \(y(1) = 0\) is"),
  opts(r"\(\log_e|x + y| - \frac{xy}{(x + y)^2} = 0\)", r"\(\log_e|x + y| - \frac{2xy}{(x + y)^2} = 0\)", r"\(\log_e|x + y| + \frac{xy}{(x + y)^2} = 0\)", r"\(\log_e|x + y| + \frac{2xy}{(x + y)^2} = 0\)"),
  ["D"],
  p(r"Let \(y = vx\)",
    r"\(v + x\frac{dv}{dx} = -\left(\frac{1 + 3v^2}{3 + v^2}\right)\)",
    r"\(\Rightarrow \frac{v^2 + 3}{(v + 1)^3}dv + \frac{1}{x}dx = 0\)",
    r"\(\Rightarrow \int \frac{4}{(v + 1)^3}dv + \int \frac{1}{v + 1}dv - \int \frac{2}{(v + 1)^2}dv + \int \frac{1}{x}dx = 0\)",
    r"\(\Rightarrow \frac{-2}{(v + 1)^2} + \ln|v + 1| + \frac{2}{v + 1} + \ln|x| = c\)",
    r"\(\Rightarrow \frac{-2x^2}{(x + y)^2} + \ln\left|\frac{x + y}{x}\right| + \frac{2x}{x + y} + \ln|x| = c\)",
    r"\(\Rightarrow \frac{2xy}{(x + y)^2} + \ln|x + y| = c\)",
    r"\(\because y(1) = 0 \Rightarrow c = 0\)",
    r"\(\Rightarrow \frac{2xy}{(x + y)^2} + \ln|x + y| = 0\)"))

at(11)

q(79, "Vector Algebra",
  p(r"Let \(\lambda \in \mathbb{R}\), \(\vec{a} = \lambda\hat{i} + 2\hat{j} - 3\hat{k}\), \(\vec{b} = \hat{i} - \lambda\hat{j} + 2\hat{k}\). If \(\left((\vec{a} + \vec{b}) \times (\vec{a} \times \vec{b})\right) \times (\vec{a} - \vec{b}) = 8\hat{i} - 40\hat{j} - 24\hat{k}\), then \(\left|\lambda(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})\right|^2\) is equal to"),
  opts("136", "132", "140", "144"),
  ["C"],
  p(r"\((\vec{b} - \vec{a}) \times \left((\vec{a} + \vec{b}) \times (\vec{a} \times \vec{b})\right) = 8\hat{i} - 40\hat{j} - 24\hat{k}\)",
    r"This is vector triple product",
    r"\(\Rightarrow \left((\vec{b} - \vec{a}) \cdot (\vec{a} \times \vec{b})\right)(\vec{a} + \vec{b}) - \left((\vec{b} - \vec{a}) \cdot (\vec{a} + \vec{b})\right)(\vec{a} \times \vec{b}) = 8\hat{i} - 40\hat{j} - 24\hat{k}\)",
    r"\(\Rightarrow 0 + \left((\vec{a} - \vec{b}) \cdot (\vec{a} + \vec{b})\right)(\vec{a} \times \vec{b}) = 8\hat{i} - 40\hat{j} - 24\hat{k}\)",
    r"\(\Rightarrow \left((\lambda^2 + 13) - (\lambda^2 + 5)\right)(\vec{a} \times \vec{b}) = 8\hat{i} - 40\hat{j} - 24\hat{k}\)",
    r"Now \(\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ \lambda & 2 & -3 \\ 1 & -\lambda & 2 \end{vmatrix} = (4 - 3\lambda)\hat{i} - (2\lambda + 3)\hat{j} - (\lambda^2 + 2)\hat{k}\)",
    r"\(\Rightarrow (4 - 3\lambda)\hat{i} - (2\lambda + 3)\hat{j} - (2 + \lambda^2)\hat{k} = \hat{i} - 5\hat{j} - 3\hat{k}\)",
    r"\(\Rightarrow 4 - 3\lambda = 1\) and \(2\lambda + 3 = 5\) and \(2 + \lambda^2 = 3\)",
    r"\(\Rightarrow \lambda = 1\) \(\Rightarrow \vec{a} \times \vec{b} = \hat{i} - 5\hat{j} - 3\hat{k}\)",
    r"Therefore \(\left|\lambda(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})\right|^2 = 2^2 |\vec{a} \times \vec{b}|^2 = 140\)"))

q(80, "Determinants",
  p(r"For \(\alpha, \beta \in \mathbb{R}\), suppose the system of linear equations",
    r"\(x - y + z = 5\)",
    r"\(2x + 2y + \alpha z = 8\)",
    r"\(3x - y + 4z = \beta\)",
    r"has infinitely many solutions. Then \(\alpha\) and \(\beta\) are the roots of"),
  opts(r"\(x^2 - 18x + 56 = 0\)", r"\(x^2 + 14x + 24 = 0\)", r"\(x^2 - 10x + 16 = 0\)", r"\(x^2 + 18x + 56 = 0\)"),
  ["A"],
  p(r"\(\Delta = \Delta_x = \Delta_y = \Delta_z = 0\)",
    r"\(\Rightarrow \Delta = \begin{vmatrix} 1 & -1 & 1 \\ 2 & 2 & \alpha \\ 3 & -1 & 4 \end{vmatrix} = 0 \Rightarrow 8 + \alpha + 8 - 3\alpha - 8 = 0\)",
    r"\(\Rightarrow \alpha = 4\)",
    r"\(\Rightarrow \Delta_z = \begin{vmatrix} 1 & -1 & 5 \\ 2 & 2 & 8 \\ 3 & -1 & \beta \end{vmatrix} = 0 \Rightarrow 3(-18) + 1(-2) + \beta(4) = 0\)",
    r"\(\Rightarrow \beta = 14\)",
    r"So equation is \(x^2 - 18x + 56 = 0\)"))

at(12)

q(81, "Three Dimensional Geometry",
  p(r"Let a line L pass through the point P(2, 3, 1) and be parallel to the line \(x + 3y - 2z - 2 = 0 = x - y + 2z\). If the distance of L from the point (5, 3, 8) is \(\alpha\), then \(3\alpha^2\) is equal to ______ ."),
  [],
  {"value": 158, "tolerance": 0},
  p(r"\(a + 3b - 2c = 0\)",
    r"\(a - b + 2c = 0\)",
    r"\(\frac{a}{4} = \frac{b}{-4} = \frac{c}{-4}\)",
    r"So dr's of L can be \(-1, 1, 1\)",
    r"\(L : \frac{x - 2}{-1} = \frac{y - 3}{1} = \frac{z - 1}{1}\)",
    r"Let \(D(2 - \lambda, 3 + \lambda, 1 + \lambda)\)",
    r"Dr's of DQ : \(3 + \lambda, -\lambda, 7 - \lambda\) where Q(5, 3, 8)",
    r"\(\therefore DQ \perp L\)",
    r"\(\Rightarrow -3 - \lambda - \lambda + 7 - \lambda = 0 \Rightarrow \lambda = \frac{4}{3}\)",
    r"\(\Rightarrow \alpha^2 = \frac{169}{9} + \frac{16}{9} + \frac{289}{9} = \frac{474}{9} \Rightarrow 3\alpha^2 = 158\)"))

q(82, "Conic Sections",
  p(r"Let \(P(a_1, b_1)\) and \(Q(a_2, b_2)\) be two distinct points on a circle with center \(C\left(\sqrt{2}, \sqrt{3}\right)\). Let O be the origin and OC be perpendicular to both CP and CQ. If the area of the triangle OCP is \(\frac{\sqrt{35}}{2}\), then \(a_1^2 + a_2^2 + b_1^2 + b_2^2\) is equal to ______ ."),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\(\frac{1}{2} \times PC \times \sqrt{5} = \frac{\sqrt{35}}{2}\); \(PC = \sqrt{7}\)",
    img(82, 12, (170, 985, 340, 1182), "Circle with centre C, the origin O inside it, and the chord PQ through C perpendicular to OC"),
    r"\(a_1^2 + b_1^2 + a_2^2 + b_2^2 = OP^2 + OQ^2\)",
    r"\(= 2(5 + 7) = 24\)"))

q(83, "Sequences and Series",
  p(r"The \(8^{\text{th}}\) common term of the series",
    r"\(S_1 = 3 + 7 + 11 + 15 + 19 + \ldots\),",
    r"\(S_2 = 1 + 6 + 11 + 16 + 21 + \ldots\)",
    r"is ______ ."),
  [],
  {"value": 151, "tolerance": 0},
  p(r"For common series \(a = 11\), \(d = \text{LCM of } (4, 5) = 20\)",
    r"\(T_8 = 11 + (8 - 1) \times 20\)",
    r"\(= 11 + 140\)",
    r"\(= 151\)"))

at(13)

q(84, "Binomial Theorem",
  p(r"\(50^{\text{th}}\) root of a number x is 12 and \(50^{\text{th}}\) root of another number y is 18. Then the remainder obtained on dividing \((x + y)\) by 25 is ______ ."),
  [],
  {"value": 23, "tolerance": 0},
  p(r"\((x)^{\frac{1}{50}} = 12\) and \((y)^{\frac{1}{50}} = 18\)",
    r"\(\Rightarrow x = 12^{50}\) \(\Rightarrow y = 18^{50}\)",
    r"\(x + y = 12^{50} + 18^{50}\)",
    r"\(= (2^2 \times 3^1)^{50} + (3^2 \times 2)^{50}\)",
    r"\(= 6^{50}(2^{50} + 3^{50})\)",
    r"\(= (5 + 1)^{50}(4^{25} + 9^{25})\)",
    r"\(= (25\lambda + 1)\left[(5 - 1)^{25} + (10 - 1)^{25}\right]\)",
    r"\(= (25\lambda + 1)(25k - 1 + 25\mu - 1)\)",
    r"\(= (25\lambda + 1)(25t + 23)\)",
    r"\(= 25\ell + 23\)",
    r"so remainder is 23, when \(x + y\) is divided by 25."))

q(85, "Probability",
  p(r"A bag contains six balls of different colours. Two balls are drawn in succession with replacement. The probability that both the balls are of the same colour is p. Next four balls are drawn in succession with replacement and the probability that exactly three balls are of the same colour is q. If \(p : q = m : n\), where m and n are co-prime, then \(m + n\) is equal to ______ ."),
  [],
  {"value": 14, "tolerance": 0},
  p(r"\(p = \frac{{}^6C_1}{6 \times 6} = \frac{1}{6}\)",
    r"\(q = \frac{{}^6C_1 \times {}^5C_1 \times 4}{6 \times 6 \times 6 \times 6} = \frac{5}{54}\)",
    r"\(\therefore p : q = 9 : 5 \Rightarrow m + n = 14\)"))

q(86, "Integrals",
  p(r"If \(\int \sqrt{\sec 2x - 1}\,dx = \alpha \log_e\left|\cos 2x + \beta + \sqrt{\cos 2x\left(1 + \cos\frac{1}{\beta}x\right)}\right|\) + constant, then \(\beta - \alpha\) is equal to ______ ."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\int \sqrt{\sec 2x - 1}\,dx = \int \sqrt{\frac{1 - \cos 2x}{\cos 2x}}\,dx = \sqrt{2}\int \frac{\sin x}{\sqrt{2\cos^2 x - 1}}\,dx\)",
    r"put \(\cos x = t \Rightarrow -\sin x\,dx = dt\)",
    r"\(= -\sqrt{2}\int \frac{dt}{\sqrt{2t^2 - 1}} = -\ln\left|\sqrt{2}\cos x + \sqrt{\cos 2x}\right| + c = -\frac{1}{2}\ln\left|\cos 2x + \frac{1}{2} + \sqrt{\cos 2x} \cdot \sqrt{1 + \cos 2x}\right| + c\)",
    r"\(\because \beta = \frac{1}{2}, \alpha = -\frac{1}{2} \Rightarrow \beta - \alpha = 1\)"))

q(87, "Permutations and Combinations",
  p(r"The number of seven digits odd numbers, that can be formed using all the seven digits 1, 2, 2, 2, 3, 3, 5 is ______ ."),
  [],
  {"value": 240, "tolerance": 0},
  p(r"Last digit 1 : \(\frac{6!}{3!\,2!} = 60\)",
    r"Last digit 3 : \(\frac{6!}{3!} = 120\)",
    r"Last digit 5 : \(\frac{6!}{3!\,2!} = 60\)",
    r"Total \(= 60 + 120 + 60 = 240\)"))

at(14)

q(88, "Relations and Functions",
  p(r"Let \(A = \lbrace 1, 2, 3, 5, 8, 9 \rbrace\). Then the number of possible functions \(f : A \rightarrow A\) such that \(f(m \cdot n) = f(m) \cdot f(n)\) for every \(m, n \in A\) with \(m \cdot n \in A\) is equal to ______ ."),
  [],
  {"value": 432, "tolerance": 0},
  p(r"\(f(1) = 1\)",
    r"\(f(9) = f(3) \times f(3)\)",
    r"\(\Rightarrow f(3) = 1\) or \(3\)",
    r"Total number of such functions \(= 1 \times 6 \times 2 \times 6 \times 6 \times 1 = 432\)"))

q(89, "Application of Integrals",
  p(r"Let A be the area of the region \(\lbrace(x, y) : y \ge x^2, y \ge (1 - x)^2, y \le 2x(1 - x)\rbrace\). Then 540 A is equal to ______ ."),
  [],
  {"value": 25, "tolerance": 0},
  p(img(89, 14, (680, 640, 1100, 930), "Parabolas y = x^2, y = (1 - x)^2 and y = 2x(1 - x), with the region between them from x = 1/3 to x = 2/3 shaded"),
    r"\(A = 2\int_{1/3}^{1/2} \left(2x - 2x^2 - (1 - x)^2\right)dx\)",
    r"\(= 2\left[2x^2 - x^3 - x\right]_{1/3}^{1/2}\)",
    r"So \(A = \frac{5}{108} \Rightarrow 540A = \frac{5}{108} \times 540 = 25\)"))

q(90, "Complex Numbers and Quadratic Equations",
  p(r"If the value of real number \(a \gt 0\) for which \(x^2 - 5ax + 1 = 0\) and \(x^2 - ax - 5 = 0\) have a common real root is \(\frac{3}{\sqrt{2\beta}}\) then \(\beta\) is equal to ______ ."),
  [],
  {"value": 13, "tolerance": 0},
  p(r"Let \(\alpha\) be the common root",
    r"So \(\alpha^2 - 5a\alpha + 1 = 0\)",
    r"\(\alpha^2 - a\alpha - 5 = 0\)",
    r"\(\Rightarrow \frac{\alpha^2}{26a} = \frac{\alpha}{6} = \frac{1}{4a}\)",
    r"\(\Rightarrow \alpha^2 = \frac{13}{2} \Rightarrow \alpha = \sqrt{\frac{13}{2}} \Rightarrow a = \frac{3}{2\alpha} = \frac{3}{\sqrt{2\beta}}\)",
    r"\(\Rightarrow \beta = 13\)"))

paper.save()
