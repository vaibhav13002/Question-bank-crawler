"""24 Feb 2021 Shift 2, Physics (Q1-Q20 single choice, then the ten numerical questions as Q21-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-24-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The paper prints its numerical-value questions as 1-10 again, after the single-choice 1-20; they are numbered 21-30 here so that no two questions share a number."

at(2)

q(1, "Waves",
  p("Which of the following represents a travelling wave ?"),
  opts(r"\(y = Ae^{x}(\cos(\omega t - \theta)\)", r"\(y = A\sin x\,(\cos \omega t\)", r"\(y = Ae^{-x^2}(vt + \theta)\)", r"\(y = A\sin(15x - 2t)\)"),
  ["D"],
  p(r"For a travelling wave the function should be in the form of \(y = f\left(t - \frac{x}{v}\right)\).",
    "So (4) is the correct answer."))

q(2, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Zener breakdown occurs in a p &minus; n junction having p and n both"),
  opts("lightly doped and have narrow depletion layer", "heavily doped and have wide depletion layer",
       "lightly doped and have wide depletion layer", "heavily doped and have narrow depletion layer"),
  ["D"],
  None)

q(3, "Dual Nature of Radiation and Matter",
  p("An X-ray tube is operated at 1.24 million volt. The shortest wavelength of the produced photon will be"),
  opts(r"\(10^{-1}\) nm", r"\(10^{-2}\) nm", r"\(10^{-4}\) nm", r"\(10^{-3}\) nm"),
  ["D"],
  p(r"\(\lambda = \frac{12400}{V} = \frac{12400}{1.24 \times 10^{6}}\)",
    r"\(= 10^{-3}\) nm"))

at(3)

q(4, "Electric Charges and Fields",
  p(r"Two electrons each are fixed at a distance '2d'. A third charge proton placed at the midpoint is displaced slightly by a distance x (x &lt;&lt; d) perpendicular to the line joining the two fixed charges. Proton will execute simple harmonic motion having angular frequency (m = mass of charged particle)."),
  opts(r"\(\left(\frac{2\pi\varepsilon_0 m d^3}{q^2}\right)^{\frac{1}{2}}\)", r"\(\left(\frac{\pi\varepsilon_0 m d^3}{2q^2}\right)^{\frac{1}{2}}\)",
       r"\(\left(\frac{q^2}{2\pi\varepsilon_0 m d^3}\right)^{\frac{1}{2}}\)", r"\(\left(\frac{2q^2}{\pi\varepsilon_0 m d^3}\right)^{\frac{1}{2}}\)"),
  ["C"],
  p(img(4, 3, (175, 520, 495, 775), "a proton +e at the top with two electrons, each -e, at the ends of a horizontal line a distance d either side of the vertical dashed axis; the proton is a height y above the line and each electron attracts it with force F1 at angle theta to the vertical"),
    r"\(F = -2(F_1\cos\theta)\)",
    r"\(F = \frac{-2q^2}{4\pi\epsilon_0(d^2 + y^2)} \times \frac{y}{\sqrt{d^2 + y^2}}\)",
    r"\(F = -\left(\frac{q^2}{2\pi\epsilon_0 d^3}\right)y\)",
    r"\(F = -Ky\)",
    r"\(\omega = \sqrt{\frac{K}{m}}\)",
    r"Here \(K = \frac{q^2}{2\pi\epsilon_0 d^3}\); \(\omega = \left(\frac{q^2}{2\pi\epsilon_0 m d^3}\right)^{1/2}\)"))

at(4)

q(5, "Motion in a Straight Line",
  p(r"A particle projected with velocity \(v_0\) along x-axis. A damping force is acting on the particle which is proportional to the square of the distance from the origin i.e. \(ma = -\alpha x^2\). The distance at which the particle stops"),
  opts(r"\(\left(\frac{2v_0}{3\alpha}\right)^{\frac{1}{3}}\)", r"\(\left(\frac{2v_0^2}{3\alpha}\right)^{\frac{1}{2}}\)",
       r"\(\left(\frac{3v_0^2}{2\alpha}\right)^{\frac{1}{2}}\)", r"\(\left(\frac{3v_0^2}{2\alpha}\right)^{\frac{1}{3}}\)"),
  ["D"],
  p(r"\(mv\frac{dv}{dx} = -\alpha x^2\)",
    r"\(\int_{v_0}^{0} v\,dv = -\frac{\alpha}{m}\int_0^x x^2\,dx\)",
    r"\(\frac{v_0^2}{2} = \frac{\alpha}{m}\cdot\frac{x^3}{3}\)",
    r"\(x = \left(\frac{3m}{2}\frac{v_0^2}{\alpha}\right)^{1/3}\)"),
  note="The working gives x = (3 m v0^2 / 2 alpha)^(1/3), with the mass m; the options (and the answer, option 4) leave m out. Printed as it is.")

q(6, "Electromagnetic Induction",
  p(r"Figure shows a circuit that contains four identical resistors with resistance R = 2.0 \(\Omega\), two identical inductors with inductance L = 2.0 mH and an ideal battery with emf E = 9 V. The current 'i' just after the switch 'S' is closed will be",
    img(6, 4, (340, 835, 880, 1065), "a circuit with a 9 V battery and a resistor R in the lower branch, an ammeter A and a switch S in the upper branch; three parallel branches on the right: a resistor R, an inductor L in series with a resistor R, and a resistor R in series with an inductor L; the current i flows up through the battery")),
  opts("2.25 A", "3.37 A", "9 A", "3.0 A"),
  ["A"],
  p("at t = 0",
    img(6, 4, (170, 1150, 640, 1370), "the circuit at t = 0: the 9 V battery in series with a 2 ohm resistor and another 2 ohm resistor, the inductor branches carrying no current"),
    r"\(i = 9/4\)"))

at(5)

q(7, "System of Particles and Rotational Motion",
  p(r"A circular hole of radius \(\left(\frac{a}{2}\right)\) is cut off a circular disc of radius 'a' as shown in figure. The centroid of the remaining circular portion with respect to point O will be",
    img(7, 5, (440, 335, 780, 580), "a circular disc of radius a with its left edge on the Y-axis at the origin O and centre a distance a from O along the X-axis; a circular hole of radius a/2 is cut out on the right-hand side of the disc, its centre on the X-axis")),
  opts(r"\(\frac{10}{11}a\)", r"\(\frac{2}{3}a\)", r"\(\frac{5}{6}a\)", r"\(\frac{1}{6}a\)"),
  ["C"],
  p(r"\(X_{com} = \dfrac{M(a) + \left(-\dfrac{M}{4}\right)\left(\dfrac{3}{2}a\right)}{M - \dfrac{M}{4}} = \dfrac{5a}{6}\)"))

q(8, "Oscillations",
  p("In the given figure, a body of mass M is held between two massless springs, on a smooth inclined plane. The free ends of the springs are attached to firm supports. If each spring has spring constant k, the frequency of oscillation of given body is",
    img(8, 5, (460, 1042, 752, 1178), "a block of mass M on a smooth plane inclined at angle alpha, held between two springs each of constant k whose far ends are fixed to supports at the bottom and top of the incline")),
  opts(r"\(\frac{1}{2\pi}\sqrt{\frac{2k}{M}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{k}{2M}}\)",
       r"\(\frac{1}{2\pi}\sqrt{\frac{k}{Mg\sin\alpha}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{2k}{Mg\sin\alpha}}\)"),
  ["A"],
  p(r"\(k_{eq} = k + k = 2k\)",
    img(8, 6, (170, 119, 520, 330), "the block of mass m between two springs of constant k on the incline"),
    img(8, 6, (170, 400, 470, 560), "the same block on the incline with a single spring of constant 2k"),
    r"\(\omega = \sqrt{\frac{2k}{m}}\)",
    r"\(f = \frac{1}{2\pi}\sqrt{\frac{2k}{m}}\)"))

at(6)

q(9, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The logic circuit shown below is equivalent to:",
    img(9, 6, (450, 745, 745, 830), "a logic circuit: input A goes straight into an OR gate, input B goes through a NOT gate into the same OR gate, and the OR output passes through a NOT gate to give C")),
  opts(img(9, 6, (170, 838, 440, 905), "option 1: input A straight into a NAND gate and input B through a NOT gate into the NAND gate, output C"),
       img(9, 6, (170, 908, 440, 975), "option 2: input A through a NOT gate into an AND gate and input B straight into the AND gate, output C"),
       img(9, 6, (170, 978, 440, 1048), "option 3: inputs A and B into a NOR gate, output C"),
       img(9, 6, (170, 1050, 440, 1120), "option 4: input A through a NOT gate into a NAND gate and input B straight into the NAND gate, output C")),
  ["B"],
  p(r"\(y = \overline{A + \bar{B}} = \bar{A}\cdot B\)"))

at(7)

q(10, "Thermodynamics",
  p(r"If one mole of an ideal gas at \((P_1, V_1)\) is allowed to expand reversibly and isothermally (A to B) its pressure is reduced to one-half of the original pressure (see figure). This is followed by a constant volume cooling till its pressure is reduced to one-fourth of the initial value (B \(\rightarrow\) C). Then it is restored to its initial state by a reversible adiabatic compression (C to A). The net work done by the gas is equal to:",
    img(10, 7, (475, 350, 715, 535), "a P-V diagram: from A at (V1, P1) an isothermal curve to B at (2V1, P1/2), a vertical drop at constant volume 2V1 to C at pressure P1/4, and an adiabatic curve from C back up to A")),
  opts(r"\(RT\ln 2\)", r"\(-\frac{RT}{2(\gamma - 1)}\)", "0", r"\(RT\left(\ln 2 - \frac{1}{2(\gamma - 1)}\right)\)"),
  ["D"],
  p(r"\(W_{AB} = P_1V_1\,\ell n\left(\frac{2V_1}{V_1}\right) = P_1V_1\,\ell n 2\)",
    r"\(W_{BC} = 0\); \(W_{CA} = \frac{\left[\frac{(P_1 \times 2V_1)}{4} - P_1V_1\right]}{\gamma - 1} = \frac{-P_1V_1}{2(\gamma - 1)}\)",
    r"\(W_{net} = P_1V_1\left[\ell n 2 - \frac{1}{2(\gamma - 1)}\right]\); \(W_{net} = RT\left[\ell n 2 - \frac{1}{2(\gamma - 1)}\right]\)"))

q(11, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Given below are two statements:",
    r"<b>Statement I :</b> PN junction diodes can be used to function as transistor, simply by connecting two diodes, back to back, which acts as the base terminal.",
    r"<b>Statement II:</b> In the study of transistor, the amplification factor \(\beta\) indicates ratio of the collector current to the base current."),
  opts("Statement I is true but Statement II is false", "Statement I is false but Statement II is true",
       "Both Statement I and Statement II are true", "Both Statement I and Statement II are false"),
  ["B"],
  None)

at(8)

q(12, "Electromagnetic Waves",
  p("Match List - I with List - II.",
    "<b>List - I</b>",
    "(a) Source of microwave frequency",
    "(b) Source of infrared frequency",
    "(c) Source of Gamma Rays",
    "(d) Source of X-rays",
    "<b>List - II</b>",
    "(i) Radioactive decay of nucleus",
    "(ii) Magnetron",
    "(iii) Inner shell electrons",
    "(iv) Vibration of atoms and molecules",
    "(v) LASER",
    "(vi) RC circuit",
    "Choose the correct answer from the options given below:"),
  opts("(a)&mdash;(ii), (b)-(iv), (c)&mdash;(i), (d)&mdash;(iii)", "(a)&mdash;(ii), (b)&mdash;(iv), (c)&mdash;(vi), (d)&mdash;(iii)",
       "(a)-(vi), (b)-(iv), (c)-(i), (d)-(v)", "(a)&mdash;(vi), (b)&mdash;(v), (c)&mdash;(i), (d)&mdash;(iv)"),
  ["A"],
  None)

q(13, "Magnetism and Matter",
  p("A soft ferromagnetic material is placed in an external magnetic field. The magnetic domains:"),
  opts("have no relation with external magnetic field.", "may increase or decrease in size and change its orientation.",
       "decrease in size and changes orientation.", "increase in size but no change in orientation."),
  ["B"],
  p("in ferromagnetic material the domain in which magnetic dipole are aligned in the direction of external magnetic field will increase size. While the domain in which magnetic dipoles aligned in the opposite direction of external magnetic field will decrease in size."))

at(9)

q(14, "Dual Nature of Radiation and Matter",
  p(r"The de Broglie wavelength of a proton and \(\alpha\)-particle are equal. The ratio of their velocities is:"),
  opts("4:2", "4:3", "1:4", "4 : 1"),
  ["D"],
  p(r"\(\lambda_P = \lambda_\alpha\)",
    r"\(\frac{h}{M_pV_p} = \frac{h}{M_\alpha V_\alpha}\)",
    r"\(\frac{V_p}{V_\alpha} = \frac{M_\alpha}{M_p} = 4\)"))

q(15, "Wave Optics",
  p("If the source of light used in a Young's double slit experiment is changed from red to violet:"),
  opts("the central bright fringe will become a dark fringe.", "the intensity of minima will increase.",
       "consecutive fringe lines will come closer.", "the fringes will become brighter."),
  ["C"],
  p(r"\(\beta = \frac{D\lambda}{d}\)",
    "As wavelength decreases so fringes will come closer."))

q(16, "Oscillations",
  p("When a particle executes SHM, the nature of graphical representation of velocity as a function of displacement is:"),
  opts("parabolic", "straight line", "circular", "elliptical"),
  ["D"],
  p(r"\(v = \omega\sqrt{A^2 - x^2}\)",
    r"\(\frac{v^2}{\omega^2} = A^2 - x^2\)",
    r"\(\frac{v^2}{\omega^2A^2} + \frac{x^2}{A^2} = 1\)",
    img(16, 9, (170, 1170, 350, 1330), "a graph of v against x: an ellipse centred on the origin")))

at(10)

q(17, "Units and Measurement",
  p(r"The period of oscillation of a simple pendulum is \(T = 2\pi\sqrt{\frac{L}{g}}\). Measured value of 'L' is 1.0 m from meter scale having a minimum division of 1 mm and time of one complete oscillation is 1.95 s measured from stopwatch of 0.01 s resolution. The percentage error in the determination of 'g' will be:"),
  opts("1.30%", "1.03 %", "1.33%", "1.13 %"),
  ["D"],
  p(r"\(g \propto \frac{\ell}{T^2}\)",
    "Error",
    r"\(\frac{\Delta g}{g} = \frac{\Delta\ell}{\ell} + \frac{2\Delta T}{T}\)",
    r"\(\frac{\Delta g}{g} = \frac{10^{-3}}{1} + \frac{2 \times 0.01}{1.95}\); \(\frac{\Delta g}{g} = 0.0113\); \(\frac{\Delta g}{g}\% = 1.13\%\)"))

q(18, "Atoms",
  p("According to Bohr atom model, in which of the following transitions will the frequency be maximum?"),
  opts("n =2 to n=1", "n =5 to n=4", "n = 4 to n=3", "n = 3 to n=2"),
  ["A"],
  p(r"\(\frac{1}{\lambda} = Rz^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)"))

q(19, "Gravitation",
  p(r"A body weighs 49 N on a spring balance at the north pole. What will be its weight recorded on the same weighing machine, if it is shifted to the equator ?",
    r"[Use \(g = \frac{GM}{R^2} = 9.8\ \mathrm{ms^{-2}}\) and radius of earth, R = 6400 km]"),
  opts("48.83 N", "49.83 N", "49N", "49.17 N"),
  ["A"],
  p(r"\(mg_{pole} = 49\)",
    r"\(m = \frac{49}{9.8} = \frac{49}{98} \times 10 = 5\) kg",
    r"\(g'_{equal} = g - R\omega^2\)",
    r"\(= 9.8 - (6400 \times 10^3)(7.27)(10^{-5})\)",
    r"\(\omega = \frac{2\pi}{T} = \frac{2 \times 3.14}{24 \times 60 \times 60} = 7.27 \times 10^{-5}\); \(= 9.8 - 0.034 = 9.766\)",
    r"\(w = 5 \times 9.766\)",
    r"\(w = 48.83\) N"),
  note="The working writes 49/9.8 as 49/88 x 10 (it should be 49/98 x 10); the mass 5 kg is right and the answer is unchanged.")

at(11)

q(20, "Kinetic Theory",
  p("On the basis of kinetic theory of gases, the gas exerts pressure because its molecules:"),
  opts("are attracted by the walls of container.", "continuously stick to the walls of container.",
       "continuously lose their energy till it reaches wall.", "suffer change in momentum when impinge on the walls of container."),
  ["D"],
  None)

q(21, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A signal of 0.1 kW is transmitted in a cable. The attenuation of cable is &minus;5 dB per km and cable length is 20 km. The power received at receiver is \(10^{-x}\) W. The value of x is ...................",
    r"[Gain in dB = \(10\log_{10}\left(\frac{P_0}{P_i}\right)\)]"),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(dB = 5 \times 20 = 100\)",
    r"\(dB = 10\log_{10}\left(\frac{P_0}{P_v}\right)\)",
    r"\(100 = 10\log_{10}\left(\frac{100}{P_i}\right)\)",
    r"\(\log_{10}10^{10} = \log_{10}\left(\frac{100}{P_i}\right)\)",
    r"\(10^{10} = \frac{10^2}{P_i}\)",
    r"\(P_i = 10^{-8}\) W",
    r"\(x = 8\)"),
  note=NUM_NOTE)

at(12)

q(22, "Kinetic Theory",
  p(r"The root mean square speed of molecules of a given mass of a gas at 27&deg;C and 1 atmosphere pressure is 200 ms<sup>&minus;1</sup>. The root mean square speed of molecules of the gas at 127&deg;C and 2 atmosphere pressure is \(\frac{x}{\sqrt{3}}\). The value of x will be ......."),
  [],
  {"value": 400, "tolerance": 0},
  p(r"\(v_{rms} = \sqrt{\frac{3RT}{M}} \Rightarrow v_{rms} \propto \sqrt{T}\); \(T_1 = 300\) K, \(T_2 = 400\) K",
    r"\(\frac{(v_{rms})_1}{(v_{rms})_2} = \sqrt{\frac{300}{400}}\)",
    r"\((v_{rms})_2 = 200 \times \frac{2}{\sqrt{3}} = \frac{400}{\sqrt{3}}\); \(x = 400\)"),
  note=NUM_NOTE)

q(23, "Work, Energy and Power",
  p(r"Two solids A and B of mass 1 kg and 2 kg respectively are moving with equal linear momentum. The ratio of their kinetic energies (KE)<sub>A</sub> : (KE)<sub>B</sub> will be \(\frac{A}{1}\), so the value of A will be ...."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\frac{KE_A}{KE_B} = \frac{P_A^2 / 2m_A}{P_B^2 / 2m_B} = \frac{m_B}{m_A} = \frac{2}{1}\)"),
  note=NUM_NOTE)

at(13)

q(24, "Electric Charges and Fields",
  p(r"A point charge of +12 \(\mu\)C is at a distance 6 cm vertically above the centre of a square of side 12 cm as shown in figure. The magnitude of the electric flux through the square will be __________ \(\times 10^3\) Nm<sup>2</sup>/C.",
    img(24, 13, (520, 405, 670, 595), "a point charge +q at the top, 6 cm vertically above the centre of a tilted square of side 12 cm")),
  [],
  {"value": 226, "tolerance": 0},
  p(r"\(\phi_{net} = \frac{q}{\epsilon_0}\)",
    r"\(\phi_{sq} = \frac{\phi_{net}}{6} \Rightarrow \frac{q}{6\epsilon_0} = \frac{12 \times 10^{-6}}{6\epsilon_0}\)",
    r"\(\frac{2}{8.85} \times 10^6 \Rightarrow 225.9 \times 10^3\)"),
  note=NUM_NOTE)

q(25, "Current Electricity",
  p(r"A cylindrical wire of radius 0.5 mm and conductivity \(5 \times 10^7\) S/m is subjected to an electric field of 10 mV/m. The expected value of current in the wire will be \(x^3\pi\) mA. The value of x is____."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(I = \frac{V}{R} = \frac{V}{L}\sigma A = 10 \times 5 \times 10^7 \times \pi(0.5 \times 10^{-3})^2 = 5^3\pi\) mA",
    "So, X = 5"),
  note=NUM_NOTE)

at(14)

q(26, "Waves",
  p(r"Two cars are approaching each other at an equal speed of 7.2 km/hr. When they see each other, both blow horns having frequency of 676 Hz. The beat frequency heard by each driver will be _____Hz. [Velocity of sound in air is 340 m/s.]"),
  [],
  {"value": 8, "tolerance": 0},
  p(img(26, 14, (180, 390, 470, 455), "two cars C1 and C2 on a straight road moving towards each other"),
    r"\(f' = f_0\left(\frac{V - V_0}{V - V_s}\right)\)",
    r"\(f' = 676\left(\frac{340 + 2}{340 - 2}\right)\)",
    r"\(f' = 684\)",
    "Beat frequency = 684 &minus; 676 = 8"),
  note=NUM_NOTE)

q(27, "System of Particles and Rotational Motion",
  p(r"A uniform thin bar of mass 6 kg and length 2.4 meter is bent to make an equilateral hexagon. The moment of inertia about an axis passing through the centre of mass and perpendicular to the plane of hexagon is ____________ \(\times 10^{-1}\) kg m<sup>2</sup>."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"MI of AB about P",
    img(27, 14, (530, 1040, 890, 1190), "the working PO = L/(12 tan 30) = root 3 L/12, beside a side AB of the hexagon seen from the centre P: triangle PAB with the perpendicular PO to AB, angle 30 degrees at P and OB = L/12"),
    r"\(PO = \frac{L}{12\tan 30^\circ} = \frac{\sqrt{3}L}{12}\)",
    r"\(= \frac{M_{AB}(L/6)^2}{12} + M_{AB}(PO)^2\)",
    r"\(= \frac{1(L^2)}{36 \times 12} + 1 \times \left(\frac{3L^2}{12^2}\right)\)",
    r"\((I_{AB}) = \frac{L^2}{36 \times 12} + \frac{3L^2}{144}\)",
    r"Total MI \(= 6(I_{AB})_P\)",
    r"\(= 6\left[\frac{L^2}{36 \times 12} + \frac{3L^2}{144}\right] = \frac{L^2}{72} + \frac{3L^2}{24}\)",
    r"\(= \frac{L^2}{72} + \frac{L^2}{8} = \frac{L^2 + 9L^2}{72} = \frac{10L^2}{72} = \frac{10 \times 2.4 \times 2.4}{72}\)",
    r"\(= 0.8\) kgm<sup>2</sup> \(= 8 \times 10^{-1}\) kgm<sup>2</sup>"),
  note=NUM_NOTE)

at(15)

q(28, "Mechanical Properties of Solids",
  p("A uniform metallic wire is elongated by 0.04 m when subjected to a linear force F. The elongation, if its length and diameter is doubled and subjected to the same force will be ___________cm."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(Y = \frac{F/A}{\Delta\ell/\ell} = \frac{F/4A}{\Delta\ell'/2\ell}\)",
    r"\(\Delta\ell' = \frac{\Delta\ell}{2} = 0.02\) m = 2 cm"),
  note=NUM_NOTE)

q(29, "Electromagnetic Waves",
  p(r"An electromagnetic wave of frequency 3 GHz enters a dielectric medium of relative electric permittivity 2.25 from vacuum. The wavelength of this wave in that medium will be ______\(\times 10^{-2}\) cm."),
  [],
  {"value": 667, "tolerance": 0},
  p(r"\(n = \sqrt{\mu_r\varepsilon_r} = \sqrt{1 \times 2.25} = 1.5\)",
    r"\(v = \frac{c}{n} = \frac{3 \times 10^8}{1.5} = 2 \times 10^8\)",
    r"\(\lambda = \frac{v}{f} = \frac{2 \times 10^8}{3 \times 10^9} = \frac{1}{15} = 666.6 \times 10^{-2}\) cm \(= 667 \times 10^{-2}\) cm"),
  note=NUM_NOTE)

q(30, "Alternating Current",
  p(r"A series LCR circuit is designed to resonate at an angular frequency \(\omega_0 = 10^5\) rad/s. The circuit draws 16 W power from 120 V source at resonance. The value of resistance R in the circuit is ______ \(\Omega\)."),
  [],
  {"value": 900, "tolerance": 0},
  p(r"\(R = \frac{V_{rms}^2}{P} = \frac{(120)^2}{16} = 900\ \Omega\)"),
  note=NUM_NOTE)

paper.save()
