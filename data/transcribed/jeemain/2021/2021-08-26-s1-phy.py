"""26 Aug 2021 Shift 1, Physics (Q1-Q20 single choice, Q21-Q30 numerical), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-26-s1-phy")
q, img, at = paper.q, paper.img, paper.at

NUM = "The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here."

at(2)

q(1, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Identify the logic operation carried out by the given circuit",
    img(1, 2, (420, 300, 770, 415), "two NAND-type gates, one with input A and one with input B, with outputs X and Y feeding the two inputs of an AND gate whose output is Z")),
  opts("NOR", "OR", "NAND", "AND"),
  ["A"],
  p(img(1, 2, (170, 525, 710, 700), "the same circuit with the outputs of the two inverting gates marked A-bar and B-bar, which feed the AND gate; the output is A-bar . B-bar = A + B"),
    "NOR GATE"))

q(2, "Thermodynamics",
  p(r"An electric appliance supplies 6000 J/min heat to the system. If the system delivers a power of 90 W. How long it would take to increase the internal energy by \(2.5 \times 10^3\) J ?"),
  opts(r"\(4.1 \times 10^1\) s", r"\(2.4 \times 10^3\) s", r"\(2.5 \times 10^2\) s", r"\(2.5 \times 10^1\) s"),
  ["C"],
  p(img(2, 2, (170, 1078, 430, 1215), "a gas in a cylinder with a piston; heat is supplied to it at 6000 J/min"),
    r"\(= \frac{6000}{60}\) J/s \(= 100\) J/s",
    r"\(\Delta U = Q - w\)",
    r"\(2500 = 100t - 90t\)",
    r"\(t = 250\) s"))

at(3)

q(3, "Mechanical Properties of Fluids",
  p(r"Two narrow bores of diameter 5.0 mm and 8.0 mm are joined together to form a U-shaped tube open at both ends. If this U-tube contains water, what is the difference in level of two limbs of the tube?",
    r"[Take surface tension of water \(T = 7.3 \times 10^{-2}\) Nm<sup>&minus;1</sup>, angle of contact = 0, g = 10 ms<sup>&minus;2</sup> and density of water = \(1.0 \times 10^3\) kg m<sup>&minus;3</sup>]"),
  opts("4.97 mm", "2.19 mm", "5.34 mm", "3.62 mm"),
  ["B"],
  p(img(3, 3, (170, 540, 640, 760), "a U-tube with a narrow left limb and a wider right limb containing water; the water surface in the narrow limb is higher by a height delta h than in the wide limb, with the pressures just below each meniscus marked"),
    r"\(P_0 - \frac{2T}{R_1} + h_1\rho g = P_0 - \frac{2T}{R_2} + h_2\rho g\)",
    r"\((h_1 - h_2)\rho g = 2T\left[\frac{1}{\frac{5}{2} \times 10^{-3}} - \frac{1}{\frac{8}{2} \times 10^{-3}}\right]\);  \(h_1 - h_2 = \frac{2 \times 7.3 \times 10^{-2}}{1000 \times 10 \times 10^{-3}} \times \frac{3}{20} = 2.19\) mm"))

q(4, "Experimental Skills",
  p(r"In a Screw Gauge, fifth division of the circular scale coincides with the reference line when the ratchet is closed. There are 50 divisions on the circular scale, and the main scale moves by 0.5 mm on a complete rotation. For a particular observation the reading on the main scale is 5 mm and the 20<sup>th</sup> division of the circular scale coincides with reference line. Calculate the true reading."),
  opts("5.00 mm", "5.20 mm", "5.25 mm", "5.15 mm"),
  ["D"],
  p(r"L.C. of screw Gauge \(= \frac{0.5}{50} = 0.01\) mm",
    r"Zero error of screw Gauge \(= 5 \times\) L.C. \(= 5 \times 0.01 = 0.05\) mm",
    r"Reading of screw gauge = main scale reading + circular scale reading \(\times\) L.C. &minus; Zero error",
    r"\(= 5 + 20 \times 0.01 - 0.05 = 5.15\) mm"))

at(4)

q(5, "Ray Optics and Optical Instruments",
  p(r"Car B overtakes another car A at relative speed of 40 ms<sup>&minus;1</sup>. How fast will the image of car B appear to move in the mirror of focal length 10 cm fitted in car A, when the car B is 1.9 m away from car A?"),
  opts(r"0.2 ms<sup>&minus;1</sup>", r"40 ms<sup>&minus;1</sup>", r"0.1 ms<sup>&minus;1</sup>", r"4 ms<sup>&minus;1</sup>"),
  ["C"],
  p(r"\(u = -1.9\) m",
    r"\(f = 10\) cm",
    r"\(m = \frac{f}{f - u} = \frac{10}{10 - (-190)}\)",
    r"\(m = \frac{10}{200} = \frac{1}{20}\)",
    r"\(V_I = -m^2 V_0 = -\left(\frac{1}{20}\right)^2 \times 40\)",
    r"\(V_I = -0.1\) m/s"))

q(6, "Electric Charges and Fields",
  p(r"A solid metal sphere of radius R having charge q is enclosed inside the concentric spherical shell of inner radius a and outer radius b as shown in figure. The approximate variation electric field \(\vec{E}\) as a function of distance r from centre O is given by:",
    img(6, 4, (530, 790, 705, 950), "a solid metal sphere of radius R with centre O, enclosed by a concentric spherical shell of inner radius a and outer radius b")),
  [{"label": "A", "body": img(6, 4, (200, 960, 495, 1150), "graph of E against r with R, a, b marked on the r axis: E rises from zero to a peak at r = R, drops to zero at r = R and stays zero up to r = b, where it jumps up and then decays")},
   {"label": "B", "body": img(6, 4, (630, 980, 905, 1150), "graph of E against r with R, a, b marked: E is zero up to r = R, then jumps up at R and decays continuously, tending to zero for large r")},
   {"label": "C", "body": img(6, 4, (200, 1175, 515, 1345), "graph of E against r with R, a, b marked: E is zero up to r = R, jumps up at R and decays to zero by r = a, stays zero between a and b, then jumps up at b and decays again")},
   {"label": "D", "body": img(6, 4, (630, 1180, 905, 1345), "graph of E against r with R, a, b marked: E is zero up to r = b, then jumps up at b and decays")}],
  ["C"],
  p(r"\(0 \lt r \lt R\) &nbsp; \(E = 0\)",
    r"\(R \le r \le a\) &nbsp; \(E = \frac{KQ}{r^2}\)",
    r"\(a \lt r \le b\) &nbsp; \(E = 0\)",
    r"\(r > b\) &nbsp; \(E = \frac{kQ}{r^2}\)"))

at(5)

q(7, "Current Electricity",
  p(r"In the given figure, the emf of the cell is 2.2 V and if internal resistance is 0.6 \(\Omega\). Calculate the power dissipated in the whole circuit :",
    img(7, 5, (460, 435, 655, 620), "a cell of emf 2.2 V and internal resistance 0.6 ohm connected across points A and B, between which four resistors of 4, 4, 2, 8, 8 and 8 ohm are joined in a network")),
  opts("0.65 W", "4.4 W", "1.32 W", "2.2 W"),
  ["D"],
  p(img(7, 5, (190, 705, 1020, 1000), "the circuit redrawn as 4, 6, 12 and 8 ohm resistors in parallel with the 2.2 V cell and 0.6 ohm internal resistance, then as one 48/30 ohm resistor in series with the cell and 0.6 ohm, then as a single 2.2 ohm resistor across the 2.2 V cell"),
    r"\(P = \frac{V^2}{R}\), &nbsp; \(P = \frac{(2.2)^2}{2.2} = 2.2\) W"))

q(8, "Electromagnetic Induction",
  p(r"An inductor coil stores 64 J of magnetic field energy and dissipates energy at the rate of 640 W when a current of 8 A is passed through it. If this coil is joined across an ideal battery, find the time constant of the circuit in seconds :"),
  opts("0.8", "0.125", "0.4", "0.2"),
  ["D"],
  p(img(8, 6, (190, 140, 470, 330), "a series circuit of a resistor R, an inductor L and a battery E carrying a current of 8 A"),
    r"\(U = \frac{1}{2}LI^2\)",
    r"\(64 = \frac{1}{2} \cdot L \cdot (8)^2 \Rightarrow L = 2\) H",
    r"and \(P = I^2R\)",
    r"\(640 = (8)^2 \cdot R \Rightarrow R = 10\ \Omega\)",
    "time constant",
    r"\(\tau = \frac{L}{R} = \frac{2}{10} = 0.2\)"))

at(6)

q(9, "Electrostatic Potential and Capacitance",
  p(r"The material filled between the plates of a parallel plate capacitor has resistivity 200 \(\Omega\)m. The value of capacitance of the capacitor is 2pF. If a potential difference of 40 V is applied across the plates of the capacitor, then the value of leakage current following out of the capacitor is: (given the value of relative permittivity of material is 50)"),
  opts(r"9.0 \(\mu\)A", "9.0 mA", "0.9 mA", r"0.9 \(\mu\)A"),
  ["C"],
  p(img(9, 6, (190, 940, 470, 1165), "a parallel plate capacitor of plate area A and separation d connected to a 40 V battery"),
    r"\(\rho = 200\ \Omega\)m",
    r"\(K = 50\)",
    r"\(C = \frac{\epsilon_0 KA}{d} = 2 \times 10^{-12}\) f",
    r"\(R = \frac{\rho d}{A}\)",
    r"\(I = \frac{V}{R} = \frac{AV}{\rho d} = \frac{V}{\rho} \cdot \frac{C}{\epsilon_0 K} = \frac{40}{200} \times \frac{2 \times 10^{-12}}{8.85 \times 10^{-12} \times 50} = 0.9\) mA"))

at(7)

q(10, "Dual Nature of Radiation and Matter",
  p(r"In a photoelectric experiment ultraviolet light of wavelength 280 nm used with lithium cathode having work function \(\phi = 2.5\) eV. If the wavelength of incident light is switched to 400 nm, find out the change in the stopping potential. (\(h = 6.63 \times 10^{-34}\) Js, \(c = 3 \times 10^8\) ms<sup>&minus;1</sup>)"),
  opts("0.6 V", "1.1 V", "1.3 V", "1.9 V"),
  ["C"],
  p(r"\(eV_0 = \frac{hc}{\lambda} - \phi\)",
    r"\(eV_1 = \frac{hc}{280\,\text{nm}} - \phi\)",
    r"\(eV_2 = \frac{hc}{400\,\text{nm}} - \phi\)",
    r"\(e(V_1 - V_2) = 1240\left(\frac{120}{280 \times 400}\right) = 1.3\) eV"))

q(11, "Laws of Motion",
  p(r"The initial mass of a rocket is 1000 kg. Calculate at what rate the fuel should be burnt so that rocket is given an acceleration of 20 ms<sup>&minus;2</sup>. The gases come out at a relative speed of 500 ms<sup>&minus;1</sup> with respect to the rocket: [Use g = 10 m/s<sup>2</sup>]"),
  opts(r"\(6.0 \times 10^2\) kg s<sup>&minus;1</sup>", r"500 kg s<sup>&minus;1</sup>", r"10 kg s<sup>&minus;1</sup>", r"60 kg s<sup>&minus;1</sup>"),
  ["D"],
  p(r"\(f_T - mg = ma\)",
    r"\(\frac{dm}{dt}v_r = mg + ma\)",
    r"\(\frac{dm}{dt} 500 = 1000\,(10 + 20)\)",
    r"\(\frac{dm}{dt} = 60\) Kg/s"))

at(8)

q(12, "Motion in a Plane",
  p(r"The magnitude of vector \(\overrightarrow{OA}\), \(\overrightarrow{OB}\) and \(\overrightarrow{OC}\) in the given figure are equal. The direction of \(\overrightarrow{OA} + \overrightarrow{OB} - \overrightarrow{OC}\) with x-axis will be:",
    img(12, 8, (460, 250, 650, 450), "vectors from the origin O: OA at 30 degrees above the +x axis, OB at 60 degrees below the +x axis, and OC in the second quadrant making 45 degrees with the -x axis")),
  opts(r"\(\tan^{-1}\frac{(1 + \sqrt{3} - \sqrt{2})}{(1 - \sqrt{3} - \sqrt{2})}\)",
       r"\(\tan^{-1}\frac{(1 - \sqrt{3} - \sqrt{2})}{(1 + \sqrt{3} + \sqrt{2})}\)",
       r"\(\tan^{-1}\frac{(\sqrt{3} - 1 + \sqrt{2})}{(1 + \sqrt{3} + \sqrt{2})}\)",
       r"\(\tan^{-1}\frac{(\sqrt{3} - 1 + \sqrt{2})}{(1 + \sqrt{3} - \sqrt{2})}\)"),
  ["B"],
  p(r"\(\overrightarrow{OA} = R[\cos 30^\circ \hat{i} + \sin 30^\circ \hat{j}]\)",
    r"\(\overrightarrow{OB} = R[\cos 60^\circ \hat{i} + (-\sin 60^\circ)\hat{j}]\)",
    r"\(\overrightarrow{OC} = R[-\cos 45^\circ \hat{i} + \sin 45^\circ \hat{j}]\)",
    r"\(\overrightarrow{OA} + \overrightarrow{OB} - \overrightarrow{OC} = R\left[\frac{1}{2} + \frac{\sqrt{3}}{2} + \frac{1}{\sqrt{2}}\right]\hat{i} + R\left[\frac{1}{2} - \frac{\sqrt{3}}{2} - \frac{1}{\sqrt{2}}\right]\hat{j}\)",
    "angle with the x&ndash;axis",
    r"\(\tan\alpha = \frac{\frac{1}{2} - \frac{\sqrt{3}}{2} - \frac{1}{\sqrt{2}}}{\frac{1}{2} + \frac{\sqrt{3}}{2} + \frac{1}{\sqrt{2}}} = \frac{1 - \sqrt{3} - \sqrt{2}}{1 + \sqrt{3} + \sqrt{2}}\)",
    r"\(\alpha = \tan^{-1}\left[\frac{1 - \sqrt{3} - \sqrt{2}}{1 + \sqrt{3} + \sqrt{2}}\right]\)"))

q(13, "Moving Charges and Magnetism",
  p(r"The fractional change in the magnetic field intensity at distance 'r' from centre on the axis of current carrying coil of radius 'a' to the magnetic field intensity at centre of the same coil is : (Take r &lt; a)"),
  opts(r"\(\frac{2}{3}\frac{r^2}{a^2}\)", r"\(\frac{3}{2}\frac{r^2}{a^2}\)", r"\(\frac{2}{3}\frac{a^2}{r^2}\)", r"\(\frac{3}{2}\frac{a^2}{r^2}\)"),
  ["B"],
  p(r"\(B_{axis} = \frac{\mu_0 iR^2}{2(R^2 + x^2)^{3/2}}\)",
    r"\(B_{centre} = \frac{\mu_0 i}{2R}\)",
    r"\(\therefore B_{axis} = \frac{\mu_0 i a^2}{2(a^2 + r^2)^{3/2}}\)",
    r"\(\therefore\) fractional change in magnetic field \(= \frac{\frac{\mu_0 i}{2a} - \frac{\mu_0 i a^2}{2(a^2 + r^2)^{3/2}}}{\frac{\mu_0 i}{2a}} = 1 - \frac{1}{\left[1 + \left(\frac{r^2}{a^2}\right)\right]^{3/2}}\)",
    r"\(\approx 1 - \left[1 - \frac{3}{2}\frac{r^2}{a^2}\right] = \frac{3}{2}\frac{r^2}{a^2}\)"))

at(9)

q(14, "Current Electricity",
  p(r"What equal length of an iron wire a copper-nickel alloy wire, each of 2 mm diameter connected parallel to give an equivalent resistance of 3 \(\Omega\)?",
    r"[Given resistivities of iron and copper-nickel alloy wire are 12 \(\mu\Omega\) cm and 51 \(\mu\Omega\) cm respectively]"),
  opts("82 m", "97 m", "110 m", "90 m"),
  ["B"],
  p(r"\(\frac{R_1 R_2}{R_1 + R_2} = 3\ \Omega\)",
    r"\(\frac{\rho_1 \rho_2}{\rho_1 + \rho_2} \times \frac{\ell}{A} = 3\ \Omega\); &nbsp; \(\ell = 3 \times A \times \frac{(\rho_1 + \rho_2)}{\rho_1 \rho_2} = \frac{3 \times \pi (10^{-3})^2 \times 63 \times 10^{-8}}{12 \times 51 \times 10^{-16}}\); &nbsp; \(\ell = 97\) m"))

q(15, "Alternating Current",
  p(r"A series LCR circuit driven by 300 V at frequency of 50 Hz contains a resistance R = 3 k\(\Omega\), an inductor of inductive reactance \(X_L = 250\,\pi\ \Omega\) and an unknown capacitor. The value of capacitance to maximize the average power should be: (take \(\pi^2 = 10\))"),
  opts(r"4 \(\mu\)F", r"400 \(\mu\)F", r"40 \(\mu\)F", r"25 \(\mu\)F"),
  ["A"],
  p("At resonance",
    r"\(X_C = X_L\)",
    r"\(\frac{1}{\omega C} = \omega L\)",
    r"\(\frac{1}{\omega C} = 250\,\pi\)",
    r"\(\omega = 2\pi f = 2\pi \times 50 = 100\pi\)",
    r"\(C = \frac{1}{100\,\pi \times 250\,\pi} = 4\,\mu\)F"))

at(10)

q(16, "Kinetic Theory",
  p(r"The rms speed of the molecules of Hydrogen, Oxygen and Carbon dioxide at the same temperature are \(V_H\), \(V_O\) and \(V_C\) respectively then :"),
  opts(r"\(V_H > V_O > V_C\)", r"\(V_H = V_O > V_C\)", r"\(V_C > V_O > V_H\)", r"\(V_H = V_O = V_C\)"),
  ["A"],
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{M}} \propto \frac{1}{\sqrt{M}}\)",
    r"\(M_{\mathrm{H_2}} \lt M_{\mathrm{O_2}} \lt M_{\mathrm{CO_2}}\)",
    r"\(V_{\mathrm{H_2}} > V_{\mathrm{O_2}} > V_{\mathrm{CO_2}}\)"))

q(17, "Atoms",
  p(r"A particular hydrogen like ion radiation of frequency \(2.92 \times 10^{15}\) Hz when it makes transition from n = 3 to n = 1. The frequency in Hz of radiation emitted in transition from n = 2 to n = 1 will be:"),
  opts(r"\(6.57 \times 10^{15}\)", r"\(2.46 \times 10^{15}\)", r"\(4.38 \times 10^{15}\)", r"\(0.44 \times 10^{15}\)"),
  ["B"],
  p(r"\(h\upsilon = E_0 z^2\left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\)",
    r"\(\therefore \upsilon \propto \left[\frac{1}{n_1^2} - \frac{1}{n_2^2}\right]\)",
    r"\(\frac{2.19 \times 10^{15}}{\upsilon} = \frac{\left[\frac{1}{1} - \frac{1}{9}\right]}{\left[\frac{1}{1} - \frac{1}{4}\right]}\)",
    r"\(\upsilon = 2.19 \times 10^{15} \times \frac{3}{4} \times \frac{9}{8}\)",
    r"\(\upsilon = 2.46 \times 10^{15}\) Hz"),
  note="The working prints the given frequency as 2.19 x 10^15 Hz, but the question gives 2.92 x 10^15 Hz (and 2.92 x 10^15 x 27/32 = 2.46 x 10^15 Hz is the printed answer); the working is typed as printed. The answer is not affected.")

at(11)

q(18, "Gravitation",
  p("Inside a uniform spherical shell:",
    "(a) The gravitation field is zero",
    "(b) The gravitational potential is zero",
    "(c) The gravitational field is same everywhere.",
    "(d) the gravitational potential is same everywhere.",
    "(e) all of the above",
    "Choose the most appropriate answer from the options given below:"),
  opts("(b), (c), and (d) only", "(e) only", "(a), (c) and (d) only", "(a), (b) and (c) only"),
  ["C"],
  p("Gravitational potential due to uniform spherical shell",
    img(18, 11, (170, 690, 420, 1020), "a uniform spherical shell of mass m and radius R, and below it the graph of potential V against r: constant at the negative value -Gm/R inside the shell, and rising towards zero as 1/r outside"),
    "Gravitational field due to uniform spherical shell",
    img(18, 11, (160, 1075, 390, 1380), "a uniform spherical shell of mass m and radius R, and below it the graph of field g against r: zero inside the shell, and falling as 1/r squared outside")))

at(12)

q(19, "Units and Measurement",
  p(r"If E, L, M and G denote the quantities as energy, angular momentum, mass and constant of gravitation respectively, then the dimension of P in the formula \(P = EL^2M^{-5}G^{-2}\) are:"),
  opts(r"\([M^1L^1T^{-2}]\)", r"\([M^{-1}L^{-1}T^2]\)", r"\([M^0L^1T^0]\)", r"\([M^0L^0T^0]\)"),
  ["D"],
  p(r"\(P = EL^2M^{-5}G^{-2}\)",
    r"\(P = [ML^2T^{-2}]\,[ML^2T^{-1}]^2\,[M^{-5}]\,[M^{-1}L^3T^{-2}]^{-2}\)",
    r"\(P = [M^0L^0T^0]\)"))

q(20, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"<strong>Statement-I :</strong> By doping semiconductor with pentavalent material, the density increases.",
    r"<strong>Statement-II:</strong> The n-type semiconductor has net negative charge.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both Statement I and Statement II are false.", "Both Statement I and Statement II are true.",
       "Statement I is false but Statement II is true.", "Statement I is true but Statement II is false."),
  ["D"],
  p(r"Pentavalent material have excess free \(e^-\) So \(e^-\) density increases but overall semiconductor is neutral."))

q(21, "Waves",
  p(r"A source and a detector move away from each other in absence of wind with a speed of 20 m/s with respect to the ground. If the detector detects a frequency of 1800 Hz of the sound coming from the source, then the original frequency of source considering speed of sound in air 340 m/s will be _____ Hz."),
  [], {"value": 2025, "tolerance": 0},
  p(r"\(f' = f\left(\frac{v - v_0}{v + v_s}\right)\)",
    r"\(1800 = f\left[\frac{340 - 20}{340 + 20}\right]\)",
    r"\(f = \frac{1800 \times 360}{320}\)",
    r"\(f = 2050\) Hz"),
  note=NUM + " The working ends with 2050 Hz but 1800 x 360 / 320 = 2025, which is the printed answer; the working is typed as printed.")

at(13)

q(22, "Mechanical Properties of Fluids",
  p(r"A soap bubble of radius 3 cm is formed inside the another soap bubble of radius 6 cm. The radius of an equivalent soap bubble which has the same excess pressure as inside the smaller bubble with respect to the atmospheric pressure is_____cm."),
  [], {"value": 2, "tolerance": 0},
  p(img(22, 13, (175, 360, 470, 565), "a soap bubble with a point inside it at pressure P0 + 4T/R"),
    r"\(P_0 + \frac{4T}{6} + \frac{4T}{3} = P_0 + \frac{4T}{R}\)",
    r"\(\frac{1}{6} + \frac{1}{3} = \frac{1}{R}\)",
    r"\(R = 2\) cm"),
  note=NUM)

q(23, "Electromagnetic Waves",
  p(r"An amplitude modulated wave is represented by \(C_m(t) = 10\,(1 + 0.2\cos 12560t)\sin(111 \times 10^4 t)\) volts. The modulating frequency in kHz will be_____."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(C_m = A_C\left[1 + \frac{A_m}{A_C}\sin 2\pi f_m t\right]\)",
    r"\(2\pi f_m = 12560\)",
    r"\(f_m = 2000\) Hz \(= 2\) KHz"),
  note=NUM)

q(24, "Electromagnetic Waves",
  p(r"The electric field in a plane electromagnetic wave is given by",
    r"\(\vec{E} = 200\cos\left[\left(\frac{0.5 \times 10^3}{\text{m}}\right)x - \left(1.5 \times 10^{11}\,\frac{\text{rad}}{\text{s}} \times t\right)\right]\frac{\text{v}}{\text{m}}\hat{j}\)  If this wave falls normally on a perfectly reflecting surface having an area of 100 cm<sup>2</sup>. If the radiation pressure exerted by the E. M. wave on the surface during a 10 minute exposure is \(\frac{x}{10^9}\frac{\text{N}}{\text{m}^2}\). Find the value of x."),
  [], {"value": 354, "tolerance": 0},
  p(r"\(E_0 = 200\)",
    r"\(I = \frac{1}{2}\epsilon_0 E_0^2 \cdot C\)",
    "Radiation pressure",
    r"\(P = \frac{2I}{C} = \left(\frac{2}{C}\right)\left(\frac{1}{2}\epsilon_0 E_0^2 C\right) = \epsilon_0 E_0^2 = 8.85 \times 10^{-12} \times 200^2 = 8.85 \times 10^{-8} \times 4 = \frac{354}{10^9}\)"),
  note=NUM)

at(14)

q(25, "Magnetism and Matter",
  p(r"Two short magnetic dipoles \(m_1\) and \(m_2\) each having magnetic moment of 1 Am<sup>2</sup> are placed at point O and P respectively. The distance between OP is 1 meter. The torque experienced by the magnetic dipole \(m_2\) due to the presence of \(m_1\) is _____\(\times 10^{-7}\) Nm.",
    img(25, 14, (530, 510, 680, 600), "dipole m1 at point O pointing up, and dipole m2 at point P, 1 m to the right of O, pointing to the right")),
  [], {"value": 1, "tolerance": 0},
  p(img(25, 14, (180, 625, 380, 745), "dipole m1 pointing up, dipole m2 pointing to the right, and the field B1 of m1 at m2 pointing down"),
    r"\(\vec{\tau} = \vec{M}_2 \times \vec{B}_1\)",
    r"\(\tau = M_2B_1\sin 90^\circ = 1 \times \frac{\mu_0}{4\pi}\frac{M}{(1)^3}1 = 10^{-7}\) N.m"),
  note=NUM)

q(26, "Motion in a Straight Line",
  p(r"Two spherical balls having equal masses with radius of 5 cm each are thrown upwards along the same vertical direction at an interval of 3s with the same initial velocity of 35 m/s, then these balls collide at a height of _____m. (take g = 10 m/s<sup>2</sup>)"),
  [], {"value": 50, "tolerance": 0},
  p(r"\(S_1 = S_2\)",
    r"\(35t + \frac{1}{2}(-g)t^2 = 35(t - 3) + \frac{1}{2}(-g)(t - 3)^2\)",
    r"\(35t - \frac{1}{2}gt^2 = 35t - 35 \times 3 - \frac{1}{2}g(t^2 - 6t + 9)\)",
    r"\(35 \times 3 + 45 = 30\,t\)",
    r"\(t = \frac{150}{30} = 5\)",
    r"height \(h = 35 \times 5 - \frac{1}{2} \times 10 \times 5^2\)",
    r"\(h = 175 - 125 = 50\) m"),
  note=NUM)

at(15)

q(27, "Wave Optics",
  p(r"White light is passed through a double slit and interference is observed on a screen 1.5 m away. The separation between the slits is 0.3 mm. The first violet and red fringes are formed 2.0 mm and 3.5 mm away from the central white fringes. The difference in wavelength of red and violet light is_____nm."),
  [], {"value": 300, "tolerance": 0},
  p(r"\(y_1 = \frac{\lambda_r D}{d}\)",
    r"\(y_2 = \frac{\lambda_v D}{d}\)",
    r"\(\lambda_r - \lambda_v = (y_1 - y_2)\frac{d}{D} = (3.5 - 2)\) mm \(\times \frac{0.3\,\text{mm}}{1.5\,\text{m}} = 300\) nm"),
  note=NUM)

q(28, "Work, Energy and Power",
  p(r"A uniform chain of length 3 meter and mass 3 kg overhangs a smooth table with 2 meter laying on the table. If k is the kinetic energy of the chain in joule as it completely slips off the table, then the value of k is _____."),
  [], {"value": 40, "tolerance": 0},
  p(img(28, 15, (170, 840, 680, 1190), "a chain on a table with 1 m hanging over the edge (centre of mass 0.5 m below the table top, mass 1 kg, U = 0 at the table top), and the same chain fully hanging, 3 m long, with its centre of mass 1.5 m below the table top"),
    r"Apply conservation of energy \(U_i + K_i = U_f + K_f\)",
    r"\(-1 \times 10 \times \left(\frac{1}{2}\right) + 0 = -3 \times 10 \times 1.5 + KE\)",
    r"K.E. \(= 45 - 5\)",
    r"K.E. \(= 40\) J"),
  note=NUM + " The question says 2 m lies on the table, but the working and answer treat 1 m as overhanging and 2 m on the table, matching the figure.")

at(16)

q(29, "System of Particles and Rotational Motion",
  p("Consider a badminton racket with length scales as shown in the figure.",
    img(29, 16, (460, 195, 770, 380), "a badminton racket: a handle of length 6r from end A to a circular head of diameter 2r, with the axis of rotation perpendicular to the handle at a distance r/2 from A"),
    r"If the mass of the linear and circular portions of the badminton racket are same (M) and the mass of the threads are negligible, the moment of inertia of the racket about an axis perpendicular to the handle and in the plane of the ring at, \(\frac{r}{2}\) distance from the end A of the handle will be_____\(Mr^2\)."),
  [], {"value": 52, "tolerance": 0},
  p(r"\(I_A = \left[\frac{Mr^2}{2} + M\left(7r - \frac{r}{2}\right)^2\right] + \left[\frac{M(6r)^2}{12} + \left(M\left(3r - \frac{r}{2}\right)^2\right)\right]\)",
    r"\(= \left[\frac{Mr^2}{2} + M\frac{(169)r^2}{4}\right] + \left[M3r^2 + \frac{M25r^2}{4}\right] = \frac{171Mr^2}{4} + \frac{37Mr^2}{4} = \frac{208}{4}Mr^2 = 52Mr^2\)"),
  note=NUM)

q(30, "Waves",
  p(r"Two travelling waves produces a standing wave represented by equation. \(y = 1.0\) mm \(\cos(1.57\ \text{cm}^{-1})x\,\sin(78.5\ \text{s}^{-1})t\). The node closest to the origin in the region x &gt; 0 will be at x =_______cm."),
  [], {"value": 1, "tolerance": 0},
  p("At Node",
    r"\(y = 0\)",
    r"\(1\cos(1.57x)\sin(178.5)t = 0\)",
    r"\(\cos(1.57x) = 0\)",
    r"\(1.57\,x = \frac{\pi}{2}\)",
    r"\(x = 1\) cm"),
  note=NUM + " The working prints the time factor as sin(178.5)t instead of sin(78.5)t; this does not affect the answer.")

paper.save()
