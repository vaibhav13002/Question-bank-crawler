"""25 Jun 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-25-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"If \(Z = \frac{A^2B^3}{C^4}\), then the relative error in Z will be :"),
  opts(r"\(\frac{\Delta A}{A} + \frac{\Delta B}{B} + \frac{\Delta C}{C}\)",
       r"\(\frac{2\Delta A}{A} + \frac{3\Delta B}{B} - \frac{4\Delta C}{C}\)",
       r"\(\frac{2\Delta A}{A} + \frac{3\Delta B}{B} + \frac{4\Delta C}{C}\)",
       r"\(\frac{\Delta A}{A} + \frac{\Delta B}{B} - \frac{\Delta C}{C}\)"),
  ["C"],
  p(r"\(Z = \frac{A^2B^3}{C^4}\)",
    r"\(\ell n(Z) = 2\ell nA + 3\ell nB - 4\ell nC\)",
    r"\(\left(\frac{dZ}{Z}\right) = 2\frac{\Delta A}{A} + 3\frac{\Delta B}{B} + 4\frac{\Delta C}{C}\)"))

q(2, "Motion in a Plane",
  p(r"\(\vec{A}\) is a vector quantity such that \(|\vec{A}|\) = non - zero constant. Which of the following expression is true for \(\vec{A}\)?"),
  opts(r"\(\vec{A} \cdot \vec{A} = 0\)", r"\(\vec{A} \times \vec{A} \lt 0\)", r"\(\vec{A} \times \vec{A} = 0\)", r"\(\vec{A} \times \vec{A} \gt 0\)"),
  ["C"],
  p(r"\(\vec{A} \times \vec{A} = |A|\)",
    r"\(|A|\sin 0 = 0\)"))

at(3)

q(3, "Motion in a Plane",
  p(r"Which of the following relations is true for two unit vector \(\hat{A}\) and \(\hat{B}\) making an angle \(\theta\) to each other ?"),
  opts(r"\(|\hat{A} + \hat{B}| = |\hat{A} - \hat{B}|\tan\frac{\theta}{2}\)",
       r"\(|\hat{A} - \hat{B}| = |\hat{A} + \hat{B}|\tan\frac{\theta}{2}\)",
       r"\(|\hat{A} + \hat{B}| = |\hat{A} - \hat{B}|\cos\frac{\theta}{2}\)",
       r"\(|\hat{A} - \hat{B}| = |\hat{A} + \hat{B}|\cos\frac{\theta}{2}\)"),
  ["B"],
  p(r"\(|\hat{A} + \hat{B}| = \sqrt{(1)^2 + (1)^2 + 2(1)(1)\cos\theta} = \sqrt{2(1 + \cos\theta)}\)",
    r"\(= \sqrt{2\left(2\cos^2\frac{\theta}{2}\right)} = 2\cos\frac{\theta}{2}\)",
    r"\(|\hat{A} - \hat{B}| = \sqrt{(1)^2 + (1)^2 - 2(1)(1)\cos\theta} = \sqrt{2(1 - \cos\theta)}\)",
    r"\(\sqrt{2\left(2\sin^2\frac{\theta}{2}\right)} = 2\sin\left(\frac{\theta}{2}\right)\)",
    r"\(\frac{|\hat{A} - \hat{B}|}{|\hat{A} + \hat{B}|} = \frac{2\sin\frac{\theta}{2}}{2\cos\frac{\theta}{2}} = \tan\left(\frac{\theta}{2}\right)\)",
    r"\(= |\hat{A} - \hat{B}| = \tan\left(\frac{\theta}{2}\right)|\hat{A} + \hat{B}|\)"))

at(4)

q(4, "System of Particles and Rotational Motion",
  p(r"If force \(\vec{F} = 3\hat{i} + 4\hat{j} - 2\hat{k}\) acts on a particle having position vector \(2\hat{i} + \hat{j} + 2\hat{k}\) then, the torque about the origin will be :"),
  opts(r"\(3\hat{i} + 4\hat{j} - 2\hat{k}\)", r"\(-10\hat{i} + 10\hat{j} + 5\hat{k}\)",
       r"\(10\hat{i} + 5\hat{j} - 10\hat{k}\)", r"\(10\hat{i} + \hat{j} - 5\hat{k}\)"),
  ["B"],
  p(r"\(\vec{\tau} = \vec{r} \times \vec{F} = (2\hat{i} + 1\hat{j} + 2\hat{k}) \times (3\hat{i} + 4\hat{j} - 2\hat{k})\)",
    r"\(\vec{\tau} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & 2 \\ 3 & 4 & -2 \end{vmatrix} = (\hat{i})(-2 - 8) - \hat{j}(-4 - 6) + \hat{k}(8 - 3)\)",
    r"\(= -10\hat{i} + 10\hat{j} + 5\hat{k}\)"))

q(5, "Gravitation",
  p("The height of any point P above the surface of earth is equal to diameter of earth. The value of acceleration due to gravity at point P will be : (Given g = acceleration due to gravity at the surface of earth)."),
  opts(r"\(g/2\)", r"\(g/4\)", r"\(g/3\)", r"\(g/9\)"),
  ["D"],
  p(r"\(g_{out} = \frac{GM}{r^2} = \frac{GM}{(R + 2R)^2} = \frac{1}{9}\frac{GM}{R^2}\)",
    r"\(g_{out} = \frac{g_S}{9}\)"))

at(5)

q(6, "Mechanical Properties of Fluids",
  p(r"The terminal velocity (\(v_t\)) of the spherical rain drop depends on the radius (r) of the spherical rain drop as :"),
  opts(r"\(r^{1/2}\)", r"\(r\)", r"\(r^2\)", r"\(r^3\)"),
  ["C"],
  p(r"\(V_t = \frac{2}{9}\frac{(\rho - \rho_i)gr^2}{\eta} \Rightarrow v_t \propto r^2\)"))

q(7, "Kinetic Theory",
  p(r"The relation between root mean square speed (\(v_{rms}\)) and most probable speed (\(v_p\)) for the molar mass M of oxygen gas molecule at the temperature of 300 K will be :"),
  opts(r"\(v_{rms} = \sqrt{\frac{2}{3}}\, v_p\)", r"\(v_{rms} = \sqrt{\frac{3}{2}}\, v_p\)",
       r"\(v_{rms} = v_p\)", r"\(v_{rms} = \sqrt{\frac{1}{3}}\, v_p\)"),
  ["B"],
  p(r"\(v_{rms} = \sqrt{\frac{3RT}{M}}\)",
    r"\(v_{mp} = \sqrt{\frac{2RT}{M}}\ ;\quad \frac{v_{rms}}{v_{mp}} = \sqrt{\frac{3}{2}}\)"))

at(6)

q(8, "Electric Charges and Fields",
  p(r"In the figure, a very large plane sheet of positive charge is shown. \(P_1\) and \(P_2\) are two points at distance \(l\) and \(2l\) from the charge distribution. If \(\sigma\) is the surface charge density, then the magnitude of electric fields \(E_1\) and \(E_2\) at \(P_1\) and \(P_2\) respectively are :",
    img(8, 6, (180, 225, 520, 440), "a large plane sheet carrying positive charge density sigma; point P1 at distance l from the sheet with field E1 pointing away, and point P2 at distance 2l with field E2 pointing away")),
  opts(r"\(E_1 = \sigma/\varepsilon_0,\ E_2 = \sigma/2\varepsilon_0\)", r"\(E_1 = 2\sigma/\varepsilon_0,\ E_2 = \sigma/\varepsilon_0\)",
       r"\(E_1 = E_2 = \sigma/2\varepsilon_0\)", r"\(E_1 = E_2 = \sigma/\varepsilon_0\)"),
  ["C"],
  p("Electric field due to a large non&ndash;conducting sheet",
    r"\(E = \frac{\sigma}{2\varepsilon_0}\) and it is uniform width distance from the sheet"))

q(9, "Electromagnetic Induction",
  p("Match List - I with List - II.",
    "List - I: (A) AC generator; (B) Galvanometer; (C) Transformer; (D) Metal detector",
    "List - II: (I) Detects the presence of current in the circuit; (II) Converts mechanical energy into electrical energy; (III) Works on the principle of resonance in AC circuit; (IV) Changes an alternating voltage for smaller or greater value",
    "Choose the <b>correct</b> answer from the options given below :"),
  opts("(A) - (II), (B) - (I), (C) - (IV), (D) - (III)", "(A) - (II), (B) - (I), (C) - (III), (D) - (IV)",
       "(A) - (III), (B) - (IV), (C) - (II), (D) - (I)", "(A) - (III), (B) - (I), (C) - (II), (D) - (IV)"),
  ["A"],
  p("Transformer is used in changing the amplitude of alternating voltage.",
    "A metal detector works on the principle of resonance"))

at(7)

q(10, "Moving Charges and Magnetism",
  p(r"A long straight wire with a circular cross-section having radius R, is carrying a steady current I. The current I is uniformly distributed across this cross-section. Then the variation of magnetic field due to current I with distance r (r &lt; R) from its centre will be :"),
  opts(r"\(B \propto r^2\)", r"\(B \propto r\)", r"\(B \propto \frac{1}{r^2}\)", r"\(B \propto \frac{1}{r}\)"),
  ["B"],
  p(r"\(B_{in} = \left(\frac{\mu_0 i}{2\pi R^2}\right)r \Rightarrow B_{in} \propto r\)"),
  note="The printed working writes the distance as n (B_in = (mu_0 i / 2 pi R^2) n, B_in proportional to n) where the question uses r; it is typed here with r.")

q(11, "Alternating Current",
  p("If wattless current flows in the AC circuit, then the circuit is :"),
  opts("Purely Resistive circuit", "Purely Inductive circuit", "LCR series circuit", "RC series circuit only"),
  ["B"],
  p(r"If the entire current passing through a wire is wattless then the phase difference between I and v should be \(\frac{\pi}{2}\), so the circuit should be either purely inductive or purely capacitive.",
    img(11, 7, (230, 1105, 380, 1285), "a phasor diagram with the voltage phasor V and the current phasor i at right angles to each other")))

at(8)

q(12, "Electromagnetic Waves",
  p(r"The electric field in an electromagnetic wave is given by \(E = 56.5 \sin\omega(t - x/c)\ \mathrm{NC^{-1}}\). Find the intensity of the wave if it is propagating along x-axis in the free space.",
    r"(Given \(\epsilon_0 = 8.85 \times 10^{-12}\ \mathrm{C^2N^{-1}m^{-2}}\))"),
  opts(r"5.65 \(\mathrm{Wm^{-2}}\)", r"4.24 \(\mathrm{Wm^{-2}}\)", r"1.9 \(\times 10^{-7}\ \mathrm{Wm^{-2}}\)", r"56.5 \(\mathrm{Wm^{-2}}\)"),
  ["B"],
  p(r"Average electrical energy density \(= \frac{1}{2}\varepsilon_0 E_{rms}^2 = \frac{1}{4}\varepsilon_0 E_0^2\)",
    r"\(\frac{dE}{Adx} = \frac{1}{2}\varepsilon_0 E_0^2\)",
    r"Intensity \(\frac{dE}{Adt} = I\)",
    r"dividing get \(\frac{dx}{dt} = \frac{I}{\frac{1}{2}\varepsilon_0 E_0^2}\) where \(\frac{dx}{dt} = C\)",
    r"\(C = \frac{I}{\frac{1}{2}\varepsilon_0 E_0^2} \Rightarrow I = \left(\frac{1}{2}\varepsilon_0 E_0^2\right)(C)\)",
    r"\(I = \frac{1}{2}(8.85 \times 10^{-12})(56.5)^2 \times (3 \times 10^8) = 4.24 \times \mathrm{W/m^2}\)"))

q(13, "Wave Optics",
  p(r"The two light beams having intensities I and 9I interfere to produce a fringe pattern on a screen. The phase difference between the beams is \(\pi/2\) at point P and \(\pi\) at point Q. Then the difference between the resultant intensities at P and Q will be :"),
  opts("2 I", "6 I", "5 I", "7 I"),
  ["B"],
  p(r"\(I_P = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\frac{\pi}{2}\)",
    r"\(I_P = I_1 + I_2 = 10I\)",
    r"\(I_Q = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\pi\)",
    r"\(= 9I + I + 2 \times 3I(-1) = 4I\)",
    r"\(\frac{I_P}{I_Q} = \frac{10}{4} = \frac{5}{2}\)"))

at(9)

q(14, "Ray Optics and Optical Instruments",
  p(r"A light wave travelling linearly in a medium of dielectric constant 4, incident on the horizontal interface separating medium with air. The angle of incidence for which the total intensity of incident wave will be reflected back into the same medium will be :",
    r"(Given : relative permeability of medium \(\mu_r = 1\))"),
  opts(r"\(10^\circ\)", r"\(20^\circ\)", r"\(30^\circ\)", r"\(60^\circ\)"),
  ["D"],
  p(r"\(n = \sqrt{\mu_r \varepsilon_r}\)",
    r"\(n_{rel} = \frac{n_D}{n_r} = \frac{\sqrt{4 \times 1}}{\sqrt{1 \times 1}} = 2\)",
    r"\(\theta \gt c\)",
    r"\(\sin\theta \gt \sin c\)",
    r"\(\sin\theta \gt \frac{1}{n_{rel}}\)",
    r"\(\sin\theta \gt 1/2\)",
    r"\(\theta \gt 30^\circ\)"))

q(15, "Dual Nature of Radiation and Matter",
  p("Given below are two statements :",
    "<b>Statement I :</b> Davisson-Germer experiment establishes the wave nature of electrons.",
    "<b>Statement II :</b> If electrons have wave nature, they can interfere and show diffraction.",
    "In the light of the above statements choose the <b>correct</b> answer from the option given below :"),
  opts("Both <b>Statement I</b> and <b>Statement II</b> are true.", "Both <b>Statement I</b> and <b>Statement II</b> are false.",
       "<b>Statement I</b> is true but <b>Statement II</b> is false.", "<b>Statement I</b> is false but <b>Statement II</b> is true."),
  ["A"],
  p("In Davisson&ndash;Germer experiment, the high speed electrons are incident on Ni crystal and they get diffracted just like a wave. So wave nature of electron was experimentally observed in this experiment."))

at(10)

q(16, "Atoms",
  p(r"The ratio for the speed of the electron in the 3<sup>rd</sup> orbit of \(\mathrm{He^+}\) to the speed of the electron in the 3<sup>rd</sup> orbit of hydrogen atom will be :"),
  opts("1 : 1", "1 : 2", "4 : 1", "2 : 1"),
  ["D"],
  p(r"\(v = (2.19 \times 10^6\ \mathrm{m/sec.})\frac{Z}{n} \Rightarrow v \propto \frac{Z}{n}\)",
    r"\(v_1 \propto \frac{2}{3}\), \(v_2 \propto \frac{1}{3}\)",
    r"\(\frac{v_1}{v_2} = \frac{2}{1}\)"))

q(17, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The photodiode is used to detect the optical signals. These diodes are preferably operated in reverse biased mode because :"),
  opts("fractional change in majority carriers produce higher forward bias current",
       "fractional change in majority carriers produce higher reverse bias current",
       "fractional change in minority carriers produce higher forward bias current",
       "fractional change in minority carriers produce higher reverse bias current"),
  ["D"],
  p("In photo&ndash;diode, the diode is connected in reverse bias, so initially the current will be very small. If light is incident on the diode, its photons produce more minority charge carriers, which are called photo generated charge carriers, due to which the reverse current increases.",
    "In reverse bias, the current is already very small, So fractional change in the current due to the light will be large."))

q(18, "Electromagnetic Waves",
  p("A signal of 100 THz frequency can be transmitted with maximum efficiency by :"),
  opts("Coaxial cable", "Optical fibre", "Twisted pair of copper wires", "Water"),
  ["B"],
  p("Such a large frequency signals (100 THz) can be transmitted by optical fibre."))

at(11)

q(19, "Ray Optics and Optical Instruments",
  p(r"The difference of speed of light in the two media A and B (\(v_A - v_B\)) is \(2.6 \times 10^7\) m/s. If the refractive index of medium B is 1.47, then the ratio of refractive index of medium B to medium A is : (Given : speed of light in vacuum \(c = 3 \times 10^8\ \mathrm{ms^{-1}}\))"),
  opts("1.303", "1.318", "1.13", "0.12"),
  ["C"],
  p(r"\(V_A = \frac{C_0}{n_A}\), \(V_B = \frac{C_0}{n_B}\)",
    r"\(V_A - V_B = C_0\left(\frac{1}{n_A} - \frac{1}{n_B}\right) = 2.6 \times 10^7\)",
    r"\((3 \times 10^8)\left(\frac{1}{1.47} - \frac{1}{n_B}\right) = 2.6 \times 10^7\)",
    r"\(n_B = 1.67 \Rightarrow \frac{n_B}{n_A} = \frac{1.67}{1.47} = 1.13\)"),
  note="The printed working puts the given 1.47 in the place of medium A's index and solves for n_B = 1.67, which does not match the question (n_B = 1.47 is given). With n_B = 1.47 the ratio n_B/n_A is also about 1.13, so the answer (C) is unchanged.")

q(20, "Experimental Skills",
  p(r"A teacher in his physics laboratory allotted an experiment to determine the resistance (G) of a galvanometer. Students took the observations for \(\frac{1}{3}\) deflection in the galvanometer.",
    "Which of the below is <b>true</b> for measuring value of G ?"),
  opts(r"\(\frac{1}{3}\) deflection method cannot be used for determining the resistance of the galvanometer.",
       r"\(\frac{1}{3}\) deflection method can be used and in this case the G equals to twice the value of shunt resistance(s).",
       r"\(\frac{1}{3}\) deflection method can be used and in this case, the G equals to three times the value of shunt resistance(s).",
       r"\(\frac{1}{3}\) deflection method can be used and in this case the G value equals to the shunt resistance(s)."),
  ["B"],
  p(img(20, 12, (170, 160, 990, 420), "two circuits. Left: a galvanometer G in series with a battery and a very large resistance R, with constant current i. Right: the same circuit with a shunt resistance S connected across the galvanometer G, again with constant current i"),
    r"If a large resistance R is connected with a battery, then current will be approximately \(\frac{\varepsilon}{R}\), and i will remain almost constant.",
    r"In 1<sup>st</sup> case, only (G) is connected \(\Rightarrow (i_g)_1 = i\)",
    r"In 2<sup>nd</sup> case, \((i_g)(R_g) = (I - i_g)(S) \Rightarrow (i_g)_2 = \left(\frac{S}{R_g + S}\right)i\)",
    r"If \((i_g)_2 = \frac{1}{3}(i_g)_1 \Rightarrow \left(\frac{S}{R_g + S}\right)i = \frac{1}{3}i\)",
    r"\(R_g = 2(S)\)"))

at(12)

q(21, "Laws of Motion",
  p("A uniform chain of 6 m length is placed on a table such that a part of its length is hanging over the edge of the table. The system is at rest. The co-efficient of static friction between the chain and the surface of the table is 0.5, the maximum length of the chain hanging from the table is __________ m."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(21, 12, (170, 955, 600, 1180), "a chain on a table with a part hanging over the edge; the horizontal part of length 6 minus x has mass (m/6)(6 minus x) and the hanging part of length x has mass (m/6)x"),
    r"To prevent sliding \(\left(\frac{m}{6}x\right)g \le \left(\frac{m}{6}(6 - x)g\right)\mu_s\)",
    r"\(x \le 2 \Rightarrow x_{max} = 2\)"))

at(13)

q(22, "Work, Energy and Power",
  p(r"A 0.5 kg block moving at a speed of 12 \(\mathrm{ms^{-1}}\) compresses a spring through a distance 30 cm when its speed is halved. The spring constant of the spring will be __________ \(\mathrm{Nm^{-1}}\)."),
  [],
  {"value": 600, "tolerance": 0},
  p(r"\(\frac{1}{2}mV^2 = \frac{1}{2}m\left(\frac{V^2}{4}\right) + \frac{1}{2}k(0.3)^2\)",
    r"\(\frac{1}{2}m\frac{3}{4}V^2 = \frac{1}{2}k(0.9)\)",
    r"\(k = 600\) N/m"),
  note="The printed working writes (0.9) where (0.3)^2 = 0.09 is meant; the answer 600 is correct.")

q(23, "Mechanical Properties of Fluids",
  p(r"The velocity of upper layer of water in a river is 36 \(\mathrm{kmh^{-1}}\). Shearing stress between horizontal layers of water is \(10^{-3}\ \mathrm{Nm^{-2}}\). Depth of the river is __________ m. (Co-efficient of viscosity of water is \(10^{-2}\) Pa.s)"),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\(F_v = \eta A\frac{\Delta v}{\Delta y}\)",
    r"Shear stress \(= \frac{F_v}{A} = \eta\frac{\Delta v}{\Delta y}\)",
    r"\(10^{-3} = (10^{-2})\frac{10 - 0}{h} \Rightarrow h = 100\) m"))

q(24, "Thermal Properties of Matter",
  p(r"A steam engine intakes 50 g of steam at 100&deg;C per minute and cools it down to 20&deg;C. If latent heat of vaporization of steam is 540 \(\mathrm{cal\ g^{-1}}\), then the heat rejected by the steam engine per minute is __________ \(\times 10^3\) cal.",
    r"(Given : specific heat capacity of water : 1 \(\mathrm{cal\ g^{-1}\ ^\circ C^{-1}}\))"),
  [],
  {"value": 31, "tolerance": 0},
  p(r"\(50 \times 540\) cal \(+ 50(1)(80)\) cal",
    r"\(= 50(540 + 80)\)",
    r"\(= 50 \times 620 = 31000\) cal",
    r"\(= 31\) kcal",
    r"\(= 31 \times 4.2\)",
    r"\(= 130.2 \times 10^3\) J"))

q(25, "Waves",
  p("The first overtone frequency of an open organ pipe is equal to the fundamental frequency of a closed organ pipe. If the length of the closed organ pipe is 20 cm. The length of the open organ pipe is __________ cm."),
  [],
  {"value": 80, "tolerance": 0},
  p(r"\(\frac{2V}{2\ell_1} = \frac{V}{4\ell_2} \Rightarrow \ell_1 = 4\ell_2 = 4 \times 20\)",
    r"\(\ell_1 = 80\) cm"))

at(14)

q(26, "Electrostatic Potential and Capacitance",
  p(r"The equivalent capacitance between points A and B in below shown figure will be __________ \(\mu\)F.",
    img(26, 14, (175, 310, 625, 405), "a chain of 8 microfarad capacitors between points A and B, with wires drawn over and under some of them so that the first two 8 microfarad capacitors are bypassed by a wire and a further wire bypasses the middle capacitors")),
  [],
  {"value": 6, "tolerance": 0},
  p(img(26, 14, (160, 475, 770, 700), "the redrawn circuit: three 8 microfarad capacitors in parallel between A and a node, in series with another 8 microfarad capacitor to B, reduced to 24 microfarad in series with 8 microfarad"),
    r"\(C_{AB} = \frac{24 \times 8}{24 + 8} = 6\ \mu\)F"))

q(27, "Current Electricity",
  p("A resistor develops 300 J of thermal energy in 15 s, when a current of 2 A is passed through it. If the current increases to 3 A, the energy developed in 10 s is __________ J."),
  [],
  {"value": 450, "tolerance": 0},
  p(r"\(H = i^2Rt\)",
    r"\(\frac{H_2}{H_1} = \frac{i_2^2 t_2}{i_1^2 t_1} = \frac{3^2 \times 10}{2^2 \times 15}\)",
    r"\(H_2 = 450\) J"))

q(28, "Current Electricity",
  p(r"The total current supplied to the circuit as shown in figure by the 5 V battery is __________ A.",
    img(28, 14, (165, 1075, 500, 1290), "a 5 V battery connected across a circuit in which three 5 ohm resistors meet at a central junction (one pair from the top of the battery loop, one to the top right, one on the right), and a 2.5 ohm resistor joins that junction to the bottom of the battery")),
  [],
  {"value": 2, "tolerance": 0},
  p(img(28, 15, (180, 125, 745, 335), "the circuit redrawn: two 5 ohm resistors in parallel, in series with a 2.5 ohm resistor, this branch in parallel with a 5 ohm resistor, across the 5 V battery; reduced to a 2.5 ohm resistor and a 5 ohm resistor in parallel across the 5 V battery"),
    r"\(i = \frac{5}{2.5} = 2\) A"))

at(15)

q(29, "Electromagnetic Induction",
  p(r"The current in a coil of self inductance 2.0 H is increasing according to \(I = 2\sin(t^2)\) A. The amount of energy spent during the period when current changes from 0 to 2 A is __________ J."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\Delta E = \frac{1}{2}Li_f^2 - \frac{1}{2}Li^2\)",
    r"\(\Delta E = \frac{1}{2}(2)(2^2 - 0^2) = 4\) J"))

q(30, "Laws of Motion",
  p(r"A force on an object of mass 100 g is \((10\hat{i} + 5\hat{j})\) N. The position of that object at t = 2 s is \((a\hat{i} + b\hat{j})\) m after starting from rest. The value of \(\frac{a}{b}\) will be __________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\vec{a} = \frac{f}{m} = 20\hat{i} + 10\hat{j}\) m/s",
    r"\(s = \frac{1}{2} \times 20 \times 2^2\hat{i} + \frac{1}{2} \times 10 \times 2^2\hat{j}\) m",
    r"\(\frac{a}{b} = \frac{2}{1}\)"))

paper.save()
