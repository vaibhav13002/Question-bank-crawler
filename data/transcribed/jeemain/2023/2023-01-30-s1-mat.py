"""30 Jan 2023 Shift 1, Maths (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-30-s1-mat")
q, img, at = paper.q, paper.img, paper.at


at(2)

q(61, "Binomial Theorem",
  p(r"If the coefficient of \(x^{15}\) in expansion of \(\left(ax^3 + \frac{1}{bx^{\frac{1}{3}}}\right)^{15}\) is equal to the coefficient of \(x^{-15}\) in the expansion of \(\left(ax^{\frac{1}{3}} - \frac{1}{bx^3}\right)^{15}\), where a and b are positive real number, then for each such ordered pair (a, b) :"),
  opts(r"\(a = 3b\)", r"\(a = b\)", r"\(ab = 1\)", r"\(ab = 3\)"),
  ["C"],
  p(r"\((r + 1)^{th}\) term in the expansion of \(\left(ax^3 + \frac{1}{bx^{\frac{1}{3}}}\right)^{15}\)",
    r"\(T_{r+1} = {}^{15}C_r (ax^3)^{15-r}\left(\frac{1}{bx^{\frac{1}{3}}}\right)^r\)",
    r"\(= {}^{15}C_r\, a^{15-r}\, x^{45 - 3r - \frac{r}{3}}\, b^{-r}\)",
    r"for coefficient of \(x^{15}\)",
    r"\(45 - 3r - \frac{r}{3} = 15\)",
    r"\(30 = \frac{10r}{3}\)",
    r"\(r = 9\)",
    r"and \((r+1)^{th}\) term in \(\left(ax^{\frac{1}{3}} - \frac{1}{bx^3}\right)^{15}\)",
    r"\(T_{r+1} = {}^{15}C_r \left(ax^{\frac{1}{3}}\right)^{15-r}\left(\frac{1}{bx^3}\right)^r\)",
    r"\({}^{15}C_r\, a^{15-r}\, b^{-r}\, x^{\frac{15-r}{3} - 3r}\)",
    r"for coefficient of \(x^{-15}\)",
    r"\(\frac{15 - r}{3} - 3r = -15\)",
    r"\(15 - r - 9r = -45\)",
    r"\(60 = 10r \Rightarrow r = 6\)",
    r"Now \({}^{15}C_9\, a^6\, b^{-9} = {}^{15}C_6\, a^9\, (-b)^{-6}\)",
    r"\(1 = a^3 b^3\)",
    r"\(ab = 1\)"))

at(3)

q(62, "Differential Equations",
  p(r"Let the solution curve \(y = y(x)\) of the differential equation \(\frac{dy}{dx} - \frac{3x^5 \tan^{-1}(x^3)}{(1 + x^6)^{\frac{3}{2}}}\, y = 2x \exp\left\lbrace\frac{x^3 - \tan^{-1} x^3}{\sqrt{(1 + x^6)}}\right\rbrace\) pass through the origin. Then \(y(1)\) is equal to :"),
  opts(r"\(\exp\left(\frac{4 + \pi}{4\sqrt{2}}\right)\)", r"\(\exp\left(\frac{4 - \pi}{4\sqrt{2}}\right)\)", r"\(\exp\left(\frac{1 - \pi}{4\sqrt{2}}\right)\)", r"\(\exp\left(\frac{\pi - 4}{4\sqrt{2}}\right)\)"),
  ["B"],
  p(r"\(\frac{dy}{dx} - \frac{3x^5 \tan^{-1} x^3}{(1 + x^6)^{3/2}}\, y = 2x \exp\left\lbrace\frac{x^3 - \tan^{-1} x^3}{\sqrt{1 + x^6}}\right\rbrace\)",
    r"I.F. \(= e^{-\int \frac{3x^5 \tan^{-1} x^3}{(1 + x^6)^{3/2}} dx}\)",
    r"\(= e^{-\int \frac{3x^2 \cdot x^3 \tan^{-1} x^3}{(1 + x^6)^{3/2}} dx}\)",
    r"Let \(\tan^{-1} x^3 = t \Rightarrow \frac{3x^2}{1 + x^6}\, dx = dt\)",
    r"\(= e^{-\int \frac{x^3}{\sqrt{1 + x^6}} \cdot \frac{3x^2 \tan^{-1} x^3}{(1 + x^6)}\, dx}\)",
    r"\(= e^{-\int \frac{\tan t}{\sec t} \cdot t\, dt}\)",
    r"\(= e^{-\int t \sin t\, dt} = e^{(t \cos t - \sin t)}\)",
    r"\(= e^{\left(\frac{\tan^{-1} x^3}{\sqrt{1 + x^6}} - \frac{x^3}{\sqrt{1 + x^6}}\right)}\)",
    r"Hence solutions of the differential equation is",
    r"\(y \cdot e^{\frac{\tan^{-1} x^3}{\sqrt{1 + x^6}} - \frac{x^3}{\sqrt{1 + x^6}}} = \int 2x \times e^{\frac{x^3 - \tan^{-1} x^3}{\sqrt{1 + x^6}}} \cdot e^{\frac{\tan^{-1} x^3 - x^3}{\sqrt{1 + x^6}}}\, dx + C\)",
    r"\(= x^2 + C\)",
    r"Passes through \((0, 0) \Rightarrow C = 0\)",
    r"Hence \(y(1) = e^{\frac{1}{\sqrt{2}}\left(1 - \frac{\pi}{4}\right)}\)"))

q(63, "Application of Derivatives",
  p(r"The number of points on the curve \(y = 54x^5 - 135x^4 - 70x^3 + 180x^2 + 210x\) at which the normal lines are parallel to \(x + 90y + 2 = 0\) is :"),
  opts("2", "4", "0", "3"),
  ["B"],
  p(r"\(y = 54x^5 - 135x^4 - 70x^3 + 180x^2 + 210x\)",
    r"\(P(x, y)\)",
    r"\(g(x) = f'(x) = 270x^4 - 540x^3 - 210x^2 + 360x + 210\)",
    r"\(f'(x) = 90\) (slope of tangent)",
    r"No. of roots of \(g(x) = 270x^4 - 540x^3 - 210x^2 + 360x + 210 = 90\)",
    r"\(g(x) = 9x^4 - 18x^3 - 7x^2 + 12x + 4 = 0\)",
    r"\(= (x - 1)(9x^3 - 9x^2 - 16x - 4) = 0\)",
    r"\(= (x - 1)(x - 2)(9x^2 + 9x + 2) = 0\)",
    r"\(= (x - 1)(x - 2)(3x + 2)(3x + 1) = 0\)",
    r"Total 4 points option (2)"))


at(4)

q(64, "Trigonometric Functions",
  p(r"If \(\tan 15^\circ + \frac{1}{\tan 75^\circ} + \frac{1}{\tan 105^\circ} + \tan 195^\circ = 2a\), then the value of \(\left(a + \frac{1}{a}\right)\) is :"),
  opts("4", "2", r"\(4 - 2\sqrt{3}\)", r"\(5 - \frac{3}{2}\sqrt{3}\)"),
  ["A"],
  p(r"\(\Rightarrow \tan 15^\circ + \tan 15^\circ - \tan 15^\circ + \tan 15^\circ = 2a\)",
    r"\(\Rightarrow a = \tan 15^\circ\)",
    r"Now \(\left(a + \frac{1}{a}\right) = \tan 15^\circ + \frac{1}{\tan 15^\circ}\)",
    r"\(= \frac{1 + \tan^2 15^\circ}{\tan 15^\circ} = \frac{2}{\sin 30^\circ} = 4\)"))

q(65, "Integrals",
  p(r"If \([t]\) denotes the greatest integer \(\le t\), then the value of \(\frac{3(e - 1)}{e} \int_1^2 x^2 e^{[x] + [x^3]} dx\) is :"),
  opts(r"\(e^8 - 1\)", r"\(e^7 - 1\)", r"\(e^9 - e\)", r"\(e^8 - e\)"),
  ["D"],
  p(r"\(\frac{3(e - 1)}{e} \int_1^2 x^2 e^{[x] + [x^3]} dx\)",
    r"let \(k = \int_1^2 x^2 e^{1 + [x^3]} dx\)",
    r"\(x^3 = t\)",
    r"\(3x^2\, dx = dt\)",
    r"\(k = \frac{1}{3} \int_1^8 e \cdot e^{[t]} dt\)",
    r"\(\frac{e}{3}\left[e + e^2 + e^3 + \dots + e^7\right] = \frac{e^2}{3}\left(\frac{e^7 - 1}{e - 1}\right)\)",
    r"\(\frac{3(e - 1)}{e}\, k = \frac{3(e - 1)}{e} \cdot \frac{e^2}{3}\left(\frac{e^7 - 1}{e - 1}\right) = e(e^7 - 1)\)",
    r"\(= e^8 - e\)"))


at(5)

q(66, "Straight Lines",
  p(r"Let \(y = x + 2\), \(4y = 3x + 6\) and \(3y = 4x + 1\) be three tangent lines to the circle \((x - h)^2 + (y - k)^2 = r^2\). Then \(h + k\) is equal to :"),
  opts("5", r"\(5\left(1 + \sqrt{2}\right)\)", "6", r"\(5\sqrt{2}\)"),
  ["A"],
  p(img(66, 5, (150, 255, 620, 514), "triangle ABC with A(2, 3), B(-2, 0), C(5, 7), AB = AC = 5, BC = 7 root 2, and its inscribed circle with centre (h, k)"),
    r"\(\triangle ABC\) is isosceles (\(AB = AC\)) so angle bisector & altitude are same then",
    r"Equation of angle bisector of angle A is equal to altitude from vertex A",
    r"\(x + y = \lambda\) (Passes through A)",
    r"\(2 + 3 = \lambda \Rightarrow \lambda = 5\)",
    r"\(x + y = 5\) (Passes through Centre)",
    r"\(h + k = 5\)"))

q(67, "Trigonometric Functions",
  p(r"If the solution of the equation \(\log_{\cos x} \cot x + 4 \log_{\sin x} \tan x = 1\), \(x \in \left(0, \frac{\pi}{2}\right)\), is \(\sin^{-1}\left(\frac{\alpha + \sqrt{\beta}}{2}\right)\), where \(\alpha, \beta\) are integers, then \(\alpha + \beta\) is equal to :"),
  opts("6", "4", "5", "3"),
  ["B"],
  p(r"\(\log_{\cos x} \cot x + 4 \log_{\sin x} \tan x = 1\)",
    r"\((\ln \cos x - \ln \sin x) \ln \sin x + 4(\ln \sin x - \ln \cos x) \ln \cos x = \ln \sin x \cdot \ln \cos x\)",
    r"\((\ln \sin x - 2 \ln \cos x)^2 = 0\)",
    r"\(\ln\left(\frac{\sin x}{\cos^2 x}\right) = 0\)",
    r"\(\frac{\sin x}{\cos^2 x} = 1\)",
    r"\(\sin^2 x + \sin x - 1 = 0\)",
    r"\(\sin x = \frac{-1 + \sqrt{5}}{2}\)",
    r"\(x = \sin^{-1}\left(\frac{-1 + \sqrt{5}}{2}\right) = \sin^{-1}\left(\frac{\alpha + \sqrt{\beta}}{2}\right)\)",
    r"\(\alpha = -1, \beta = 5, \alpha + \beta = 4\)."))

q(68, "Probability",
  p(r"If an unbiased die, marked with \(-2, -1, 0, 1, 2, 3\) on its faces, is thrown five times, then the probability that the product of the outcomes is positive, is :"),
  opts(r"\(\frac{440}{2592}\)", r"\(\frac{881}{2592}\)", r"\(\frac{27}{288}\)", r"\(\frac{521}{2592}\)"),
  ["D"],
  p(r"All positive or 3 positive and 2 negative or 1 positive and 4 negative",
    r"\(\Rightarrow P = \left(\frac{3}{6}\right)^5 + {}^5C_2 \left(\frac{2}{6}\right)^2 \left(\frac{3}{6}\right)^3 + {}^5C_1 \left(\frac{3}{6}\right)\left(\frac{2}{6}\right)^4\)",
    r"\(= \frac{3^5}{6^5} + \frac{10 \cdot 2^2 \cdot 3^3}{6^5} + \frac{5 \cdot 3 \cdot 2^4}{6^5}\)",
    r"\(= \frac{243 + 1080 + 240}{6^5} = \frac{1563}{6^5} = \frac{521}{2592}\)"))


at(6)

q(69, "Binomial Theorem",
  p(r"The coefficient of \(x^{301}\) in \((1 + x)^{500} + x(1 + x)^{499} + x^2(1 + x)^{498} + \dots + x^{500}\) is :"),
  opts(r"\({}^{500}C_{301}\)", r"\({}^{501}C_{200}\)", r"\({}^{500}C_{300}\)", r"\({}^{501}C_{302}\)"),
  ["B"],
  p(r"\((1 + x)^{500} + x(1 + x)^{499} + x^2(1 + x)^{498} + \dots + (1 + x)^0 x^{500}\)",
    r"\(= \frac{(1 + x)^{500}\left[1 - \left(\frac{x}{1 + x}\right)^{501}\right]}{1 - \frac{x}{1 + x}}\)",
    r"\(= \frac{(1 + x)^{501}\left[1 - \left(\frac{x}{1 + x}\right)^{501}\right]}{1 + x - x}\)",
    r"\(= (1 + x)^{501} - x^{501}\)",
    r"Now coefficient of \(x^{301}\) in \((1 + x)^{501} - x^{501}\)",
    r"\(= {}^{501}C_{301} = {}^{501}C_{200}\)"))

q(70, "Sequences and Series",
  p(r"If \(a_n = \frac{-2}{4n^2 - 16n + 15}\), then \(a_1 + a_2 + \dots + a_{25}\) is equal to :"),
  opts(r"\(\frac{52}{147}\)", r"\(\frac{50}{141}\)", r"\(\frac{51}{144}\)", r"\(\frac{49}{138}\)"),
  ["B"],
  p(r"\(a_1 + a_2 + \dots + a_{25} = \sum_{n=1}^{25} a_n\)",
    r"\(= \sum \frac{-2}{4n^2 - 16n + 15} = \sum \frac{-2}{(2n - 5)(2n - 3)}\)",
    r"\(= \sum_{n=1}^{25}\left(\frac{1}{2n - 3} - \frac{1}{2n - 5}\right)\)",
    r"\(= \left[\left(\frac{1}{-1} - \frac{1}{-3}\right) + \left(\frac{1}{1} - \frac{1}{-1}\right) + \left(\frac{1}{3} - \frac{1}{1}\right) + \dots\right]\)",
    r"\(= \frac{1}{2(25) - 3} + \frac{1}{3} = \frac{50}{141}\)"))


at(7)

q(71, "Relations and Functions",
  p(r"The minimum number of elements that must be added to the relation \(R = \lbrace(a, b), (b, c)\rbrace\) on the set \(\lbrace a, b, c\rbrace\) so that it becomes symmetric and transitive is :"),
  opts("3", "7", "4", "5"),
  ["B"],
  p(r"Required elements in sets for symmetric and transitive \((a, a), (b, b), (c, c), (b, a), (c, b), (a, c), (c, a)\)",
    r"Minimum no. of elements required \(= 7\)"),
  key='Verified on review (printed key: option 4)',
  note='The printed key (4) = 5 is wrong; its own working lists 7 pairs. Symmetry adds (b, a), (c, b); transitivity then forces (a, a), (b, b), (c, c), (a, c), (c, a), so all 9 pairs are needed and 7 must be added, option 2.')

q(72, "Conic Sections",
  p(r"If \(P(h, k)\) be a point on the parabola \(x = 4y^2\), which is nearest to the point \(Q(0, 33)\), then the distance of P from the directrix of the parabola \(y^2 = 4(x + y)\) is equal to :"),
  opts("4", "2", "8", "6"),
  ["D"],
  p(r"\(4y^2 = x\)",
    r"\(8y \frac{dy}{dx} = 1\)",
    r"\(\frac{dy}{dx} = \frac{1}{8y}\)",
    r"\(m_n = -8k = \frac{k - 33}{h}\)",
    r"\(-8k = \frac{k - 33}{4k^2}\)",
    r"\(-32k^2 = k - 33\)",
    r"\(32k^2 + k - 33 = 0\)",
    r"\((32k + 33)(k - 1) = 0\)",
    r"\(k = -\frac{33}{32}\), \(k = 1\), \(h = 4\)",
    r"\(P(4, 1)\)",
    r"curve \(y^2 - 4y = 4x\)",
    r"\((y - 2)^2 = 4(x + 1)\)",
    r"directrix \(x + 1 = -1\)",
    r"\(x + 2 = 0\)",
    r"req. dist. \(= |4 + 2| = 6\)"))

q(73, "Determinants",
  p(r"Let the system of linear equations",
    r"\(x + y + kz = 2\)",
    r"\(2x + 3y - z = 1\)",
    r"\(3x + 4y + 2z = k\)",
    r"have infinitely many solutions. Then the system",
    r"\((k + 1)x + (2k - 1)y = 7\)",
    r"\((2k + 1)x + (k + 5)y = 10\)",
    r"has :"),
  opts("infinitely many solution", r"unique solution satisfying \(x - y = 1\)", "no solution", r"unique solution satisfying \(x + y = 1\)"),
  ["D"],
  p(r"\(D = 0\)",
    r"\(\begin{vmatrix} 1 & 1 & k \\ 2 & 3 & -1 \\ 3 & 4 & 2 \end{vmatrix} = 0\)",
    r"\(6 + 8k - 3 - 9k + 4 - 4 = 0\)",
    r"\(k = 3\)",
    r"\(4x + 5y = 7\) ..... (1)",
    r"\(7x + 8y = 10\) ...... (2)",
    r"\((2) - (1) \Rightarrow 3x + 3y = 3\)",
    r"\(x + y = 1\)",
    r"These are two intersecting line has unique solution",
    r"Option (4) is correct."))


at(8)

q(74, "Three Dimensional Geometry",
  p(r"The line \(\ell_1\) passes through the point \((2, 6, 2)\) and is perpendicular to the plane \(2x + y - 2z = 10\). Then the shortest distance between the line \(\ell_1\) and the line \(\frac{x + 1}{2} = \frac{y + 4}{-3} = \frac{z}{2}\) is :"),
  opts(r"\(\frac{19}{3}\)", "7", "9", r"\(\frac{13}{3}\)"),
  ["C"],
  p(r"Line \(l_1\) : \(\frac{x - 2}{2} = \frac{y - 6}{1} = \frac{z - 2}{-2}\)",
    r"\(2^{nd}\) line \(\frac{x + 1}{2} = \frac{y + 4}{-3} = \frac{z}{2}\)",
    r"shortest distance \(\left|\frac{(\vec{b} - \vec{a}) \cdot (\vec{p} \times \vec{q})}{|\vec{p} \times \vec{q}|}\right| = \frac{\begin{vmatrix} 3 & 10 & 2 \\ 2 & 1 & -2 \\ 2 & -3 & 2 \end{vmatrix}}{\left|\begin{matrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -2 \\ 2 & -3 & 2 \end{matrix}\right|}\)",
    r"\(= \left|\frac{6 - 12 - 40 - 4 - 18 - 40}{\sqrt{16 + 64 + 64}}\right|\)",
    r"\(= \frac{108}{12} = 9\)",
    r"Option (3) is correct."))

q(75, "Vector Algebra",
  p(r"If \(\vec{a}, \vec{b}, \vec{c}\) are three non-zero vectors and \(\hat{n}\) is a unit vector perpendicular to \(\vec{c}\) such that \(\vec{a} = \alpha\vec{b} - \hat{n}\), \((\alpha \ne 0)\) and \(\vec{b} \cdot \vec{c} = 12\), then \(\left|\vec{c} \times (\vec{a} \times \vec{b})\right|\) is equal to :"),
  opts("9", "15", "6", "12"),
  ["D"],
  p(r"\(\vec{n} \cdot \vec{c} = 0\), \(|\vec{n}| = 1\)",
    r"\(\vec{a} = \alpha\vec{b} - \hat{n}\) & \(\vec{b} \cdot \vec{c} = 12\)",
    r"\(\vec{a} \cdot \vec{c} = \alpha\vec{b} \cdot \vec{c} - 0\)",
    r"\(\vec{a} \cdot \vec{c} = 12\alpha\)",
    r"\(\left|\vec{c} \times (\vec{a} \times \vec{b})\right|\)",
    r"\(\left|(\vec{c} \cdot \vec{b})\vec{a} - (\vec{c} \cdot \vec{a})\vec{b}\right|\)",
    r"\(|12\vec{a} - 12\alpha\vec{b}|\)",
    r"\(12\left|\vec{a} - \alpha\vec{b}\right|\)",
    r"\(12\left|-\hat{n}\right| = 12\)."))


at(9)

q(76, "Sets",
  p(r"Among the statements :",
    r"(S1) \(((p \vee q) \Rightarrow r) \Leftrightarrow ((p \Rightarrow r))\)",
    r"(S2) \(((p \vee q) \Rightarrow r) \Leftrightarrow ((p \Rightarrow r) \vee (q \Rightarrow r))\)"),
  opts(r"only (S2) is a tautology", r"both (S1) and (S2) are tautologies", r"only (S1) is a tautology", r"neither (S1) nor (S2) is a tautology"),
  ["D"],
  p(r"If \(p = F, q = T, r = F\)",
    r"S1 : \(((F \vee T) \rightarrow F) \leftrightarrow (F \rightarrow F) = (T \rightarrow F) \leftrightarrow T = F \leftrightarrow T = F\)",
    r"S2 : \(((F \vee T) \rightarrow F) \leftrightarrow ((F \rightarrow F) \vee (T \rightarrow F)) = (T \rightarrow F) \leftrightarrow (T \vee F)\)",
    r"\(= F \leftrightarrow T = F\)"))

q(77, "Three Dimensional Geometry",
  p(r"Let a unit vector \(\overrightarrow{OP}\) make angles \(\alpha, \beta, \gamma\) with the positive directions of the co-ordinate axes OX, OY, OZ respectively, where \(\beta \in \left(0, \frac{\pi}{2}\right)\). If \(\overrightarrow{OP}\) is perpendicular to the plane through points \((1, 2, 3)\), \((2, 3, 4)\) and \((1, 5, 7)\), then which one of the following is true ?"),
  opts(r"\(\alpha \in \left(0, \frac{\pi}{2}\right)\) and \(\gamma \in \left(0, \frac{\pi}{2}\right)\)",
       r"\(\alpha \in \left(\frac{\pi}{2}, \pi\right)\) and \(\gamma \in \left(\frac{\pi}{2}, \pi\right)\)",
       r"\(\alpha \in \left(\frac{\pi}{2}, \pi\right)\) and \(\gamma \in \left(0, \frac{\pi}{2}\right)\)",
       r"\(\alpha \in \left(0, \frac{\pi}{2}\right)\) and \(\gamma \in \left(\frac{\pi}{2}, \pi\right)\)"),
  ["B"],
  p(r"\(\overrightarrow{OP} = \vec{n} = \pm\left(\overrightarrow{AB} \times \overrightarrow{AC}\right)\)",
    r"\(A = (1, 2, 3)\), \(B = (2, 3, 4)\), \(C(1, 5, 7)\)",
    r"\(\vec{n} = \pm\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 1 \\ 0 & 3 & 4 \end{vmatrix}\)",
    r"\(\vec{n} = \pm\left(\hat{i} - 4\hat{j} + 3\hat{k}\right)\)",
    r"\(\beta \in (0, \pi/2)\)",
    r"So, \(\overrightarrow{OP} = \vec{n} = -\hat{i} + 4\hat{j} - 3\hat{k}\)",
    r"\(\widehat{OP}\): \(\alpha \in (\pi/2, \pi)\) & \(\gamma \in (\pi/2, \pi)\)"))


at(10)

q(78, "Straight Lines",
  p(r"A straight line cuts off the intercepts \(OA = a\) and \(OB = b\) on the positive directions of x-axis and y-axis respectively. If the perpendicular from origin O to this line makes an angle of \(\frac{\pi}{6}\) with positive direction of y-axis and the area of \(\triangle OAB\) is \(\frac{98}{3}\sqrt{3}\), then \(a^2 - b^2\) is equal to :"),
  opts(r"\(\frac{392}{3}\)", r"\(\frac{196}{3}\)", "196", "98"),
  ["A"],
  p(img(78, 10, (640, 380, 930, 590), "line cutting x-axis at A (distance a) and y-axis at B (distance b), with perpendicular OP from the origin making 30 degrees with the y-axis"),
    r"Area of \(\triangle OAB = \frac{98}{3}\sqrt{3}\)",
    r"\(\Rightarrow \frac{1}{2}ab = \frac{98}{3}\sqrt{3} \Rightarrow \sqrt{3}ab = 196\) ..................... (1)",
    r"Now \(OP = OB \cos 30^\circ = OA \cos 60^\circ\)",
    r"\(\Rightarrow b \cdot \frac{\sqrt{3}}{2} = a \cdot \frac{1}{2}\)",
    r"\(\Rightarrow \sqrt{3}b = a\) ..................... (2)",
    r"by (1) and (2)",
    r"\(a^2 = 196\)",
    r"and \(b^2 = \frac{a^2}{3}\)",
    r"so \(a^2 - b^2 = a^2 - \frac{a^2}{3} = \frac{2a^2}{3} = \frac{2}{3} \times 196 = \frac{392}{3}\)"))

q(79, "Matrices",
  p(r"Let \(A = \begin{pmatrix} m & n \\ p & q \end{pmatrix}\), \(d = |A| \ne 0\) and \(|A - d(\text{Adj } A)| = 0\). Then"),
  opts(r"\(1 + d^2 = m^2 + q^2\)", r"\(1 + d^2 = (m + q)^2\)", r"\((1 + d)^2 = m^2 + q^2\)", r"\((1 + d)^2 = (m + q)^2\)"),
  ["D"],
  p(r"\(A = \begin{bmatrix} m & n \\ p & q \end{bmatrix}\)",
    r"\(d = mq - np\)",
    r"\(\text{adj } A = \begin{bmatrix} q & -n \\ -p & m \end{bmatrix}\)",
    r"\(|A - d\, \text{Adj } A| = 0\)",
    r"\(\begin{bmatrix} m - dq & n + dn \\ p + dp & q - dm \end{bmatrix}\)",
    r"\((m - dq)(q - dm) - (d + 1)^2 np = 0\)",
    r"\(mq - dm^2 - dq^2 + d^2 mq = (d + 1)^2 np\)",
    r"\(mq(1 + d^2) - d(m^2 + q^2) = (d + 1)^2 (mq - d)\)",
    r"\(mq(1 + d^2) - d(m^2 + q^2) = (d^2 + 2d + 1)mq - (d + 1)^2 d\)",
    r"\((m + q)^2 = (d + 1)^2\)"))


at(11)

q(80, "Relations and Functions",
  p(r"Suppose \(f : \mathbb{R} \rightarrow (0, \infty)\) be a differentiable function such that \(5f(x + y) = f(x) \cdot f(y),\ \forall\, x, y \in \mathbb{R}\). If \(f(3) = 320\), then \(\sum_{n=0}^{5} f(n)\) is equal to :"),
  opts("6575", "6825", "6875", "6525"),
  ["B"],
  p(r"\(5f(x + y) = f(x) \cdot f(y)\)",
    r"\(f(x) = 5a^x\)",
    r"\(x = 3\), \(320 = 5 \cdot a^3\)",
    r"\(64 = a^3\)",
    r"\(a = 4\)",
    r"\(f(x) = 5 \cdot 4^x\)",
    r"\(\sum_{n=0}^{5} f(n) = 5\sum_{n=0}^{5} 4^n = \frac{5(4^6 - 1)}{4 - 1}\)",
    r"\(= \frac{5 \times 4095}{3} = 5 \times 1365 = 6825\) Ans. Option (2)"))

q(81, "Limits and Derivatives",
  p(r"\(\lim_{x \to 0} \frac{48}{x^4} \int_0^x \frac{t^3}{t^6 + 1}\, dt\) is equal to ________ ."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\lim_{x \to 0} \left(\frac{48 \int_0^x \frac{t^3}{1 + t^6}\, dt}{x^4}\right)\) \(\left(\frac{0}{0}\text{ form}\right)\)",
    r"using Leibniz theorem we have",
    r"\(\lim_{x \to 0} \frac{48 \frac{x^3}{1 + x^6}}{4x^3} = \frac{48}{4} = 12\)"))

q(82, "Application of Integrals",
  p(r"Let \(\alpha\) be the area of the larger region bounded by the curve \(y^2 = 8x\) and the lines \(y = x\) and \(x = 2\), which lies in the first quadrant. Then the value of \(3\alpha\) is equal to _______ ."),
  [],
  {"value": 22, "tolerance": 0},
  p(img(82, 11, (550, 1030, 990, 1380), "parabola y squared = 8x with the lines y = x and x = 2, meeting at (8, 8); regions A1 (left of x = 2) and A2 (right of x = 2) between the parabola and the line"),
    r"\(y^2 = 8x\)",
    r"\(A_1 = \int_0^2 \left(2\sqrt{2}x^{\frac{1}{2}} - x\right) dx\)",
    r"\(= \left[2\sqrt{2} \times \frac{2}{3}x^{\frac{3}{2}}\right]_0^2 - \left[\frac{x^2}{2}\right]_0^2 = \frac{10}{3}\)",
    r"\(A_2 = \int_2^8 \left(2\sqrt{2}x^{\frac{1}{2}} - x\right) dx\)",
    r"\(= \left[2\sqrt{2} \times \frac{2}{3}x^{\frac{3}{2}}\right]_2^8 - \left[\frac{x^2}{2}\right]_2^8 = \frac{22}{3}\)",
    r"\(\because A_2 > A_1\)",
    r"\(\therefore\) Required area, \(A_2 = \frac{22}{3} = \alpha\)",
    r"So, \(3\alpha = 3 \times \frac{22}{3} = 22\)"))


at(12)

q(83, "Sequences and Series",
  p(r"Let \(\sum_{n=0}^{\infty} \frac{n^3((2n)!) + (2n - 1)(n!)}{(n!)((2n)!)} = ae + \frac{b}{e} + c\), where \(a, b, c \in \mathbb{Z}\) and \(e = \sum_{n=0}^{\infty} \frac{1}{n!}\). Then \(a^2 - b + c\) is equal to ________ ."),
  [],
  {"value": 26, "tolerance": 0},
  p(r"\(\sum_{n=0}^{\infty} \frac{n^3(2n)! + (2n - 1)n!}{(2n)!\, n!} = \sum_{n=0}^{\infty}\left(\frac{n^3}{n!} + \frac{2n - 1}{(2n)!}\right)\)",
    r"\(= \sum_{n=0}^{\infty}\left[\frac{n^2}{(n - 1)!} + \frac{1}{(2n - 1)!} - \frac{1}{(2n)!}\right]\)",
    r"\(= \sum_{n=0}^{\infty}\left(\frac{n^2 - 1}{(n - 1)!} + \frac{1}{(n - 1)!}\right) + \left(-e^{-1}\right)\)",
    r"\(= \sum_{n=2}^{\infty} \frac{n + 1}{(n - 2)!} + e - \frac{1}{e}\)",
    r"\(= \sum_{n=2}^{\infty} \frac{n - 2 + 3}{(n - 2)!} + e - \frac{1}{e}\)",
    r"\(= \sum_{n=3}^{\infty} \frac{1}{(n - 3)!} + \sum_{n=2}^{\infty} \frac{3}{(n - 2)!} + e - \frac{1}{e}\)",
    r"\(= e + 3e + e - \frac{1}{e} = 5e - \frac{1}{e}\)",
    r"\(a = 5, b = -1, c = 0\)",
    r"\(a^2 - b + c = (5)^2 - (-1) + 0 = 26\)"))

q(84, "Permutations and Combinations",
  p(r"Number of 4-digit numbers (the repetition of digits is allowed) which are made using the digits 1, 2, 3 and 5, and are divisible by 15, is equal to ________"),
  [],
  {"value": 21, "tolerance": 0},
  p(r"Unit place of numbers is always 5 and sum of first three digits is 4, 7, 10, 13",
    r"\(5, 1, 1, 2 \longrightarrow \frac{3!}{2!} \times 1 = 3\)",
    r"\(5, 1, 3, 3 \longrightarrow \frac{3!}{2!} \times 1 = 3\)",
    r"\(5, 5, 3, 2 \longrightarrow 3! \times 1 = 6\)",
    r"\(5, 5, 5, 3 \longrightarrow \frac{3!}{2!} \times 1 = 3\)",
    r"\(5, 2, 2, 3 \longrightarrow \frac{3!}{2!} \times 1 = 3\)",
    r"\(5, 5, 1, 1 \longrightarrow \frac{3!}{2!} \times 1 = 3\)",
    r"21 Ans."))

at(13)

q(85, "Permutations and Combinations",
  p(r"Let \(S = \lbrace 1, 2, 3, 4, 5, 6 \rbrace\). Then the number of one-one functions \(f : S \rightarrow P(S)\), where \(P(S)\) denote the power set of S, such that \(f(n) \subset f(m)\) where \(n \lt m\) is ________ ."),
  [],
  {"value": 3240, "tolerance": 0},
  p(r"Case I",
    r"\(f(1)\) has only 1 element in \(\lbrace 1 \rbrace, \lbrace 2 \rbrace, \lbrace 3 \rbrace, \lbrace 4 \rbrace, \lbrace 5 \rbrace, \lbrace 6 \rbrace\)",
    r"\(f(2)\) has 2 elements in which 1 is same as \(f(1)\)",
    r"and so on",
    r"\({}^6C_1 \cdot {}^5C_1 \cdot {}^4C_1 \cdot {}^3C_1 \cdot {}^2C_1 \cdot 1 = 720\)",
    r"Case II",
    r"\(f(1) = \phi\)",
    r"\(f(2), f(3), f(4), f(5), f(6)\) have 1, 2, 3, 4, 5 elements respectively:",
    r"\(1, 2, 3, 4, 5\) : \({}^6C_1 \cdot {}^5C_1 \cdot {}^4C_1 \cdot {}^3C_1 \cdot {}^2C_1 = 720\)",
    r"\(1, 2, 3, 4, 6\) : \({}^6C_1 \cdot {}^5C_1 \cdot {}^4C_1 \cdot {}^3C_1 \cdot {}^1C_1 = 360\)",
    r"\(1, 2, 3, 5, 6\); \(1, 2, 4, 5, 6\); \(1, 3, 4, 5, 6\); \(2, 3, 4, 5, 6\) : \(4 \times 360\)",
    r"Total \(720 + 720 + 360 + 4 \times 360 = 3240\)"))

q(86, "Three Dimensional Geometry",
  p(r"If the equation of the plane passing through the point \((1, 1, 2)\) and perpendicular to the line \(x - 3y + 2z - 1 = 0 = 4x - y + z\) is \(Ax + By + Cz = 1\), then \(140(C - B + A)\) is equal to ______ ."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(\vec{n} = \vec{n}_1 \times \vec{n}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -3 & 2 \\ 4 & -1 & 1 \end{vmatrix} = -\hat{i} + 7\hat{j} + 11\hat{k}\)",
    r"Eq\(^n\). of plane : \(-1(x - 1) + 7(y - 1) + 11(z - 2) = 0\)",
    r"\(-x + 7y + 11z = 28\)",
    r"\(A = -\frac{1}{28}\), \(B = \frac{7}{28}\), \(C = \frac{11}{28}\)",
    r"\(140(C - B + A) = 140\left(\frac{11 - 7 - 1}{28}\right) = 15\) Ans."))


at(14)

q(87, "Statistics",
  p(r"The mean and variance of 7 observations are 8 and 16 respectively. If one observation 14 is omitted and a and b are respectively mean and variance of remaining 6 observation, then \(a + 3b - 5\) is equal to ________ ."),
  [],
  {"value": 37, "tolerance": 0},
  p(r"\(\sum_{i=1}^{7} x_i = 7 \times 8 = 56\)",
    r"\(\sum x_i^2 = 7(16 + 64) = 560\)",
    r"Where 14 is removed then",
    r"Now mean \(a \Rightarrow 6a = \sum_{i=1}^{7} x_i - 14\)",
    r"\(\Rightarrow 6a + 14 = 56\)",
    r"\(\Rightarrow a = 7\)",
    r"New variance \(b \Rightarrow 6b = \left(\sum_{i=1}^{7} x_i^2 - 196\right) - (7)^2 \cdot 6\)",
    r"\(\Rightarrow 6b = 560 - 196 - 294\)",
    r"\(\Rightarrow 6b = 560 - 490 = 70\)",
    r"\(\Rightarrow 3b = 35\)",
    r"Hence \(a + 3b - 5 = 7 + 35 - 5 = 37\)"))

q(88, "Three Dimensional Geometry",
  p(r"If \(\lambda_1 < \lambda_2\) are two values of \(\lambda\) such that the angle between the planes \(P_1 : \vec{r} \cdot \left(3\hat{i} - 5\hat{j} + \hat{k}\right) = 7\) and \(P_2 : \vec{r} \cdot \left(\lambda\hat{i} + \hat{j} - 3\hat{k}\right) = 9\) is \(\sin^{-1}\left(\frac{2\sqrt{6}}{5}\right)\), then the square of the length of perpendicular from the point \((38\lambda_1, 10\lambda_2, 2)\) to the plane \(P_1\) is _______ ."),
  [],
  {"value": 315, "tolerance": 0},
  p(r"\(\theta\) = angle between planes \(P_1\) & \(P_2\)",
    r"\(\sin\theta = \frac{2\sqrt{6}}{5}\), \(\cos\theta = \frac{1}{5}\)",
    r"\(\vec{n}_1 \cdot \vec{n}_2 = |\vec{n}_1||\vec{n}_2| \cos\theta\)",
    r"\(3\lambda - 5 - 3 = \sqrt{35}\sqrt{\lambda^2 + 10} \times \frac{1}{5}\)",
    r"\(19\lambda^2 - 120\lambda + 125 = 0\)",
    r"\(\lambda_1 = \frac{25}{19}, \lambda_2 = 5\)",
    r"\((38\lambda_1, 10\lambda_2, 2) = (50, 50, 2)\)",
    r"and \(P_1 : 3x - 5y + z = 7\)",
    r"\(d^2 = \left(\frac{3 \times 50 - 5 \times 50 + 2 - 7}{\sqrt{9 + 25 + 1}}\right)^2\)",
    r"\(= 315\)"))


at(15)

q(89, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z = 1 + i\) and \(z_1 = \frac{1 + i\bar{z}}{\bar{z}(1 - z) + \frac{1}{z}}\). Then \(\frac{12}{\pi}\arg(z_1)\) is equal to ______ ."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(z_1 = \frac{1 + i\bar{z}}{\bar{z}(1 - z) + \frac{1}{z}}\), \(z = 1 + i\)",
    r"\(= \frac{1 + i(1 - i)}{(1 - i)[1 - (1 + i)] + \frac{1}{1 + i}} = \frac{1 + i + 1}{-i - 1 + \frac{1 - i}{2}} = \frac{(i + 2)2}{-2 - 2i + 1 - i}\)",
    r"\(= \frac{2(i + 2)(1 - 3i)}{-(1 + 3i)(1 - 3i)}\)",
    r"\(= \frac{(i + 3 + 2 - 6i)}{-5}\)",
    r"\(= \frac{5 - 5i}{-5} = -1 + i\)",
    r"\(\arg(z_1) = \pi - \tan^{-1}\left|\frac{y}{x}\right|\)",
    r"\(= \pi - \tan^{-1}(1)\)",
    r"\(\pi - \frac{\pi}{4} = \frac{3\pi}{4}\)",
    r"\(\frac{12}{\pi}\arg(z_1) = \frac{12}{\pi} \times \frac{3\pi}{4} = 9\)"))

q(90, "Relations and Functions",
  p(r"Let \(f^1(x) = \frac{3x + 2}{2x + 3}\), \(x \in \mathbb{R} - \left\lbrace\frac{-3}{2}\right\rbrace\)",
    r"For \(n \ge 2\), define \(f^n(x) = f^1 \circ f^{n-1}(x)\).",
    r"If \(f^5(x) = \frac{ax + b}{bx + a}\), \(\gcd(a, b) = 1\), then \(a + b\) is equal to _____ ."),
  [],
  {"value": 3125, "tolerance": 0},
  p(r"\(f^1(x) = \frac{3x + 2}{2x + 3} = \frac{a_1 x + b_1}{b_1 x + a_1}\), \(a_1 + b_1 = 3 + 2 = 5\)",
    r"\(f^2(x) = f^1(f^1 x) = \frac{3\left(\frac{3x + 2}{2x + 3}\right) + 2}{2\left(\frac{3x + 2}{2x + 3}\right) + 3} = \frac{(3^2 + 2^2)x + 2 \cdot 3 \cdot 2}{(3^2 + 2^2) + 2 \cdot 3 \cdot 2x} = \frac{a_2 x + b_2}{b_2 x + a_2}\)",
    r"\(a_2 + b_2 = (3 + 2)^2 = 5^2\)",
    r"Similarly \(f^3(x) = \frac{a_3 x + b_3}{b_3 x + a_3} \Rightarrow a_3 + b_3 = (3 + 2)^3 = 5^3\)",
    r"\(f^5(x) = \frac{ax + b}{bx + a} \Rightarrow a + b = (3 + 2)^5 = 3125\)"))

paper.save()
