"""27 Jan 2024 Shift 2, Physics (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-27-s2-phy")
q, img, at = paper.q, paper.img, paper.at


at(1)

q(1, "Mechanical Properties of Solids",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> The property of body, by virtue of which it tends to regain its original shape when the external force is removed, is Elasticity.",
    "<strong>Reason (R):</strong> The restoring force depends upon the bonded inter atomic and inter molecular force of solid.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below."),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "(A) is false but (R) is true",
       "(A) is true but (R) is false",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)"),
  ["A"],
  p("The elasticity is responsible for shape regain of material and it is caused due to inter atomic bond and intermolecular bond."))

q(2, "Current Electricity",
  p(r"Three voltmeters, all having different internal resistance are joined as shown in figure when some potential difference is applied across A and B, their reading are V<sub>1</sub>, V<sub>2</sub> and V<sub>3</sub>. Choose the correct option.",
    img(2, 1, (415, 800, 805, 962), "V1 and V2 in series in the upper branch, in parallel with V3 in the lower branch, between terminals A and B")),
  opts(r"\(V_1 + V_2 \gt V_3\)", r"\(V_1 = V_2\)", r"\(V_1 \ne V_3 - V_2\)", r"\(V_1 + V_2 = V_3\)"),
  ["D"],
  p(r"V<sub>1</sub> and V<sub>2</sub> are in series and they are in parallel with V<sub>3</sub>.",
    r"\(\therefore V_1 + V_2 = V_3\)"))

q(3, "Electrostatic Potential and Capacitance",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> Work done by electric field on moving a positive charge on an equipotential surface is always zero.",
    "<strong>Reason (R):</strong> Electric lines of forces are always perpendicular to equipotential surfaces.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts("(A) is correct but (R) not correct",
       "(A) is not correct but (R) is correct",
       "Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "Both (A) and (R) are true and (R) is not the correct explanation of (A)"),
  ["C"],
  p(r"The potential on an equipotential surface remains same everywhere, so no work is needed to move any charged particle and \(\vec{E}\) is perpendicular to equipotential surface."))

at(2)

q(4, "Alternating Current",
  p(r"Primary side of a transformer is connected to 230 V, 50 Hz supply. Turns ratio of primary to secondary winding is 10 : 1. Load resistance connected to secondary side is 46 Ω. The power consumed in it is"),
  opts("10.0 W", "12.0 W", "11.5 W", "12.5 W"),
  ["C"],
  p(r"\(\because \frac{N_p}{N_s} = \frac{V_p}{V_s}\)",
    r"\(\Rightarrow V_s = 23\) V",
    r"\(\Rightarrow \text{Power} = \frac{V_s^2}{R} = 11.5\) W"))

q(5, "Moving Charges and Magnetism",
  p(r"A current of 200 μA deflects the coil of a moving coil galvanometer through 60°. The current to cause deflection through \(\frac{\pi}{10}\) radian is"),
  opts("120 μA", "180 μA", "30 μA", "60 μA"),
  ["D"],
  p(r"\(i \propto \theta\) (angle of deflection)",
    r"Current \(i = \frac{200\ \mu\text{A}}{\left(\frac{\pi}{3}\right)} \times \frac{\pi}{10} = 60\ \mu\text{A}\)"))

q(6, "Dual Nature of Radiation and Matter",
  p("The threshold frequency of a metal with work function 6.63 eV is :"),
  opts(r"\(1.6 \times 10^{15}\) Hz", r"\(16 \times 10^{12}\) Hz", r"\(1.6 \times 10^{12}\) Hz", r"\(16 \times 10^{15}\) Hz"),
  ["A"],
  p(r"Here \(\phi = 6.63\) eV, \(h = 6.63 \times 10^{-34}\) J s",
    r"\(\nu = \frac{\phi}{h} = 1.6 \times 10^{15}\) Hz"))

q(7, "Laws of Motion",
  p("Given below are two statements:",
    "<strong>Statement (I):</strong> The limiting force of static friction depends on the area of contact and independent of material.",
    "<strong>Statement (II):</strong> The limiting force of kinetic friction is independent of the area of contact and depends on materials.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct"),
  ["B"],
  p("Friction force is independent of area and it only depends on nature of material in contact."))

q(8, "Motion in a Straight Line",
  p(r"A bullet is fired into a fixed target loses one third of its velocity after travelling 4 cm. It penetrates further \(D \times 10^{-3}\) m before coming to rest. The value of D is"),
  opts("5", "3", "4", "2"),
  ["A", "B", "C", "D"],
  p("No option is correct.",
    r"\(v = \frac{2u}{3}\)",
    r"\(v^2 - u^2 = 2a(0.04)\)",
    r"\(-\frac{5}{9}u^2 = 2a \times (0.04)\)",
    r"\(-\frac{u^2}{2a} = \frac{9}{5} \times 0.04\)",
    r"\(\therefore\) distance travelled further \(= \frac{9}{5} \times 0.04 - 0.04 = 32 \times 10^{-3}\)",
    r"D = 32",
    "None of the option is correct."),
  status="BONUS",
  key="Career Point: Bonus (no option is correct)",
  note="Bonus: 5u²/9 = 2a(4 cm) and 4u²/9 = 2aD give D = 3.2 cm = 32 × 10⁻³ m; none of the options (5, 3, 4, 2) matches.")

at(3)

q(9, "Oscillations",
  p(r"A ball suspended by a thread swings in a vertical plane so that its magnitude of acceleration in the extreme position and lowest position are equal. The angle (θ) of thread deflection in the extreme position will be :"),
  opts(r"\(2\tan^{-1}\left(\frac{1}{2}\right)\)", r"\(\tan^{-1}\left(\sqrt{2}\right)\)",
       r"\(\tan^{-1}\left(\frac{1}{2}\right)\)", r"\(2\tan^{-1}\left(\frac{1}{\sqrt{5}}\right)\)"),
  ["A"],
  p("At extreme position",
    r"\(a_1 = g\sin\theta\)",
    "At mean position",
    r"\(a_2 = \frac{v^2}{\ell}\)",
    r"\(a_2 = 2g(1 - \cos\theta)\)",
    r"\(2g(1 - \cos\theta) = g\sin\theta\)",
    r"\(\tan\frac{\theta}{2} = \frac{1}{2}\)",
    r"\(\theta = 2\tan^{-1}\left(\frac{1}{2}\right)\)"))

q(10, "Current Electricity",
  p(r"Wheatstone bridge principle is used to measure the specific resistance (S<sub>1</sub>) of given wire, having length L, radius r. If X is the resistance of wire, then specific resistance is; \(S_1 = X\left(\frac{\pi r^2}{L}\right)\). If the length of the wire gets doubled, then the value of specific resistance will be"),
  opts(r"\(S_1\)", r"\(\frac{S_1}{2}\)", r"\(\frac{S_1}{4}\)", r"\(2S_1\)"),
  ["A"],
  p(r"\(S_1 = X\left(\frac{\pi r^2}{L}\right)\)",
    "Specific resistance is independent of the other factors. So, it will remain same."))

at(4)

q(11, "Kinetic Theory",
  p("The total kinetic energy of 1 mole of oxygen at 27°C is",
    "[Use universal gas constant (R) = 8.31 J/mole K]"),
  opts("6232.5 J", "5670.5 J", "5942.0 J", "6845.5 J"),
  ["A"],
  p(r"Kinetic energy \(= \frac{5}{2}RT\)",
    r"\(= \frac{5}{2} \times 8.31 \times 300\)",
    r"= 6232.5 J"))

q(12, "System of Particles and Rotational Motion",
  p(r"A heavy iron bar of weight 12 kg is having its one end on the ground and the other on the shoulder of a man. The rod makes an angle 60° with the horizontal, the weight experienced by the man is :"),
  opts(r"\(6\sqrt{3}\) kg", "12 kg", "3 kg", "6 kg"),
  ["C"],
  p("Net torque about point of contact on ground",
    r"\(\tau_{net} = 0\)",
    img(12, 4, (195, 545, 515, 795), "bar resting on the ground at 60° with the horizontal, normal force N at its upper end perpendicular to the bar, weight mg at its middle"),
    r"\(N\ell = mg \times \frac{\ell}{2}\cos 60^\circ\)"))

q(13, "Thermodynamics",
  p(r"During an adiabatic process, the pressure of a gas is found to be proportional to the cube of its absolute temperature. The ratio of \(\frac{C_p}{C_v}\) for the gas is :"),
  opts(r"\(\frac{7}{5}\)", r"\(\frac{5}{3}\)", r"\(\frac{3}{2}\)", r"\(\frac{9}{7}\)"),
  ["C"],
  p("Here, process is adiabatic",
    r"and \(P \propto T^3\)",
    r"\(\Rightarrow PT^{-3} = \text{const}\)",
    r"or \(PV^{3/2} = \text{const}\)",
    r"so \(\frac{C_p}{C_v} = \frac{3}{2}\)"))

q(14, "Gravitation",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> The angular speed of the moon in its orbit about the earth is more than the angular speed of the earth in its orbit about the sun.",
    "<strong>Reason (R):</strong> The moon takes less time to move around the earth than the time taken by the earth to move around the sun.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "(A) is false but (R) is true",
       "(A) is true but (R) is false",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)"),
  ["A"],
  p(r"Angular speed of moon \((\omega_m) \gt\) Angular speed of Earth \((\omega_e)\)",
    r"Time period \(T = \frac{2\pi}{\omega}\)",
    "So moon takes less time to move around the earth than earth around sun."))

at(5)

q(15, "Units and Measurement",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> In Vernier caliper if positive zero error exists, then while taking measurements, the reading taken will be more than the actual reading.",
    "<strong>Reason (R):</strong> The zero error in Vernier Calliper might have happened due to manufacturing defect or due to rough handling.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts("(A) is true but (R) is false",
       "Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
       "(A) is false but (R) is true"),
  ["B"],
  p("In case of positive error, measured value will be more than real and it may happen due to manufacturing defect or due to rough handling."))

q(16, "Units and Measurement",
  p(r"The equation of state of a real gas is given by \(\left(P + \frac{a}{V^2}\right)(V - b) = RT\), where P, V and T are pressure, volume and temperature respectively and R is the universal gas constant. The dimensions of \(\frac{a}{b^2}\) is similar to that of :"),
  opts("P", "RT", "R", "PV"),
  ["A"],
  p(r"\(\left(P + \frac{a}{V^2}\right)(V - b) = RT\)",
    r"\([a] = [RTV]\)",
    r"\([b] = \left[\frac{RT}{P}\right]\)",
    r"\([ab] = [RTV^2]\)",
    r"\([PV] = [RT]\)",
    r"Then \(\left[\frac{a}{b^2}\right] = \left[\frac{RTV}{(RT)^2}P^2\right] = [P]\)"))

q(17, "Nuclei",
  p(r"The atomic mass of \(_6\mathrm{C}^{12}\) is 12.000000 u and that of \(_6\mathrm{C}^{13}\) is 13.003354 u. The required energy to remove a neutron from \(_6\mathrm{C}^{13}\), if mass of neutron is 1.008665 u, will be :"),
  opts("49.5 MeV", "62.5 MeV", "6.25 MeV", "4.95 MeV"),
  ["D"],
  p(r"\(_6\mathrm{C}^{13} \longrightarrow {}_6\mathrm{C}^{12} + {}_0\mathrm{n}^1\)",
    r"\(\Delta E = \Delta m c^2\)",
    r"= (0.005311) × 931.5 MeV",
    r"= 4.95 MeV"))

at(6)

q(18, "Electromagnetic Waves",
  p(r"An object is placed in a medium of refractive index 3. An electromagnetic wave of intensity \(6 \times 10^8\) W/m<sup>2</sup> falls normally on the object and it is absorbed completely. The radiation pressure on the object would be (speed of light in free space = \(3 \times 10^8\) m/s):"),
  opts(r"6 Nm<sup>−2</sup>", r"18 Nm<sup>−2</sup>", r"2 Nm<sup>−2</sup>", r"36 Nm<sup>−2</sup>"),
  ["A"],
  p(r"Radiation pressure \(P = \frac{I_0}{C'}\)",
    r"\(= \frac{6 \times 10^8}{\left(\frac{3 \times 10^8}{3}\right)}\)",
    r"= 6 Nm<sup>−2</sup>"))

def tt(ys):
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{y}</td></tr>" for (a, b), y in zip([(0, 0), (0, 1), (1, 0), (1, 1)], ys))
    return f"<table><tr><th>A</th><th>B</th><th>Y</th></tr>{rows}</table>"

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The truth table of the given circuit diagram is :",
    img(19, 6, (190, 500, 665, 645), "A goes to an AND gate together with NOT B; B goes to a second AND gate together with NOT A; the two AND outputs feed an OR gate with output Y")),
  opts(tt("0001"), tt("0110"), tt("1001"), tt("1110")),
  ["B"],
  p(r"\(Y = A \cdot \overline{B} + B \cdot \overline{A}\)",
    tt("0110")))

q(20, "Wave Optics",
  p("When a Polaroid sheet is rotated between two crossed polaroids then the transmitted light intensity will be maximum for a rotation of :"),
  opts("30°", "45°", "60°", "90°"),
  ["B"],
  p(r"\(I = I_0\cos^2\theta \cdot \sin^2\theta\)",
    r"\(I = I_0\left(\frac{2\sin\theta \cdot \cos\theta}{2}\right)^2\)",
    r"\(= \frac{I_0}{4}(\sin 2\theta)^2\)",
    r"\(I \rightarrow \max,\ \sin 2\theta = 1\)",
    r"\(\theta = 45^\circ\)"))

at(7)

q(21, "Waves",
  p("A closed organ pipe 150 cm long gives 7 beats per second with an open organ pipe of length 350 cm, both vibrating in fundamental mode. The velocity of sound is ____ m/s."),
  [],
  {"value": 294, "tolerance": 0},
  p(r"For close pipe: \(n_1 = \frac{V}{4L_1} = \frac{V}{6}\)",
    r"For open pipe: \(n_2 = \frac{V}{2L_2} = \frac{V}{7}\)",
    r"\(n_1 - n_2 = 7\)",
    "V = 294.00 m/s"))

q(22, "Motion in a Straight Line",
  p(r"A body falling under gravity covers two points A and B separated by 80 m in 2 s. The distance of upper point A from the starting point is ______ m (use g = 10 ms<sup>−2</sup>)"),
  [],
  {"value": 45, "tolerance": 0},
  p("Let time taken to reach point A is t,",
    r"Then \(V_A = gt\), \(V_B = gt + 2g\)",
    r"\(80 = (gt)(2) + \frac{1}{2}g(2)^2\)",
    "t = 3 s.",
    r"Distance of point A, \(S = \frac{1}{2}(g)(3)^2 = 45\) m"))

q(23, "Electric Charges and Fields",
  p(r"Two charges of −4 μC and +4 μC are placed at the point A(1, 0, 4) m and B(2, −1, 5) m located in an electric field \(\vec{E} = 0.20\,\hat{i}\) V/cm. The magnitude of the torque acting on the dipole is \(8\sqrt{\alpha} \times 10^{-5}\) Nm, where α = ____."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Torque \(\vec{\tau} = \vec{P} \times \vec{E}\)",
    r"\(= q(\vec{\ell} \times \vec{E})\)",
    r"\(= 4 \times 10^{-6}(\hat{i} - \hat{j} + \hat{k}) \times (0.2\hat{i})\frac{\text{V}}{10^{-2}\ \text{m}}\)",
    r"\(|\vec{\tau}| = 8\sqrt{2} \times 10^{-5}\) N m"))

q(24, "Electrostatic Potential and Capacitance",
  p(r"The electric potential at the surface of an atomic nucleus (z = 50) of radius \(9 \times 10^{-13}\) cm is ____ \(\times 10^6\) V."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"Potential \(V = \frac{Kz(e)}{r}\)",
    r"\(= \frac{9 \times 10^9 \times 50(1.6 \times 10^{-19})}{9 \times 10^{-15}}\)",
    r"\(= 8 \times 10^6\) V"))

q(25, "Atoms",
  p(r"If Rydberg's constant is R, the longest wavelength of radiation in Paschen series will be \(\frac{\alpha}{7R}\), where α = ____."),
  [],
  {"value": 144, "tolerance": 0},
  p(r"\(\frac{1}{\lambda} = RZ^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"For given data, \(n_1 = 3\), \(n_2 = 4\), Z = 1",
    r"\(\frac{1}{\lambda} = R\left(\frac{1}{9} - \frac{1}{16}\right)\)",
    r"\(\frac{1}{\lambda} = \frac{7R}{144}\)",
    r"\(\lambda = \frac{144}{7R}\)"))

at(8)

q(26, "Alternating Current",
  p(r"A series LCR circuit with \(L = \frac{100}{\pi}\) mH, \(C = \frac{10^{-3}}{\pi}\) F and R = 10 Ω, is connected across an ac source of 220 V, 50 Hz supply. The power factor of the circuit would be ______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Power factor \(= \frac{R}{Z}\)",
    r"here, \(X_C = X_L = 10\ \Omega\)",
    r"so Z = 10 Ω",
    r"power factor \(= \frac{10}{10} = 1\)"))

q(27, "Moving Charges and Magnetism",
  p(r"The magnetic field at the centre of a wire loop formed by two semicircular wires of radii \(R_1 = 2\pi\) m and \(R_2 = 4\pi\) m, carrying current I = 4 A as per figure given below is \(\alpha \times 10^{-7}\) T. The value of α is ______. (Centre O is common for all segments)",
    img(27, 8, (505, 880, 715, 1050), "loop made of a large upper semicircle of radius R2 and a small lower semicircle of radius R1 about a common centre O, joined by straight segments along the diameter")),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Net magnetic field \(B = B_1 + B_2\)",
    r"\(= \frac{\mu_0 I}{4}\left(\frac{1}{R_1} + \frac{1}{R_2}\right)\)",
    r"\(= \frac{\mu_0 I}{4} \times \frac{3}{4\pi}\)",
    r"\(= 3 \times 10^{-7}\) T"))

q(28, "Mechanical Properties of Fluids",
  p(r"The reading of pressure metre attached with a closed pipe is \(4.5 \times 10^4\) N/m<sup>2</sup>. On opening the valve, water starts flowing and the reading of pressure metre falls to \(2.0 \times 10^4\) N/m<sup>2</sup>. The velocity of water is found to be \(\sqrt{V}\) m/s. The value of V is ______."),
  [],
  {"value": 50, "tolerance": 0},
  p(r"Change in pressure \(\Delta P = \frac{1}{2}\rho V^2\)",
    r"\(2.5 \times 10^4 = \frac{1}{2} \times 10^3 V^2\)",
    r"\(V = \sqrt{50}\) m/s"))

at(9)

q(29, "System of Particles and Rotational Motion",
  p(r"A ring and a solid sphere roll down the same inclined plane without slipping. They start from rest. The radii of both bodies are identical and the ratio of their kinetic energies is \(\frac{7}{x}\), where x is ______."),
  [],
  {"value": 7, "tolerance": 0},
  p("If mass of ring and solid sphere will be same, then total kinetic energy of ring will be equal to total kinetic energy of solid sphere.",
    r"so \(\frac{(K.E.)_{ring}}{(K.E.)_{sphere}} = 1\)"))

q(30, "Wave Optics",
  p(r"A parallel beam of monochromatic light of wavelength 5000 Å is incident normally on a single narrow slit of width 0.001 mm. The light is focused by convex lens on screen, placed on its focal plane. The first minima will be formed for the angle of diffraction of ______ (degree)."),
  [],
  {"value": 30, "tolerance": 0},
  p("for first minima",
    r"\(a\sin\theta = \lambda\)",
    r"\(\sin\theta = \frac{5000 \times 10^{-10}}{0.001 \times 10^{-3}}\)",
    r"\(\sin\theta = \frac{1}{2} \Rightarrow \theta = 30^\circ\)"))

paper.save()
