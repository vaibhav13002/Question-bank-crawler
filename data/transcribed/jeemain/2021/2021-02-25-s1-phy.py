"""25 Feb 2021 Shift 1, Physics (Q1-Q20 single choice, Q21-Q30 numerical), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-25-s1-phy")
q, img, at = paper.q, paper.img, paper.at

NUMNOTE = "The paper numbers the numerical-value questions 1-10 again after the single-choice 1-20; this is its printed number {n}, entered here as Q{m} so that no two questions share a number."

at(2)

q(1, "Electromagnetic Waves",
  p("Given below are two statements :",
    "<b>Statement I :</b> A speech signal of 2 kHz is used to modulate a carrier signal of 1MHz. The bandwidth requirement for the signal is 4 kHz.",
    "<b>Statement II :</b> The side band frequencies are 1002 kHz and 998 kHz.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both Statement I and Statement II are false",
       "Statement I is true but Statement II is false",
       "Both Statement I and Statement II are true",
       "Statement I is false but Statement II is true"),
  ["C"],
  p("Maximum frequency of modulated signal = carrier wave frequency + signal frequency",
    "Minimum frequency of modulated signal = carrier wave frequency &minus; signal frequency"))

q(2, "Motion in a Plane",
  p(r"In an octagon ABCDEFGH of equal side, what is the sum of \(\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD} + \overrightarrow{AE} + \overrightarrow{AG} + \overrightarrow{AH}\)",
    r"If \(\overrightarrow{AO} = 2\hat{i} + 3\hat{j} - 4\hat{k}\).",
    img(2, 2, (500, 895, 700, 1075), "a regular octagon ABCDEFGH with vertices A and B at the top, C and D on the right, E and F at the bottom, G and H on the left, and its centre O marked")),
  opts(r"\(16\hat{i} + 24\hat{j} + 32\hat{k}\)", r"\(16\hat{i} + 24\hat{j} - 32\hat{k}\)",
       r"\(16\hat{i} - 24\hat{j} + 32\hat{k}\)", r"\(-16\hat{i} - 24\hat{j} + 32\hat{k}\)"),
  ["B"],
  p(r"\(\overrightarrow{AO} = 2\hat{i} + 3\hat{j} - 4\hat{k}\)",
    r"\(\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD} + \overrightarrow{AE} + \overrightarrow{AF} + \overrightarrow{AG} + \overrightarrow{AH}\)",
    r"\(\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{BC}\)",
    r"\(\Rightarrow \overrightarrow{AB} + (\overrightarrow{AB} + \overrightarrow{BC}) + (\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD}) + (\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DE}) + (\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DE} + \overrightarrow{EF}) + (\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DE} + \overrightarrow{EF} + \overrightarrow{FG}) + (\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DE} + \overrightarrow{EF} + \overrightarrow{FG} + \overrightarrow{GH})\)",
    r"\([\overrightarrow{EF} = -\overrightarrow{AB},\ \overrightarrow{FG} = -\overrightarrow{BC},\ \overrightarrow{GH} = -\overrightarrow{CD},\ \overrightarrow{HA} = -\overrightarrow{DE}]\)",
    r"\(\Rightarrow \overrightarrow{AB} + (\overrightarrow{AB} + \overrightarrow{BC}) + (\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD}) + (\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DE}) + (\overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DE}) + (\overrightarrow{CD} + \overrightarrow{DE}) + (\overrightarrow{DE})\)",
    r"\(\Rightarrow 4 \times (\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DE}) = 4 \times \overrightarrow{AE}\)",
    r"\(\Rightarrow 4 \times 2\overrightarrow{AO}\)",
    r"\(\Rightarrow 8(2\hat{i} + 3\hat{j} - 4\hat{k})\)",
    r"\(\Rightarrow 16\hat{i} + 24\hat{j} - 32\hat{k}\)"))

at(3)

q(3, "Waves",
  p("A student is performing the experiment of resonance column. The diameter of the column tube is 6 cm. The frequency of the tuning fork is 504 Hz. Speed of the sound at the given temperature is 336 m/s. The zero of the metre scale coincides with the top end of the resonance column tube. The reading of the water level in the column when the first resonance occurs is :"),
  opts("14.8 cm", "13 cm", "16.6 cm", "18.4 cm"),
  ["A"],
  p(r"\(V = f\lambda\)",
    r"\(\lambda = V/f\)",
    r"\(\lambda = \frac{336}{504}\)",
    r"\(\ell + e = \frac{\lambda}{4}\)",
    r"\((\ell + 0.3 \times 6) \times 10^{-2} = \frac{336}{4 \times 504}\)",
    r"\(\ell = 14.87\) cm"))

at(4)

q(4, "Moving Charges and Magnetism",
  p("Magnetic fields at two points on the axis of a circular coil at a distance of 0.05 m and 0.2m from the centre are in the ratio 8 : 1 The radius of coil is___."),
  opts("0.2 m", "0.15 m", "1.0 m", "0.1 m"),
  ["D"],
  p(r"\(B = \frac{\mu_0 NIR^2}{2(X^2 + R^2)^{3/2}}\)",
    r"\(\frac{B_1}{B_2} = 8\)",
    r"\(\frac{\frac{\mu_0 NIR^2}{2(X_1^2 + R^2)^{3/2}}}{\frac{\mu_0 NIR^2}{2(X_2^2 + R^2)^{3/2}}} = 8\)",
    r"\(\frac{(X_2^2 + R^2)}{X_1^2 + R^2} = 4\)",
    r"\((0.2)^2 + R^2 = 4\big((0.05)^2 + R^2\big)\)",
    r"\(\frac{4}{100} + R^2 = 4\left(\frac{25}{100 \times 100} + R^2\right)\)",
    r"\(\frac{4}{100} + R^2 = \frac{1}{100} + 4R^2\)",
    r"\(\frac{3}{100} = 3R^2\)",
    r"\(R = \frac{1}{10} = 0.1\) m"))

q(5, "Thermal Properties of Matter",
  p("Given below are two statements: one is labelled as Assertion A and the other is labelled as Reason R.",
    "<b>Assertion A :</b> When a rod lying freely is heated, no thermal stress is developed in it.",
    "<b>Reason R :</b> On heating the length of the rod increases.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("A is false but R is true",
       "A is true but R is false",
       "Both A and R true and R is the correct explanation of A",
       "Both A and R are true but R is NOT the correct explanation of A"),
  ["D"],
  None)

at(5)

q(6, "Dual Nature of Radiation and Matter",
  p(r"An \(\alpha\) particle and a proton are accelerated from rest by a potential difference of 200 V. After this , their de Broglie wavelengths are \(\lambda_\alpha\) and \(\lambda_p\) respectively. The ratio \(\frac{\lambda_p}{\lambda_\alpha}\) is :"),
  opts("3.8", "7.8", "2.8", "8"),
  ["C"],
  p(r"\(\lambda = \frac{h}{P} = \frac{h}{\sqrt{2mqV}}\)",
    r"\(\frac{\lambda_p}{\lambda_\alpha} = \sqrt{\frac{4m \times 2e}{m \times e}} = 2\sqrt{2}\)"))

q(7, "Alternating Current",
  p("The angular frequency of alternating current in L-C-R Circuits is 100 rad/s. The components connected are shown in figure. Find the value of inductance of the coil and capacity of condenser.",
    img(7, 5, (388, 550, 782, 745), "a circuit with a 60 ohm resistor (15 V across it) in the top wire, a capacitor C (10 V across it) on the left, a 40 ohm resistor R' in the middle branch and an inductor L (20 V across it) in the right branch, with an AC source in the bottom wire")),
  opts(r"0.8 H and 250 \(\mu\)F", r"0.8 H and 150 \(\mu\)F", r"1.33 H and 150 \(\mu\)F", r"1.33 H and 250 \(\mu\)F"),
  ["A"],
  p(r"Current through the 40 \(\Omega\) resistance is \(20/40 = 1/2\) A, so the current through the 60 \(\Omega\) resistor and the capacitor is \(\frac{1}{4}\) A and the current through the inductor is \(\frac{1}{4}\) A.",
    r"Current through resistance is \(20/40 = 1/2\) A",
    r"Voltage across capacitor is 10 Volt and current is \(1/4\) A",
    r"\(\frac{1}{\omega C} \times \frac{1}{4} = 10\)",
    r"\(C = 250\ \mu\)F",
    r"Voltage across inductor is 20 Volt and current is \(1/4\) A",
    r"\(\omega L \times \frac{1}{4} = 20\)",
    r"\(L = 0.8\) H"))

at(6)

q(8, "Experimental Skills",
  p("The pitch of the screw gauge is 1 mm and there are 100 divisions on the circular scale. When nothing is put in between the jaws, the zero of the circular scale lies 8 divisions below the reference line. When a wire is placed between the jaws, the first linear scale division is clearly visible while 72<sup>nd</sup> division on circular scale coincides with the reference line. The radius of the wire is :"),
  opts("1.64 mm", "1.80 mm", "0.90 mm", "0.82 mm"),
  ["D"],
  p(r"\(LC = \frac{\text{pitch}}{\text{number of division}} = \frac{1}{100}\)",
    r"error \(= 8 \times \frac{1}{100}\)",
    r"Reading \((2R) = 1 + 72 \times \frac{1}{100} - 8 \times \frac{1}{100}\)",
    r"\(2R = 1.64\)",
    r"\(R = 0.82\) mm"))

q(9, "Moving Charges and Magnetism",
  p(r"A proton, a deuteron and an \(\alpha\) particle are moving with same momentum in a uniform magnetic field. The ratio of magnetic forces acting on them is ____and their speed is"),
  opts("2 : 1 : 1 and 4 : 2 : 1", "1 : 2 : 4 and 1 : 1 : 2", "1 : 2 : 4 and 2 : 1 : 1", "4 : 2 : 1 and 2 : 1 : 1"),
  ["A"],
  p(r"\(F = qvB\)",
    r"\(= \frac{q(mv)B}{m}\)",
    r"\(F \propto \frac{q}{m}\)",
    r"\(F_1 : F_2 : F_3 = \frac{1}{1} : \frac{1}{2} : \frac{2}{4}\)",
    r"\(= 4 : 2 : 2\)",
    r"\(= 2 : 1 : 1\)",
    r"\(P = mv \Rightarrow v \propto \frac{1}{m}\)",
    r"\(v_1 : v_2 : v_3 = \frac{1}{1} : \frac{1}{2} : \frac{1}{4} = 4 : 2 : 1\)"))

at(7)

q(10, "Gravitation",
  p(r"A solid sphere of radius R gravitationally attracts a particle placed at 3R from its centre with a force \(F_1\). Now a spherical cavity of radius \(\left(\frac{R}{2}\right)\) is made in the sphere (as shown in figure) and the force becomes \(F_2\). The value of \(F_1 : F_2\) is :",
    img(10, 7, (388, 295, 682, 450), "a solid sphere with centre O and a spherical cavity of half its radius, centre B, touching the sphere's right edge; a particle of mass m at A, a distance 2R from the sphere's right edge, on the line through O and B")),
  opts("41 : 50", "50 : 41", "36 : 25", "25 : 36"),
  ["B"],
  p(r"\(F_1 = \frac{GmM}{9R^2}\)",
    r"\(F_2 = F_1 - \frac{G\frac{M}{8}m}{\left(\frac{5}{2}R\right)^2}\)",
    r"\(F_2 = \frac{GMm}{R^2}\left(\frac{1}{9} - \frac{1}{50}\right) \Rightarrow \frac{41}{9 \times 50}\frac{GMm}{R^2}\)",
    r"\(\frac{F_1}{F_2} = \frac{50}{41}\)"))

q(11, "Nuclei",
  p(r"Two radioactive substances X and Y originally have \(N_1\) and \(N_2\) nuclei respectively. Half life of X is half of the half life of Y. After three half lives of Y, number of nuclei of both are equal. The ratio \(\frac{N_1}{N_2}\) will be equal to :"),
  opts(r"\(\frac{3}{1}\)", r"\(\frac{8}{1}\)", r"\(\frac{1}{8}\)", r"\(\frac{1}{3}\)"),
  ["B"],
  p(r"We know \(N = \frac{N_0}{(2)^{t/T}} = \frac{N_0}{(2)^n}\)",
    r"Given that \(N = \frac{N_1}{(2)^{n_1}} = \frac{N_2}{(2)^{n_2}}\)",
    r"Also given that \(n_1 = 2n_2 = 6\)",
    r"So \(\frac{N_1}{N_2} = (2)^{n_1 - n_2} = 2^{6-3} = 8\)"))

at(8)

q(12, "Electromagnetic Induction",
  p(r"The current (i) at time t = 0 and t = \(\infty\) respectively for the given circuit is :",
    img(12, 8, (315, 180, 625, 400), "a circuit with a battery E in a vertical middle branch carrying current i; 5 ohm resistors on the top left and top right, 1 ohm and 4 ohm resistors on the bottom left and bottom right, and an inductor L joining the left and right ends in a loop underneath")),
  opts(r"\(\frac{18E}{55}, \frac{5E}{18}\)", r"\(\frac{5E}{18}, \frac{10E}{33}\)", r"\(\frac{10E}{33}, \frac{5E}{18}\)", r"\(\frac{5E}{18}, \frac{18E}{55}\)"),
  ["B"],
  p(r"at t = 0, the inductor offers '\(\infty\)' resistance, so the circuit is the battery with \(5\ \Omega + 1\ \Omega = 6\ \Omega\) on one side and \(5\ \Omega + 4\ \Omega = 9\ \Omega\) on the other, in parallel.",
    r"\(R_{eq} = \frac{6 \times 9}{15} = \frac{18}{5}\ \Omega\)",
    r"\(I_1 = \frac{E}{\frac{18}{5}} = \frac{5E}{18}\)",
    r"at t = \(\infty\), the inductor offers 0 resistance, so it acts as a plain wire joining the two ends: the two 5 \(\Omega\) resistors are then in parallel with each other, and the 1 \(\Omega\) and 4 \(\Omega\) resistors are in parallel with each other, the two pairs being in series across the battery.",
    r"\(R_{eq} = \frac{5}{2} + \frac{4 \times 1}{5} = \frac{5}{2} + \frac{4}{5}\)",
    r"\(= \frac{25 + 8}{10} = \frac{33}{10}\)",
    r"\(I_2 = \frac{E}{\frac{33}{10}} = \frac{10E}{33}\)"))

at(9)

q(13, "Units and Measurement",
  p("Match List-I with List-II :",
    "<b>List-I</b>",
    "(a) h (Plank's constant)",
    "(b) E (kinetic energy)",
    "(c) V (electric potential)",
    "(d) P (Linear momentum)",
    "<b>List-II</b>",
    r"(i) \([M\,L\,T^{-1}]\)",
    r"(ii) \([M\,L^2\,T^{-1}]\)",
    r"(iii) \([M\,L^2\,T^{-2}]\)",
    r"(iv) \([M\,L^2\,I^{-1}\,T^{-3}]\)",
    "Choose the correct answer from the options given below:"),
  opts(r"(a) \(\rightarrow\) (ii), (b) \(\rightarrow\) (iii), (c) \(\rightarrow\) (iv), (d) \(\rightarrow\) (i)",
       r"(a) \(\rightarrow\) (iii), (b) \(\rightarrow\) (ii), (c) \(\rightarrow\) (iv), (d) \(\rightarrow\) (i)",
       r"(a) \(\rightarrow\) (iii), (b) \(\rightarrow\) (iv), (c) \(\rightarrow\) (ii), (d) \(\rightarrow\) (i)",
       r"(a) \(\rightarrow\) (i), (b) \(\rightarrow\) (ii), (c) \(\rightarrow\) (iv), (d) \(\rightarrow\) (iii)"),
  ["A"],
  None)

q(14, "Gravitation",
  p(r"Two satellites A and B of masses 200 kg and 400 kg are revolving round the earth at height of 600 km and 1600 km respectively. If \(T_A\) and \(T_B\) are the time periods of A and B respectively then the value of \(T_B - T_A\) :",
    img(14, 9, (460, 635, 665, 815), "the earth E at the centre with two concentric circular orbits around it, satellite A on the inner orbit and satellite B on the outer orbit"),
    r"[Given : radius of earth = 6400 km, mass of earth = \(6 \times 10^{24}\) kg]"),
  opts(r"\(3.33 \times 10^2\) s", r"\(4.214 \times 10^3\) s", r"\(4.24 \times 10^2\) s", r"\(1.33 \times 10^3\) s"),
  ["D"],
  p("The earth has mass m = 6&times;10<sup>23</sup> kg and radius 6400 km as printed in the working's figure; satellite A (200 kg) is 600 km above the surface and satellite B (400 kg) is 1600 km above it.",
    r"\(T = \frac{2\pi (R)^{3/2}}{\sqrt{Gm}}\)",
    r"Thus, \(T_B - T_A = \frac{2\pi}{\sqrt{GM}}\left((8000 \times 10^3)^{3/2} - (7000 \times 10^3)^{3/2}\right)\)",
    r"\(= 1.287 \times 10^3\) sec"),
  note="The question gives the mass of the earth as 6 x 10^24 kg, but the figure in the working labels it 6 x 10^23 kg. The working's value 1.287 x 10^3 s is closest to option (4), the printed answer.")

at(10)

q(15, "Wave Optics",
  p(r"Two coherent light sources having intensity in the ratio 2x produce an interference pattern. The ratio \(\frac{I_{max} - I_{min}}{I_{max} + I_{min}}\) will be:"),
  opts(r"\(\frac{2\sqrt{2x}}{2x + 1}\)", r"\(\frac{\sqrt{2x}}{x + 1}\)", r"\(\frac{\sqrt{2x}}{2x + 1}\)", r"\(\frac{2\sqrt{2x}}{x + 1}\)"),
  ["A"],
  p(r"\(\frac{I_{max} - I_{min}}{I_{max} + I_{min}} = \frac{(\sqrt{I_2} + \sqrt{I_1})^2 - (\sqrt{I_2} - \sqrt{I_1})^2}{(\sqrt{I_2} + \sqrt{I_1})^2 + (\sqrt{I_2} - \sqrt{I_1})^2}\)",
    r"\(= \frac{\left(\sqrt{\frac{I_2}{I_1}} + 1\right)^2 - \left(\sqrt{\frac{I_2}{I_1}} - 1\right)^2}{\left(\sqrt{\frac{I_2}{I_1}} + 1\right)^2 + \left(\sqrt{\frac{I_2}{I_1}} - 1\right)^2}\)",
    r"\(= \frac{(\sqrt{2x} + 1)^2 - (\sqrt{2x} - 1)^2}{(\sqrt{2x} + 1)^2 + (\sqrt{2x} - 1)^2} = \frac{(2x + 1 + 2\sqrt{2x}) - (2x + 1 - 2\sqrt{2x})}{(2x + 1 + 2\sqrt{2x}) + (2x + 1 - 2\sqrt{2x})} = \frac{4\sqrt{2x}}{4x + 2} = \frac{2\sqrt{2x}}{2x + 1}\)"))

q(16, "Gravitation",
  p("Given below are two statement : one labelled as Assertion A and the other is labelled as Reason R.",
    "<b>Assertion A :</b> The escape velocities of planet A and B are same. But A and B are of unequal mass.",
    r"<b>Reason R :</b> The product of their mass and radius must be same. \(M_1R_1 = M_2R_2\).",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("A is not correct but R is correct",
       "Both A and R are correct but R is NOT the correct explanation of A",
       "A is correct but R is not correct",
       "Both A and R are correct and R is the correct explanation of A"),
  ["C"],
  p(r"\(V_E = \sqrt{\frac{2GM}{R}}\)",
    r"\(\frac{M_1}{R_1} = \frac{M_2}{R_2}\)"))

at(11)

q(17, "Thermodynamics",
  p(r"A diatomic gas, having \(C_p = \frac{7}{2}R\) and \(C_V = \frac{5}{2}R\), is heated at constant pressure. The ratio dU : dQ : dW :"),
  opts("5 : 7 : 2", "5 : 7 : 3", "3 : 5 : 2", "3 : 7 : 2"),
  ["A"],
  p(r"\(\Delta U = nC_v\Delta T = n\left(\frac{5R}{2}\right)\Delta T\)",
    r"\(\Delta W = nR\Delta T\)",
    r"\(\Delta Q = nC_p\Delta T = n\left(\frac{7R}{2}\right)\Delta T\)",
    r"\(\Delta U : \Delta Q : \Delta W = 5 : 7 : 2\)"))

q(18, "Motion in a Straight Line",
  p("An engine of a train, moving with uniform acceleration, passes the signal-post with velocity u and the last compartment with velocity v. The velocity with which middle point the train passes the signal post is"),
  opts(r"\(\frac{v - u}{2}\)", r"\(\sqrt{\frac{v^2 + u^2}{2}}\)", r"\(\sqrt{\frac{v^2 - u^2}{2}}\)", r"\(\frac{u + v}{2}\)"),
  ["B"],
  p(r"\(v^2 = v_c^2 + 2a\ell\)  [length of train = \(2\ell\)]",
    r"\(v_c^2 = u^2 + 2a\ell\)",
    r"\(v^2 - v_c^2 = v_c^2 - u^2\)",
    r"\(v_c = \sqrt{\frac{u^2 + v^2}{2}}\)"))

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A 5 V battery is connected across the points X and Y. Assume D<sub>1</sub> and D<sub>2</sub> to be normal silicon diodes. Find the current supplied by the battery if the +ve terminal of the battery is connected to point X.",
    img(19, 11, (388, 1000, 662, 1210), "two parallel branches between the left and right wires: diode D1 in series with a 10 ohm resistor, and diode D2 in series with a 5 ohm resistor, D2 pointing the opposite way to D1, with the battery terminals X and Y at the bottom")),
  opts(r"\(\sim\) 1.5 A", r"\(\sim\) 0.86 A", r"\(\sim\) 0.5 A", r"\(\sim\) 0.43 A"),
  ["D"],
  p(r"\(i = \frac{5 - 0.7}{10} = 0.43\) A"))

at(12)

q(20, "Oscillations",
  p("If the time period of a two meter long simple pendulum is 2 s, the acceleration due to gravity at the place where pendulum is executing S.H.M. is :"),
  opts(r"16 m/s<sup>2</sup>", r"9.8 m/s<sup>&minus;2</sup>", r"\(2\pi^2\) m/s<sup>&minus;2</sup>", r"\(\pi^2\) m/s<sup>&minus;2</sup>"),
  ["C"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g_{planet}}}\)",
    r"\(g_{planet} = \frac{4\pi^2\ell}{T^2}\)",
    r"\(g_{planet} = 2\pi^2\)"))

q(21, "Current Electricity",
  p(r"In the given circuit of potentiometer, the potential difference E across AB (10 m length) is larger than \(E_1\) and \(E_2\) as well. For key \(K_1\) (closed), the jockey is adjusted to touch the wire at point \(J_1\) so that there is no deflection in the galvanometer. Now the first battery (\(E_1\)) is replaced by second battery (\(E_2\)) for working by making \(K_1\) open and \(K_2\) closed. The galvanometer gives then null deflection at \(J_2\). The value of \(\frac{E_1}{E_2}\) is \(\frac{a}{b}\), where a = _______.",
    img(21, 12, (315, 880, 672, 1215), "a potentiometer with a 1 m wire folded back and forth between A and B, a driver battery E with key K and rheostat Rh, and batteries E1 (key K1) and E2 (key K2) joined through a galvanometer G to the jockey; the null point J1 is marked 20 cm along the wire and J2 is marked 60 cm along the wire")),
  [], {"value": 1, "tolerance": 0},
  p(r"We know \(E \propto l\)",
    r"\(E_1 = K(380)\) ;  \(E_2 = K(760)\)",
    r"\(\frac{E_1}{E_2} = \frac{1}{2} = \frac{a}{b}\)"),
  note=NUMNOTE.format(n=1, m=21))

at(13)

q(22, "Electromagnetic Induction",
  p("A coil of inductance 2 H having negligible resistance is connected to a source of supply whose voltage is given by V = 3t volt (where t is in second). If the voltage is applied when t = 0. Then the energy stored in the coil after 4 s is____ J."),
  [], {"value": 144, "tolerance": 0},
  p(r"\(v = L\frac{di}{dt}\)",
    r"\(i = \int_0^4 \frac{v}{L}dt\)",
    r"\(i = \int_0^4 \frac{3t}{2}dt\)",
    r"\(= \left.\frac{3t^2}{4}\right|_0^4\)",
    r"\(i = 12\)",
    r"\(E = \frac{1}{2}Li^2\)",
    r"\(= \frac{1}{2} \times 2 \times (12)^2 = 144\) J"),
  note=NUMNOTE.format(n=2, m=22))

q(23, "Ray Optics and Optical Instruments",
  p("The same size images are formed by convex lens when the object is placed is 20 cm or at 10 cm form the lens. The focal length of convex lens is _____cm."),
  [], {"value": 15, "tolerance": 0},
  p("As size of image is same",
    r"So \(|m_1| = |m_2|\)",
    r"\(\left|\frac{f}{f + u_1}\right| = \left|\frac{f}{f + u_2}\right|\)",
    r"\(\frac{f}{f + u_1} = -\frac{f}{f + u_2}\) \(\rightarrow\) as one image is real &amp; other is virtual",
    r"\(f + u_2 = -f - u_1\)",
    r"\(2f = -u_2 - u_1\)",
    r"\(2f = -(-10) - (-20)\)",
    r"\(2f = 10 + 20\)",
    r"\(f = 15\) cm"),
  note=NUMNOTE.format(n=3, m=23))

at(14)

q(24, "Electromagnetic Waves",
  p(r"A transmitting station releases waves of wavelength 960 m. A capacitor of 256 \(\mu\)F is used in the resonant circuit. The self inductance of coil necessary for resonance is ______\(\times 10^{-8}\) H."),
  [], {"value": 0.1, "tolerance": 0.005},
  p(r"\(v = n\lambda\)",
    r"\(\Rightarrow n = \frac{V}{\lambda} = \frac{3 \times 10^8}{960}\)",
    r"At resonance \(\omega L = \frac{1}{\omega C}\)",
    r"\(\Rightarrow L = \frac{1}{\omega^2 C} = \frac{960 \times 960}{4\pi^2 \times 9 \times 10^{16} \times 256 \times 10^{-6}}\)",
    r"\(L = \frac{921600}{4\pi^2 \times 9 \times 10^{16} \times 2.56 \times 10^{-4}} \approx 1.01 \times 10^{-9}\ \text{H} = 0.1 \times 10^{-8}\) H"),
  key="Verified on review (printed answer: 10)",
  note=NUMNOTE.format(n=4, m=24) + " The printed answer 10 (x 10^-8 H) does not follow from the data: L = λ^2/(4π^2 c^2 C) = 1.01 x 10^-9 H = 0.1 x 10^-8 H (exactly 0.1 with π^2 = 10). The printed working's last line (10 x 10^-8 'Hz') is corrected; the tolerance covers 0.100 to 0.101.")

q(25, "Laws of Motion",
  p(r"A small bob tied at one end of a thin string of length 1 m is describing a vertical circle so that the maximum and minimum tension in the string are in the ratio 5 : 1. The velocity of the bob at the highest position is ______m/s. (Take g = 10 m/s<sup>2</sup>)"),
  [], {"value": 5, "tolerance": 0},
  p(r"The bob moves in a vertical circle with speed u at the lowest point A (tension \(T_1\)) and speed v at the highest point B (tension \(T_2\)).",
    r"We know that \(T_{max} - T_{min} = 6mg\)",
    r"and given that \(T_{max}/T_{min} = 5\)",
    r"Solving these \(T_{max} = \frac{15}{2}mg\) and \(T_{min} = \frac{3}{2}mg\)",
    r"\(T_2 = T_{min} = \frac{mv^2}{r} - mg\) ; \(\frac{5}{2}mg = \frac{mv^2}{r}\)",
    r"\(v = 5\) m/s"),
  note=NUMNOTE.format(n=5, m=25))

at(15)

q(26, "Work, Energy and Power",
  p(r"The potential energy (U) of a diatomic molecule is a function dependent on r (interatomic distance) as \(U = \frac{\alpha}{r^{10}} - \frac{\beta}{r^5} - 3\) where, \(\alpha\) and \(\beta\) are positive constants. The equilibrium distance between two atoms will be \(\left(\frac{2\alpha}{\beta}\right)^{\frac{a}{b}}\), where a = _____."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(U = \frac{\alpha}{r^{10}} - \frac{\beta}{r^5} - 3\)",
    r"\(F = -\frac{dU}{dr} = \frac{\alpha(-10)}{r^{11}} - \frac{\beta(-5)}{r^6}\)",
    r"At Equilibrium F = 0",
    r"\(\frac{\alpha(10)}{r^{11}} = \frac{5\beta}{r^6}\)",
    r"\(r^5 = \frac{10\alpha}{5\beta}\)",
    r"\(r = \left(\frac{2\alpha}{\beta}\right)^{\frac{1}{5}} = \left(\frac{2\alpha}{\beta}\right)^{\frac{a}{b}}\)",
    r"\(\frac{a}{b} = \frac{1}{5}\)",
    r"\(\therefore\) a = 1, b = 5"),
  note=NUMNOTE.format(n=6, m=26))

q(27, "Kinetic Theory",
  p(r"A monoatomic gas of mass 4.0 u is kept in an insulated container. Container is moving with velocity 30 m/s. If container is suddenly stopped then change in temperature of the gas (R = gas constant) is \(\frac{x}{3R}\). Value of x is _____."),
  [], {"value": 3600, "tolerance": 0},
  p(r"\(\frac{1}{2} \times n \times Mv^2 = n \cdot C_v\Delta T\)",
    r"\(= n \cdot \frac{3}{2} \times R\Delta T\)",
    r"\(\Delta T = \frac{Mv^2}{3R} = \frac{4 \times 30 \times 30}{3 \times R} = \frac{3600}{3R}\)"),
  note=NUMNOTE.format(n=7, m=27))

at(16)

q(28, "Electric Charges and Fields",
  p(r"The electric field in a region is given by \(\vec{E} = \left(\frac{3}{5}E_0\hat{i} + \frac{4}{5}E_0\hat{j}\right)\frac{N}{C}\). The ratio of flux of reported field through the rectangular surface of area 0.2 m<sup>2</sup> (parallel to y &ndash; z plane) to that of the surface of area 0.3 m<sup>2</sup> (parallel to x &ndash; z plane) is a : b, where a = _____.",
    r"[Here \(\hat{i}, \hat{j}\), and \(\hat{k}\) are unit vectors along x, y and z-axes respectively]"),
  [], {"value": 1, "tolerance": 0},
  p(r"Flux \(\Rightarrow \phi = \vec{E} \cdot \vec{A}\)",
    r"For Y-Z plane, \(A_1 = 0.2\,\hat{i}\)",
    r"Then \(|\phi_1| = \left(\frac{3}{5}E_0\hat{i} + \frac{4}{5}E_0\hat{j}\right) \cdot (0.2\hat{i}) = \frac{0.6}{5}E_0\)",
    r"For X-Z plane, \(A_2 = 0.3\,\hat{j}\)",
    r"\(|\phi_2| = \left(\frac{3}{5}E_0\hat{i} + \frac{4}{5}E_0\hat{j}\right) \cdot 0.3\hat{j} = \frac{1.2}{5}E_0\)",
    r"so \(\frac{\phi_1}{\phi_2} = \frac{0.6}{1.2} = \frac{1}{2} = \frac{a}{b}\)"),
  note=NUMNOTE.format(n=8, m=28))

q(29, "Thermodynamics",
  p(r"In a certain thermodynamical process, the pressure of a gas depends on its volume as \(kV^3\). The work done when the temperature changes from 100&deg;C to 300&deg;C will be ______nR, where n denotes number of moles of gas."),
  [], {"value": 50, "tolerance": 0},
  p(r"\(\int P\,dV\)",
    r"\(= \int kV^3\,dV\)",
    r"\(= \left.\frac{kV^4}{4}\right|_{V_1}^{V_2}\)",
    r"\(= \frac{kV_2^4 - kV_1^4}{4}\)",
    r"\(kV_2^3 = P_2,\ kV_1^3 = P_1,\ kV_2^4 = P_2V_2,\ kV_1^4 = P_1V_1\)",
    r"\(kV_2^4 - kV_1^4 = nR(T_2 - T_1)\)",
    r"\(= \frac{nR(T_2 - T_1)}{4}\)",
    r"\(= \frac{nR(300 - 100)}{4} = 50\,nR\)"),
  note=NUMNOTE.format(n=9, m=29))

at(17)

q(30, "Electrostatic Potential and Capacitance",
  p("512 identical drops of mercury are charged to potential of 2v each. The drops are joined to from a single drop. The potential of this drop is ______V."),
  [], {"value": 128, "tolerance": 0},
  p(r"R \(\rightarrow\) radius of bigger drop",
    r"r \(\rightarrow\) radius of small drop",
    r"\(\text{Volume}_{\text{bigger drop}} = 512\ \text{Volume}_{\text{smaller drop}}\)",
    r"\(\frac{4}{3}\pi R^3 = 512\,\frac{4}{3}\pi r^3\)",
    r"\(R = 8r\)",
    r"\(V = \frac{Kq}{r}\)",
    r"\(2 = \frac{kq}{r} \Rightarrow q = \frac{2r}{k}\)",
    r"\(Q = 512q\) : charge on bigger drop",
    r"\(Q = \frac{1024r}{k}\)",
    r"\(V' = \frac{KQ}{R} = \frac{k \times \frac{1024r}{k}}{8r}\)",
    r"\(V' = 128\) Volt"),
  note=NUMNOTE.format(n=10, m=30))

paper.save()
