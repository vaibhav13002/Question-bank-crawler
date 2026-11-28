"""28 Jan 2025 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-28-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Relations and Functions",
  p(r"Let \(f: \mathbb{R} \to \mathbb{R}\) be a function defined by",
    r"\(f(x) = (2 + 3a)x^2 + \left(\frac{a+2}{a-1}\right)x + b,\ a \ne 1.\)",
    r"If \(f(x + y) = f(x) + f(y) + 1 - \frac{2}{7}xy\), then the value of \(28\sum_{i=1}^{5}|f(i)|\) is"),
  opts("735", "675", "545", "715"),
  ["B"],
  p(r"\(f(x) = (2 + 3a)x^2 + \left(\frac{a+2}{a-1}\right)x + b\) .... (i)",
    r"\(f(x + y) = f(x) + f(y) + 1 - \frac{2}{7}xy\) .... (ii)",
    r"comparing the value of \(f(x + y)\) from both the given equations",
    r"\(\Rightarrow (2 + 3a)(x^2 + 2xy + y^2) + \left(\frac{a+2}{a-1}\right)(x + y) + b = (2 + 3a)x^2 + \left(\frac{a+2}{a-1}\right)x + b + (2 + 3a)y^2 + \left(\frac{a+2}{a-1}\right)y + b + 1 - \frac{2}{7}xy\)",
    r"\(\Rightarrow (2 + 3a)(2xy) = b + 1 - \frac{2}{7}xy \Rightarrow b = -1,\ a = -\frac{5}{7}\)",
    r"putting the value of a & b in the first equation",
    r"\(f(x) = -\frac{x^2}{7} - \frac{3x}{4} - 1\) \(\quad x > 0 \Rightarrow f(x) \lt 0\)",
    r"\(|f(x)| = \frac{x^2}{7} + \frac{3x}{4} + 1\)",
    r"\(28\sum_{i=1}^{5}|f(i)| = \sum_{i=1}^{5}\left(4x^2 + 21x + 28\right) = 4 \times 55 + 21 \times 15 + 28 \times 5 = 675\)"))

q(2, "Inverse Trigonometric Functions",
  p(r"\(\cos\left(\sin^{-1}\frac{3}{5} + \sin^{-1}\frac{5}{13} + \sin^{-1}\frac{33}{65}\right)\) is equal to :"),
  opts("1", "0", r"\(\frac{32}{65}\)", r"\(\frac{33}{65}\)"),
  ["B"],
  p(r"\(\cos\left(\tan^{-1}\left(\frac{3}{4}\right) + \tan^{-1}\left(\frac{5}{12}\right) + \tan^{-1}\left(\frac{33}{56}\right)\right)\)",
    r"\(\cos\left(\tan^{-1}\left(\frac{\frac{3}{4} + \frac{5}{12}}{1 - \frac{3}{4} \times \frac{5}{12}}\right) + \tan^{-1}\left(\frac{33}{56}\right)\right)\)",
    r"\(\cos\left(\tan^{-1}\left(\frac{36 + 20}{48 - 15}\right) + \tan^{-1}\left(\frac{33}{56}\right)\right)\)",
    r"\(\cos\left(\tan^{-1}\left(\frac{56}{33}\right) + \tan^{-1}\left(\frac{33}{56}\right)\right)\)",
    r"\(\cos\left(\frac{\pi}{2}\right) = 0\)"))

at(3)

q(3, "Sequences and Series",
  p(r"Let \(\langle a_n \rangle\) be a sequence such that \(a_0 = 0\), \(a_1 = \frac{1}{2}\) and \(2a_{n+2} = 5a_{n+1} - 3a_n\), \(n = 0, 1, 2, 3, \ldots\) Then \(\sum_{k=1}^{100} a_k\) is equal to"),
  opts(r"\(3a_{99} + 100\)", r"\(3a_{100} - 100\)", r"\(3a_{99} - 100\)", r"\(3a_{100} + 100\)"),
  ["B"],
  p(r"\(2a_{n+2} = 5a_{n+1} - 3a_n\)",
    r"\(\Rightarrow 2t^2 - 5t + 3 = 0\)",
    r"\(\Rightarrow t = 1, \frac{3}{2}\)",
    r"\(\therefore a_n = A(1)^n + B\left(\frac{3}{2}\right)^n\)",
    r"\(a_0 = 0,\ a_1 = \frac{1}{2}\)",
    r"\(a_0 = A + B = 0\) .....(1)",
    r"\(a_1 = A + \frac{3B}{2} = \frac{1}{2}\) .... (2)",
    r"\(A = -1,\ B = 1\)",
    r"\(\therefore a_n = \left(\frac{3}{2}\right)^n - 1\) \(\quad \therefore a_{100} = \left(\frac{3}{2}\right)^{100} - 1\)",
    r"\(\sum_{n=1}^{100} a_n = \frac{\frac{3}{2}\left[\left(\frac{3}{2}\right)^{100} - 1\right]}{\frac{3}{2} - 1} - 100\)",
    r"\(= \frac{3}{2}\left[\left(\frac{3}{2}\right)^{100} - 1\right] - 100\)",
    r"\(= 3a_{100} - 100\)"),
  note="In the working the second-last line drops the factor 2 from dividing by 3/2 − 1 = 1/2; it should read 3[(3/2)^100 − 1] − 100. The final line and the answer are right.")

q(4, "Relations and Functions",
  p(r"The relation \(R = \left\lbrace (x, y) : x, y \in \mathbb{Z} \text{ and } x + y \text{ is even} \right\rbrace\) is"),
  opts("reflexive and symmetric but not transitive", "an equivalence relation",
       "reflexive and transitive but not symmetric", "symmetric and transitive but not reflexive"),
  ["B"],
  p(r"\(x + y = 2\lambda =\) even",
    r"Reflexive: \(x + x = 2x =\) even",
    r"Symmetric: If \(x + y = 2\lambda\), then \(y + x\) also \(2\lambda\) even.",
    r"Transitive: \(x + y = 2\lambda\), \(y + z = 2\mu\)",
    r"Then, \(x + z\): \(x + 2y + z = 2\lambda + 2\mu\)",
    r"\(x + z = 2\lambda + 2\mu - 2y = 2(\lambda + \mu - y) =\) even.",
    "It is also Transitive.",
    "Hence it is Equivalence."))

at(4)

q(5, "Three Dimensional Geometry",
  p(r"Let A(x, y, z) be a point in xy-plane, which is equidistant from three points (0, 3, 2), (2, 0, 3) and (0, 0, 1). Let B = (1, 4, −1) and C = (2, 0, −2). Then among the statements",
    r"(S1) : \(\Delta ABC\) is an isosceles right angled triangle, and (S2) : the area of \(\Delta ABC\) is \(\frac{9\sqrt{2}}{2}\),"),
  opts("both are true", "only (S1) is true", "only (S2) is true", "both are false"),
  ["B"],
  p("Let point A(x, y, 0),",
    "Let, D(0, 3, 2), E(2, 0, 3) and F(0, 0, 1).",
    "AD = AE = AF",
    r"\(x^2 + (y - 3)^2 + 4 = (x - 2)^2 + y^2 + 9 = x^2 + y^2 + 1\)",
    r"AD = AF: \(x^2 + (y - 3)^2 + 4 = x^2 + y^2 + 1 \Rightarrow y = 2\)",
    r"AE = AF: \((x - 2)^2 + y^2 + 9 = x^2 + y^2 + 1 \Rightarrow -4x + 13 = 1 \Rightarrow x = 3\)",
    "A(3, 2, 0)",
    r"AB = 3, BC = \(3\sqrt{2}\), AC = 3",
    r"\(\because AB^2 + AC^2 = BC^2\) and AB = AC",
    "therefore ABC is right angled isosceles triangle",
    r"Now area of triangle ABC is \(\frac{1}{2} \times 3 \times 3 = \frac{9}{2}\)"))

q(6, "Application of Derivatives",
  p("The sum of all local minimum values of the function",
    r"\[f(x) = \begin{cases} 1 - 2x, & x \lt -1 \\ \frac{1}{3}(7 + 2|x|), & -1 \le x \le 2 \\ \frac{11}{18}(x - 4)(x - 5), & x > 2 \end{cases}\]"),
  opts(r"\(\frac{157}{72}\)", r"\(\frac{167}{72}\)", r"\(\frac{131}{72}\)", r"\(\frac{171}{72}\)"),
  ["A"],
  p(img(6, 4, (200, 1018, 735, 1335), "graph of f with local minima 7/3 at x = 0 and −11/72 at x = 4.5"),
    r"Local minima \(= \frac{7}{3} - \frac{11}{72} = \frac{157}{72}\)"))

at(5)

q(7, "Integrals",
  p(r"If \(\int_{-\pi/2}^{\pi/2}\frac{96x^2\cos^2 x}{(1 + e^x)}dx = \pi(\alpha\pi^2 + \beta),\ \alpha, \beta \in \mathbb{Z}\), then \((\alpha + \beta)^2\) equals"),
  opts("64", "100", "196", "144"),
  ["B"],
  p(r"\(I = \int_{-\pi/2}^{\pi/2}\frac{96x^2\cos^2 x}{1 + e^x}dx\)",
    r"\(I = \int_{-\pi/2}^{\pi/2}\frac{(96x^2\cos^2 x)e^x}{1 + e^x}dx\) \(\quad \int_a^b f(x)dx = \int_a^b f(a + b - x)dx\)",
    r"\(2I = \int_{-\pi/2}^{\pi/2}(96x^2\cos^2 x)dx\)",
    r"\(I = \int_0^{\pi/2}96x^2\cos^2 x\,dx\)",
    r"\(I = 48\int_0^{\pi/2}x^2(1 + \cos 2x)dx\)",
    r"\(I = 48\left[\frac{x^3}{3}\right]_0^{\pi/2} + 48\int_0^{\pi/2}x^2\cos 2x\,dx\) (use integration by parts)",
    r"\(I = \pi[2\pi^2 - 12] = \pi(\alpha\pi^2 + \beta)\)",
    r"\(\therefore \alpha = 2,\ \beta = -12\)",
    r"\((\alpha + \beta)^2 = (2 - 12)^2 = 100\)"))

q(8, "Straight Lines",
  p(r"Let \({}^nC_{r-1} = 28\), \({}^nC_r = 56\) and \({}^nC_{r+1} = 70\). Let A(4cos t, 4sin t), B(2sin t, −2cos t) and C(3r − n, \(r^2 - n - 1\)) be the vertices of a triangle ABC, where t is a parameter. If \((3x - 1)^2 + (3y)^2 = \alpha\), is the locus of the centroid of triangle ABC, then \(\alpha\) equals"),
  opts("8", "20", "18", "6"),
  ["B"],
  p(r"\(\frac{{}^nC_r}{{}^nC_{r-1}} = \frac{56}{28} \Rightarrow \frac{n - r + 1}{r} = 2 \Rightarrow 3r = n + 1\) .... (1)",
    r"Now \(\frac{{}^nC_{r+1}}{{}^nC_r} = \frac{70}{56} \Rightarrow \frac{n - r}{r + 1} = \frac{70}{56} \Rightarrow 4n - 9r = 5\) ....(2)",
    "From (1) and (2) n = 8, r = 3",
    "Now A(4cos t, 4sin t) B(2sin t, −2cos t) C(1, 0)",
    "Let centroid (h, k)",
    r"\(h = \frac{4\cos t + 2\sin t + 1}{3},\ k = \frac{4\sin t - 2\cos t}{3}\)",
    r"Given locus of centroid \(= (3x - 1)^2 + (3y)^2 = \alpha\)",
    r"\(\therefore\) h, k satisfies the given equation",
    r"\(\left(\frac{3(4\cos t + 2\sin t + 1)}{3} - 1\right)^2 + \left(\frac{3(4\sin t - 2\cos t)}{3}\right)^2 = \alpha\)",
    r"\(= 16(\sin^2 t + \cos^2 t) + 4(\sin^2 t + \cos^2 t) = \alpha\)",
    r"\(\alpha = 20\)"))

at(6)

q(9, "Relations and Functions",
  p(r"If \(f(x) = \frac{2^x}{2^x + \sqrt{2}},\ x \in \mathbb{R}\), then \(\sum_{k=1}^{81} f\left(\frac{k}{82}\right)\) is equal to"),
  opts(r"\(81\sqrt{2}\)", "41", "82", r"\(\frac{81}{2}\)"),
  ["D"],
  p(r"\(f(x) + f(1 - x) = 1\)",
    r"\(\sum_{k=1}^{81} f\left(\frac{k}{82}\right) = f\left(\frac{1}{82}\right) + f\left(\frac{2}{82}\right) + \ldots + f\left(\frac{40}{82}\right) + f\left(\frac{41}{82}\right) + f\left(\frac{42}{82}\right) + \ldots + f\left(\frac{80}{82}\right) + f\left(\frac{81}{82}\right)\)",
    r"\(= 40 + f\left(\frac{1}{2}\right)\)",
    r"\(f\left(\frac{1}{2}\right) = \frac{\sqrt{2}}{\sqrt{2} + \sqrt{2}} = \frac{1}{2} \Rightarrow \sum_{k=1}^{81} f\left(\frac{k}{82}\right) = 40 + \frac{1}{2} = \frac{81}{2}\)"))

q(10, "Complex Numbers and Quadratic Equations",
  p(r"Let O be the origin, the point A be \(z_1 = \sqrt{3} + 2\sqrt{2}i\), the point \(B(z_2)\) be such that \(\sqrt{3}|z_2| = |z_1|\) and \(\arg(z_2) = \arg(z_1) + \frac{\pi}{6}\). Then"),
  opts(r"area of triangle ABO is \(\frac{11}{4}\)", "ABO is a scalene triangle",
       "ABO is an obtuse angled isosceles triangle", r"area of triangle ABO is \(\frac{11}{\sqrt{3}}\)"),
  ["C"],
  p(r"\(z_1 = \sqrt{3} + 2\sqrt{2}i\)",
    r"\(\sqrt{3}|z_2| = |z_1| \Rightarrow \left|\frac{z_2}{z_1}\right| = \frac{1}{\sqrt{3}}\)",
    r"Also \(\arg(z_2) = \arg(z_1) + \pi/6\)",
    r"\(\arg\left(\frac{z_2}{z_1}\right) = \frac{\pi}{6}\)",
    r"\(\therefore z_2 = \frac{|z_2|}{|z_1|}z_1 e^{i(\pi/6)}\)",
    r"\(z_2 = \frac{(\sqrt{3} + 2\sqrt{2}i)(\sqrt{3} + i)}{2\sqrt{3}}\)",
    r"\(z_2 = \frac{(3 - 2\sqrt{2}) + i(2\sqrt{6} + \sqrt{3})}{2\sqrt{3}}\)",
    r"\(z_1 - z_2 = \frac{(3 + 2\sqrt{2}) + i(2\sqrt{6} - \sqrt{3})}{2\sqrt{3}}\)",
    r"\(|z_1 - z_2| = |z_2|\)",
    r"\(\therefore \Delta ABO =\) Isosceles triangle and angles are \(\frac{\pi}{6}, \frac{\pi}{6}, \frac{2\pi}{3}\)",
    r"\(\therefore\) obtuse angle triangle"))

at(7)

q(11, "Permutations and Combinations",
  p("The number of different 5 digit numbers greater than 50000 that can be formed using the digits 0, 1, 2, 3, 4, 5, 6, 7 such that the sum of their first and last digits should not be more than 8, is"),
  opts("5719", "5720", "4608", "4607"),
  ["D"],
  p("Case-1 when 5 is at 10 thousand place: last digit from (0, 1, 2, 3)",
    "1 × 8 × 8 × 8 × 4 ways",
    r"Total ways \(= 8^3 \times 4\) but in this case when except at 10 thousand place 0 is selected at all other places then the number formed will be 50000 so we need to subtract this number from total numbers.",
    r"\(\therefore\) Total number \(= 8^3 \times 4 - 1\)",
    "Case-2 when 6 is at 10 thousand place: last digit from (0, 1, 2)",
    "1 × 8 × 8 × 8 × 3 ways",
    r"Total numbers \(= 8^3 \times 3\)",
    "Case-3 when 7 is at 10 thousand place: last digit from (0, 1)",
    "1 × 8 × 8 × 8 × 2 ways",
    r"Total numbers \(= 8^3 \times 2\)",
    r"Total numbers formed will be \(= 8^3(4 + 3 + 2) - 1 = 4607\)"))

q(12, "Probability",
  p("Three defective oranges are accidently mixed with seven good ones and on looking at them, it is not possible to differentiate between them. Two oranges are drawn at random from the lot. If x denote the number of defective oranges, then the variance of x is"),
  opts(r"\(14/25\)", r"\(26/75\)", r"\(28/75\)", r"\(18/25\)"),
  ["C"],
  p(r"Variance in probability \(= \sum X^2P(X) - \left(\sum XP(X)\right)^2\)",
    r"<table><tr><td>X</td><td>0</td><td>1</td><td>2</td></tr>"
    r"<tr><td>P(X)</td><td>\(\frac{{}^7C_2}{{}^{10}C_2}\)</td><td>\(\frac{{}^7C_1\,{}^3C_1}{{}^{10}C_2}\)</td><td>\(\frac{{}^3C_2}{{}^{10}C_2}\)</td></tr></table>",
    r"Variance \(= 0^2\left(\frac{{}^7C_2}{{}^{10}C_2}\right) + 1^2\left(\frac{{}^7C_1\,{}^3C_1}{{}^{10}C_2}\right) + 2^2\left(\frac{{}^3C_2}{{}^{10}C_2}\right) - \left(0\frac{{}^7C_2}{{}^{10}C_2} + 1\frac{{}^7C_1\,{}^3C_1}{{}^{10}C_2} + 2\frac{{}^3C_2}{{}^{10}C_2}\right)^2\)",
    r"\(= \frac{11}{15} - \left(\frac{7}{15} + \frac{2}{15}\right)^2 = \frac{28}{75}\)"))

q(13, "Sequences and Series",
  p(r"Let \(T_r\) be the \(r^{th}\) term of an A.P. If for some m, \(T_m = \frac{1}{25}\), \(T_{25} = \frac{1}{20}\), and \(20\sum_{r=1}^{25}T_r = 13\), then \(5m\sum_{r=m}^{2m}T_r\) is equal to"),
  opts("112", "126", "142", "98"),
  ["B"],
  p(r"\(T_r = a + (r - 1)d\)",
    r"\(T_m = a + (m - 1)d = \frac{1}{25}\)",
    r"\(T_{25} = \frac{1}{20}\)",
    r"\(a + 24d = \frac{1}{20}\)",
    r"\(20\sum_{r=1}^{25}T_r = 13\)",
    r"\(20 \times \frac{25}{2}[2a + 24d] = 13\)",
    r"\(250a + \frac{25}{2} = 13\)",
    r"\(a = \frac{1}{500}\)",
    r"\(\frac{1}{500} + 24d = \frac{1}{20}\)",
    r"\(24d = \frac{1}{20} - \frac{1}{500}\)",
    r"\(d = \frac{1}{500}\)",
    "So, a = d",
    r"\(T_m = a + (m - 1)d = \frac{1}{25}\)",
    r"\(a[1 + m - 1] = \frac{1}{25}\)",
    r"\(m = \frac{1}{25a} = 20\)",
    r"\(5m\sum_{r=m}^{2m}T_r = 5m\left[\frac{(m + 1)}{2}\left\lbrace 2T_m + md \right\rbrace\right]\)",
    r"\(= 5m\frac{(m + 1)}{2}\left[\frac{2}{25} + md\right]\)",
    r"\(= 5m\frac{(m + 1)}{2}\left[\frac{2}{25} + \frac{1}{25a}a\right]\)",
    r"\(= 5m\frac{(m + 1)}{2}\left[\frac{3}{25}\right] = 126.\)"))

at(8)

q(14, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(\left\lbrace (x, y) : 0 \le y \le 2|x| + 1,\ 0 \le y \le x^2 + 1,\ |x| \le 3 \right\rbrace\) is"),
  opts(r"\(\frac{64}{3}\)", r"\(\frac{17}{3}\)", r"\(\frac{32}{3}\)", r"\(\frac{80}{3}\)"),
  ["A"],
  p(img(14, 9, (170, 118, 550, 465), "region under y = x² + 1 for |x| ≤ 2 and under y = 2|x| + 1 for 2 ≤ |x| ≤ 3, shaded"),
    r"\(x^2 + 1 = 2|x| + 1 \Rightarrow x^2 = 2|x| \Rightarrow x = 0, \pm 2\)",
    "area of shaded region",
    r"\(2\left(\int_0^2(x^2 + 1)dx + \int_2^3(2x + 1)dx\right)\)",
    r"\(\left(\left(\frac{8}{3} + 2\right) + \left[x^2 + x\right]_2^3\right) = \frac{14}{3} + 12 - 6\)",
    r"\(\frac{32}{3} \times 2 = \frac{64}{3}\)"))

at(9)

q(15, "Differential Equations",
  p(r"Let for some function \(y = f(x)\), \(\int_0^x t f(t)dt = x^2 f(x),\ x > 0\) and \(f(2) = 3\). Then \(f(6)\) is equal to"),
  opts("1", "6", "3", "2"),
  ["A"],
  p(r"\(\int_0^x t\,f(t)\,dt = x^2 f(x)\)",
    "Differentiating both sides,",
    r"\(x f(x) = x^2 f'(x) + f(x) \cdot 2x\)",
    r"\(-\frac{1}{x} = \frac{f'(x)}{f(x)}\ (x \ne 0)\)",
    r"\(\log f(x) = -\log x + C\) (integrating both sides)",
    r"As \(f(2) = 3\), \(\log f(2) = -\log(2) + C\)",
    r"\(\log 3 = -\log(2) + C\)",
    r"\(\Rightarrow C = \log(6)\)",
    r"Thus, \(\log f(x) = -\log x + \log 6\)",
    r"\(\log f(6) = -\log 6 + \log 6 = 0\) (Putting x = 6)",
    r"\(\log f(6) = \log(1)\)",
    r"\(\Rightarrow f(6) = 1\)"))

at(10)

q(16, "Conic Sections",
  p(r"Let the equation of the circle, which touches x-axis at the point (a, 0), a > 0 and cuts off an intercept of length b on y-axis be \(x^2 + y^2 - \alpha x + \beta y + \gamma = 0\). If the circle lies below x-axis, then the ordered pair \((2a, b^2)\) is equal to"),
  opts(r"\((\gamma, \beta^2 + 4\alpha)\)", r"\((\alpha, \beta^2 - 4\gamma)\)", r"\((\gamma, \beta^2 - 4\alpha)\)", r"\((\alpha, \beta^2 + 4\gamma)\)"),
  ["B"],
  p(img(16, 10, (170, 250, 440, 440), "circle below the x-axis touching it at (a, 0)"),
    r"\(a = \frac{\alpha}{2}\)",
    r"\(2a = \alpha\) ..(1)",
    "Y intercepts is b",
    r"\(2\sqrt{\frac{\beta^2}{4} - \gamma} = b\)",
    r"\(\beta^2 - 4\gamma = b^2\)",
    r"So \((2a, b^2) = (\alpha, \beta^2 - 4\gamma)\)"))

q(17, "Three Dimensional Geometry",
  p(r"If the image of the point (4, 4, 3) in the line \(\frac{x - 1}{2} = \frac{y - 2}{1} = \frac{z - 1}{3}\) is \((\alpha, \beta, \gamma)\), then \(\alpha + \beta + \gamma\) is equal to"),
  opts("12", "9", "7", "8"),
  ["B"],
  p(img(17, 10, (170, 785, 460, 1055), "P(4, 4, 3), its foot R(2λ + 1, λ + 2, 3λ + 1) on line L and image Q(α, β, γ)"),
    r"Let \(\frac{x - 1}{2} = \frac{y - 2}{1} = \frac{z - 1}{3} = \lambda\)",
    r"Direction ratio of PR : \((2\lambda - 3, \lambda - 2, 3\lambda - 2)\)",
    "Direction ratio of L : (2, 1, 3)",
    r"\(PR \perp L\)",
    r"therefore \(2(2\lambda - 3) + 1(\lambda - 2) + 3(3\lambda - 2) = 0 \Rightarrow \lambda = 1\)",
    "R(3, 3, 4)",
    "Now R is mid point of PQ.",
    r"therefore \(\left(\frac{4 + \alpha}{2}, \frac{4 + \beta}{2}, \frac{3 + \gamma}{2}\right) \equiv (3, 3, 4)\)",
    r"\(\alpha = 2, \beta = 2, \gamma = 5\)",
    r"\(\alpha + \beta + \gamma = 9\)"))

at(11)

q(18, "Probability",
  p(r"Two number \(k_1\) and \(k_2\) are randomly chosen from the set of natural numbers. Then the probability that the value of \(i^{k_1} + i^{k_2}\), \((i = \sqrt{-1})\) is non-zero, equals"),
  opts(r"\(\frac{2}{3}\)", r"\(\frac{3}{4}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{2}\)"),
  ["B"],
  p(r"\(i^{4\lambda} = 1\)", r"\(i^{4\lambda+1} = i\)", r"\(i^{4\lambda+2} = -1\)", r"\(i^{4\lambda+3} = -i\)",
    "Now favourable cases",
    r"= Total cases – cases when \(i^{k_1} + i^{k_2}\) is equal to zero",
    r"\(\therefore i^{k_1} + i^{k_2} = 0\)",
    r"Where \(k_1 = 4\lambda\), \(k_2 = 4\lambda + 2\): 2 cases",
    r"\(k_1 = 4\lambda + 1\), \(k_2 = 4\lambda + 3\): 2 cases",
    "4 cases",
    r"Now total cases \(= 4^2\)",
    r"\(\therefore\) required probability \(= \frac{4^2 - 4}{4^2} = \frac{3}{4}\)"))

q(19, "Complex Numbers and Quadratic Equations",
  p(r"The sum of the squares of all the roots of the equation \(x^2 + |2x - 3| - 4 = 0\), is"),
  opts(r"\(6(3 - \sqrt{2})\)", r"\(3(2 - \sqrt{2})\)", r"\(3(3 - \sqrt{2})\)", r"\(6(2 - \sqrt{2})\)"),
  ["D"],
  p(r"\(x^2 + 2x - 3 - 4 = 0\); \(x \ge \frac{3}{2}\)",
    r"\(x^2 + 2x - 7 = 0\)",
    r"\(x = \frac{-2 \pm \sqrt{4 + 28}}{2} = -1 \pm 2\sqrt{2}\)",
    r"\(x = 2\sqrt{2} - 1\) given \(x \ge \frac{3}{2}\)",
    r"\(x^2 + 3 - 2x - 4 = 0\); \(x \le \frac{3}{2}\)",
    r"\(x = \frac{2 \pm 2\sqrt{2}}{2}\)",
    r"\(\Rightarrow x = 1 - \sqrt{2}\)",
    "then sum of square of roots",
    r"\(\left(2\sqrt{2} - 1\right)^2 + \left(1 - \sqrt{2}\right)^2\)",
    r"\(= 8 + 1 - 4\sqrt{2} + 1 + 2 - 2\sqrt{2}\)",
    r"\(= 12 - 6\sqrt{2} = 6(2 - \sqrt{2})\)"))

at(12)

q(20, "Conic Sections",
  p(r"Let ABCD be a trapezium whose vertices lie on the parabola \(y^2 = 4x\). Let the sides AD and BC of the trapezium be parallel to y-axis. If the diagonal AC is of length \(\frac{25}{4}\) and it passes through the point (1, 0), then the area of ABCD is"),
  opts(r"\(\frac{125}{8}\)", r"\(\frac{25}{2}\)", r"\(\frac{75}{8}\)", r"\(\frac{75}{4}\)"),
  ["D"],
  p(img(20, 12, (170, 340, 480, 660), "trapezium ABCD on y² = 4x with focal chord AC through (1, 0), C(at², 2at), A(a/t², −2a/t), E(1/4, 0), F(4, 0)"),
    r"Length of focal chord \(= a\left(t + \frac{1}{t}\right)^2 = \frac{25}{4}\)",
    "a = 1",
    r"\(\left(t + \frac{1}{t}\right) = \pm\frac{5}{2}\)",
    r"\(t = 2, \frac{-1}{2}\)",
    r"\(A \equiv \left(\frac{1}{4}, -1\right)\), \(B \equiv (4, -4)\), \(C \equiv (4, 4)\), \(D \equiv \left(\frac{1}{4}, 1\right)\)",
    r"AD = 2 & BC = 8, EF \(= \frac{15}{4}\)",
    "Area of trapezium",
    r"\(= \frac{1}{2}(\text{sum of parallel sides}) \times \text{height}\)",
    r"\(= \frac{1}{2}(AD + BC) \times EF = \frac{1}{2}(10)\left(\frac{15}{4}\right) = \frac{75}{4}\)"))

q(21, "Matrices",
  p(r"Let M denote the set of all real matrices of order \(3 \times 3\) and let \(S = \left\lbrace -3, -2, -1, 1, 2 \right\rbrace\). Let",
    r"\(S_1 = \left\lbrace A = [a_{ij}] \in M : A = A^T \text{ and } a_{ij} \in S,\ \forall\, i, j \right\rbrace\)",
    r"\(S_2 = \left\lbrace A = [a_{ij}] \in M : A = -A^T \text{ and } a_{ij} \in S,\ \forall\, i, j \right\rbrace\)",
    r"\(S_3 = \left\lbrace A = [a_{ij}] \in M : a_{11} + a_{22} + a_{33} = 0 \text{ and } a_{ij} \in S,\ \forall\, i, j \right\rbrace\)",
    r"If \(n(S_1 \cup S_2 \cup S_3) = 125\alpha\), then \(\alpha\) equals ______"),
  [], {"value": 1613, "tolerance": 0},
  p(r"\(S = \left\lbrace -3, -2, -1, 1, 2 \right\rbrace\)",
    r"\(S_1 =\) symmetric matrices",
    r"\(S_1 = \begin{bmatrix} a & d & e \\ d & b & f \\ e & f & c \end{bmatrix}\)",
    r"\(n(S_1) = 5^6 \times 1 \times 1 \times 1 = 5^6\)",
    r"\(S_2 =\) skew symmetric matrix",
    r"\(n(S_2) = 0 \quad \because 0 \notin S\)",
    r"\(S_3 = a + b + c = 0\)",
    r"Case-1: \(a, b, c \in \left\lbrace -3, 2, 1 \right\rbrace\). Number of matrices \(\Rightarrow 5^6 \times 3!\)",
    r"Case-2: \(a, b, c \in \left\lbrace -2, 1, 1 \right\rbrace\). Number of matrices \(\Rightarrow 5^6 \times \frac{3!}{2} = 5^6 \times 3\)",
    r"Case-3: \(a, b, c \in \left\lbrace 2, -1, -1 \right\rbrace\). Number of matrices \(\Rightarrow 5^6 \times \frac{3!}{2} = 5^6 \times 3\)",
    r"Now \(n(S_1 \cap S_3) = 5^3 \times 3! + 5^3 \times \frac{3!}{2} + 5^3 \times \frac{3!}{2} = 5^3(12)\)",
    r"\(n(S_1 \cup S_2 \cup S_3) = 5^6 + 5^6 \times 6 + 5^6 \times 3 + 5^6 \times 3 - 5^3 \times 6 - 5^3 \times 3 - 5^3 \times 3\)",
    r"\(= 5^3[5^3 \times 13 - 12]\)",
    r"\(= 5^3[1613] = 5^3(\alpha) \Rightarrow \alpha = 1613\)"))

at(13)

q(22, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + \hat{j} + \hat{k}\), \(\vec{b} = 2\hat{i} + 2\hat{j} + \hat{k}\) and \(\vec{d} = \vec{a} \times \vec{b}\). If \(\vec{c}\) is a vector such that \(\vec{a} \cdot \vec{c} = |\vec{c}|\), \(|\vec{c} - 2\vec{a}|^2 = 8\) and the angle between \(\vec{d}\) and \(\vec{c}\) is \(\frac{\pi}{4}\), then \(|10 - 3\vec{b} \cdot \vec{c}| + |\vec{d} \times \vec{c}|^2\) is equal to ______"),
  [], {"value": 6, "tolerance": 0},
  p(r"\(\vec{d} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 1 \\ 2 & 2 & 1 \end{vmatrix} = -\hat{i} + \hat{j}\)",
    r"\(|\vec{a}| = \sqrt{3}\)",
    r"\(|\vec{b}| = 3\)",
    r"Let \(\vec{c} = x\hat{i} + y\hat{j} + z\hat{k}\)",
    r"Now \(\Rightarrow \vec{a} \cdot \vec{c} = |\vec{c}|\)",
    r"\(\Rightarrow |\vec{a}||\vec{c}|\cos\theta = |\vec{c}|\)",
    r"\(|\vec{c}|(|\vec{a}|\cos\theta - 1) = 0\)",
    r"\(\cos\theta = \frac{1}{|\vec{a}|} = \frac{1}{\sqrt{3}}\)",
    r"\(|\vec{c} - 2\vec{a}|^2 = 8\)",
    r"\(|\vec{c}|^2 + 4|\vec{a}|^2 - 4|\vec{a}||\vec{c}|\cos\theta = 8\)",
    r"\(|\vec{c}|^2 - 4|\vec{c}| + 4 = 0\)",
    r"\((|\vec{c}| - 2)^2 = 0\)",
    r"\(|\vec{c}| = 2\)",
    r"Now \(\vec{a} \cdot \vec{c} = |\vec{c}|\)",
    r"\(\Rightarrow (\hat{i} + \hat{j} + \hat{k}) \cdot (x\hat{i} + y\hat{j} + z\hat{k}) = 2\)",
    r"\(\Rightarrow x + y + z = 2\) .... (i)",
    r"\(\therefore \vec{d} \cdot \vec{c} = |\vec{d}||\vec{c}|\cos\frac{\pi}{4}\)",
    r"\((-\hat{i} + \hat{j}) \cdot (x\hat{i} + y\hat{j} + z\hat{k}) = \sqrt{2} \times 2 \times \frac{1}{\sqrt{2}}\)",
    r"\(x - y = -2\) ..... (ii)",
    r"from (i) + (ii) \(x + z = 0\)",
    r"\(\therefore y = 2\)",
    r"\(x = z = 0\)",
    r"\(\therefore \vec{c} = 2\hat{j}\)",
    r"\(\therefore |10 - 3\vec{b} \cdot \vec{c}| + |\vec{d} \times \vec{c}|^2 = |10 - 3(2\hat{i} + 2\hat{j} + \hat{k}) \cdot (2\hat{j})| + \left||\vec{d}||\vec{c}|\sin\frac{\pi}{4}\right|^2 = 2 + 4 = 6\)"),
  note="The working's step 'from (i) + (ii) x + z = 0' does not follow; with |c| = 2 the conditions give c = 2ĵ or c = (−2/3, 4/3, 4/3). Both give |10 − 3b·c| = 2, so the answer 6 is unaffected.")

at(14)

q(23, "Continuity and Differentiability",
  p(r"Let \[f(x) = \begin{cases} 3x, & x \lt 0 \\ \min\left\lbrace 1 + x + [x],\ x + 2[x] \right\rbrace, & 0 \le x \le 2 \\ 5, & x > 2 \end{cases}\]",
    r"Where [.] denotes greatest integer function. If \(\alpha\) and \(\beta\) are the number of points, where f is not continuous and is not differentiable, respectively, then \(\alpha + \beta\) equals"),
  [], {"value": 5, "tolerance": 0},
  p(r"\[f(x) = \begin{cases} 3x, & x \lt 0 \\ \min\left\lbrace 1 + x,\ x \right\rbrace, & 0 \le x \lt 1 \\ \min\left\lbrace 2 + x,\ 2 + x \right\rbrace, & 1 \le x \le 2 \\ 5, & x > 2 \end{cases}\]",
    img(23, 14, (170, 985, 735, 1298), "graph of f: y = 3x for x < 0, y = x on [0, 1), y = x + 2 on [1, 2], y = 5 for x > 2"),
    r"\(\therefore\) points of discontinuity \(= \alpha = 2\)",
    r"\(\therefore\) points of non-differentiability \(= \beta = 3\)",
    r"\(\therefore \alpha + \beta = 5\)"))

at(15)

q(24, "Binomial Theorem",
  p(r"If \(\alpha = 1 + \sum_{r=1}^{6}(-3)^{r-1}\,{}^{12}C_{2r-1}\) then the distance of the point \((12, \sqrt{3})\) from the line \(\alpha x - \sqrt{3}y + 1 = 0\) is"),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\alpha = 1 + \sum_{r=1}^{6}(-3)^{r-1} \cdot {}^{12}C_{2r-1}\)",
    r"\(= 1 + \sum_{r=1}^{6}\left[(\sqrt{3}i)^2\right]^{r-1} \cdot {}^{12}C_{2r-1}\)",
    r"\(= 1 + \frac{1}{\sqrt{3}i}\sum_{r=1}^{6}(\sqrt{3}i)^{2r-1} \cdot {}^{12}C_{2r-1}\)",
    r"Let \(\sqrt{3}i = x\)",
    r"\(\alpha = 1 + \frac{1}{\sqrt{3}i}\sum_{r=1}^{6}{}^{12}C_{2r-1} \cdot x^{2r-1}\)",
    r"\(\alpha = 1 + \frac{1}{\sqrt{3}i}\left[{}^{12}C_1x^1 + {}^{12}C_3x^3 + \ldots + {}^{12}C_{11}x^{11}\right]\)",
    r"\(\Rightarrow \alpha = 1 + \frac{1}{\sqrt{3}i}\left[\frac{(1 + x)^{12} - (1 - x)^{12}}{2}\right]\)",
    r"\(\alpha = 1 + \frac{1}{\sqrt{3}i}\left[\frac{(1 + \sqrt{3}i)^{12} - (1 - \sqrt{3}i)^{12}}{2}\right]\)",
    r"\(\omega = \frac{-1 + \sqrt{3}i}{2} \Rightarrow -2\omega = 1 - \sqrt{3}i\)",
    r"\(\omega^2 = \frac{-1 - \sqrt{3}i}{2} \Rightarrow -2\omega^2 = 1 + \sqrt{3}i\)",
    r"\(\alpha = 1 + \frac{1}{\sqrt{3}i}\left(\frac{(-2\omega^2)^{12} - (-2\omega)^{12}}{2}\right)\)",
    r"\(\alpha = 1 + \frac{2^{11}}{\sqrt{3}i}\left(\omega^{24} - \omega^{12}\right)\)",
    r"\(\alpha = 1 + \frac{2^{11}}{\sqrt{3}i}(1 - 1)\)",
    r"\(\alpha = 1\)",
    r"\(\therefore\) given equation of line is \(\alpha x - \sqrt{3}y + 1 = 0\)",
    r"\(\Rightarrow x - \sqrt{3}y + 1 = 0\)",
    r"Distance of point \((12, \sqrt{3})\) from \(x - \sqrt{3}y + 1 = 0\)",
    r"\(= \frac{12 - \sqrt{3}(\sqrt{3}) + 1}{\sqrt{(1)^2 + (\sqrt{3})^2}} = 5\)"))

at(16)

q(25, "Conic Sections",
  p(r"Let \(E_1 : \frac{x^2}{9} + \frac{y^2}{4} = 1\) be an ellipse. Ellipses \(E_i\)'s are constructed such that their centres and eccentricities are same as that of \(E_1\), and the length of minor axis of \(E_i\) is the length of major axis of \(E_{i+1}\) \((i \ge 1)\). If \(A_i\) is the area of the ellipse \(E_i\), then \(\frac{5}{\pi}\left(\sum_{i=1}^{\infty}A_i\right)\), is equal to ______"),
  [], {"value": 54, "tolerance": 0},
  p(r"\(E_1 = \frac{x^2}{9} + \frac{y^2}{4} = 1\)",
    r"\(e = \sqrt{1 - \frac{4}{9}} = \frac{\sqrt{5}}{3}\)",
    r"\(E_2 = \frac{x^2}{a^2} + \frac{y^2}{4} = 1\)",
    r"\(e = \frac{\sqrt{5}}{3} = \sqrt{1 - \frac{a^2}{4}}\)",
    r"\(a^2 = \frac{16}{9}\)",
    r"\(E_2 = \frac{x^2}{16/9} + \frac{y^2}{4} = 1\)",
    r"\(E_3 = \frac{x^2}{16/9} + \frac{y^2}{b^2} = 1\)",
    r"\(e = \frac{\sqrt{5}}{3} = \sqrt{1 - \frac{b^2}{16/9}} \Rightarrow b^2 = \frac{64}{81}\)",
    r"\(E_3 = \frac{x^2}{16/9} + \frac{y^2}{64/81} = 1\)",
    r"\(A_1 = \pi \times 3 \times 2 = 6\pi\)",
    r"\(A_2 = \pi \times \frac{4}{3} \times 2 = \frac{8\pi}{3}\)",
    r"\(A_3 = \pi \times \frac{4}{3} \times \frac{8}{9} = \frac{32}{27}\pi\)",
    r"\(\sum_{i=1}^{\infty}A_i = 6\pi + \frac{8\pi}{3} + \frac{32}{27}\pi + \ldots \infty\)",
    r"\(= \frac{6\pi}{1 - 4/9} = \frac{54\pi}{5}\)",
    "Now",
    r"\(\frac{5}{\pi}\sum_{i=1}^{\infty}A_i = \frac{5}{\pi} \times \frac{54\pi}{5} = 54\)"))


paper.save()
