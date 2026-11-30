"""25 Feb 2021 Shift 2, Physics (Q1-Q20 single choice, then the ten numerical questions as Q21-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-25-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The paper prints its numerical-value questions as 1-10 again, after the single-choice 1-20; they are numbered 21-30 here so that no two questions share a number."


def table(rows):
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><tr><th>A</th><th>B</th><th>Y</th></tr>{body}</table>"


at(2)

q(1, "System of Particles and Rotational Motion",
  p(r"A sphere of radius 'a' and mass 'm' rolls along a horizontal plane with constant speed \(v_0\). It encounters an inclined plane at angle \(\theta\) and climbs upward. Assuming that it rolls without slipping, how far up the sphere will travel?",
    img(1, 2, (450, 543, 740, 702), "a sphere of radius a rolling to the right with speed v0 along a horizontal plane towards an incline of angle theta")),
  opts(r"\(\frac{7v_0^2}{10g\sin\theta}\)", r"\(\frac{v_0^2}{2g\sin\theta}\)", r"\(\frac{v_0^2}{5g\sin\theta}\)", r"\(\frac{2}{5}\frac{v_0^2}{g\sin\theta}\)"),
  ["A"],
  p(img(1, 2, (175, 870, 610, 1100), "the sphere of mass m and radius R rolling with speed V0 initially, and finally at rest (v = 0, omega = 0) a distance l up the incline of angle theta, at height h"),
    r"\(K_i + U_i = K_f + U_f\)",
    r"\(\frac{1}{2}mv_0^2\left(1 + \frac{2}{5}\right) = mgh\)",
    r"\(h = \frac{7}{10}\frac{v_0^2}{g}\)",
    r"\(\ell = \frac{h}{\sin\theta} = \frac{7}{10}\frac{v_0^2}{g\sin\theta}\)"),
  key="Verified on review (JEE answer as quoted by Resonance: option 1; Resonance: no option matching)",
  note="Energy conservation for rolling, (1/2)mv0^2(1 + 2/5) = mgh, gives l = 7v0^2/(10 g sinθ). The source printed option 1 as 10v0^2/(7 g sinθ), the same expression with 7 and 10 swapped; option 1 is restored to 7v0^2/(10 g sinθ), matching NTA's answer (1).")

at(3)

q(2, "Electric Charges and Fields",
  p(r"a charge 'q' is placed at one corner of a cube as shown in figure. The flux of electrostatic field \(\vec{E}\) through the shaded area is:",
    img(2, 3, (432, 290, 758, 515), "a cube with axes X, Y, Z and a charge q at one lower corner at the origin; a triangular region on the far top and right faces is shaded")),
  opts(r"\(\frac{q}{48\varepsilon_0}\)", r"\(\frac{q}{4\varepsilon_0}\)", r"\(\frac{q}{24\varepsilon_0}\)", r"\(\frac{q}{8\varepsilon_0}\)"),
  ["C"],
  p(img(2, 3, (170, 665, 445, 960), "the cube with corners labelled A (carrying the charge q), B, C, D, E, F, G, H and edge length a; the shaded region consists of triangle EHF on the top face and triangle ECF on the right face"),
    r"Flux through the cube \(= \frac{q}{8\varepsilon_0}\)",
    "Flux through surfaces ABEH, ADGH, ABCD will be zero as",
    "Electric field grazes the surface; the rest three surfaces have the same orientation w.r.t. charge 'q'.",
    r"\(\phi_{EFGH} = \phi_{DCFG} = \phi_{EBCF} = \frac{q}{24\varepsilon_0}\)",
    r"\(\phi\)[troughed shaded region] \(= \phi_{ECF} + \phi_{EHF} = \phi_{EFGH} = q/24\varepsilon_0\)",
    r"\(\phi_{ECF} = \phi_{EHF}\) (As they are in the same orientation w.r.t. charge q)"))

at(4)

q(3, "Dual Nature of Radiation and Matter",
  p(r"An electron of mass \(m_e\) and a proton of mass \(m_p = 1836\,m_e\) are moving with the same speed. The ratio of their de Broglie wavelength \(\frac{\lambda_{electron}}{\lambda_{proton}}\) will be:"),
  opts("918", r"\(\frac{1}{1836}\)", "1836", "1"),
  ["C"],
  p(r"\(\lambda = \frac{h}{mv} \Rightarrow \lambda \propto \frac{1}{m}\)",
    r"\(\frac{\lambda_e}{\lambda_p} = \frac{m_p}{m_e} = 1836\)"))

q(4, "Dual Nature of Radiation and Matter",
  p(r"The stopping potential for electrons emitted from a photosensitive surface illuminated by light of wavelength 491 nm is 0.710 V. When the incident wavelength is changed to a new value, the stopping potential is 1.43 V. The new wavelength is:"),
  opts("309 nm", "382 nm", "329 nm", "400 nm"),
  ["B"],
  p(r"\(eV_{S_1} = KE_1 = \frac{hc}{\lambda_1} - \phi\)",
    r"\(\phi = \frac{1240}{491} - 0.71\)",
    r"\(\phi = 2.52 - 0.71 = 1.81\)",
    "Now,",
    r"\(eV_{S_2} = KE_2 = \frac{hc}{\lambda_2} - \phi\)",
    r"\(\frac{hc}{\lambda_2} = 1.43 + 1.81 = 3.24\)",
    r"\(\lambda_2 = \frac{1240}{3.24} = 382\) nm"))

at(5)

q(5, "Thermodynamics",
  p(r"Thermodynamic process is shown below on a P-V diagram for one mole of an ideal gas. If \(V_2 = 2V_1\) then the ratio of temperature \(T_2/T_1\) is :",
    img(5, 5, (288, 275, 608, 500), "P-V diagram: a decreasing curve from state 1 (P1, V1, T1) to state 2 (P2, V2, T2), labelled PV^(1/2) = constant, with dashed lines down to V1 and V2 on the V axis")),
  opts(r"\(\sqrt{2}\)", r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{2}\)", "2"),
  ["A"],
  p(r"\(PV^{1/2} = C\) \(\because PV = nRT\)",
    r"\(\frac{nRT}{V}(V^{1/2}) = C\)",
    r"\(T \propto \sqrt{V}\)",
    r"\(\frac{T_2}{T_1} = \sqrt{\frac{V_2}{V_1}} = \sqrt{\frac{2V_1}{V_1}} = \sqrt{2}\)"))

q(6, "Units and Measurement",
  p(r"If e is the electronic charge, c is the speed of light in free space and h is Planck's constant, the quantity \(\frac{1}{4\pi\varepsilon_0}\frac{|e|^2}{\hbar c}\) has dimensions of:"),
  opts(r"\([M^0L^0T^0]\)", r"\([LC^{-1}]\)", r"\([MLT^{-1}]\)", r"\([MLT^0]\)"),
  ["A"],
  p(r"\(\frac{Fr^2}{\hbar c} = \frac{Fr^2}{E\lambda} = [M^0L^0T^0]\)"))

at(6)

q(7, "Oscillations",
  p(r"Two identical springs of spring constant '2k' are attached to a block of mass m and to fixed support (see figure). When the mass is displaced from equilibrium position on either side, it executes simple harmonic motion. The time period of oscillations of this system is:",
    img(7, 6, (412, 350, 780, 455), "a block of mass m on a horizontal floor between two fixed walls, joined to each wall by a spring of spring constant 2k")),
  opts(r"\(2\pi\sqrt{\frac{m}{k}}\)", r"\(\pi\sqrt{\frac{m}{2k}}\)", r"\(\pi\sqrt{\frac{m}{k}}\)", r"\(2\pi\sqrt{\frac{m}{2k}}\)"),
  ["C"],
  p("In parallel",
    r"\(k_{eq} = k_1 + k_2 = 4k\)",
    r"\(T = 2\pi\sqrt{\frac{m}{4k}}\); \(T = \pi\sqrt{\frac{m}{k}}\)"))

q(8, "Alternating Current",
  p(r"An LCR circuit contains resistance of 110 \(\Omega\) and a supply of 220 V at 300 rad/s angular frequency. If only capacitance is removed from the circuit, current lags behind the voltage by 45&deg;. If on the other hand, only inductor is removed the current leads by 45&deg; with the applied voltage. The rms current flowing in the circuit will be:"),
  opts("2 A", "1 A", "1.5 A", "2.5 A"),
  ["A"],
  p("When L and C are connected with R in series the circuit will come in resonance. So current in the circuit will be :",
    r"\(I_{rms} = \frac{V_{rms}}{R} = \frac{220}{110} = 2\) A"))

at(7)

q(9, "Motion in a Plane",
  p(r"The point A moves with a uniform speed along the circumference of a circle of radius 0.36 m and covers 30&deg; in 0.1 s. The perpendicular projection 'P' from 'A' on the diameter MN represents the simple harmonic motion of 'P'. The restoration force per unit mass when P touches M will be:",
    img(9, 7, (486, 380, 705, 547), "a circle with diameter MN and centre O, radius 0.36 m; point A on the circumference at 30 degrees above ON covers this angle in 0.1 s, and P is the foot of the perpendicular from A on MN")),
  opts("0.49 N", "100 N", "50 N", "9.87 N"),
  ["D"],
  p(img(9, 7, (180, 680, 480, 960), "the circle with diameter MN and centre O; at t = 0.1 s the point A is at 30 degrees above ON, P is the foot of the perpendicular on MN, and x is the distance OP"),
    r"\(\omega = \frac{\theta}{t} = \frac{\pi/6}{0.1} = \frac{5\pi}{3}\)",
    "for SHM",
    r"\(\frac{F}{m} = -\omega^2 x\)",
    "when p touches m",
    r"\(x = A\)",
    r"So \(\frac{F}{m} = \left(\frac{5\pi}{3}\right)^2 \times 0.36\)",
    r"\(= 9.87\) N \((m = 1)\)"))

at(8)

q(10, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The truth table for the following logic circuit is:",
    img(10, 8, (385, 180, 820, 306), "a logic circuit with inputs A and B: each input goes to an AND gate directly and, crossed over, through a NOT gate to the other AND gate; the two AND outputs feed an OR gate followed by a NOT bubble giving output Y")),
  [{"label": "A", "body": table([[0, 0, 0], [0, 1, 1], [1, 0, 1], [1, 1, 0]])},
   {"label": "B", "body": table([[0, 0, 1], [0, 1, 0], [1, 0, 1], [1, 1, 0]])},
   {"label": "C", "body": table([[0, 0, 0], [0, 1, 1], [1, 0, 0], [1, 1, 1]])},
   {"label": "D", "body": table([[0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 1]])}],
  ["D"],
  table([[0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 1]]))

q(11, "Kinetic Theory",
  p("Given below are two statements:",
    r"<b>Statement I :</b> In a diatomic molecule, the rotational energy at a given temperature obeys Maxwell's distribution.",
    r"<b>Statement II :</b> In a diatomic molecule, the rotational energy at a given temperature equals the translational kinetic energy for each molecule.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both statement I and Statement II are true.",
       "Statement I is false but Statement II is true.",
       "Both Statement I and Statement II are false.",
       "Statement I is true but Statement II is false."),
  ["D"],
  p(r"<b>Statement I :</b> correct statement",
    r"<b>Statement II :</b> For given temperature, for each diatomic molecule",
    r"Translational kinetic energy \(= \frac{3}{2}kT\)",
    r"and Rotational kinetic energy \(= \frac{2}{2}kT\)",
    "So they are not equal"))

at(9)

q(12, "Electrostatic Potential and Capacitance",
  p(r"An electron with kinetic energy \(K_1\) enters between parallel plates of a capacitor at an angle '\(\alpha\)' with the plates. It leaves the plates at angle '\(\beta\)' with kinetic energy \(K_2\). Then the ratio of kinetic energies \(K_1 : K_2\) will be:"),
  opts(r"\(\frac{\cos^2\beta}{\cos^2\alpha}\)", r"\(\frac{\cos\beta}{\sin\alpha}\)", r"\(\frac{\cos\beta}{\cos\alpha}\)", r"\(\frac{\sin^2\beta}{\cos^2\alpha}\)"),
  ["A"],
  p(img(12, 9, (170, 710, 620, 900), "two horizontal parallel plates, the upper one positive and the lower negative; the electron enters at A with velocity V1 at angle alpha to the plates and leaves at B with velocity V2 at angle beta"),
    r"Velocity \(\perp\) to electric field will remain same",
    r"So, \(V_1\cos\alpha = V_2\cos\beta\)",
    r"\(\frac{K_1}{K_2} = \frac{\frac{1}{2}mV_1^2}{\frac{1}{2}mV_2^2} = \frac{\cos^2\beta}{\cos^2\alpha}\)"))

q(13, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Match List I and with List II.") +
  "<table><tr><th></th><th>List I</th><th></th><th>List II</th></tr>"
  "<tr><td>(a)</td><td>Rectifier</td><td>(i)</td><td>Used either for stepping up or stepping down the a.c. voltage</td></tr>"
  "<tr><td>(b)</td><td>Stabilizer</td><td>(ii)</td><td>Used to convert a.c. voltage into d.c. voltage</td></tr>"
  "<tr><td>(c)</td><td>Transformer</td><td>(iii)</td><td>Used to remove any ripple in the rectified output voltage</td></tr>"
  "<tr><td>(d)</td><td>Filter</td><td>(iv)</td><td>Used for constant output voltage even when the input voltage or load current change</td></tr></table>" +
  p("Choose the correct answer from the options given below:"),
  opts("(a)-(ii), (b)-(iv), (c)-(i), (d)-(iii)", "(a)-(ii), (b)-(i), (c)-(iii), (d)-(iv)",
       "(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)", "(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)"),
  ["A"],
  "<table><tr><td>Rectifier</td><td>: Used to convert a.c. voltage into d.c. voltage</td></tr>"
  "<tr><td>Stabilizer</td><td>: Used for constant output voltage even when the input voltage or load current change</td></tr>"
  "<tr><td>Transformer</td><td>: Used either for stepping up or stepping down the a.c. voltage</td></tr>"
  "<tr><td>Filter</td><td>: Used to remove any ripple in the rectified output voltage</td></tr></table>")

at(10)

q(14, "Wave Optics",
  p(r"Consider the diffraction pattern obtained from the sunlight incident on a pinhole of diameter 0.1 \(\mu\)m. If the diameter of the pinhole is slightly increased, it will affect the diffraction pattern such that:"),
  opts("its size increases, but intensity decreases", "its size decreases, and intensity decreases",
       "its size decreases, but intensity increases", "its size increases, and intensity increases"),
  ["C"],
  p(r"\(\sin\theta = \frac{1.22\lambda}{D} \Rightarrow\) if D is increased \(\Rightarrow \sin\theta\) decreased",
    r"\(\therefore\) size of circular fringe will decrease",
    "Intensity will increase."))

at(11)

q(15, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For extrinsic semiconductors; when doping level is increased:"),
  opts("Fermi-level of p-type semiconductors will go downward and Fermi-level of n-type semiconductor will go upward.",
       r"Fermi-level of both p-type and n-type semiconductors will go upward for \(T \gt T_F\) K and downward for \(T \lt T_F\) K, where \(T_F\) is Fermi temperature.",
       "Fermi-level of p-type semiconductor will go upward and Fermi-level of n-type semiconductors will go downward.",
       "Fermi-level of p and n-type semiconductors will not be affected."),
  ["A"],
  p("In extrinsic semiconductors with doping level increase Fermi-level for p-type shift towards valence band and for n-type shift towards conduction band."))

q(16, "Oscillations",
  p(r"\(Y = A\sin(\omega t + \phi_0)\) is the time-displacement equation of a SHM. At t = 0 the displacement of the particle is \(Y = A/2\) and it is moving along negative x-direction. Then the initial phase angle \(\phi_0\) will be:"),
  opts(r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{6}\)", r"\(\frac{2\pi}{3}\)", r"\(\frac{5\pi}{6}\)"),
  ["D"],
  p(img(16, 11, (640, 905, 780, 1110), "a vertical line with origin 0 and a particle at y = A/2 above it moving downward, velocity V(-)"),
    r"\(y = A\sin(\omega t + \phi)\)",
    r"\(t = 0,\ x = A/2\)",
    r"\(1/2 = \sin\phi\)",
    r"\(\phi = \pi/6,\ 5\pi/6\)",
    r"\(v = dy/dt = A\omega\cos(\omega t + \phi)\)",
    r"\(t = 0,\ v = A\omega\cos\phi\)",
    r"\(\phi = \pi/6\), for V(+)",
    r"\(\phi = 5\pi/6\), for V(\(-\))",
    r"\(\therefore \phi = 5\pi/6\)"))

at(12)

q(17, "Electromagnetic Waves",
  p(r"If a message signal of frequency '\(f_m\)' is amplitude modulated with a carrier signal of frequency '\(f_c\)' and radiated through an antenna, the wavelength of the corresponding signal in air is:"),
  opts(r"\(\frac{c}{f_c - f_m}\)", r"\(\frac{c}{f_c + f_m}\)", r"\(\frac{c}{f_m}\)", r"\(\frac{c}{f_c}\)"),
  ["D"],
  p("Equation of amplitude modulated wave",
    r"\(y = (A_c + A_m\sin\omega_m t)\sin\omega_c t\)",
    r"Here angular frequency of modulated signal \(= \omega_c\)",
    r"Thus frequency of modulated signal \(= f_c\)",
    r"Thus, wavelength \(= \frac{c}{f_c}\)"))

q(18, "Magnetism and Matter",
  p("In a ferromagnetic material, below the curie temperature, a domain is defined as:"),
  opts("a macroscopic region with consecutive magnetic dipoles oriented in opposite direction.",
       "a macroscopic region with randomly oriented magnetic dipoles.",
       "a macroscopic region with saturation magnetization.",
       "a macroscopic region with zero magnetization."),
  ["C"],
  p("When ferromagnetic material cooled below curie temperature the material spontaneously divides into many small regions called magnetic domains.",
    "The magnetization within each domain points in a uniform direction."))

q(19, "Atoms",
  p("The wavelength of the photon emitted by a hydrogen atom when an electron makes a transition from n = 2 to n = 1 state is:"),
  opts("490.7 nm", "194.8 nm", "121.8 nm", "913.3 nm"),
  ["C"],
  p(r"\(\frac{1}{\lambda} = R\left[\frac{1}{n_f^2} - \frac{1}{n_i^2}\right]\)",
    r"\(\Rightarrow \frac{1}{\lambda} = R\left[\frac{1}{1} - \frac{1}{4}\right]\)",
    r"\(\frac{1}{\lambda} = 1.097\times10^7 \times \frac{3}{4}\)",
    r"\(\lambda = 121.8\) nm"))

at(13)

q(20, "Motion in a Straight Line",
  p("A stone is dropped from the top of a building. When it crosses a point 5 m below the top, another stone starts to fall from a point 25 m below the top. Both stones reach the bottom of building simultaneously. The height of the building is:"),
  opts("35 m", "25 m", "50 m", "45 m"),
  ["D"],
  p(img(20, 13, (840, 740, 1000, 1100), "a vertical diagram: the first stone falls from the top through h = 5 m in time t', a second stone starts 25 m below the top; the total time is t and the building height is H"),
    "For 1st particle",
    r"\(H = \frac{1}{2}g(t)^2\)",
    r"\(5 = \frac{1}{2}gt'^2\)",
    r"\(t' = 5\) sec",
    "For 2nd particle",
    r"\(H - 25 = \frac{1}{2}g(t-1)^2\)",
    r"\(\frac{1}{2}gt^2 - 25 = \frac{1}{2}gt^2 + \frac{g}{2} - gt\)",
    r"\(t = 3\) sec",
    r"\(H = \frac{1}{2}\times10\times9 = 45\) m"))

at(14)

q(21, "Work, Energy and Power",
  p(r"Two particles having masses 4 g and 16 g respectively are moving with equal kinetic energies. The ratio of the magnitudes of their linear momentum is n : 2. The value of n will be _____."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(P = \sqrt{2m(K.E.)}\)",
    r"Thus, \(\frac{P_1}{P_2} = \sqrt{\frac{m_1}{m_2}} = \sqrt{\frac{4}{16}} = 1 : 2\)"),
  note=NUM_NOTE)

q(22, "Electric Charges and Fields",
  p(r"Two identical conducting spheres with negligible volume have 2.1 nC and \(-\)0.1 nC charges, respectively. They are brought into contact and then separated by a distance of 0.5 m. The electrostatic force acting between the spheres is _________ \(\times\) 10<sup>&minus;9</sup> N. [Given : \(4\pi\varepsilon_0 = \frac{1}{9\times10^9}\) SI unit]"),
  [], {"value": 36, "tolerance": 0},
  p("By Conservation of charge",
    r"\(q_1 + q_2 = 2q\)",
    r"\(q = 1\) nC",
    r"\(F = \frac{1}{4\pi\varepsilon_0}\frac{(q)^2}{(0.5)^2}\)",
    r"\(= \frac{9\times10^9\times(10^{-9})^2}{0.25} = 36\)"),
  note=NUM_NOTE + " The given constant is printed as 4 pi epsilon_0 = 1/(9 x 10^9); the working uses 1/(4 pi epsilon_0) = 9 x 10^9, so the printed line should read 1/(4 pi epsilon_0) = 9 x 10^9 (answer unchanged).")

at(15)

q(23, "Thermodynamics",
  p("A reversible heat engine converts one-fourth of the heat input into work. When the temperature of the sink is reduced by 52 K, its efficiency is doubled. The temperature in Kelvin of the source will be _________."),
  [], {"value": 208, "tolerance": 0},
  p(r"\(\eta = \frac{W}{Q_{in}} = \frac{1}{4} = 1 - \frac{T_L}{T_H}\)",
    r"\(\frac{T_L}{T_H} = \frac{3}{4}\)",
    "When sink temp. is decreased by 52 K",
    r"\(\eta' = 2\eta = \frac{1}{2}\)",
    r"\(\eta' = \frac{1}{2} = 1 - \frac{(T_L - 52)}{T_H}\)",
    r"\(\frac{1}{2} = 1 - \frac{T_L}{T_H} + \frac{52}{T_H}\)",
    r"\(\frac{1}{4} = \frac{52}{T_H}\)",
    r"\(T_H = 208\)"),
  note=NUM_NOTE)

q(24, "Waves",
  p("The percentage increase in the speed of transverse waves produced in a stretched string if the tension is increased by 4%, will be ______%."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(V = \sqrt{\frac{T}{\mu}}\)",
    r"\(\frac{dV}{V} = \frac{1}{2}\frac{dT}{T}\)",
    r"% change in speed \(= \frac{1}{2}\frac{dT}{T}\times100\)",
    r"\(= \frac{1}{2}\times4 = 2\%\)"),
  note=NUM_NOTE)

at(16)

q(25, "Electromagnetic Waves",
  p(r"The peak electric field produced by the radiation coming from the 8 W bulb at a distance of 10 m is \(\frac{x}{10}\sqrt{\frac{\mu_0 c}{\pi}}\ \frac{V}{m}\). The efficiency of the bulb is 10% and it is a point source. The value of x is______."),
  [], {"value": 2, "tolerance": 0},
  p("Given 10% efficiency signifies that from the total power only 10% will generate visible EM wave. For calculation of Electrical field we use 100% radiation",
    r"\(\frac{P}{4\pi r^2} = \frac{1}{2}\varepsilon_0 E_0^2 c\)",
    r"\(E_0 = \sqrt{\frac{P}{2\pi r^2 c\varepsilon_0}}\) \(\left(\varepsilon_0 = \frac{1}{c^2\mu_0}\right)\)",
    r"\(= \sqrt{\frac{8}{2\times100}}\sqrt{\frac{\mu_0 c}{\pi}} = \frac{2}{\sqrt{100}}\sqrt{\frac{\mu_0 c}{\pi}} \Rightarrow x = 2\)"),
  note=NUM_NOTE)

q(26, "Electric Charges and Fields",
  p(r"Two small spheres each of mass 10 mg are suspended from a point by threads 0.5 m long. They are equally charged and repel each other to a distance of 0.20 m. The charge on each of the sphere is \(\frac{a}{21}\times10^{-8}\) C. The value of 'a' will be_______ (given g = 10 ms<sup>&minus;2</sup>)"),
  [], {"value": 20, "tolerance": 0},
  p(img(26, 16, (170, 1070, 620, 1320), "two small charged spheres q hanging from a point on threads 0.5 m long, a distance d = 0.20 m apart (0.10 m each side of the vertical); on the left sphere the electric force F_e acts horizontally outward, the weight mg downward, and the thread makes angle theta with the vertical"),
    r"\(mg\tan\theta = \frac{kq^2}{d^2}\)",
    r"\(q = \sqrt{\frac{mg\tan\theta}{25K}}\)",
    r"\(= \sqrt{\frac{10\times10^{-6}\times10\times1}{\sqrt{24}(25)\,9\times10^{9}}}\)",
    r"\(= \sqrt{\frac{10^{-4}\times4}{\sqrt{24}\times25\times4\times9\times10^{9}}} = \frac{2}{3}\sqrt{\frac{10^{-4}}{\sqrt{24}\times10^{11}}}\)",
    r"Thus \(\frac{a}{21}\times10^{-8} = \frac{2}{3}\times\sqrt{\frac{10^{-15}}{\sqrt{24}}} = \frac{2}{3}\sqrt{\frac{10^{-16}}{0.49}}\)",
    r"\(a = \frac{2\times21}{3\times0.7} = 20\)"),
  note=NUM_NOTE)

at(17)

q(27, "Dual Nature of Radiation and Matter",
  p(r"The wavelength of an X-ray beam is 10 &Aring;. The mass of a fictitious particle having the same energy as that of the X-ray photons is \(\frac{x}{3}h\) kg. The value of x is_________",
    "(h = Planck's constant)"),
  [], {"value": 10, "tolerance": 0},
  p(r"\(\frac{hc}{\lambda} = E = (mc^2)\)",
    r"\(\frac{hc}{\lambda} = \left(\frac{xh}{3}\right)c^2\)",
    r"\(x = \frac{3}{\lambda c} = \frac{3}{3\times10^8\times10\times10^{-10}} = 10\)"),
  note=NUM_NOTE)

q(28, "Motion in a Plane",
  p(r"If \(\vec{P}\times\vec{Q} = \vec{Q}\times\vec{P}\), the angle between \(\vec{P}\) and \(\vec{Q}\) is \(\theta\) (0&deg; \(\lt \theta \lt\) 360&deg;). The value of '\(\theta\)' will be______&deg;."),
  [], {"value": 180, "tolerance": 0},
  p(r"\(\vec{P}\times\vec{Q} = \vec{Q}\times\vec{P}\)",
    r"\(\vec{P}\times\vec{Q} = -(\vec{P}\times\vec{Q})\)",
    r"\(2(\vec{P}\times\vec{Q}) = 0\)",
    r"\(PQ\sin\theta = 0\)",
    r"\(\sin\theta = 0\)",
    r"\(\theta = 180^\circ\) (0&deg; \(\lt \theta \lt\) 360&deg;)"),
  note=NUM_NOTE)

at(18)

q(29, "Gravitation",
  p(r"The initial velocity \(v_i\) required to project a body vertically upward from the surface of the earth to reach a height of 10R, where R is the radius of the earth, may be described in terms of escape velocity \(v_e\) such that \(v_i = \sqrt{\frac{x}{y}}\times v_e\). The value of x will be______."),
  [], {"value": 10, "tolerance": 0},
  p(img(29, 18, (185, 395, 510, 510), "the earth of radius R with a body launched upward with speed V_i; the final point is at distance 11R from the centre"),
    r"\(\frac{1}{2}mV_i^2 - \frac{GMm}{R} = \frac{-GMm}{11R}\)",
    r"\(V_i^2 = \left(2 - \frac{2}{11}\right)\frac{GM}{R}\)",
    r"\(V_i = \sqrt{\frac{20}{11}\frac{GM}{R}} = \sqrt{\frac{10}{11}}V_e\)",
    r"Thus, \(x = 10,\ y = 11\)"),
  note=NUM_NOTE)

q(30, "Current Electricity",
  p(r"A current of 6 A enters one corner P of an equilateral triangle PQR having 3 wires of resistance \(2\Omega\) each and leaves by the corner R. The currents \(i_1\) in ampere is______.",
    img(30, 18, (481, 890, 709, 1125), "an equilateral triangle PQR of three 2 ohm resistors; 6 A enters through a 2 ohm resistor at the top corner P and leaves at corner R; current i1 flows from P towards Q and i2 from P towards R")),
  [], {"value": 2, "tolerance": 0},
  p("In parallel",
    r"\(I_1R_1 = I_2R_2\)",
    r"\(\frac{I_2}{I_1} = \frac{R_1}{R_2}\)",
    r"\(I_2 = 2I_1\)",
    r"\(I_1 + I_2 = 6\)",
    r"\(I_1 + 2I_1 = 6\)",
    r"\(I_1 = 2\)"),
  note=NUM_NOTE)

paper.save()
