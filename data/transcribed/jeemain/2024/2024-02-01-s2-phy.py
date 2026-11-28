"""1 Feb 2024 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-02-01-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "System of Particles and Rotational Motion",
  p("A disc of radius R and mass M is rolling horizontally without slipping with speed v. It then moves up an inclined smooth surface as shown in figure. The maximum height that the disc can go up the incline is :",
    img(1, 1, (478, 491, 780, 596), "disc rolling to the right with speed v along a horizontal surface, then up a smooth incline to a height h")),
  opts(r"\(\frac{2}{3}\frac{v^2}{g}\)", r"\(\frac{v^2}{g}\)", r"\(\frac{3}{4}\frac{v^2}{g}\)", r"\(\frac{1}{2}\frac{v^2}{g}\)"),
  ["D"],
  p(r"\(\frac{1}{2}Mv^2 = Mgh\)  (No change in \(KE_{rotational}\))",
    r"\(h = \frac{1}{2}\frac{v^2}{g}\)"))

q(2, "Gravitation",
  p(r"A light planet is revolving around a massive star in a circular orbit of radius R with a period of revolution T. If the force of attraction between planet and star is proportional to \(R^{-3/2}\) then choose the correct option :"),
  opts(r"\(T^2 \propto R^{5/2}\)", r"\(T^2 \propto R^3\)", r"\(T^2 \propto R^{3/2}\)", r"\(T^2 \propto R^{7/2}\)"),
  ["A"],
  p(r"\(F = \frac{mv^2}{R} \Rightarrow \frac{K}{R^{3/2}} = \frac{mv^2}{R} \Rightarrow v = \frac{K'}{R^{3/4}}\)",
    r"\(T = \frac{2\pi R}{V} = \frac{2\pi R}{\frac{K'}{R^{1/4}}} = \frac{2\pi}{K'}R^{5/4}\)",
    r"\(T \propto R^{5/4} \Rightarrow T^2 \propto R^{5/2}\)"))

q(3, "Dual Nature of Radiation and Matter",
  p(r"Monochromatic light of frequency \(6 \times 10^{14}\) Hz is produced by a laser. The power emitted is \(2 \times 10^{-3}\) W. How many photons per second on an average, are emitted by the source? (Given h = \(6.63 \times 10^{-34}\) Js)"),
  opts(r"\(6 \times 10^{15}\)", r"\(5 \times 10^{15}\)", r"\(7 \times 10^{16}\)", r"\(9 \times 10^{18}\)"),
  ["B"],
  p(r"\(n = \frac{\text{Power}}{\text{Energy of one photon}} = \frac{P}{h\nu}\)",
    r"\(n = \frac{2 \times 10^{-3}}{6.63 \times 10^{-34} \times 6 \times 10^{14}} = 5 \times 10^{15}\)"))

at(2)

q(4, "Dual Nature of Radiation and Matter",
  p(r"Conductivity of a photodiode starts changing only if the wavelength of incident light is less than 660 nm. The band gap of photodiode is found to be \(\left(\frac{X}{8}\right)\) eV. The value of X is",
    r"(Given, h = \(6.6 \times 10^{-34}\) Js, e = \(1.6 \times 10^{-19}\) C)"),
  opts("13", "11", "21", "15"),
  ["D"],
  p(r"\(E = \frac{hc}{\lambda} \Rightarrow \left(\frac{X}{8}\right)\text{ eV} = \left(\frac{1240}{660}\right)\text{ eV}\)",
    r"\(X = \frac{124 \times 8}{66} = 15\)"))

q(5, "Thermodynamics",
  p(r"A diatomic gas (\(\gamma = 1.4\)) does 200 J of work when it is expanded isobarically. The heat given to the gas in the process is :"),
  opts("800 J", "600 J", "700 J", "850 J"),
  ["C"],
  p(r"\(W = nR\Delta T \Rightarrow \Delta T = \frac{200}{nR}\)",
    r"and \(Q = U + W = \frac{F}{2}nR\Delta T + nR\Delta T = \left(\frac{F}{2} + 1\right)nR\Delta T\)",
    r"\(\Rightarrow Q = \left(\frac{5}{2} + 1\right) \times nR \times \frac{200}{nR} = 700\) J"))

q(6, "Mechanical Properties of Fluids",
  p("A big drop is formed by coalescing 1000 small droplets of water. The surface energy will become :"),
  opts("100 times", r"\(\frac{1}{100}\)th", r"\(\frac{1}{10}\)th", "10 times"),
  ["C"],
  p(r"\(\therefore\ \frac{4}{3}\pi r^3 \times 1000 = \frac{4}{3}\pi R^3 \Rightarrow R = 10r\)",
    r"Initial surface energy = \(k \cdot \pi r^2 \times 1000\)",
    r"Final surface energy = \(k \cdot \pi (10r)^2\)",
    r"\(E_f = \frac{1}{10}E_i\)"))

q(7, "Laws of Motion",
  p("A cricket player catches a ball of mass 120 g moving with 25 m/s speed. If the catching process is completed in 0.1 s, then the magnitude of force exerted by the ball on the hand of player will be (in SI unit)"),
  opts("24", "25", "30", "12"),
  ["C"],
  p(r"Force exerted \(= \frac{\Delta P}{\Delta t} = \frac{0.12 \times 25 - 0}{0.10}\)",
    r"\(= \frac{12 \times 25}{10}\) N",
    "= 30 N"))

q(8, "Current Electricity",
  p("In an ammeter, 5% of the main current passes through the galvanometer. If resistance of the galvanometer is G, the resistance of ammeter will be :"),
  opts("200 G", r"\(\frac{G}{199}\)", "199 G", r"\(\frac{G}{200}\)"),
  ["A", "B", "C", "D"],
  p(img(8, 3, (185, 135, 465, 305), "galvanometer G carrying current 0.05 I in parallel with a shunt resistor carrying 0.95 I, main current I"),
    r"\(0.05I\,G = 0.95I\,r\)",
    r"\(r = \frac{G}{19}\)",
    r"\(R_A = G \parallel \frac{G}{19} = \frac{G}{20}\)"),
  status="BONUS",
  key="Career Point: none of these",
  note="Bonus: the working gives the ammeter resistance as G/20, which is not among the options (200 G, G/199, 199 G, G/200); Career Point's answer is 'None of these'.")

at(3)

q(9, "Wave Optics",
  p("A microwave of wavelength 2.0 cm falls normally on a slit of width 4.0 cm. The angular spread of the central maxima of the diffraction pattern obtained on a screen 1.5 m away from the slit, will be :"),
  opts("45°", "15°", "60°", "30°"),
  ["C"],
  p(r"Half angular spread : \(\theta\) ; \(d\sin\theta = \lambda\)",
    r"\(\sin\theta = \frac{\lambda}{d} = \frac{2}{4} = \frac{1}{2} \Rightarrow \theta = 30°\)",
    r"Angular spread = \(2\theta = 60°\)"))

q(10, "Nuclei",
  p("From the statements given below :",
    r"(A) The angular momentum of an electron in n<sup>th</sup> orbit is an integral multiple of \(\hbar\).",
    "(B) Nuclear forces do not obey inverse square law.",
    "(C) Nuclear forces are spin dependent.",
    "(D) Nuclear forces are central and charge independent.",
    "(E) Stability of nucleus is inversely proportional to the value of packing fraction.",
    "Choose the correct answer from the options given below :"),
  opts("(A), (B), (C), (D) only", "(B), (C), (D), (E) only", "(A), (C), (D), (E) only", "(A), (B), (C), (E) only"),
  ["D"],
  p("(D) is incorrect. Rest all are correct.",
    "Nuclear forces are non-central forces."))

q(11, "Electrostatic Potential and Capacitance",
  p(r"A galvanometer (G) of 2 Ω resistance is connected in the given circuit. The ratio of charge stored in \(C_1\) and \(C_2\) is :",
    img(11, 3, (503, 1023, 745, 1303), "bridge circuit with 4 Ω and 6 Ω resistors and capacitors C1 = 4 μF and C2 = 6 μF in its four arms, galvanometer G across the middle, 6 V battery")),
  opts("1", r"\(\frac{3}{2}\)", r"\(\frac{2}{3}\)", r"\(\frac{1}{2}\)"),
  ["D"],
  p(r"\(i_{steady} = \frac{6}{12} = \frac{1}{2}\) A",
    r"\(q_1 = C_1 \times \Delta V_1 = 4 \times 3 = 12\ \mu\)C",
    r"\(q_2 = C_2 \times \Delta V_2 = 6 \times 4 = 24\ \mu\)C",
    r"\(\frac{q_1}{q_2} = \frac{1}{2}\)"))

at(4)

q(12, "Current Electricity",
  p(r"To measure the temperature coefficient of resistivity \(\alpha\) of a semiconductor, an electrical arrangement shown in the figure is prepared. The arm BC is made up of the semiconductor. The experiment is being conducted at 25°C and resistance of the semiconductor arm is 3 mΩ. Arm BC is cooled at a constant rate of 2°C/s. If the galvanometer G shows no deflection after 10 s, then \(\alpha\) is :",
    img(12, 4, (470, 424, 790, 705), "Wheatstone bridge ABCD with 0.8 mΩ in arm AB, 1 mΩ in arm AD, 3 mΩ in arm CD, galvanometer G between B and D, supply V = 5 mV across A and C")),
  opts(r"\(-1 \times 10^{-2}\ °\text{C}^{-1}\)", r"\(-2.5 \times 10^{-2}\ °\text{C}^{-1}\)", r"\(-1.5 \times 10^{-2}\ °\text{C}^{-1}\)", r"\(-2 \times 10^{-2}\ °\text{C}^{-1}\)"),
  ["A"],
  p(r"\(\therefore\) Wheatstone bridge : \(0.8 \times 3 = 1 \times R\)",
    r"\(R = 2.4\) mΩ",
    r"\(R = R_0(1 + \alpha\Delta T) \Rightarrow 2.4 = 3(1 + 20\alpha)\)",
    r"\(\frac{2.4}{3} - 1 = 20\alpha \Rightarrow -\frac{0.6}{3 \times 20} = \alpha = -1 \times 10^{-2}\ °\text{C}^{-1}\)"))

q(13, "Motion in a Straight Line",
  p(r"Train A is moving along two parallel rail tracks towards north with speed 72 km/h and train B is moving towards south with speed 108 km/h. Velocity of train B with respect to A and velocity of ground with respect to B are (in \(\text{ms}^{-1}\))"),
  opts("–50 and –30", "50 and –30", "–50 and 30", "–30 and 50"),
  ["C"],
  p(r"\(\vec{V}_{BA} = \vec{V}_B - \vec{V}_A = -30 - 20 = -50\) m/s",
    r"\(\vec{V}_{GB} = \vec{V}_G - \vec{V}_B = 0 - (-30) = 30\) m/s"))

q(14, "Electromagnetic Waves",
  p("If frequency of electromagnetic wave is 60 MHz and it travels in air along z direction then the corresponding electric and magnetic field vectors will be mutually perpendicular to each other and the wavelength of the wave (in m) is :"),
  opts("2", "2.5", "10", "5"),
  ["D"],
  p(r"\(\lambda = \frac{c}{f} = \frac{3 \times 10^8}{60 \times 10^6} = \frac{30 \times 10^7}{6 \times 10^7}\)",
    "= 5 m"))

at(5)

q(15, "Laws of Motion",
  p(r"A body of mass 4 kg experiences two forces \(\vec{F}_1 = 5\hat{i} + 8\hat{j} + 7\hat{k}\) and \(\vec{F}_2 = 3\hat{i} - 4\hat{j} - 3\hat{k}\). The acceleration acting on the body is :"),
  opts(r"\(-2\hat{i} - \hat{j} - \hat{k}\)", r"\(2\hat{i} + \hat{j} + \hat{k}\)", r"\(4\hat{i} + 2\hat{j} + 2\hat{k}\)", r"\(2\hat{i} + 3\hat{j} + 3\hat{k}\)"),
  ["B"],
  p(r"\(\vec{a} = \frac{\vec{F}_{net}}{m} = \frac{(5\hat{i} + 8\hat{j} + 7\hat{k}) + (3\hat{i} - 4\hat{j} - 3\hat{k})}{4}\)",
    r"\(= 2\hat{i} + \hat{j} + \hat{k}\)"))


def sf(rows):
    body = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in rows)
    return f"<table><tr><th colspan=\"2\">List-I<br>(Number)</th><th colspan=\"2\">List-II<br>(Significant figure)</th></tr>{body}</table>"


q(16, "Units and Measurement",
  p("Match List-I with List-II. :",
    sf([("(A)", "1001", "(I)", "3"), ("(B)", "010.1", "(II)", "4"), ("(C)", "100.100", "(III)", "5"), ("(D)", "0.0010010", "(IV)", "6")]),
    "Choose the correct answer from the options given below :"),
  opts("(A)-(II), (B)-(I), (C)-(IV), (D)-(III)", "(A)-(I), (B)-(II), (C)-(III), (D)-(IV)",
       "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)", "(A)-(IV), (B)-(III), (C)-(I), (D)-(II)"),
  ["A"],
  p("Significant figures are as",
    r"\(\therefore\) 1001 : 4 ; 010.1 : 3 ; 100.100 : 6 ; 0.0010010 : 5",
    "(Significant figures)"))

q(17, "Kinetic Theory",
  p("If the root mean square velocity of hydrogen molecule at a given temperature and pressure is 2 km/s, the root mean square velocity of oxygen at the same condition in km/s is :"),
  opts("1.5", "1.0", "0.5", "2.0"),
  ["C"],
  p(r"\(V_{RMS} \propto \frac{1}{\sqrt{M}} \Rightarrow \frac{V_{O_2}}{V_{H_2}} = \sqrt{\frac{M_{H_2}}{M_{O_2}}} \Rightarrow \frac{V_{O_2}}{2} = \sqrt{\frac{2}{32}}\)",
    r"\(\Rightarrow V_{O_2} = \frac{2}{4} = 0.5\) km/s"))

q(18, "Current Electricity",
  p(r"In a metre-bridge when a resistance in the left gap is 2Ω and unknown resistance in the right gap, the balance length is found to be 40 cm. On shunting the unknown resistance with 2 Ω, the balance length changes by :"),
  opts("22.5 cm", "20 cm", "65 cm", "62.5 cm"),
  ["A"],
  p(r"\(\therefore\) Value of R : \(\frac{2}{R} = \frac{40}{60} \Rightarrow R = 3\) Ω",
    r"After shunting : \(\frac{2}{6/5} = \frac{\ell}{100 - \ell} \Rightarrow \ell = 62.5\) cm",
    "Shifting of length = 62.5 – 40 = 22.5 cm"))

q(19, "Alternating Current",
  p("A transformer has an efficiency of 80% and works at 10 V and 4 kW. If the secondary voltage is 240 V, then the current in the secondary coil is :"),
  opts("1.59 A", "15.1 A", "13.33 A", "1.33 A"),
  ["C"],
  p(r"\(\eta = \frac{P_{output}}{P_{input}} = \frac{E_s \cdot I_s}{P_{input}} \Rightarrow \frac{80}{100} = \frac{240 \times i_S}{4000}\)",
    r"\(i_S = \frac{40}{3}\) A = 13.33 A"))

at(6)

q(20, "Electric Charges and Fields",
  p(r"\(C_1\) and \(C_2\) are two hollow concentric cubes enclosing charges 2Q and 3Q respectively as shown in figure. The ratio of electric flux passing through \(C_1\) and \(C_2\) is :",
    img(20, 6, (524, 306, 730, 515), "small cube C1 enclosing charge 2Q inside a larger concentric cube C2, with charge 3Q between the two cubes")),
  opts("2 : 3", "5 : 2", "2 : 5", "3 : 4"),
  ["C"],
  p(r"\(\varphi_{C_1} = \frac{2Q}{\varepsilon_0}\), \(\varphi_{C_2} = \frac{2Q + 3Q}{\varepsilon_0}\)",
    r"\(\frac{\varphi_{C_1}}{\varphi_{C_2}} = \frac{2}{5}\); \(\varphi_{C_1} : \varphi_{C_2} = 2 : 5\)"))

q(21, "System of Particles and Rotational Motion",
  p(r"A uniform rod AB of mass 2 kg and length 30 cm at rest on a smooth horizontal surface. An impulse of force 0.2 Ns is applied to end B. The time taken by the rod to turn through at right angles will be \(\frac{\pi}{x}\) s, where x = _______."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Angular impulse \(= I \cdot \frac{\ell}{2} = \frac{m\ell^2}{12} \cdot \omega\)",
    r"\(\Rightarrow \omega = \frac{6I}{m\ell}\)",
    r"\(\omega = 2\) rad/s ; \(\because\ \theta = \omega t\)",
    r"\(\Rightarrow \frac{\pi}{2} = 2 \cdot t\)",
    r"\(\Rightarrow t = \frac{\pi}{4}\)",
    r"\(\Rightarrow x = 4\)"))

q(22, "Electric Charges and Fields",
  p(r"Suppose a uniformly charged wall provides a uniform electric field of \(2 \times 10^4\) N/C normally. A charged particle of mass 2 g being suspended through a silk thread of length 20 cm and remain stayed at a distance of 10 cm from the wall. Then the charge on the particle will be \(\frac{1}{\sqrt{x}}\) μC where x = ……… . [Use g = 10 m/s<sup>2</sup>]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\sin\theta = \frac{1}{2}\)",
    r"\(\Rightarrow \tan\theta = \frac{1}{\sqrt{3}}\)",
    r"\(\tan\theta = \frac{qE}{mg} = \frac{1}{\sqrt{3}} = \frac{1 \times 2 \times 10^4 \times 10^{-6}}{\sqrt{x} \times 20 \times 10^{-3}} \Rightarrow x = 3\)"))

at(7)

q(23, "Mechanical Properties of Solids",
  p(r"One end of a metal wire is fixed to a ceiling and a load of 2 kg hangs from the other end. A similar wire is attached to the bottom of the load and another load of 1 kg hangs from this lower wire. Then the ratio of longitudinal strain of upper wire to that of the lower wire will be _______.",
    r"[Area of cross section of wire = \(0.005\ \text{cm}^2\), Y = \(2 \times 10^{11}\ \text{Nm}^{-2}\) and g = \(10\ \text{ms}^{-2}\)]"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Strain \(= \frac{\text{Stress}}{Y} = \frac{F}{AY}\)",
    r"\(\Rightarrow\) Stress \(\propto F\)",
    r"\(\frac{(\text{Stress})_U}{(\text{Stress})_L} = \frac{F_U}{F_L} = \frac{30}{10} = 3\)"))

q(24, "Motion in a Straight Line",
  p(r"A particle initially at rest starts moving from reference point x = 0 along x-axis, with velocity v that varies as \(v = 4\sqrt{x}\) m/s. The acceleration of the particle is _______ \(\text{ms}^{-2}\)."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(a = v \cdot \frac{dv}{dx}\)",
    r"\(\Rightarrow a = 4\sqrt{x} \cdot \frac{4}{2\sqrt{x}}\)",
    r"\(\Rightarrow a = 8\) m/s<sup>2</sup>"))

q(25, "Oscillations",
  p(r"A mass m is suspended from a spring of negligible mass and the system oscillates with a frequency \(f_1\). The frequency of oscillations if a mass 9m is suspended from the same spring is \(f_2\). The value of \(\frac{f_1}{f_2}\) is _______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(f = \frac{1}{2\pi}\sqrt{\frac{K}{m}}\)",
    r"\(\Rightarrow f \propto \frac{1}{\sqrt{m}}\)",
    r"\(\frac{f_1}{f_2} = \sqrt{\frac{m_2}{m_1}} = \sqrt{\frac{9m}{m}} = 3\)"))

q(26, "Wave Optics",
  p(r"In Young’s double slit experiment, monochromatic light of wavelength 5000 Å is used. The slits are 1.0 mm apart and screen is placed at 1.0 m away from slits. The distance from the centre of the screen where intensity becomes half of the maximum intensity for the first time is __________ \(\times 10^{-6}\) m."),
  [],
  {"value": 125, "tolerance": 0},
  p(r"\(2I_0 = 4I_0\cos^2\left(\frac{\Delta\varphi}{2}\right) \Rightarrow \cos\frac{\Delta\varphi}{2} = \frac{1}{\sqrt{2}} \Rightarrow \phi = \frac{\pi}{2}\)",
    r"\(y = \frac{\Delta x \cdot D}{d} = \frac{\lambda\varphi \cdot D}{2\pi d} = \frac{\lambda D}{4d} = \frac{5 \times 10^{-7} \times 1}{4 \times 10^{-3}}\)",
    r"\(y = 125 \times 10^{-6}\)"))

at(8)

q(27, "Atoms",
  p(r"A particular hydrogen-like ion emits the radiation of frequency \(3 \times 10^{15}\) Hz when it makes transition from n = 2 to n = 1. The frequency of radiation emitted in transition from n = 3 to n = 1 is \(\frac{x}{9} \times 10^{15}\) Hz, when x = _______."),
  [],
  {"value": 32, "tolerance": 0},
  p(r"\(\frac{1}{\lambda_1} = \frac{F_1}{C} = RZ^2\left(\frac{1}{1} - \frac{1}{4}\right) = \frac{3}{4}RZ^2 \Rightarrow F_1 = 3 \times 10^{15}\) Hz",
    r"\(\frac{3}{4}RZ^2 \cdot C = 3 \times 10^{15}\)",
    r"\(\frac{1}{\lambda_2} = \frac{F_2}{C} = RZ^2\left(\frac{1}{1} - \frac{1}{9}\right) = \frac{8}{9}RZ^2 \Rightarrow F_2 = \frac{8}{9}RZ^2 \cdot C\)",
    r"\(F_2 = \frac{8}{9} \times \frac{4}{3} \times 3 \times 10^{15} = \frac{32}{9} \times 10^{15}\) Hz"))

q(28, "Electrostatic Potential and Capacitance",
  p(r"In an electrical circuit drawn below the amount of charge stored in the capacitor is _______ μC.",
    img(28, 8, (500, 522, 770, 742), "10 V battery in series with R1 = 4 Ω, capacitor C = 10 μF in series with R2 = 5 Ω in a parallel branch, and R3 = 6 Ω in the bottom branch")),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\(i_{steady} = \frac{10}{10} = 1\) A",
    r"\(q = C \cdot V_{steady} = (10 \times 6)\ \mu\)C \(= 60\ \mu\)C"))

q(29, "Moving Charges and Magnetism",
  p(r"A moving coil galvanometer has 100 turns and each turn has an area of \(2.0\ \text{cm}^2\). The magnetic field produced by the magnet is 0.01 T and deflection in the coil is 0.05 radian when a current of 10 mA is passed through it. The torsional constant of the suspension wire is \(x \times 10^{-5}\) N-m/rad. The value of x is _______."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(i = \frac{C\theta}{NBA} \Rightarrow C = \frac{NBAi}{\theta} = \frac{100 \times 0.01 \times 2 \times 10^{-4} \times 10^{-2}}{0.05}\)",
    r"\(C = \frac{2 \times 10^{-6}}{50 \times 10^{-3}} = 4 \times 10^{-5}\) N-m/rad",
    r"\(\Rightarrow x = 4\)"))

q(30, "Electromagnetic Induction",
  p(r"A coil of 200 turns and area \(0.20\ \text{m}^2\) is rotated at half a revolution per second and is placed in uniform magnetic field of 0.01 T perpendicular to axis of rotation of the coil. The maximum voltage generated in the coil is \(\frac{2\pi}{\beta}\) volt. The value of \(\beta\) is _______."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"T = 2 sec \(\Rightarrow \omega = \pi\) rad/s",
    r"\(\phi = NBA\cos\omega t \Rightarrow \varepsilon = NBA\omega\sin\omega t\)",
    r"\(\varepsilon_0 = NBA\omega = 200 \times 0.01 \times 0.2 \times \pi = 0.4\pi = \frac{2\pi}{\beta}\)",
    r"\(\beta = 5\)"))

paper.save()
