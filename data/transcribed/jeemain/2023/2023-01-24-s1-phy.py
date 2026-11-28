"""24 Jan 2023 Shift 1, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-24-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Given below are two Statements : one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>",
    "<strong>Assertion A:</strong> Photodiodes are preferably operated in reverse bias condition for light intensity measurement",
    "<strong>Reason R :</strong> The current in the forward bias is more than the current in the reverse bias for a p-n junction diode.",
    "In the light of the above statement, choose the correct answer from the option given below:"),
  opts(r"<strong>A</strong> is true but <strong>R</strong> is false",
       r"Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>",
       r"<strong>A</strong> is false but <strong>R</strong> is true",
       r"Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is <strong>NOT</strong> the correct explanation of <strong>A</strong>"),
  ["D"],
  None)

q(2, "Waves",
  p(r"A travelling wave is described by the equation \(y(x, t) = [0.05\sin(8x - 4t)]\) m The velocity of the wave is : [all the quantities are is SI unit]"),
  opts(r"\(4\ \mathrm{ms^{-1}}\)", r"\(8\ \mathrm{ms^{-1}}\)", r"\(0.5\ \mathrm{ms^{-1}}\)", r"\(2\ \mathrm{ms^{-1}}\)"),
  ["C"],
  p(r"Compare the given equation with \(y = a\sin(kx - \omega t)\)",
    r"\(k = 8,\ \omega = 4\)",
    r"\(\therefore\) Velocity \(v = \frac{\omega}{k} = \frac{4}{8} = 0.5\) m/s"))

q(3, "Moving Charges and Magnetism",
  p(r"Two long straight wires P and Q carrying equal current 10 A each were kept parallel to each other at 5 cm distance. Magnitude of magnetic force experienced by 10 cm length of wire P is \(F_1\). if distance between wires is halved and currents on them are doubled, force \(F_2\) on 10 cm length of wire P will be:"),
  opts(r"\(10\,F_1\)", r"\(8\,F_1\)", r"\(\frac{F_1}{8}\)", r"\(\frac{F_1}{10}\)"),
  ["B"],
  p(r"\(\frac{F_m}{\ell} = \frac{\mu_0 i_1 i_2}{2\pi d}\)",
    r"\(\Rightarrow\ \frac{F_m}{\ell} \propto \frac{(2)(2)}{(1/2)} = 8\) times",
    r"\(\therefore\ F_2 = 8F_1\)"))

q(4, "Nuclei",
  p("Consider the following radioactive decay process",
    r"\({}^{218}_{84}\mathrm{A} \xrightarrow{\alpha} \mathrm{A}_1 \xrightarrow{\beta^-} \mathrm{A}_2 \xrightarrow{\gamma} \mathrm{A}_3 \xrightarrow{\alpha} \mathrm{A}_4 \xrightarrow{\beta^+} \mathrm{A}_5 \xrightarrow{\gamma} \mathrm{A}_6\)",
    r"The mass number and the atomic number of \(\mathrm{A}_6\) are given by:"),
  opts("211 and 80", "210 and 80", "210 and 82", "10 and 84"),
  ["B"],
  p(r"\({}^{218}_{84}\mathrm{A} \xrightarrow{\alpha} {}^{218-4}_{82}\mathrm{A}_1 \xrightarrow{\beta^-} {}^{218-4}_{83}\mathrm{A}_2 \xrightarrow{\gamma} {}^{218-4}_{83}\mathrm{A}_3 \xrightarrow{\alpha} {}^{218-8}_{81}\mathrm{A}_4 \xrightarrow{\beta^+} {}^{218-8}_{80}\mathrm{A}_5 \xrightarrow{\gamma} {}^{210}_{80}\mathrm{A}_6\)"))

at(3)

q(5, "Dual Nature of Radiation and Matter",
  p("From the photoelectric effect experiment, following observations are made. Identify which of these are correct.",
    "(A) The stopping potential depends only on the work function of the metal.",
    "(B) The saturation current increases as the intensity of incident light increases.",
    "(C) The maximum kinetic energy of a photo electron depends on the intensity of the incident light.",
    "(D) Photoelectric effect can be explained using wave theory of light.",
    "Choose the correct answer from the options given below:"),
  opts("A, B, D only", "B only", "A, C, D only", "B,C only"),
  ["B"],
  None)

q(6, "Thermodynamics",
  p(r"1g of a liquid is converted to vapour at \(3 \times 10^5\) Pa pressure. If 10% of the heat supplied is used for increasing the volume by 1600 cm<sup>3</sup> during this phase change, then the increase in internal energy in the process will be:"),
  opts("4800 J", "4320 J", r"\(4.32 \times 10^8\) J", "432000 J"),
  ["B"],
  p(r"\(W = P\Delta V\)",
    r"\(= 3 \times 10^5 \times 1600 \times 10^{-6}\)",
    r"\(= 480\) J",
    r"10% of \(Q = W\)",
    r"\(Q = 4800\) J",
    r"\(\Rightarrow\ Q = \Delta U + W\)",
    r"\(\Delta U = Q - W = 4800 - 480 = 4320\) J"))

q(7, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A modulating signal is a square wave, as shown in the figure.",
    img(7, 3, (410, 820, 850, 925), "square wave m(t) in volts against t in seconds, alternating between +1 and -1 with a change at every half second"),
    r"If the carrier wave is given as \(c(t) = 2\sin(8\pi t)\) volts, the modulation index is:"),
  opts(r"\(1/3\)", "1", r"\(1/2\)", r"\(1/4\)"),
  ["C"],
  p(r"\(\mu = \frac{A_m}{A_c} = \frac{1}{2}\)"))

q(8, "Kinetic Theory",
  p("Given below are two statement",
    r"<strong>Statement I :</strong> The temperature of a gas is \(-73^\circ\mathrm{C}\). When the gas is heated to \(527^\circ\mathrm{C}\), the root mean square speed of the molecules is doubled.",
    "<strong>Statement II :</strong> The product of pressure and volume of an ideal gas will be equal to translational kinetic energy of the molecules.",
    "In the light of the above statements, choose the correct answer from the option given below:"),
  opts("Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false"),
  ["D"],
  p(r"Statement I: \(V_{rms} = \sqrt{\frac{3RT}{M_0}}\)",
    r"\(\frac{v_{r.m.s_1}}{v_{r.m.s_2}} = \sqrt{\frac{T_1}{T_2}} = \sqrt{\frac{200}{800}} = \frac{1}{2}\)",
    r"Statement II: \(KE_{trans} = \frac{3}{2}PV\)"))

at(4)

q(9, "Electromagnetic Waves",
  p(r"In \(\vec{E}\) and \(\vec{K}\) represent electric field and propagation vectors of the EM waves in vacuum, then magnetic field vector is given by: (\(\omega\)-angular frequency):"),
  opts(r"\(\frac{1}{\omega}\left(\vec{K} \times \vec{E}\right)\)", r"\(\omega\left(\vec{K} \times \vec{E}\right)\)",
       r"\(\vec{K} \times \vec{E}\)", r"\(\omega\left(\vec{E} \times \vec{K}\right)\)"),
  ["A"],
  p(r"\(\vec{E}\), \(\vec{B}\) and \(\vec{K}\) are mutually perpendicular, with \(\vec{K}\) along \(\vec{E} \times \vec{B}\).",
    r"\(\vec{K} \parallel \vec{E} \times \vec{B}\)",
    r"\(\vec{K} \times \vec{E} \parallel \vec{B}\)"))

q(10, "Moving Charges and Magnetism",
  p(r"A circular loop of radius r is carrying current I A. The ratio of magnetic field at the center of circular loop and at a distance r from the center of the loop on its axis is :"),
  opts(r"\(1 : 3\sqrt{2}\)", r"\(2\sqrt{2} : 1\)", r"\(\sqrt{2} : 2\)", r"\(1 : \sqrt{2}\)"),
  ["B"],
  p(r"At the centre (point 1): \(B_1 = \frac{\mu_0 I R^2}{2R^3} = \frac{\mu_0 I}{2R}\)",
    r"On the axis at a distance \(R\) (point 2): \(B_2 = \frac{\mu_0 I R^2}{2(R^2 + R^2)^{3/2}} = \frac{\mu_0 I R^2}{2 \times 2^{3/2} R^3} = \frac{\mu_0 I}{4\sqrt{2}R}\)",
    r"\(\frac{B_1}{B_2} = \frac{\mu_0 I}{2R} \times \frac{4\sqrt{2}R}{\mu_0 I} = 2\sqrt{2}\)"))

at(5)

q(11, "Mechanical Properties of Solids",
  p(r"A 100 m long wire having cross-sectional area \(6.25 \times 10^{-4}\ \mathrm{m^2}\) and Young's modulus is \(10^{10}\ \mathrm{Nm^{-2}}\) is subjected to a load of 250 N, then the elongation in the wire will be:"),
  opts(r"\(6.25 \times 10^{-3}\) m", r"\(4 \times 10^{-3}\) m", r"\(4 \times 10^{-4}\) m", r"\(6.25 \times 10^{-6}\) m"),
  ["B"],
  p(r"\(Y = \frac{F/A}{\Delta L/L}\)",
    r"\(\frac{F}{A} = Y\frac{\Delta L}{L}\ ;\ \ \Delta L = \frac{F \times L}{YA}\)",
    r"\(\Delta L = \frac{250 \times 100}{10^{10} \times 6.25 \times 10^{-4}} \Rightarrow \Delta L = \frac{250 \times 100}{625} \times 10^{-4}\)",
    r"\(\Delta L = 4 \times 10^{-3}\) m"))

q(12, "Laws of Motion",
  p(r"As per given figure, a weightless pulley P is attached on a double inclined frictionless surface. The tension in the string (massless) will be (if g = 10 m/s<sup>2</sup>)",
    img(12, 5, (395, 735, 740, 930), "a pulley P at the top of a double inclined plane, a 4 kg block on the 60 degree incline on the left and a 1 kg block on the 30 degree incline on the right, joined by a string over the pulley")),
  opts(r"\(\left(4\sqrt{3} - 1\right)\) N", r"\(4\left(\sqrt{3} - 1\right)\) N", r"\(\left(4\sqrt{3} + 1\right)\) N", r"\(4\left(\sqrt{3} + 1\right)\) N"),
  ["D"],
  p(r"\(a = \frac{F_{net}}{m_1 + m_2}\)",
    r"\(a = \frac{4g\sin 60^\circ - 1g\sin 30^\circ}{4 + 1} \Rightarrow a = \frac{4 \times 10 \times \frac{\sqrt{3}}{2} - 10 \times \frac{1}{2}}{5}\)",
    r"\(a = 4\sqrt{3} - 1\ \mathrm{m/s^2}\)",
    r"\(T = 1 \cdot a + 1 \cdot g\sin 30^\circ = 4\sqrt{3} - 1 + 10 \times \frac{1}{2}\)",
    r"\(T = 4\left(\sqrt{3} + 1\right)\) N"))

at(6)

q(13, "Current Electricity",
  p(r"As shown in the figure, a network of resistors is connected to battery of 24 V with an internal resistance of \(3\,\Omega\). The current through the resistors \(R_4\) and \(R_5\) are \(I_4\) and \(I_5\) respectively. The values of \(I_4\) and \(I_5\) are:",
    img(13, 6, (400, 175, 810, 380), "battery of 24 V with internal resistance 3 ohm in series with a network: R1 = 2 ohm and R2 = 2 ohm in parallel, then R3 = 2 ohm, then R4 = 20 ohm and R5 = 5 ohm in parallel, then R6 = 2 ohm")),
  opts(r"\(I_4 = \frac{8}{5}\) A and \(I_5 = \frac{2}{5}\) A", r"\(I_4 = \frac{6}{5}\) A and \(I_5 = \frac{24}{5}\) A",
       r"\(I_4 = \frac{2}{5}\) A and \(I_5 = \frac{8}{5}\) A", r"\(I_4 = \frac{24}{5}\) A and \(I_5 = \frac{6}{5}\) A"),
  ["C"],
  p(r"The equivalent circuit has \(1\,\Omega\), \(2\,\Omega\), \(4\,\Omega\) and \(2\,\Omega\) in series with the 24 V, \(3\,\Omega\) battery, so \(I = \frac{24}{1 + 2 + 4 + 2 + 3} = 2\) A.",
    r"This 2 A divides between \(R_4 = 20\,\Omega\) and \(R_5 = 5\,\Omega\):",
    r"\(I_4 = \frac{2}{(20 + 5)} \times 5 = \frac{2}{5}\) A",
    r"\(I_5 = \frac{2}{(20 + 5)} \times 20 = \frac{8}{5}\) A"))

q(14, "Units and Measurement",
  p(r"Match <strong>List I</strong> with <strong>List II</strong>",
    r"<strong>List I</strong>: (A) Planck's constant (h); (B) Stopping potential (Vs); (C) Work function (\(\phi\)); (D) Momentum (p)",
    r"<strong>List II</strong>: I. \([M^1L^2T^{-2}]\); II. \([M^1L^1T^{-1}]\); III. \([M^1L^2T^{-1}]\); IV. \([M^1L^2T^{-3}A^{-1}]\)",
    "Choose the correct answer from the options given below:"),
  opts("A-II, B-IV, C-III, D-I", "A-III, B-IV, C-I, D-II", "A-I, B-III, C-IV, D-II", "A-III, B-I, C-II, D-IV"),
  ["B"],
  p(r"\(E = h\nu\)",
    r"\(h = \frac{E}{\nu} = \frac{ML^2T^{-2}}{1/T} = [ML^2T^{-1}]\)",
    r"\(V_0 = \frac{W}{q} = \frac{ML^2T^{-2}}{AT} = [ML^2A^{-1}T^{-3}]\)",
    r"\(\phi = W = [ML^2T^{-2}]\)",
    r"\(P = mv = [MLT^{-1}]\)"))

at(7)

q(15, "Laws of Motion",
  p("Given below are two statement",
    "<strong>Statement I :</strong> An elevator can go up or down uniform speed when its weight is balanced with the tension of its cable.",
    "<strong>Statement II:</strong> Force exerted by the floor of an elevator on the foot a person standing on it is more than his/her weight when the elevator goes down with increasing speed.",
    "In the light of the above statement, choose the correct from the options given below:"),
  opts("Statement I is false but Statement II is true", "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are false", "Both Statement I and Statement II are true"),
  ["B"],
  None)

q(16, "Gravitation",
  p(r"The weight of a body at the surface of earth is 18 N. The weight of the body at an altitude of 3200 km above the earth's surface is (given, radius of earth \(R_e = 6400\) km)"),
  opts("19.6 N", "9.8 N", "4.9 N", "8 N"),
  ["D"],
  p(r"\(W_A = 18\) N, \(W_B = ?\)",
    r"\(g_{eff} = \frac{g}{\left[1 + \frac{h}{R}\right]^2} = \frac{4g}{9}\)",
    r"\(W_B = m \times \frac{4g}{9}\)",
    r"\(\frac{W_A}{W_B} = \frac{mg}{m \times \frac{4}{9}g} = \frac{18}{W_B} \Rightarrow W_B = \frac{4}{9} \times 18 = 8\) N"))

at(8)

q(17, "Electromagnetic Induction",
  p(r"A conducting circular loop of radius \(\frac{10}{\sqrt{\pi}}\) cm is placed perpendicular to a uniform magnetic field of 0.5 T. The magnetic field is decreased to zero in 0.5 sec at a steady rate. The induced emf in the circular loop at 0.25 s is :"),
  opts("emf = 1 mV", "emf = 100 mV", "emf = 5 mV", "emf = 10 mV"),
  ["D"],
  p(r"\(\phi = BA = B(t) \times \pi \times \left(\frac{0.1}{\sqrt{\pi}}\right)^2\)",
    r"\(\phi(t) = B(t) \times 10^{-2}\)",
    r"EMF \(= \frac{d\phi}{dt} = (10^{-2})\frac{dB}{dt} = (10^{-2})\left(\frac{0.5}{0.5}\right)\)",
    r"EMF \(= 0.01 = 10\) mV"))

q(18, "Wave Optics",
  p("Given below are two statement:",
    r"<strong>Statement I :</strong> If the Brewster's angle for the light propagating from air to glass is \(\theta_B\), then the Brewster's angle for the light propagating from glass to air is \(\frac{\pi}{2} - \theta_B\).",
    r"<strong>Statement II:</strong> The Brewster's angle for the light propagating from glass to air is \(\tan^{-1}(\mu_g)\) where \(\mu_g\) is the refractive index of glass.",
    "In the light of the above statement, choose the correct answer from the option given below:"),
  opts("Both Statement I and Statement II are true", "Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false", "Statement I is false but Statement II is true"),
  ["C"],
  None)

q(19, "Motion in a Plane",
  p("The maximum vertical height to which a man can throw a ball is 136 m. The maximum horizontal distance upto which he can throw the same ball is:"),
  opts("68 m", "136 m", "192 m", "272 m"),
  ["D"],
  p(r"\(H_{max} = \frac{u^2}{2g} = 136\) m. \(\Rightarrow\ R_{max} = \frac{u^2}{g} = 136 \times 2 = 272\) m"))

q(20, "Electric Charges and Fields",
  p("If two charges q<sub>1</sub> and q<sub>2</sub> are separated with distance 'd' and placed in a medium of dielectric constant K. What will be the equivalent distance between charges in air for the same electrostatic force?"),
  opts(r"\(k\sqrt{d}\)", r"\(1.5\,d\sqrt{d}\)", r"\(2d\sqrt{k}\)", r"\(d\sqrt{k}\)"),
  ["D"],
  p(r"\(F_1 = \frac{1}{4\pi\epsilon_0 k}\frac{q_1 q_2}{d^2}\ \ldots(1)\)",
    r"\(F_2 = \frac{1}{4\pi\epsilon_0}\frac{q_1 q_2}{d'^2}\ \ldots(2)\)",
    r"(1) = (2)",
    r"\(d'^2 = kd^2\)",
    r"\(d' = d\sqrt{k}\)"))

at(9)

q(21, "Thermal Properties of Matter",
  p(r"A hole is drilled in a metal sheet. At \(27^\circ\mathrm{C}\), the diameter of hole is 5 cm. When the sheet is heated to \(177^\circ\mathrm{C}\), the change in the diameter of hole is \(d \times 10^{-3}\) cm. The value of d will be_____if coefficient of linear expansion of the metal is \(1.6 \times 10^{-5}\ /^\circ\mathrm{C}\)."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\Delta\ell = \ell_0 \alpha \Delta T\)",
    r"\(\Delta d = d\alpha\Delta T = 5 \times 10^{-2} \times 1.6 \times 10^{-5} \times (177 - 27)\)",
    r"\(= 8 \times 10^{-7} \times 150 = 12 \times 10^{-5}\) m",
    r"\(= 12 \times 10^{-3}\) cm"))

q(22, "Work, Energy and Power",
  p(r"A spherical body of mass 2 kg starting from rest acquires a kinetic energy of 10000 J at the end of 5<sup>th</sup> second. The force acted on the body is_______N."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"Kinetic energy at \(t_5 = 10000\) J",
    r"\(\Rightarrow\ \frac{1}{2}mv^2 = 10000 \Rightarrow \frac{1}{2} \times 2 \times v^2 = 10000\)",
    r"\(v = 100\) m/s",
    r"\(v = u + at\)",
    r"\(100 = 0 + a \times 5\)",
    r"\(a = 20\ \mathrm{m/s^2}\)",
    r"\(\frac{F}{m} = 20\)",
    r"\(F = 2 \times 20 = 40\) N"))

q(23, "Current Electricity",
  p(r"A hollow cylindrical conductor has length of 3.14 m, while its inner and outer diameters are 4 mm and 8 mm respectively. The resistance of the conductor is \(n \times 10^{-3}\ \Omega\). If the resistivity of the material is \(2.4 \times 10^{-8}\ \Omega\mathrm{m}\). The value of n is________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(R = \frac{\rho\ell}{A} = \frac{2.4 \times 10^{-8} \times 3.14}{\pi(R_2^2 - R_1^2)}\)",
    r"\(= \frac{2.4 \times 10^{-8}}{(4 + 2)(4 - 2) \times 10^{-6}} = 2 \times 10^{-3}\ \Omega\)"))

q(24, "Nuclei",
  p(r"Assume the proton and neutrons have equal masses. Mass of a nucleon is \(1.6 \times 10^{-27}\) kg and radius of nucleus is \(1.5 \times 10^{-15}\,A^{1/3}\) m. The approximate ratio of the nuclear density and water density is \(n \times 10^{13}\). The value of n is _____."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"Nuclear density \(= \frac{\text{mass of nucleus}}{\text{volume of nucleus}}\)",
    r"\(= \frac{A \times \mathrm{amu}}{v} = \frac{1.6 \times 10^{-27} \times A}{\frac{4}{3}\pi R_0^3 A}\)  (\(R = R_0 A^{1/3}\))",
    r"\(= \frac{11.81 \times 10^{16}}{10^3} = 11.81 \times 10^{13}\)"))

at(10)

q(25, "Motion in a Plane",
  p(r"Vectors \(a\hat{i} + b\hat{j} + \hat{k}\) and \(2\hat{i} - 3\hat{j} + 4\hat{k}\) are perpendicular to each other when \(3a + 2b = 7\), the ratio of a and b is \(\frac{x}{2}\). The value of x is______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Let \(\vec{A} = a\hat{i} + b\hat{j} + \hat{k}\) and \(\vec{B} = 2\hat{i} - 3\hat{j} + 4\hat{k}\)",
    r"\(\vec{A} \perp \vec{B}\), so \(\vec{A} \cdot \vec{B} = 0\)",
    r"\((a\hat{i} + b\hat{j} + \hat{k}) \cdot (2\hat{i} - 3\hat{j} + 4\hat{k}) = 0\)",
    r"\(2a - 3b + 4 = 0\)",
    r"\(2a - 3b = -4\ \ \ldots\)(i)",
    r"\(3a + 2b = 7\ \ \ldots\)(ii)",
    r"after solving we get, \(a = 1\) and \(b = 2\)",
    r"\(\Rightarrow\ \frac{a}{b} = \frac{1}{2} = \frac{x}{2}\ \ \Rightarrow\ x = 1\)"))

q(26, "Ray Optics and Optical Instruments",
  p("As shown in the figure, a combination of a thin plano concave lens and a thin plano convex lens is used to image an object placed at infinity. The radius of curvature of both the lenses is 30 cm and refraction index of the material for both the lenses is 1.75. both lenses are placed at distance of 40 cm from each other. Due to the combination, the image of the object is formed at distance x = _______cm, from concave lens.",
    img(26, 10, (465, 770, 640, 930), "parallel rays from the left fall on a plano-concave lens, and a plano-convex lens stands 40 cm to its right; the axis through O is marked x")),
  [],
  {"value": 120, "tolerance": 0},
  p(r"\(\frac{1}{f} = (\mu - 1) \times \left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"For lens 1: \(\frac{1}{f_1} = 0.75 \times \left(-\frac{1}{30}\right) \Rightarrow f_1 = -40\) cm",
    r"For lens 2: \(\frac{1}{f_2} = 0.75 \times \left(+\frac{1}{30}\right) \Rightarrow f_2 = +40\) cm",
    r"Using lens formula \(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)",
    r"\(u \to \infty\): \(\frac{1}{v} = \frac{1}{-40}\ \therefore\ v = -40\) cm",
    r"This image will act as an object for 2<sup>nd</sup> lens.",
    r"Now, \(u_2 = -80\) cm and \(f_2 = +40\) cm, \(v_2 = ?\)",
    r"\(\frac{1}{v_2} + \frac{1}{80} = \frac{1}{40}\)",
    r"\(\frac{1}{v_2} = \frac{1}{40} - \frac{1}{80} = \frac{1}{80}\)",
    r"\(\therefore\ v_2 = 80\) cm",
    r"Distance of final image from 1<sup>st</sup> lens is \(x = (40 + 80) = 120\) cm"))

at(11)

q(27, "Electric Charges and Fields",
  p(r"A stream of a positively charged particles \(\frac{q}{m} = 2 \times 10^{11}\ \frac{\mathrm{C}}{\mathrm{kg}}\) and velocity \(\vec{v}_0 = 3 \times 10^7\,\hat{i}\) m/s is deflected by an electric field \(1.8\,\hat{j}\) k V/m. The electric field exists in a region of 10 cm along x direction. Due to the electric field, the deflection of the charge particles in the y direction is _____mm."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\vec{v}_x = \vec{v}_0 = 3 \times 10^7\,\hat{i}\) m/s",
    r"\(v_x = 3 \times 10^7\) m/s",
    r"\(\Rightarrow\ t = \frac{x}{v_x}\)",
    r"\(t = \frac{10 \times 10^{-2}}{3 \times 10^7}\) s",
    r"\(t = \frac{1}{3 \times 10^8}\) s",
    "Now in y-direction",
    r"\(y = u_y t + \frac{1}{2}a_y t^2\)",
    r"\(y = 0 + \frac{1}{2} \times \frac{qE}{m} \times t^2\)",
    r"\(y = \frac{1}{2} \times 2 \times 10^{11} \times 1.8 \times 10^3 \times \frac{1}{9 \times 10^{16}}\)",
    r"\(y = 2 \times 10^{-3}\) m",
    r"\(y = 2\) mm"))

at(12)

q(28, "Alternating Current",
  p("In the circuit shown in the figure, the ratio of the quality factor and the band width is ______s.",
    img(28, 12, (400, 140, 760, 325), "series circuit of a 230 V AC source, a 10 ohm resistor, a 27 microfarad capacitor and a 3.0 H inductor")),
  [],
  {"value": 10, "tolerance": 0},
  p(r"Band width \(= \frac{R}{L} = \frac{10}{3}\)",
    r"Quality factor \(= \frac{\sqrt{L}}{R\sqrt{C}} = \frac{\sqrt{3}}{10\sqrt{27 \times 10^{-6}}}\)",
    r"\(\frac{\text{quality factor}}{\text{Band width}} = \frac{\sqrt{3} \times 3}{10\sqrt{27 \times 10^{-6}} \times 10} = \frac{1}{10^{-1}} = 10\)"))

q(29, "System of Particles and Rotational Motion",
  p(r"Solid sphere A is rotating about an axis PQ. If the radius of the sphere is 5 cm then its radius of gyration about PQ will be \(\sqrt{x}\) cm. The value of x is ______.",
    img(29, 12, (480, 660, 660, 800), "a solid sphere A whose centre is 10 cm from the vertical axis PQ")),
  [],
  {"value": 110, "tolerance": 0},
  p(r"The axis through the centre of the sphere parallel to PQ is at a distance of 10 cm from PQ; the radius of the sphere is 5 cm.",
    r"\(I_{PQ} = I_{COM} + Md^2\)",
    r"\(I_{PQ} = \frac{2}{5}MR^2 + Md^2 = M\left[\frac{2}{5} \times 25 + 10^2\right]\)",
    r"\(I_{PQ} = M[10 + 100] = 110\,M\)",
    r"\(MK^2 = 110\,M\)",
    r"\(k = \sqrt{110}\)"))

at(13)

q(30, "Oscillations",
  p(r"A block of a mass 2 kg is attached with identical springs of spring constant 20 N/m. each. The block is placed on a frictionless surface and the ends of the spring are attached to right supports (see figure). When the mass is displaced from its equilibrium position, it executes a simple harmonic motion. The time period of oscillation is \(\frac{\pi}{\sqrt{x}}\) in SI unit. The value of x is ______.",
    img(30, 13, (470, 262, 705, 308), "a 2 kg block on a horizontal surface held between two identical springs, each fixed to a wall")),
  [],
  {"value": 5, "tolerance": 0},
  p("The springs are in parallel.",
    r"\(K_{net} = K_1 + K_2 = 40\)",
    r"\(\omega = \sqrt{\frac{K}{m}} = \sqrt{\frac{40}{2}} = \sqrt{20}\ \Rightarrow\ T = \frac{2\pi}{\omega} = \frac{2\pi}{\sqrt{20}} = \frac{\pi}{\sqrt{x}}\)",
    r"\(x = 5\)"))

paper.save()
