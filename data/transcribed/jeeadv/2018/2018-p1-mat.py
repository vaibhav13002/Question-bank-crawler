"""JEE Advanced 2018 Paper 1, Maths (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF; answers are Resonance's (not the official final key)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-p1-mat")
q, img, at = paper.q, paper.img, paper.at


at(3)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"For a non-zero complex number z, let arg(z) denote the principal argument with \(-\pi \lt \arg(z) \le \pi\). Then, which of the following statement(s) is (are) FALSE ?"),
  opts(r"\(\mathrm{Arg}(-1 - i) = \frac{\pi}{4}\), where \(i = \sqrt{-1}\)",
       r"The function \(f : \mathbb{R} \to (-\pi, \pi]\), defined by \(f(t) = \arg(-1 + it)\) for all \(t \in \mathbb{R}\), is continuous at all points of \(\mathbb{R}\), where \(i = \sqrt{-1}\)",
       r"For any two non-zero complex numbers \(z_1\) and \(z_2\), \(\arg\left(\frac{z_1}{z_2}\right) - \arg(z_1) + \arg(z_2)\) is an integer multiple of \(2\pi\)",
       r"For any three given distinct complex numbers \(z_1, z_2\) and \(z_3\), the locus of the point z satisfying the condition \(\arg\left(\frac{(z - z_1)(z_2 - z_3)}{(z - z_3)(z_2 - z_1)}\right) = \pi\), lies on a straight line."),
  ["A", "B", "D"],
  p(r"(A) \(\mathrm{Arg}(-1 - i) = -\frac{3\pi}{4}\)",
    r"(B) \(f(t) = \mathrm{Arg}(-1 + it) = \begin{cases} \pi - \tan^{-1} t, & t \ge 0 \\ -(\pi + \tan^{-1} t), & t \lt 0 \end{cases}\)",
    r"It is discontinuous at \(t = 0\).",
    r"(C) \(\mathrm{Arg}\left(\frac{z_1}{z_2}\right) = \mathrm{Arg}\,z_1 - \mathrm{Arg}\,z_2 + 2n\pi\), so the expression becomes \(2n\pi\).",
    r"(D) \(\mathrm{Arg}\left(\frac{(z - z_1)(z_2 - z_3)}{(z - z_3)(z_2 - z_1)}\right) = \pi\): the locus is a circle.",
    img(1, 4, (600, 440, 760, 610), "a circle through the points z1, z2, z3 and z, with the equal angles theta marked at z subtended by the chords to z1 and z3 and at z2"),
    ),
  multi=True)

at(4)

q(2, "Trigonometric Functions",
  p(r"In a triangle PQR, let \(\angle PQR = 30^\circ\) and the sides PQ and QR have lengths \(10\sqrt{3}\) and 10, respectively. Then, which of the following statement(s) is (are) TRUE?"),
  opts(r"\(\angle QPR = 45^\circ\)",
       r"The area of the triangle PQR is \(25\sqrt{3}\) and \(\angle QRP = 120^\circ\)",
       r"The radius of the incircle of the triangle PQR is \(10\sqrt{3} - 15\)",
       r"The area of the circumcircle of the triangle PQR is \(100\pi\)"),
  ["B", "C", "D"],
  p(r"\(\cos Q = \frac{100 + 300 - (PR)^2}{2 \cdot 10 \cdot 10\sqrt{3}} \Rightarrow \frac{\sqrt{3}}{2} = \frac{100 + 300 - (PR)^2}{2 \cdot 10 \cdot 10\sqrt{3}}\)",
    r"\(300 = 400 - (PR)^2 \Rightarrow PR = 10\)",
    r"\(\Delta = \frac{1}{2}(PQ)(QR)\sin Q = \frac{1}{2} \cdot 10 \cdot 10\sqrt{3} \times \frac{1}{2} = 25\sqrt{3}\)",
    r"\(r = \frac{\Delta}{s} = \frac{25\sqrt{3} \times 2}{(20 + 10\sqrt{3})} = \frac{50\sqrt{3}}{20 + 10\sqrt{3}} = \frac{5\sqrt{3}}{2 + \sqrt{3}} \times \frac{2 - \sqrt{3}}{2 - \sqrt{3}} = 5(2\sqrt{3} - 3) = 10\sqrt{3} - 15\)",
    r"By sine rule \(\frac{10\sqrt{3}}{\sin R} = \frac{10}{\sin Q} \Rightarrow \angle R = 30^\circ\)",
    r"\(2(\text{circumradius}) = \frac{PR}{\sin Q} = \frac{10}{1/2} \Rightarrow\) circumradius \(= 10\)",
    r"Hence area of circumcircle \(= \pi R^2 = 100\pi\)"),
  multi=True)


at(5)

q(3, "Three Dimensional Geometry",
  p(r"Let \(P_1 : 2x + y - z = 3\) and \(P_2 : x + 2y + z = 2\) be two planes. Then, which of the following statement(s) is (are) TRUE?"),
  opts(r"The line of intersection of \(P_1\) and \(P_2\) has direction ratios 1, 2, &minus;1",
       r"The line \(\frac{3x - 4}{9} = \frac{1 - 3y}{9} = \frac{z}{3}\) is perpendicular to the line of intersection of \(P_1\) and \(P_2\)",
       r"The acute angle between \(P_1\) and \(P_2\) is \(60^\circ\)",
       r"If \(P_3\) is the plane passing through the point \((4, 2, -2)\) and perpendicular to the line of intersection of \(P_1\) and \(P_2\), then the distance of the point \((2, 1, 1)\) from the plane \(P_3\) is \(\frac{2}{\sqrt{3}}\)"),
  ["C", "D"],
  p(r"(A) Direction ratio of the common line is \(\vec{n}_1 \times \vec{n}_2\)",
    r"\(\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -1 \\ 1 & 2 & 1 \end{vmatrix} = \hat{i}(3) - \hat{j}(3) + \hat{k}(3) = 3(\hat{i} - \hat{j} + \hat{k})\)",
    r"(B) \(\frac{x - 4/3}{3} = \frac{y - 1/3}{-3} = \frac{z}{3}\). This is parallel to the line of intersection.",
    r"(C) \(\cos\theta = \frac{x_1 x_2}{|x_1||x_2|} = \frac{2 + 2 - 1}{\sqrt{6}\sqrt{6}} = \frac{3}{6} = \frac{1}{2} \Rightarrow \theta = \frac{\pi}{3}\)",
    r"(D) \(P_3 : x - y + z = \lambda\) satisfies \((4, 2, -2)\)",
    r"\(4 - 2 - 2 = \lambda \Rightarrow x - y + z = 0\)",
    r"Distance of \((2, 1, 1)\): \(\left|\frac{2 - 1 + 1}{\sqrt{3}}\right| = \frac{2}{\sqrt{3}}\)"),
  multi=True)

q(4, "Application of Derivatives",
  p(r"For every twice differentiable function \(f : \mathbb{R} \to [-2, 2]\) with \((f(0))^2 + (f'(0))^2 = 85\), which of the following statement(s) is (are) TRUE?"),
  opts(r"There exist r, \(s \in \mathbb{R}\), where \(r \lt s\), such that f is one-one on the open interval (r, s)",
       r"There exists \(x_0 \in (-4, 0)\) such that \(|f'(x_0)| \le 1\)",
       r"\(\lim_{x \to \infty} f(x) = 1\)",
       r"There exists \(\alpha \in (-4, 4)\) such that \(f(\alpha) + f''(\alpha) = 0\) and \(f'(\alpha) \ne 0\)"),
  ["A", "B", "D"],
  p(r"\(f^2(0) + (f'(0))^2 = 85, \quad f : \mathbb{R} \to [-2, 2]\)",
    r"(A) This is true of every continuous function.",
    r"(B) \(f'(c) = \frac{f(-4) - f(0)}{-4 - 0}\)",
    r"\(|f'(c)| = \left|\frac{f(-4) - f(0)}{4}\right|\)",
    r"\(-2 \le f(-4) \le 2\) and \(-2 \le f(0) \le 2\), so \(-4 \le f(-4) - f(0) \le 4\).",
    r"Thus \(|f'(c)| \le 1\).",
    r"(C) \(\lim_{x \to \infty} f(x) = 1\). Note f(x) should have a bound at \(\infty\), which can be concluded by considering \(f(x) = 2\sin\left(\frac{\sqrt{85}\,x}{2}\right)\), \(f'(x) = \sqrt{85}\cos\left(\frac{\sqrt{85}\,x}{2}\right)\); \(f^2(0) + (f'(0))^2 = 85\) and \(\lim_{x \to \infty} f(x)\) does not exist.",
    r"(D) Consider \(H(x) = f^2(x) + (f'(x))^2\), \(H(0) = 85\).",
    r"By (B), there exists some \(x_0\) such that \((f'(x_0))^2 \le 1\) for some \(x_0\) in \((-4, 0)\); hence \(H(x_0) = f^2(x_0) + (f'(x_0))^2 \le 4 + 1\), i.e. \(H(x_0) \le 5\).",
    r"Hence let \(p \in (-4, 0)\) for which \(H(p) = 5\) (note that we have considered p as the largest such negative number). Similarly let q be the smallest positive number in \((0, 4)\) such that \(H(q) = 5\).",
    r"Hence by Rolle's theorem in \((p, q)\), \(H'(c) = 0\) for some \(c \in (-4, 4)\), and since \(H(x)\) is greater than 5 as we move from \(x = p\) to \(x = q\) and \(f^2(x) \le 4\)",
    r"\(\Rightarrow (f'(x))^2 \ge 1\) in \((p, q)\)",
    r"Thus \(H'(c) = 0 \Rightarrow f'f + f'f'' = 0\), so \(f + f'' = 0\) and \(f' \ne 0\)."),
  multi=True)

at(6)

q(5, "Differential Equations",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) and \(g : \mathbb{R} \to \mathbb{R}\) be two non-constant differentiable functions. If \(f'(x) = \left(e^{(f(x) - g(x))}\right) g'(x)\) for all \(x \in \mathbb{R}\), and \(f(1) = g(2) = 1\), then which of the following statement(s) is (are) TRUE?"),
  opts(r"\(f(2) \lt 1 - \log_e 2\)", r"\(f(2) \gt 1 - \log_e 2\)", r"\(g(1) \gt 1 - \log_e 2\)", r"\(g(1) \lt 1 - \log_e 2\)"),
  ["B", "C"],
  p(r"\(f'(x) = e^{f(x) - g(x)} g'(x)\); \(f(1) = g(2) = 1\)",
    r"\(e^{-f(x)} \cdot f'(x) = e^{-g(x)} \cdot g'(x)\)",
    r"\(\int d(e^{-f(x)}) = \int d(e^{-g(x)})\)",
    r"\(e^{-f(x)} = e^{-g(x)} + c\)",
    r"\(x = 1:\ \frac{1}{e} = e^{-g(1)} + c\)",
    r"\(x = 2:\ e^{-f(2)} = \frac{1}{e} + c\)",
    r"\(e^{-f(2)} = 2e^{-1} - e^{-g(1)}\)",
    r"\(e^{-1} - e^{-f(2)} = e^{-g(1)} - e^{-1} \Rightarrow e^{-g(1)} + e^{-f(2)} = 2e^{-1}\)",
    r"\(e^{-g(1)} \lt 2e^{-1} \Rightarrow -g(1) \lt \ln 2 - 1\)",
    r"\(\therefore\ g(1) \gt 1 - \ln 2\)",
    r"Similarly \(f(2) \gt 1 - \ln 2\)"),
  multi=True)


at(7)

q(6, "Application of Integrals",
  p(r"Let \(f : [0, \infty) \to \mathbb{R}\) be a continuous function such that \(f(x) = 1 - 2x + \int_0^x e^{x - t} f(t)\,dt\) for all \(x \in [0, \infty)\). Then, which of the following statement(s) is (are)) TRUE?"),
  opts(r"The curve \(y = f(x)\) passes through the point (1, 2)",
       r"The curve \(y = f(x)\) passes through the point (2, &minus;1)",
       r"The area of the region \(\{(x, y) \in [0, 1] \times \mathbb{R} : f(x) \le y \le \sqrt{1 - x^2}\}\) is \(\frac{\pi - 2}{4}\)",
       r"The area of the region \(\{(x, y) \in [0, 1] \times \mathbb{R} : f(x) \le y \le \sqrt{1 - x^2}\}\) is \(\frac{\pi - 1}{4}\)"),
  ["B", "C"],
  p(r"\(f(x) = 1 - 2x + \int_0^x e^{x - t} f(t)\,dt \Rightarrow f(x)\,e^{-x} = (1 - 2x)e^{-x} + \int_0^x e^{-t} f(t)\,dt\)",
    r"\(\Rightarrow f'(x)e^{-x} - e^{-x} f(x) = -2e^{-x} - (1 - 2x)e^{-x} + e^{-x} f(x)\)",
    r"\(\Rightarrow f'(x) - 2f(x) = (2x - 3)\)",
    r"I.F. \(= e^{-2x}\)",
    r"\(\therefore\ y \cdot e^{-2x} = \int (2x - 3) e^{-2x}\,dx\)",
    r"\(\Rightarrow y \cdot e^{-2x} = (2x - 3) \cdot \frac{e^{-2x}}{-2} - 2\int \frac{e^{-2x}}{-2}\,dx \Rightarrow y \cdot e^{-2x} = -\frac{(2x - 3)e^{-2x}}{2} - \frac{e^{-2x}}{2} + c\)",
    r"\(\Rightarrow y = (1 - x) + c \cdot e^{2x}\)",
    r"Put \(x = 0\): \(1 = 1 + c \Rightarrow c = 0\)",
    r"\(\therefore\ y = 1 - x\), which passes through the point \((2, -1)\)",
    img(6, 8, (220, 640, 530, 845), "the quarter circle y = sqrt(1 - x^2) in the first quadrant and the line y = f(x) = 1 - x, with the region between them shaded"),
    r"Now required area \(= \frac{1}{4}\pi(1)^2 - \frac{1}{2} \cdot 1 \cdot 1 = \frac{\pi}{4} - \frac{1}{2}\)"),
  multi=True)


at(9)

q(7, "Relations and Functions",
  p(r"The value of \(\left((\log_2 9)^2\right)^{\frac{1}{\log_2(\log_2 9)}} \times (\sqrt{7})^{\frac{1}{\log_4 7}}\) is ___________."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\left((\log_2 9)^2\right)^{\frac{1}{\log_2(\log_2 9)}} \times (\sqrt{7})^{\log_7 4}\)",
    r"\((\log_2 9)^{2\log_{(\log_2 9)} 2} \cdot (2) = 4 \cdot 2 = 8\)"))

q(8, "Permutations and Combinations",
  p(r"The number of 5 digit numbers which are divisible by 4, with digits from the set {1, 2, 3, 4, 5} and the repetition of digits is allowed, is _______."),
  [],
  {"value": 625, "tolerance": 0},
  p(r"Last two digits are 12, 32, 24, 52, 44",
    r"Number of numbers \(= 5 \times 5 \times 5 \times 5 = 625\)"))

q(9, "Sequences and Series",
  p(r"Let X be the set consisting of the first 2018 terms of the arithmetic progression 1, 6, 11, \(\ldots\), and Y be the set consisting of the first 2018 terms of the arithmetic progression 9, 16, 23, \(\ldots\). Then, the number of elements in the set \(X \cup Y\) is _____."),
  [],
  {"value": 3748, "tolerance": 0},
  p(r"\(P = \{1, 6, 11, \ldots\}\)",
    r"\(Q = \{9, 16, 23, \ldots\}\)",
    r"Common terms: 16, 51, 86",
    r"\(t_p = 16 + (p - 1)35 = 35p - 19 \le 10086 \Rightarrow p \le 288.7\)",
    r"\(\therefore\ n(P \cup Q) = n(P) + n(Q) - n(P \cap Q) = 2018 + 2018 - 288 = 3748\)"))

q(10, "Inverse Trigonometric Functions",
  p(r"The number of real solutions of the equation",
    r"\[\sin^{-1}\left(\sum_{i=1}^{\infty} x^{i+1} - x\sum_{i=1}^{\infty}\left(\frac{x}{2}\right)^i\right) = \frac{\pi}{2} - \cos^{-1}\left(\sum_{i=1}^{\infty}\left(-\frac{x}{2}\right)^i - \sum_{i=1}^{\infty}(-x)^i\right)\]",
    r"lying in the interval \(\left(-\frac{1}{2}, \frac{1}{2}\right)\) is __________.",
    r"(Here, the inverse trigonometric functions \(\sin^{-1}x\) and \(\cos^{-1}x\) assume values in \(\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]\) and \([0, \pi]\), respectively)."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\left(\frac{x^2}{1 - x} - x\cdot\frac{x/2}{1 - x/2}\right) = \frac{x}{1 + x} + \frac{\left(-\frac{x}{2}\right)}{1 + \frac{x}{2}}\)",
    r"\(\frac{x^2}{1 - x} - \frac{x^2}{2 - x} = \frac{x}{1 + x} - \frac{x}{2 + x}\)",
    r"\(\frac{x^2}{1 - x} - \frac{x}{1 + x} = \frac{x^2}{2 - x} - \frac{x}{2 + x}\)",
    r"\(\frac{x(1 + x) - (1 - x)}{1 - x^2} = \frac{2x + x^2 - 2 + x}{4 - x^2}\) or \(x = 0\)",
    r"\(\frac{x^2 + 2x - 1}{1 - x^2} = \frac{x^2 + 3x - 2}{4 - x^2}\)",
    r"\(\Rightarrow x^3 + 2x^2 + 5x - 2 = 0\)",
    r"Let \(f(x) = x^3 + 2x^2 + 5x - 2\), \(f'(x) \gt 0\)",
    r"\(f(0) = -2\) and \(f(1/2) = 9/8\), so one root in \(\left(0, \frac{1}{2}\right)\)",
    r"\(\Rightarrow\) 2 roots"))


at(10)

q(11, "Limits and Derivatives",
  p(r"For each positive integer n, let \(y_n = \frac{1}{n}\left((n + 1)(n + 2)\ldots(n + n)\right)^{1/n}\). For \(x \in \mathbb{R}\), let [x] be the greatest integer less than or equal to x. If \(\lim_{n \to \infty} y_n = L\), then the value of [L] is ________."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(y_n = \left(\frac{n + 1}{n}\cdot\frac{n + 2}{n}\cdots\frac{n + n}{n}\right)^{1/n}\)",
    r"\(\log L = \lim_{n \to \infty}\frac{1}{n}\sum_{r=1}^{n}\log\left(1 + \frac{r}{n}\right)\)",
    r"\(= \int_0^1 \log(1 + x)\,dx = \int_1^2 \log x\,dx = \left[x\log x - x\right]_1^2 = 2\log 2 - 1 = \log\frac{4}{e}\)",
    r"\(\Rightarrow L = \frac{4}{e} \Rightarrow [L] = 1\)"))


at(11)

q(12, "Vector Algebra",
  p(r"Let \(\vec{a}\) and \(\vec{b}\) be two unit vectors such that \(\vec{a} \cdot \vec{b} = 0\). For some \(x, y \in \mathbb{R}\), let \(\vec{c} = x\vec{a} + y\vec{b} + (\vec{a} \times \vec{b})\). If \(|\vec{c}| = 2\) and the vector \(\vec{c}\) is inclined at the same angle \(\alpha\) to both \(\vec{a}\) and \(\vec{b}\), then the value of \(8\cos^2\alpha\) is _______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\vec{c} = x\vec{a} + y\vec{b} + \vec{a} \times \vec{b}\) and \(\vec{a} \cdot \vec{b} = 0\)",
    r"\(\vec{a}\,\hat{}\,\vec{c} = \vec{b}\,\hat{}\,\vec{c} = \alpha\)",
    r"\(\vec{c} \cdot \vec{a} = \vec{c} \cdot \vec{b} = 2\cos\alpha \Rightarrow x = y = 2\cos\alpha\)",
    r"\(|\vec{c}|^2 = x^2 + y^2 + |\vec{a} \times \vec{b}|^2 = 2(4\cos^2\alpha) + 1 - 0\)",
    r"\(4 = 8\cos^2\alpha + 1 \Rightarrow 8\cos^2\alpha = 3\)"))

q(13, "Trigonometric Functions",
  p(r"Let a, b, c be three non-zero real numbers such that the equation \(\sqrt{3}\,a\cos x + 2b\sin x = c\), \(x \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]\), has two distinct real roots \(\alpha\) and \(\beta\) with \(\alpha + \beta = \frac{\pi}{3}\). Then, the value of \(\frac{b}{a}\) is ______."),
  [],
  {"value": 0.5, "tolerance": 0.01},
  p(r"\(\sqrt{3}\,a\cos x + 2b\sin x = c\), \(x \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]\)",
    r"\(\sqrt{3}\,a\left(\frac{1 - t^2}{1 + t^2}\right) + 2b\left(\frac{2t}{1 + t^2}\right) = c\), where \(t = \tan\frac{x}{2}\)",
    r"\(\sqrt{3}\,a(1 - t^2) + 4bt = c(1 + t^2)\)",
    r"\(t^2(c + \sqrt{3}\,a) - 4bt + c - \sqrt{3}\,a = 0\)",
    r"\(\frac{\alpha + \beta}{2} = \frac{\pi}{6}\), so \(\tan\left(\frac{\alpha + \beta}{2}\right) = \frac{1}{\sqrt{3}}\)",
    r"\(\Rightarrow \frac{t_1 + t_2}{1 - t_1 t_2} = \frac{1}{\sqrt{3}}\)",
    r"\(\Rightarrow \frac{4b}{c + \sqrt{3}\,a - c + \sqrt{3}\,a} = \frac{1}{\sqrt{3}}\)",
    r"\(\frac{b}{a} = \frac{1}{2}\)"))


at(12)

q(14, "Application of Integrals",
  p(r"A farmer \(F_1\) has a land in the shape of a triangle with vertices at P(0, 0), Q(1, 1) and R(2, 0). From this land, a neighbouring farmer \(F_2\) takes away the region which lies between the side PQ and a curve of the form \(y = x^n\) (n &gt; 1). If the area of the region taken away by the farmer \(F_2\) is exactly 30% of the area of \(\triangle PQR\), then the value of n is ______."),
  [],
  {"value": 4, "tolerance": 0},
  p(img(14, 12, (170, 277, 510, 460), "triangle PQR with P(0,0), Q(1,1), R(2,0) and the curve y = x^n from P to Q, the region between PQ and the curve shaded"),
    r"\(\int_0^1 (x - x^n)\,dx = \frac{3}{10}\left(\frac{1}{2} \times 2 \times 1\right) \Rightarrow \left[\frac{x^2}{2} - \frac{x^{n+1}}{n + 1}\right]_0^1 = \frac{3}{10}\)",
    r"\(\Rightarrow \frac{1}{2} - \frac{1}{n + 1} = \frac{3}{10}\)",
    r"\(\Rightarrow \frac{1}{n + 1} = \frac{1}{2} - \frac{3}{10} = \frac{1}{5} \Rightarrow n = 4\)"))

q(15, "Conic Sections",
  p(r"Let S be the circle in the xy-plane defined by the equation \(x^2 + y^2 = 4\).",
    r"Let \(E_1E_2\) and \(F_1F_2\) be the chords of S passing through the point \(P_0(1, 1)\) and parallel to the x-axis and the y-axis, respectively. Let \(G_1G_2\) be the chord of S passing through \(P_0\) and having slope &minus;1. Let the tangents to S at \(E_1\) and \(E_2\) meet at \(E_3\), the tangents to S at \(F_1\) and \(F_2\) meet at \(F_3\), and the tangents to S at \(G_1\) and \(G_2\) meet at \(G_3\). Then, then, the points \(E_3\), \(F_3\), and \(G_3\) lie on the curve"),
  opts(r"\(x + y = 4\)", r"\((x - 4)^2 + (y - 4)^2 = 16\)", r"\((x - 4)(y - 4) = 4\)", r"\(xy = 4\)"),
  ["A"],
  p(r"Tangents at \(E_1\) and \(E_2\) are \(-\sqrt{3}x + y = 4\) and \(\sqrt{3}x + y = 4\)",
    r"They intersect at \(E_3(0, 4)\), where \(E_1(-\sqrt{3}, 1)\) and \(E_2(\sqrt{3}, 1)\).",
    r"\(F_1(1, \sqrt{3})\), \(F_2(1, -\sqrt{3})\), \(F_3(4, 0)\)",
    r"\(G_1(0, 2)\), \(G_2(2, 0)\), \(G_3(2, 2)\)",
    r"\(E_3, F_3, G_3\) lie on the line \(x + y = 4\)"))

at(13)

q(16, "Conic Sections",
  p(r"Let S be the circle in the xy-plane defined by the equation \(x^2 + y^2 = 4\).",
    r"Let P be a point on the circle S with both coordinates being positive. Let the tangent to S at P intersect the coordinate axes at the points M and N. Then, the mid-point of the line segment MN must lie on the curve"),
  opts(r"\((x + y)^2 = 3xy\)", r"\(x^{2/3} + y^{2/3} = 2^{4/3}\)", r"\(x^2 + y^2 = 2xy\)", r"\(x^2 + y^2 = x^2y^2\)"),
  ["D"],
  p(r"Let \(P(2\cos\theta, 2\sin\theta)\)",
    r"Tangent is \(x\cos\theta + y\sin\theta = 2\)",
    r"\(M\left(\frac{2}{\cos\theta}, 0\right)\), \(N\left(0, \frac{2}{\sin\theta}\right)\)",
    r"\(x = \frac{1}{\cos\theta}\) and \(y = \frac{1}{\sin\theta} \Rightarrow \frac{1}{x^2} + \frac{1}{y^2} = 1 \Rightarrow x^2 + y^2 = x^2y^2\)"))

q(17, "Probability",
  p(r"There are five students \(S_1, S_2, S_3, S_4\) and \(S_5\) in a music class and for them there are five seats \(R_1, R_2, R_3, R_4\) and \(R_5\) arranged in a row, where initially the seat \(R_i\) is allotted to the student \(S_i\), i = 1, 2, 3, 4, 5. But, on the examination day, the five students are randomly allotted the five seats.",
    r"The probability that, on the examination day, the student \(S_1\) gets the previously allotted seat \(R_1\), and NONE of the remaining students gets the seat previously allotted to him/her, is"),
  opts(r"\(\frac{3}{40}\)", r"\(\frac{1}{8}\)", r"\(\frac{7}{40}\)", r"\(\frac{1}{5}\)"),
  ["A"],
  p(r"Probability \(= \frac{4!\left(1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \frac{1}{4!}\right)}{5!} = \frac{9}{120} = \frac{3}{40}\)"))


at(14)

q(18, "Probability",
  p(r"There are five students \(S_1, S_2, S_3, S_4\) and \(S_5\) in a music class and for them there are five seats \(R_1, R_2, R_3, R_4\) and \(R_5\) arranged in a row, where initially the seat \(R_i\) is allotted to the student \(S_i\), i = 1, 2, 3, 4, 5. But, on the examination day, the five students are randomly allotted the five seats.",
    r"For i = 1, 2, 3, 4, let \(T_i\) denote the event that the students \(S_i\) and \(S_{i+1}\) do NOT sit adjacent to each other on the day of the examination. Then, the probability of the event \(T_1 \cap T_2 \cap T_3 \cap T_4\) is"),
  opts(r"\(\frac{1}{15}\)", r"\(\frac{1}{10}\)", r"\(\frac{7}{60}\)", r"\(\frac{1}{5}\)"),
  ["C"],
  p(r"Total cases \(= 5!\)",
    r"Favourable ways \(= 14\)",
    r"1 3 5 2 4 and 1 4 2 5 3: 2 ways",
    r"5 \(\to\) 2",
    r"2 4 1 ... : 2 ways; 2 5 3 1 4: 1 way",
    r"4 \(\to\) 3",
    r"3 1 5 2 4 and 3 1 4 2 5: 2 ways; 3 5 ... : 2 ways",
    r"\(= 14\)",
    r"Probability \(= \frac{14}{120}\)"))

paper.save()
