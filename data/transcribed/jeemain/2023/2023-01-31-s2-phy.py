"""31 Jan 2023 Shift 2, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-31-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>",
    "<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    "<tr><td>A.</td><td>Angular momentum</td><td>I.</td><td>" r"\([ML^2T^{-2}]\)" "</td></tr>"
    "<tr><td>B.</td><td>Torque</td><td>II.</td><td>" r"\([ML^{-2}T^{-2}]\)" "</td></tr>"
    "<tr><td>C.</td><td>Stress</td><td>III.</td><td>" r"\([ML^2T^{-1}]\)" "</td></tr>"
    "<tr><td>D.</td><td>Pressure gradient</td><td>IV.</td><td>" r"\([ML^{-1}T^{-2}]\)" "</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A – IV, B – II, C – I, D – III", "A – II, B – III, C – I, D – I",
       "A – III, B – I, C – IV, D – II", "A – I, B – IV, C – III, D – II"),
  ["C"],
  None,
  note="The printed option (2) reads 'D – I', which repeats 'C – I' (a source typo); it is not the keyed option, which is option (3).")

q(2, "Mechanical Properties of Solids",
  p(r"Under the same load, wire A having length 5.0 m and cross section \(2.5 \times 10^{-5}\ \mathrm{m^2}\) stretches uniformly by the same amount as another wire B of length 6.0 m and a cross section of \(3.0 \times 10^{-5}\ \mathrm{m^2}\) stretches. The ratio of the Young's modulus of wire A to that of wire B will be:"),
  opts("1 : 4", "1 : 1", "1 : 10", "1 : 2"),
  ["B"],
  p(r"\(Y_A = \frac{F \times L_A}{A_A \times \Delta L}\)",
    r"\(Y_B = \frac{F \times L_B}{A_B \times \Delta L}\)  (\(\Delta L\) is constant)",
    r"\(\frac{Y_A}{Y_B} = \frac{L_A \times A_B}{L_B \times A_A} = \frac{5 \times 3 \times 10^{-5}}{6 \times 2.5 \times 10^{-5}}\)",
    r"\(\frac{Y_A}{Y_B} = \frac{1}{1}\)"))

q(3, "Alternating Current",
  p(r"An alternating voltage source \(V = 260\sin(628t)\) is connected across a pure inductor of 5 mH. Inductive reactance in the circuit is :"),
  opts(r"\(3.14\ \Omega\)", r"\(6.28\ \Omega\)", r"\(0.318\ \Omega\)", r"\(0.5\ \Omega\)"),
  ["A"],
  p(r"\(X_L = \omega L = 628 \times 5 \times 10^{-3} = 3140 \times 10^{-3}\)",
    r"\(X_L = 3.14\ \Omega\)"))

q(4, "Motion in a Plane",
  p("A body is moving with constant speed, in a circle of radius 10 m. The body completes one revolution in 4 s. At the end of 3rd second, the displacement of body (in m) from its starting point is:"),
  opts(r"\(15\pi\)", r"\(10\sqrt{2}\)", "30", r"\(5\pi\)"),
  ["B"],
  p(r"Completing \(2\pi\) angle in 4 second",
    r"\(\omega\) (Angular velocity) \(= \frac{2\pi}{4} = \frac{\pi}{2}\) rad/sec.",
    r"Angular displacement \(= \omega t\)",
    r"Angular displacement in 3 sec. \(= \left(\frac{\pi}{2}\right)(3) = \frac{3\pi}{2}\) rad.",
    img(4, 3, (165, 325, 490, 535), "circle of radius R: the body starts at the initial position on the right and after 3π/2 rad is at the final position at the bottom; the dashed chord joins them"),
    r"Displacement \(= R\sqrt{2} = 14\) m"))

at(3)

q(5, "Electrostatic Potential and Capacitance",
  p("Considering a group of positive charges, which of the following statements is correct?"),
  opts("Net potential of the system cannot be zero at a point but net electric field can be zero at that point.",
       "Net potential of the system at a point can be zero but net electric field can't be zero at that point.",
       "Both the net potential and the net electric field cannot be zero at a point.",
       "Both the net potential and the net field can be zero at a point."),
  ["A"],
  None)

q(6, "Current Electricity",
  p("The H amount of thermal energy is developed by a resistor in 10 s when a current of 4A is passed through it. If the current is increased to 16A, the thermal energy developed by the resistor in 10 s will be:"),
  opts(r"\(\frac{H}{4}\)", "H", "4H", "16 H"),
  ["D"],
  p(r"\(H = i^2Rt = 16 \times R \times t\)",
    r"\(H^1 = 256 \times R \times t\)",
    r"\(\frac{H^1}{H} = 16 \Rightarrow H^1 = 16H\)"))

q(7, "Waves",
  p(r"For a solid rod, the Young's modulus of elasticity is \(3.2 \times 10^{11}\ \mathrm{Nm^{-2}}\) and density is \(8 \times 10^3\ \mathrm{kg\ m^{-3}}\). The velocity of longitudinal wave in the rod will be."),
  opts(r"\(3.65 \times 10^3\ \mathrm{ms^{-1}}\)", r"\(18.96 \times 10^3\ \mathrm{ms^{-1}}\)",
       r"\(145.75 \times 10^3\ \mathrm{ms^{-1}}\)", r"\(6.32 \times 10^3\ \mathrm{ms^{-1}}\)"),
  ["D"],
  p(r"\(V = \sqrt{\frac{Y}{\rho}}\)  (\(Y\to\) Young's modulus, \(\rho\to\) density, \(V\to\) velocity of wave)",
    r"\(V = \sqrt{\frac{3.2 \times 10^{11}}{8 \times 10^3}}\)",
    r"\(V = 6.32 \times 10^3\) m/s"))

at(4)

q(8, "Moving Charges and Magnetism",
  p("A long conducting wire having a current I flowing through it, is bent into a circular coil of N turns. Then it is bent into a circular coil of n turns. The magnetic field is calculated at the centre of coils in both the cases. The ratio of the magnetic field in first case to that of second case is :"),
  opts("n : N", "N : n", r"\(N^2 : n^2\)", r"\(n^2 : N^2\)"),
  ["C"],
  p(r"\(B_1 = \frac{\mu_0 i \times N}{2R}\)",
    r"\(B_2 = \frac{\mu_0 i \times n}{2R'}\)",
    r"But \((2\pi R)N = (2\pi R')n\)",
    r"So, \(R'/R = N/n\)",
    r"\(\frac{B_1}{B_2} = \left(\frac{N}{n}\right)^2\)"))

q(9, "Atoms",
  p("The radius of electron's second stationary orbit in Bohr's atom is R. The radius of 3rd orbit will be :"),
  opts(r"\(\frac{R}{3}\)", "9R", "2.25R", "3R"),
  ["C"],
  p(r"\(r_n = \frac{n^2 r_0}{Z}\)  (\(Z = 1\) for hydrogen)",
    r"for \(n = 2\): \(R = 2^2 r_0\), so \(r_0 = \frac{R}{4}\)",
    r"for \(n = 3\): \(r_3 = 3^2 \times \frac{R}{4} = \frac{9}{4}R\)",
    r"\(r_3 = 2.25\,R\)"))

q(10, "Dual Nature of Radiation and Matter",
  p("If the two metals A and B are exposed to radiation of wavelength 350 nm. The work functions of metals A and B are 4.8 eV and 2.2 eV. Then choose the correct option."),
  opts("Both metals A and B will emit photo-electrons", "Metal B will not emit photo-electrons",
       "Both metals A and B will not emit photo-electrons", "Metal A will not emit photo-electrons"),
  ["D"],
  p(r"For photo-emission \(h\nu > \phi\)",
    r"E of photon \(= \frac{12400}{350 \times 10^{-9}} = \frac{12400}{3500\ \mathrm{\AA}} = \frac{124}{35} = 3.54\) eV",
    r"for \(\phi_1\): \(h\nu < \phi_1\), \(3.54\ \mathrm{eV} < 4.8\ \mathrm{eV}\)",
    r"for \(\phi_2\): \(h\nu > \phi_2\), \(3.54\ \mathrm{eV} > 2.2\ \mathrm{eV}\)",
    "So, second plate will be able to emit electron."))

at(5)

q(11, "Moving Charges and Magnetism",
  p("The number of turns of the coil of a moving coil galvanometer is increased in order to increase current sensitivity by 50%. The percentage change in voltage sensitivity of the galvanometer will be:"),
  opts("50%", "75%", "0%", "100%"),
  ["C"],
  p("As current sensitivity increased, deflection in current increased but there will not be any change in voltage."))

q(12, "Electromagnetic Waves",
  p("Given below are two statements :",
    r"<strong>Statement I</strong> : For transmitting a signal, size of antenna (\(\ell\)) should be comparable to wavelength of signal (at least \(\ell = \frac{\lambda}{4}\) in dimension)",
    "<strong>Statement II :</strong> In amplitude modulation, amplitude of carrier wave remains constant (unchanged).",
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct"),
  ["A"],
  None)

q(13, "Laws of Motion",
  p(r"A body of mass 10 kg is moving with an initial speed of 20 m/s. The body stops after 5 s due to friction between body and the floor. The value of the coefficient of friction is: (Take acceleration due to gravity \(g = 10\ \mathrm{ms^{-2}}\))"),
  opts("0.2", "0.4", "0.5", "0.3"),
  ["B"],
  p(r"Block of mass 10 kg moving with \(U = 20\) m/s on the floor; its weight is 100 N, which gives the normal force \(N\).",
    r"Friction force \(= \mu N\)",
    r"retardation \(a = -\frac{\mu N}{m} = -10\mu\)",
    r"\(V_{final} = 0\), \(U_{initial} = 20\) m/s, time taken to stop = 5 sec.",
    r"\(v = u + at\)",
    r"\(0 = 20 + (-10\mu)(5)\)",
    r"\(\Rightarrow 50\mu = 20\)",
    r"\(\mu = \frac{20}{50} = \frac{2}{5} = 0.4\)"),
  note="The printed working shows the weight as 20 N and friction as μ(20), which does not match the question (mass 10 kg, g = 10 m/s²); the working here is corrected to give the same printed result a = −10μ, μ = 0.4.")

at(6)

q(14, "Electromagnetic Waves",
  p("Match <strong>List-I</strong> with <strong>List-II</strong>",
    "<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    "<tr><td>A.</td><td>Microwaves</td><td>I.</td><td>Physiotherapy</td></tr>"
    "<tr><td>B.</td><td>UV rays</td><td>II.</td><td>Treatment of cancer</td></tr>"
    "<tr><td>C.</td><td>Infra-red light</td><td>III.</td><td>Lasik eye surgery</td></tr>"
    "<tr><td>D.</td><td>X-ray</td><td>IV.</td><td>Aircraft navigation</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A – IV, B – I, C – II, D – III", "A – II, B – IV, C – III, D – I",
       "A – IV, B – III, C – I, D – II", "A – III, B – II, C – I, D – IV"),
  ["C"],
  None)

q(15, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Given below are two statements:",
    "<strong>Statement I :</strong> In a typical transistor, all three regions emitter, base and collector have same doping level.",
    "<strong>Statement II :</strong> In a transistor, collector is the thickest and base is the thinnest segment.",
    "In the light of the above statements, choose the <strong>most appropriate</strong> answer from the options given below."),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> are incorrect",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct"),
  ["D"],
  None)

q(16, "Thermodynamics",
  p("Heat energy of 735 J is given to a diatomic gas allowing the gas to expand at constant pressure. Each gas molecule rotates around an internal axis but do not oscillate. The increase in the internal energy of the gas will be:"),
  opts("572 J", "735 J", "441 J", "525 J"),
  ["D"],
  p(r"For isobaric process \(\Delta\theta = nC_P\Delta T\)",
    r"\(\Delta\theta = n\frac{7}{2}R\Delta T \Rightarrow nR\Delta T = \frac{2}{7}\Delta\theta\)",
    "now change in internal energy",
    r"\(\Delta U = \frac{5}{2}nR\Delta T \Rightarrow \Delta U = \frac{5}{2} \times \frac{2}{7}\Delta\theta \Rightarrow \frac{5}{7}\Delta\theta = \frac{5}{7} \times 735 = 525\) J"))

q(17, "Laws of Motion",
  p("A stone of mass 1 kg is tied to end of a massless string of length 1 m. If the breaking tension of the string is 400 N, then maximum linear velocity, the stone can have without breaking the string, while rotating in horizontal plane, is:"),
  opts(r"\(40\ \mathrm{ms^{-1}}\)", r"\(20\ \mathrm{ms^{-1}}\)", r"\(400\ \mathrm{ms^{-1}}\)", r"\(10\ \mathrm{ms^{-1}}\)"),
  ["B"],
  p(r"The tension \(T\) provides the centripetal force \(\frac{mv^2}{R}\) towards the centre O.",
    r"\(T = \frac{Mv^2}{R}\)",
    r"\(400 = \frac{1 \times v^2}{1}\)",
    r"\(v = 20\) m/s"))

at(7)

q(18, "Gravitation",
  p("A body weight W, is projected vertically upwards from earth's surface to reach a height above the earth which is equal to nine times the radius of earth. The weight of the body at that height will be:"),
  opts(r"\(\frac{W}{100}\)", r"\(\frac{W}{3}\)", r"\(\frac{W}{91}\)", r"\(\frac{W}{9}\)"),
  ["A"],
  p(r"\(W = \frac{Gm_e}{R_e^2} \times m\)",
    r"\(W' = \frac{Gm_e}{(9R_e + R_e)^2} \times m = \frac{Gm_e}{(10R_e)^2} \times m\)",
    r"\(W' = \frac{Gm_e}{100R_e^2} \times m \Rightarrow W' = \frac{1}{100} \times W\)"))

q(19, "Ray Optics and Optical Instruments",
  p(r"A microscope is focused on an object at the bottom of a bucket. If liquid with refractive index \(\frac{5}{3}\) is poured inside the bucket, then microscope have to be raised by 30 cm to focus the object again. The height of the liquid in the bucket is :"),
  opts("12 cm", "18 cm", "50 cm", "75 cm"),
  ["D"],
  p(r"\(d = h\left(1 - \frac{1}{\mu}\right)\)",
    r"\(30 = h\left(1 - \frac{3}{5}\right)\)",
    r"\(30 = h \times \frac{2}{5}\)",
    r"\(\therefore\ h = 75\) cm",
    img(19, 6, (170, 925, 300, 1145), "bucket with liquid of height h; the microscope above it is raised by 30 cm")))

q(20, "Thermodynamics",
  p(r"A hypothetical gas expands adiabatically such that its volume changes from 8 litres to 27 litres. If the ratio of final pressure of the gas to initial pressure of the gas is \(\frac{16}{81}\). Then the ratio of \(\frac{C_p}{C_v}\) will be."),
  opts(r"\(\frac{3}{1}\)", r"\(\frac{3}{2}\)", r"\(\frac{1}{2}\)", r"\(\frac{4}{3}\)"),
  ["D"],
  p(r"We know \(\frac{C_P}{C_V} = \gamma\)",
    r"and for an adiabatic process \(P_1V_1^\gamma = P_2V_2^\gamma\)",
    r"\(\frac{P_1}{P_2} = \left(\frac{V_2}{V_1}\right)^\gamma\)",
    r"\(\frac{81}{16} = \left(\frac{27}{8}\right)^\gamma\)",
    r"\(\left(\frac{3}{2}\right)^4 = \left(\frac{3}{2}\right)^{3\gamma}\)",
    "comparing power index",
    r"\(4 = 3\gamma\)",
    r"\(\gamma = 4/3\)"))

at(8)

q(21, "Wave Optics",
  p(r"Two light waves of wavelengths 800 and 600 nm are used in Young's double slit experiment to obtain interference fringes on a screen placed 7 m away from plane of slits. If the two slits are separated by 0.35 mm, then shortest distance from the central bright maximum to the point where the bright fringes of the two wavelength coincide will be ___________ mm."),
  [],
  {"value": 48, "tolerance": 0},
  p(r"\(D = 7\) m",
    r"\(d = 0.35 \times 10^{-3}\) m",
    r"\(\lambda_1 = 800 \times 10^{-9}\) m",
    r"\(\lambda_2 = 600 \times 10^{-9}\) m",
    "Let Y be the common distance of the bright fringes by the both wavelength",
    r"\(Y = \frac{n_1\lambda_1D}{d} = \frac{n_2\lambda_2D}{d}\)",
    r"\(n_1\lambda_1 = n_2\lambda_2\)",
    r"\(n_1 \times 800 \times 10^{-9} = n_2 \times 600 \times 10^{-9}\)",
    r"\(4n_1 = 3n_2\)",
    r"for \(n\) to be minimum and integer: \(n_1 = 3,\ n_2 = 4\)",
    r"\(Y = \frac{n_1\lambda_1D}{d}\)",
    r"\(Y = \frac{3 \times 800 \times 10^{-9} \times 7}{0.35 \times 10^{-3}}\)",
    r"\(Y = 48\) mm"))

q(22, "Current Electricity",
  p(r"For the given circuit, in the steady state, \(|V_B - V_D| =\) _________ V.",
    img(22, 8, (555, 1210, 715, 1380), "bridge circuit: 6 V battery across A and C; A to B is 2 ohm, B to C is a 1 ohm resistor in parallel with a branch containing 2 ohm and 1 microfarad capacitors, A to D is 10 ohm and D to C is 2 ohm")),
  [],
  {"value": 1, "tolerance": 0},
  p("After a long time the capacitors carry no current, so the 2 Ω + 1 Ω arm ABC carries 2 A (6 V across 3 Ω) and the 10 Ω + 2 Ω arm ADC carries 1/2 A (6 V across 12 Ω).",
    img(22, 9, (170, 140, 440, 390), "steady-state circuit: 2 A through the 2 ohm resistor AB and the 1 ohm resistor BC, 1/2 A through the 10 ohm resistor AD and the 2 ohm resistor DC"),
    "KVL :",
    r"\(V_B - 2 \times 1 + 2 \times \frac{1}{2} = V_D\)",
    r"\(\Rightarrow V_B - V_D = 1\) V"))

q(23, "Electrostatic Potential and Capacitance",
  p(r"Two parallel plate capacitors \(C_1\) and \(C_2\) each having capacitance of \(10\ \mu\mathrm{F}\) are individually charged by a 100 V D.C. source. Capacitor \(C_1\) is kept connected to the source and a dielectric slab is inserted between it plates. Capacitor \(C_2\) is disconnected from the source and then a dielectric slab is inserted in it. Afterwards the capacitor \(C_1\) is also disconnected from the source and the two capacitors are finally connected in parallel combination. The common potential of the combination will be___________ V. (Assuming Dielectric constant = 10)"),
  [],
  {"value": 55, "tolerance": 0},
  p(img(23, 9, (170, 685, 520, 975), "capacitor A (k = 10, still connected to the 100 V source) has charge 10000 and capacitance 100 microfarad; capacitor B (k = 10, disconnected) keeps charge 1000 and has capacitance 100 microfarad"),
    r"\(V = \frac{1000 + 10000}{100 + 100} = \frac{11000}{200} = 55\) V"),
  note="In the printed figure the labels A and B are interchanged relative to the question: the capacitor kept connected to the source ends with charge 10000 and the disconnected one keeps charge 1000. The final answer is unaffected.")

q(24, "Work, Energy and Power",
  p("A ball is dropped from a height of 20 m. If the coefficient of restitution for the collision between ball and floor is 0.5, after hitting the floor, the ball rebounds to a height of_________m."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Ball dropped from \(H = 20\) m reaches the floor with speed \(v\) and rebounds with speed \(ev\).",
    r"\(v = \sqrt{2gH}\ \ \ldots(1)\)",
    r"\(H_{max} = \frac{e^2v^2}{2g}\ \ \ldots(2)\)",
    "from equation (1) and (2)",
    r"\(H_{max} = \frac{e^2(2gH)}{2g}\)",
    r"\(H_{max} = \frac{1}{4} \times 20 = 5\) m"))

at(10)

q(25, "Alternating Current",
  p(r"A series LCR circuit consists of \(R = 80\ \Omega\), \(X_L = 100\ \Omega\), and \(X_C = 40\ \Omega\). The input voltage is \(2500\cos(100\pi t)\) V. The amplitude of current, in the circuit, is______________ A."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(V_0 = I_0Z\)  \(\left[Z = \sqrt{R^2 + (X_L - X_C)^2}\right]\)",
    r"\(I_0 = \frac{V_0}{Z}\)",
    r"\(I_0 = \frac{2500}{\sqrt{(80)^2 + (100 - 40)^2}} = \frac{2500}{\sqrt{80^2 + 60^2}} = \frac{2500}{100} = 25\) A"))

q(26, "System of Particles and Rotational Motion",
  p(r"Two discs of same mass and different radii are made of different materials such that their thicknesses are 1 cm and 0.5 cm respectively. The densities of materials are in the ratio 3:5. The moment of inertia of these discs respectively about their diameters will be in the ratio of \(\frac{x}{6}\). The value of x is_________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(m_1 = m_2\)",
    r"\(\pi R_1^2 \times t_1 \times \rho_1 = \pi R_2^2 \times t_2 \times \rho_2\)",
    r"\(\frac{R_1^2}{R_2^2} = \frac{25}{30}\)",
    r"\(\frac{I_1}{I_2} = \frac{\frac{mR_1^2}{4}}{\frac{mR_2^2}{4}} = \frac{R_1^2}{R_2^2} = \frac{25}{30} = \frac{5}{6}\)"))

q(27, "Waves",
  p(r"The displacement equations of two interfering waves are given by",
    r"\(y_1 = 10\sin\left(\omega t + \frac{\pi}{3}\right)\) cm, \(y_2 = 5\left[\sin\omega t + \sqrt{3}\cos\omega t\right]\) cm respectively.",
    "The amplitude of the resultant wave is_______ cm."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(y_1 = 10\sin\left(\omega t + \frac{\pi}{3}\right)\)",
    r"\(y_2 = 5 \times 2\left(\frac{\sqrt{3}}{2}\cos\omega t + \frac{1}{2}\sin\omega t\right) = 10\sin\left(\omega t + \frac{\pi}{3}\right)\)",
    r"\(y_{net} = y_1 + y_2 = 20\sin\left(\omega t + \frac{\pi}{3}\right)\)"))

at(11)

q(28, "Atoms",
  p(r"If the binding energy of ground state electron in a hydrogen atom is 13.6 eV, then, the energy required to remove the electron from the second excited state of \(\mathrm{Li^{2+}}\) will be : \(x \times 10^{-1}\) eV. The value of x is_____."),
  [],
  {"value": 136, "tolerance": 0},
  p(r"\(E = 13.6 \times \frac{z^2}{n^2}\) eV  \([n = 3;\ z = 3]\)",
    r"\(E_{Li} = 13.6 \times \frac{(3)^2}{(3)^2}\)",
    r"\(E_{Li} = 13.6\) eV \(= 136 \times 10^{-1}\) eV"))

q(29, "Thermal Properties of Matter",
  p(r"A water heater of power 2000 W is used to heat water. The specific heat capacity of water is \(4200\ \mathrm{J\ kg^{-1}\ K^{-1}}\). The efficiency of heater is 70%. Time required to heat 2 kg of water from 10°C to 60°C is______S. (Assume that the specific heat capacity of water remains constant over the temperature range of the water)."),
  [],
  {"value": 300, "tolerance": 0},
  p(r"Power of heater = 2000 W",
    r"heat required \(= ms\Delta T = 2 \times 4200 \times (60 - 10) = 420000\) J",
    "efficiency of power is 70%",
    r"70% of power \(= \frac{70}{100} \times 2000 = 1400\) W",
    r"Time taken \(= \frac{\text{heat}}{\text{power}} = \frac{420000}{1400} = 300\) s"))

q(30, "Motion in a Plane",
  p(r"Two bodies are projected from ground with same speeds \(40\ \mathrm{ms^{-1}}\) at two different angles with respect to horizontal. The bodies were found to have same range. If one of the body was projected at an angle of \(60^\circ\), with horizontal then sum of the maximum heights, attained by the two projectiles, is_______ m. (Given \(g = 10\ \mathrm{ms^{-2}}\))"),
  [],
  {"value": 80, "tolerance": 0},
  p(img(30, 11, (170, 740, 380, 920), "two trajectories from the same point with the same range R, launched at 30 degrees and 60 degrees, with maximum heights H1 and H2"),
    r"\(H_1 = \frac{u^2\sin^2 30^\circ}{2g}\),  \(H_2 = \frac{u^2\sin^2 60^\circ}{2g}\)",
    r"\(H_1 = \frac{u^2}{8g}\),  \(H_2 = \frac{3u^2}{8g}\)",
    r"\(\therefore\ H_1 + H_2 = \frac{4u^2}{8g} = 80\) m"))

paper.save()
