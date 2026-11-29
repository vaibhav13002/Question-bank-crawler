"""25 Jun 2022 Shift 2, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-25-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Motion in a Plane",
  p("Given below are two statements. One is labelled as Assertion A and the other is labelled as Reason R.",
    r"Assertion A: Two identical balls A and B thrown with same velocity 'u' at two different angles with horizontal attained the same range R. If A and B reached the maximum height \(h_1\) and \(h_2\) respectively, then \(R = 4\sqrt{h_1 h_2}\)",
    r"Reason R: Product of said heights. \(h_1 h_2 = \left(\frac{u^2\sin^2\theta}{2g}\right)\cdot\left(\frac{u^2\cos^2\theta}{2g}\right)\)",
    "Question: Choose the correct answer :"),
  opts(r"Both A and R are true and R is the correct explanation of A.",
       r"Both A and R are true but R is NOT the correct explanation of A.",
       r"A is true but R is false.",
       r"A is false but R is true."),
  ["A"],
  p(r"\(R_1 = \frac{u^2\sin 2\theta_1}{g} = R_2 = \frac{u^2\sin 2\theta_2}{g}\)",
    r"\(H_1 = \frac{u^2\sin^2\theta_1}{2g} = H_2 = \frac{u^2\cos^2\theta_1}{2g}\)",
    r"\(H_1H_2 = \frac{u^4\sin^2\theta\cos^2\theta}{2^2 g^2}\)"))

q(2, "Motion in a Straight Line",
  p(r"Two buses P and Q start from a point at the same time and move in a straight line and their positions are represented by \(X_P(t) = \alpha t + \beta t^2\) and \(X_Q(t) = ft - t^2\). At what time, both the buses have same velocity ?"),
  opts(r"\(\frac{\alpha - f}{1+\beta}\)", r"\(\frac{\alpha + f}{2(\beta - 1)}\)", r"\(\frac{\alpha + f}{2(1+\beta)}\)", r"\(\frac{f - \alpha}{2(1+\beta)}\)"),
  ["D"],
  p(r"\(V_P = \frac{dX_P}{dt} = \alpha + 2\beta t\)",
    r"\(V_Q = \frac{dX_Q}{dt} = f - 2t\)",
    r"so \(V_P = V_Q\)",
    r"\(\alpha + 2\beta t = f - 2t\)",
    r"\(t = \frac{f - \alpha}{2(1+\beta)}\)"))

at(3)

q(3, "Laws of Motion",
  p(r"A disc with a flat small bottom beaker placed on it at a distance R from its center is revolving about an axis passing through the center and perpendicular to its plane with an angular velocity \(\omega\). The coefficient of static friction between the bottom of the beaker and the surface of the disc is \(\mu\). The beaker will revolve with the disc if :"),
  opts(r"\(R \le \frac{\mu g}{2\omega^2}\)", r"\(R \le \frac{\mu g}{\omega^2}\)", r"\(R \ge \frac{\mu g}{2\omega^2}\)", r"\(R \ge \frac{\mu g}{\omega^2}\)"),
  ["B"],
  p("From FBD",
    img(3, 3, (235, 883, 550, 1072), "a disc rotating with angular velocity omega with the beaker as a small square at distance r from the centre; friction fr acts on the beaker towards the centre, the outward arrow is labelled m r omega squared, and N = mg acts out of the page"),
    "For circular motion",
    r"\(f = m\omega^2 r\)",
    r"\(\mu N \ge m\omega^2 r\)",
    r"\(\mu mg \ge m\omega^2 r\)",
    r"\(r \le \frac{\mu g}{\omega^2}\)"))

at(4)

q(4, "Thermal Properties of Matter",
  p(r"A solid metallic cube having total surface area 24 m<sup>2</sup> is uniformly heated. If its temperature is increased by 10&deg;C, calculate the increase in volume of the cube. (Given \(\alpha = 5.0\times10^{-4}\ ^\circ\mathrm{C}^{-1}\))."),
  opts(r"\(2.4\times10^6\) cm<sup>3</sup>", r"\(1.2\times10^5\) cm<sup>3</sup>", r"\(6.0\times10^4\) cm<sup>3</sup>", r"\(4.8\times10^5\) cm<sup>3</sup>"),
  ["B"],
  p(r"Given total surface area \(6l^2 = 24 \Rightarrow l = \sqrt{\frac{24}{6}} = 2\) m",
    r"\(\Delta V = V_0\gamma\Delta\theta = l^3(3\alpha)\Delta\theta = 3\times2^3\times5\times10^{-4}\times10 = 12\times10^{-2}\ \mathrm{m^3} = 1.2\times10^5\ \mathrm{cm^3}\)"))

q(5, "Thermal Properties of Matter",
  p(r"A copper block of mass 5.0 kg is heated to a temperature of 500&deg;C and is placed on a large ice block. What is the maximum amount of ice that can melt?",
    r"[Specific heat of copper : \(0.39\ \mathrm{J\,g^{-1}\,^\circ C^{-1}}\) and latent heat of fusion of water : \(335\ \mathrm{J\,g^{-1}}\)]"),
  opts("1.5 kg", "5.8 kg", "2.9 kg", "3.8 kg"),
  ["C"],
  p("Heat given by block = heat received by ice.",
    r"\(M S(T - 0) = M_{ice} L\)",
    r"\(\therefore M_{ice} = \frac{MST}{L} = \frac{5\times500\times0.39}{335} = 2.9\) kg"))

at(5)

q(6, "Kinetic Theory",
  p(r"The ratio of specific heats \(\left(\frac{C_P}{C_V}\right)\) in terms of degree of freedom (f) is given by :"),
  opts(r"\(\left(1+\frac{f}{3}\right)\)", r"\(\left(1+\frac{2}{f}\right)\)", r"\(\left(1+\frac{f}{2}\right)\)", r"\(\left(1+\frac{1}{f}\right)\)"),
  ["B"],
  None)

q(7, "Motion in a Plane",
  p(r"For a particle in uniform circular motion, the acceleration \(\vec{a}\) at any point \(P(R,\theta)\) on the circular path of radius R is (when \(\theta\) is measured from the positive x-axis and v is uniform speed) :"),
  opts(r"\(-\frac{v^2}{R}\sin\theta\,\hat{i} + \frac{v^2}{R}\cos\theta\,\hat{j}\)",
       r"\(-\frac{v^2}{R}\cos\theta\,\hat{i} + \frac{v^2}{R}\sin\theta\,\hat{j}\)",
       r"\(-\frac{v^2}{R}\cos\theta\,\hat{i} - \frac{v^2}{R}\sin\theta\,\hat{j}\)",
       r"\(-\frac{v^2}{R}\hat{i} + \frac{v^2}{R}\hat{j}\)"),
  ["C"],
  p(img(7, 5, (165, 1088, 585, 1312), "a circle of radius R with the particle at P at angle theta from the positive x-axis through the centre, the acceleration a drawn from P towards the centre, and i-hat and j-hat axes shown beside it"),
    r"\(a = \frac{v^2}{R}\)",
    r"\(\vec{a} = a\cos\theta(-\hat{i}) + a\sin\theta(-\hat{j})\)",
    r"\(= -\frac{v^2}{R}\cos\theta\,\hat{i} - \frac{v^2}{R}\sin\theta\,\hat{j}\)"))

at(6)

q(8, "Electrostatic Potential and Capacitance",
  p(r"Two metallic plates form a parallel plate capacitor. The distance between the plates is 'd'. A metal sheet of thickness \(\frac{d}{2}\) and of area equal to area of each plate is introduced between the plates. What will be the ratio of the new capacitance to the original capacitance of the capacitor?"),
  opts("2:1", "1:2", "1:4", "4:1"),
  ["A"],
  p("Initial",
    img(8, 6, (245, 700, 480, 855), "two parallel plates with the distance d between them marked by a double arrow"),
    r"\(C = \frac{\epsilon_0 A}{d}\)",
    "Final",
    img(8, 6, (245, 955, 485, 1120), "the same two plates with a metal sheet of thickness d/2 placed between them"),
    "Final",
    r"\(C' = \frac{\epsilon_0 A}{d - d/2} = \frac{2\epsilon_0 A}{d}\)",
    r"\(\frac{C'}{C} = 2\)"))

at(7)

q(9, "Current Electricity",
  p(r"Two cells of same emf but different internal resistances \(r_1\) and \(r_2\) are connected in series with a resistance R. The value of resistance R, for which the potential difference across second cell is zero, is :"),
  opts(r"\(r_2 - r_1\)", r"\(r_1 - r_2\)", r"\(r_1\)", r"\(r_2\)"),
  ["A"],
  p(img(9, 7, (185, 490, 585, 685), "a series circuit of resistance R, a cell of emf epsilon with internal resistance r1, and a second cell of emf epsilon with internal resistance r2"),
    r"\(i = \frac{2\epsilon}{r_1 + r_2 + R}\)",
    r"\(\Delta V_2 = \epsilon - ir_2 = 0\)",
    r"\(\epsilon = \frac{2\epsilon}{r + r_2 + R}\times r_2\)",
    r"\(R = r_2 - r_1\)"))

q(10, "Magnetism and Matter",
  p("Given below are two statements :",
    "Statement &ndash; I : Susceptibilities of paramagnetic and ferromagnetic substances increase with decrease in temperature.",
    "Statement &ndash; II : Diamagnetism is a result of orbital motions of electrons developing magnetic moments opposite to the applied magnetic field.",
    "Choose the correct answer from the options given below :-"),
  opts("Both Statement &ndash; I and Statement &ndash; II are true.",
       "Both Statement &ndash; I and Statement &ndash; II are false.",
       "Statement &ndash; I is true but Statement &ndash; II is false.",
       "Statement &ndash; I is false but Statement &ndash; II is true."),
  ["A"],
  None)

at(8)

q(11, "Moving Charges and Magnetism",
  p("A long solenoid carrying a current produces a magnetic field B along its axis. If the current is doubled and the number of turns per cm is halved, the new value of magnetic field will be equal to"),
  opts(r"\(B\)", r"\(2B\)", r"\(4B\)", r"\(\frac{B}{2}\)"),
  ["A"],
  p(r"\(B = \mu_0\left(\frac{N}{\ell}\right)I\) &hellip;&hellip;&hellip;(i)",
    r"\(N' = \frac{N}{2}\), \(I' = 2I\)",
    r"\(B' = \mu_0\left(\frac{N/2}{\ell}\right)2I\); \(B' = B\)."))

q(12, "Alternating Current",
  p(r"A sinusoidal voltage \(V(t) = 210\sin 3000t\) volt is applied to a series LCR circuit in which L = 10 mH, C = 25 \(\mu\)F and R = 100 \(\Omega\). The phase difference (\(\Phi\)) between the applied voltage and resultant current will be :"),
  opts(r"\(\tan^{-1}(0.17)\)", r"\(\tan^{-1}(9.46)\)", r"\(\tan^{-1}(0.30)\)", r"\(\tan^{-1}(13.33)\)"),
  ["A"],
  p(r"\(X_C = \frac{1}{\omega C} = \frac{1}{3000\times25\times10^{-6}} = \frac{40}{3}\ \Omega\)",
    r"\(X_L = \omega L = 3000\times10\times10^{-3} = 30\ \Omega\)",
    r"\(X = X_L - X_C = 30 - \frac{40}{3} = \frac{50}{3}\ \Omega\)",
    r"\(\tan\phi = \frac{X}{R} = \frac{50/3}{100} = \frac{1}{6}\)",
    r"\(\tan\phi = \frac{1}{6} = 0.17\)"))

at(9)

q(13, "Electromagnetic Waves",
  p(r"The electromagnetic waves travel in a medium at a speed of \(2.0\times10^8\) m/s. The relative permeability of the medium is 1.0. The relative permittivity of the medium will be :"),
  opts("2.25", "4.25", "6.25", "8.25"),
  ["A"],
  p(r"\(\frac{1}{\sqrt{\mu\epsilon}} = 2\times10^8 = \frac{1}{\sqrt{\mu_r\epsilon_r}\sqrt{\mu_0\epsilon_0}} = \frac{3\times10^8}{\sqrt{\epsilon_r}}\)",
    r"\(\epsilon_r = 9/4\)"))

q(14, "Wave Optics",
  p(r"The interference pattern is obtained with two coherent light sources of intensity ratio 4:1. And the ratio \(\frac{I_{max} + I_{min}}{I_{max} - I_{min}}\) is \(\frac{5}{x}\). Then, the value of x will be equal to :"),
  opts("3", "4", "2", "1"),
  ["B"],
  p(r"\(\frac{I_1}{I_2} = \frac{4}{1} \Rightarrow \frac{A_1}{A_2} = \frac{2}{1}\)",
    r"\(\frac{(A)_{max}}{(A)_{min}} = \frac{2+1}{2-1} = \frac{3}{1}\)",
    r"\(\frac{(I)_{max}}{(I)_{min}} = \left(\frac{3}{1}\right)^2 = \frac{9}{1}\)",
    r"\(\frac{(I)_{max} + (I)_{min}}{(I)_{max} - (I)_{min}} = \frac{9+1}{9-1} = \frac{10}{8} = \frac{5}{4}\)",
    "So, x = 4"))

at(10)

q(15, "Ray Optics and Optical Instruments",
  p("A light whose electric field vectors are completely removed by using a good polaroid, allowed to incident on the surface of the prism at Brewster's angle. Choose the most suitable option for the phenomenon related to the prism."),
  opts("Reflected and refracted rays will be perpendicular to each other.",
       "Wave will propagate along the surface of prism.",
       "No refraction, and there will be total reflection of light.",
       "No reflection, and there will be total transmission of light."),
  ["D"],
  None)

q(16, "Dual Nature of Radiation and Matter",
  p(r"A proton, a neutron, an electron and an \(\alpha\)-particle have same energy. If \(\lambda_p\), \(\lambda_n\), \(\lambda_e\) and \(\lambda_\alpha\) are the de Broglie's wavelengths of proton, neutron, electron and \(\alpha\) particle respectively, then choose the correct relation from the following :"),
  opts(r"\(\lambda_p = \lambda_n > \lambda_e > \lambda_\alpha\)", r"\(\lambda_\alpha \lt \lambda_n \lt \lambda_p \lt \lambda_e\)",
       r"\(\lambda_e \lt \lambda_p = \lambda_n > \lambda_\alpha\)", r"\(\lambda_e = \lambda_p = \lambda_n = \lambda_\alpha\)"),
  ["B"],
  p(r"\(\lambda = \frac{h}{\sqrt{2mE}}\)",
    r"\(\lambda \propto \frac{1}{\sqrt{m}}\)",
    r"Let mass of electron \(= m_e\)",
    "Let mass of Proton = m",
    "Let mass of Neutron = 2m",
    r"Let mass of \(\alpha\) particle = 4m",
    r"and \(m_e \lt m\)"),
  note="The working takes the neutron's mass as 2m against the proton's m, which is not true (they are nearly equal); the working also stops before stating the conclusion. The printed answer (B) is kept.")

at(11)

q(17, "Nuclei",
  p(r"Which of the following figure represents the variation of \(\ln\left(\frac{R}{R_0}\right)\) with \(\ln A\) (if R = radius of a nucleus and A = its mass number)"),
  [{"label": "A", "body": img(17, 11, (205, 230, 400, 385), r"graph of ln(R/R0) against ln A: a curve rising steeply from near the origin, concave upward")},
   {"label": "B", "body": img(17, 11, (205, 395, 400, 545), r"graph of ln(R/R0) against ln A: a straight line rising from near the origin")},
   {"label": "C", "body": img(17, 11, (205, 555, 400, 720), r"graph of ln(R/R0) against ln A: a curve rising steeply at first then flattening, concave downward")},
   {"label": "D", "body": img(17, 11, (205, 750, 425, 915), r"graph of ln(R/R0) against ln A: a curve starting high and falling, concave downward")}],
  ["B"],
  p(r"\(R = R_0A^{1/3}\)",
    r"\(\frac{R}{R_0} = A^{1/3} \Rightarrow \log\left(\frac{R}{R_0}\right) = \frac{1}{3}\log(A)\)",
    r"\(y = mx\)",
    r"slope \(= \frac{1}{3}\)"))

at(12)

q(18, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Identify the logic operation performed by the given circuit :",
    img(18, 12, (190, 160, 600, 285), "logic circuit: inputs A and B each go to a gate with an inverting bubble, and the outputs of these two gates feed a third gate with an inverting bubble that gives output Y")),
  opts("AND gate", "OR gate", "NOR gate", "NAND gate"),
  ["A"],
  p(img(18, 12, (175, 480, 580, 690), r"the same circuit redrawn: A and B each pass through a NOT gate to give A-bar and B-bar, which feed a final gate with an inverting bubble giving the output"),
    r"Output \(= \overline{\overline{A} + \overline{B}}\)",
    r"\(= \overline{\overline{A}}\cdot\overline{\overline{B}}\)",
    r"\(= A\cdot B\)"))

q(19, "Electromagnetic Waves",
  p("Match List I with List II",
    "List I: A. Facsimile; B. Guided media Channel; C. Frequency Modulation; D. Digital Signal",
    "List II: I. Static Document Image; II. Local Broadcast Radio; III. Rectangular wave; IV. Optical Fiber",
    "Choose the correct answer from the following options :"),
  opts("A-IV, B-III, C-II, D-I", "A-I, B-IV, C-II, D-III", "A-IV, B-II, C-III, D-I", "A-I, B-II, C-III, D-IV"),
  ["B"],
  None)

at(13)

q(20, "Moving Charges and Magnetism",
  p(r"If n represents the actual number of deflections in a converted galvanometer of resistance G and shunt resistance S. Then the total current I when its figure of merit is K will be :"),
  opts(r"\(\frac{KS}{(S+G)}\)", r"\(\frac{(G+S)}{nKS}\)", r"\(\frac{nKS}{(G+S)}\)", r"\(\frac{nK(G+S)}{S}\)"),
  ["D"],
  p(img(20, 13, (175, 560, 440, 660), "a galvanometer G of resistance R_G carrying current I_G in parallel with a shunt S carrying I minus I_G, between terminals A and B with total current I entering at A"),
    r"Given figure of merit \(K = \frac{I_g}{n}\)",
    r"\(I = \frac{I_g(R_g + s)}{s}\)",
    r"\(I = \frac{nk(G+s)}{s}\)"))

q(21, "Units and Measurement",
  p(r"For \(z = a^2x^3y^{\frac{1}{2}}\), where 'a' is a constant. If percentage error in measurement of 'x' and 'y' are 4% and 12%, respectively, then the percentage error for 'z' will be ______%."),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(R = a^2x^3y^{1/2}\)",
    r"\(\left|\frac{\Delta R}{R}\right|_{max}\times100 = 3\left(\frac{\Delta x}{x}\times100\right) + \frac{1}{2}\left(\frac{\Delta y}{y}\right)\times100\)",
    r"\(= 3.(4) + \frac{1}{2}\times(12)\)",
    r"\(= 12 + 6 = 18\%\)"))

q(22, "Laws of Motion",
  p("A curved in a level road has a radius 75 m. The maximum speed of a car turning this curved road can be 30 m/s without skidding. If radius of curved road is changed to 48 m and the coefficient of friction between the tyres and the road remains same, then maximum allowed speed would be ______ m/s."),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\(\tan\theta = \frac{v^2}{Rg}\), then \(v \propto \sqrt{r}\)",
    r"\(\frac{v_2}{v_1} = \frac{\sqrt{r_2}}{\sqrt{r_1}} = \sqrt{\frac{48}{75}}\)",
    r"\(v_2 = \frac{4}{5}\times30 = 24\) m/s"))

at(14)

q(23, "Laws of Motion",
  p(r"A block of mass 200 g is kept stationary on a smooth inclined plane by applying a minimum horizontal force \(F = \sqrt{x}\) N as shown in figure.",
    img(23, 14, (505, 430, 838, 705), "a 200 g block on a smooth plane inclined at 60 degrees to the horizontal, held by a horizontal force F pointing towards the incline"),
    "The value of x = ______."),
  [],
  {"value": 12, "tolerance": 0},
  p(img(23, 14, (175, 790, 450, 965), "free-body diagram of the block on the incline at 60 degrees: N perpendicular to the surface, mg downward, mg sin 60 down the slope, mg cos 60 into the surface, F horizontal and its component F cos 60 up the slope"),
    "A long surface",
    r"\(F\cos60^\circ = mg\sin60^\circ\)",
    r"\(F = mg\tan60^\circ\)",
    r"\(= 200\times10\times\sqrt{3}\times10^{-3} = 2\sqrt{3} = \sqrt{12}\) N"))

at(15)

q(24, "System of Particles and Rotational Motion",
  p(r"Moment of Inertia (M.I.) of four bodies having same mass 'M' and radius '2R' are as follows :",
    r"\(I_1\) = M.I. of solid sphere about its diameter",
    r"\(I_2\) = M.I. of solid cylinder about its axis",
    r"\(I_3\) = M.I. of solid circular disc about its diameter",
    r"\(I_4\) = M.I. of thin circular ring about its diameter",
    r"If \(2(I_2 + I_3) + I_4 = x\cdot I_1\) then the value of x will be ______."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(2(I_2 + I_3) + I_4 = x\cdot I_1\)",
    r"\(2\left[\frac{MR^2}{2} + \frac{MR^2}{4}\right] + \frac{MR^2}{2} = x\left[\frac{2}{5}MR^2\right]\)",
    r"\(2MR^2 = x\left[\frac{2}{5}MR^2\right]\)",
    r"\(x = 5\)"))

q(25, "Gravitation",
  p(r"Two satellites \(S_1\) and \(S_2\) are revolving in circular orbits around a planet with radius \(R_1 = 3200\) km and \(R_2 = 800\) km respectively. The ratio of speed of satellite \(S_1\) to the speed of satellite \(S_2\) in their respective orbits would be \(\frac{1}{x}\) where x ="),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(V \propto \frac{1}{\sqrt{R}}\)",
    r"\(\frac{V_1}{V_2} = \sqrt{\frac{R_2}{R_1}} = \sqrt{\frac{800}{3200}} = \frac{1}{2}\)"))

q(26, "Kinetic Theory",
  p(r"When a gas filled in a closed vessel is heated by raising the temperature by 1&deg;C, its pressure increases by 0.4%. The initial temperature of the gas is ______ K."),
  [],
  {"value": 250, "tolerance": 0},
  p(r"Given \(\Delta T = 1\), \(\Delta P = 0.4\%\)",
    r"\(P \propto T\)",
    r"\(\frac{\Delta P}{P} = \frac{\Delta T}{T}\)",
    r"\(0.4 = \frac{1\times100}{T}\)",
    r"\(T = 250\)"))

at(16)

q(27, "Electrostatic Potential and Capacitance",
  p(r"27 identical drops are charged at 22 V each. They combine to form a bigger drop. The potential of the bigger drop will be ______ V."),
  [],
  {"value": 198, "tolerance": 0},
  p(r"\(R = (27)^{1/3}r = 3r\)",
    r"\(V = \frac{KQ}{R} = \frac{K(27q)}{3r} = 9\times v = 9\times22 = 198\) Volt"))

q(28, "Current Electricity",
  p(r"The length of a given cylindrical wire is increased to double of its original length. The percentage increase in the resistance of the wire will be ______%."),
  [],
  {"value": 300, "tolerance": 0},
  p(r"A wire of resistance R and length \(\ell\) is stretched to length \(2\ell\), with resistance R'.",
    r"\(R' = n^2R\)",
    r"\(R' = 4R\)",
    r"% change \(= \left(\frac{R' - R}{R}\right)\times100 = \left(\frac{4R - R}{R}\right)\times100 = 300\%\)."))

q(29, "Alternating Current",
  p(r"In a series LCR circuit, the inductance, capacitance and resistance are L = 100 mH, C = 100 \(\mu\)F and R = 10 \(\Omega\) respectively. They are connected to an AC source of voltage 220 V and frequency of 50 Hz. The approximate value of current in the circuit will be ______ A.",
    img(29, 16, (180, 915, 580, 1100), "a series circuit of a 100 mH inductor, a 100 microfarad capacitor and a 10 ohm resistor connected to a 220 V, 50 Hz AC source")),
  [],
  {"value": 22, "tolerance": 0},
  p(r"\(X_C = \frac{1}{\omega C} = \frac{1}{2\pi\times50\times100\times10^{-6}} = \frac{100}{\pi} = 10\pi\ \Omega\)",
    r"\(X_L = \omega L = 2\pi\times50\times100\times10^{-3} = 10\pi\ \Omega\)",
    r"\(X = X_C - X_L = 10\pi - 10\pi = 0\)",
    r"Current \(= i = \frac{V}{Z} = \frac{V}{\sqrt{R^2 + X^2}} = \frac{220}{10} = 22\) A"))

at(17)

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In an experiment of CE configuration of n-p-n transistor, the transfer characteristics are observed as given in figure.",
    img(30, 17, (175, 171, 520, 515), "graph of collector current I_C in mA against base current I_B in microamperes: a straight line from the origin passing through the points (100, 5), (200, 10) and (300, 15), marked by dashed lines"),
    r"If the input resistance is 200 \(\Omega\) and output resistance is 60 \(\Omega\), the voltage gain in this experiment will be ______."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(\beta_{AC} = \frac{\Delta i_c}{\Delta i_B} = \frac{5\times10^{-3}}{100\times10^{-6}} = 50\)",
    r"\(A_v = \beta_{AC}\times\frac{R_{out}}{R_{in}} = (50)\left(\frac{60}{200}\right) = 15\)"))

paper.save()
