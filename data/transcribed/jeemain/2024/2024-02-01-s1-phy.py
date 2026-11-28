"""1 Feb 2024 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-02-01-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the given circuit if the power rating of Zener diode is 10 mW, the value of series resistance \(R_S\) to regulate the input unregulated supply is :",
    img(1, 1, (410, 504, 870, 700), "Zener regulator circuit: a supply V_S of 8 V in series with R_S feeds a Zener diode (V_z = 5 V) in parallel with a load R_L = 1 kΩ")),
  opts(r"\(5\ \text{k}\Omega\)", r"\(10\ \Omega\)", r"\(10\ \text{k}\Omega\)", r"\(1\ \text{k}\Omega\)"),
  ["D"],
  p(r"\(\frac{3}{R_S} + \frac{10\,\text{mW}}{5\,\text{V}} = \frac{5}{1\,\text{k}\Omega}\)",
    r"\(\frac{3}{R_S} = 3\ \text{mA}\)",
    r"\(\Rightarrow R_S = 1\ \text{k}\Omega\)"))

q(2, "Motion in a Plane",
  p(r"A particle moving in a circle of radius R with uniform speed takes time T to complete one revolution. If this particle is projected with the same speed at an angle θ to the horizontal, the maximum height attained by it is equal to 4R. The angle of projection θ is then given by:"),
  opts(r"\(\cos^{-1}\left[\frac{2gT^2}{\pi^2 R}\right]^{\frac{1}{2}}\)", r"\(\sin^{-1}\left[\frac{2gT^2}{\pi^2 R}\right]^{\frac{1}{2}}\)",
       r"\(\sin^{-1}\left[\frac{\pi^2 R}{2gT^2}\right]^{\frac{1}{2}}\)", r"\(\cos^{-1}\left[\frac{\pi R}{2gT^2}\right]^{\frac{1}{2}}\)"),
  ["B"],
  p(r"\(T = \frac{2\pi R}{V}\)",
    r"\(H_{max} = \frac{v^2\sin^2\theta}{2g} \Rightarrow 4R = \frac{v^2\sin^2\theta}{2g}\)",
    r"\(\sin^2\theta = \frac{8gR}{v^2} = \frac{2gT^2}{\pi^2 R}\)",
    r"\(\theta = \sin^{-1}\left(\frac{2gT^2}{\pi^2 R}\right)^{1/2}\)"))

at(2)

q(3, "Electrostatic Potential and Capacitance",
  p("Two identical capacitors have same capacitance C. One of them is charged to the potential V and other to the potential 2V. The negative ends of both are connected together. When the positive ends are also joined together, the decrease in energy of the combined system is :"),
  opts(r"\(\frac{1}{4}CV^2\)", r"\(\frac{3}{4}CV^2\)", r"\(2CV^2\)", r"\(\frac{1}{2}CV^2\)"),
  ["A"],
  p(r"\(E_i = \frac{1}{2}CV^2 + \frac{1}{2}C(2V)^2 = \frac{5}{2}CV^2\)",
    r"\(E_f = 2 \times \left(\frac{Q^2}{2C}\right) = \frac{9C^2V^2}{4C} = \frac{9}{4}CV^2\)",
    "Decrease in energy",
    r"\(= E_i - E_f = \left(\frac{5}{2} - \frac{9}{4}\right)CV^2 = \frac{1}{4}CV^2\)"))

q(4, "Moving Charges and Magnetism",
  p(r"A galvanometer has a resistance of 50 Ω and it allows maximum current of 5 mA. It can be converted into voltmeter to measure upto 100 V by connecting in series a resistor of resistance:"),
  opts(r"\(20050\ \Omega\)", r"\(5975\ \Omega\)", r"\(19950\ \Omega\)", r"\(19500\ \Omega\)"),
  ["C"],
  p(r"\(V = i_g(r_g + s) \Rightarrow 100 = 5 \times 10^{-3}(50 + s)\)",
    r"\(2 \times 10^4 = 50 + s \Rightarrow s = 20000 - 50 = 19950\ \Omega\)"))

q(5, "Current Electricity",
  p("The reading in the ideal voltmeter (V) shown in the given circuit diagram is :",
    img(5, 2, (435, 684, 830, 986), "circuit: two branches of three 5 V cells each with 0.2 Ω internal resistances, a 5 V cell with 0.2 Ω on the left, and a 5 V cell with 0.2 Ω on the right in series with an ideal voltmeter V")),
  opts("0 V", "5 V", "10 V", "3 V"),
  ["A"],
  p(r"Total 8 cells : \(40 - i \times (8 \times 0.2) = 0 \Rightarrow i = 25\ \text{A}\)",
    r"\(V_B - (25 \times 0.2) + 5 = V_A\)",
    r"\(V_B + 0 = V_A \Rightarrow V_A - V_B = 0\) (Reading)"))

q(6, "Laws of Motion",
  p(r"A ball of mass 0.5 kg is a string of length 50 cm. The ball is rotated on a horizontal circular path about its vertical axis. The maximum tension that the string can bear is 400 N. The maximum possible value of angular velocity of the ball in rad/s is, :"),
  opts("1000", "40", "20", "1500"),
  ["B"],
  p(r"\(T\cos\theta = mg,\ T\sin\theta = m\omega^2\ell\sin\theta\)",
    r"\(\Rightarrow T = m\omega^2\ell\)",
    r"\(\Rightarrow 400 = 0.5 \times \omega^2 \times 0.5\)",
    r"\(\Rightarrow \omega^2 = 1600\)",
    r"\(\Rightarrow \omega = 40\ \text{rad/s}\)"))

at(3)

q(7, "Atoms",
  p("The minimum energy required by a hydrogen atom in ground state to emit radiation in Balmer series is nearly :"),
  opts("13.6 eV", "1.5 eV", "12.1 eV", "1.9 eV"),
  ["C"],
  p(r"Balmer emission: transition to \(n = 2\)",
    r"To transition to \(n = 2\), minimum state to transition from is \(n = 3\)",
    r"\(\Delta E = E_{ground} - E_{n=3} = 12.1\ \text{eV}\)"))

q(8, "Units and Measurement",
  p("The dimensional formula of angular impulse is :"),
  opts(r"\([ML^2T^{-2}]\)", r"\([ML^{-2}T^{-1}]\)", r"\([ML^2T^{-1}]\)", r"\([MLT^{-1}]\)"),
  ["C"],
  p("Angular impulse = Impulse × distance from axis",
    r"[Angular impulse] = [Force] [Time] [Length] = \([ML^2T^{-1}]\)"))

q(9, "Thermodynamics",
  p(r"The pressure and volume of an ideal gas are related as \(PV^{3/2} = K\) (Constant). The work done when the gas is taken from state \(A(P_1, V_1, T_1)\) to state \(B(P_2, V_2, T_2)\) is :"),
  opts(r"\(2(P_2\sqrt{V_2} - P_1\sqrt{V_1})\)", r"\(2(P_1V_1 - P_2V_2)\)", r"\(2(P_2V_2 - P_1V_1)\)", r"\(2(\sqrt{P_1}V_1 - \sqrt{P_2}V_2)\)"),
  ["B"],
  p(r"\(W = \frac{P_FV_f - P_iV_i}{1 - \gamma} = \frac{P_2V_2 - P_1V_1}{1 - \frac{3}{2}} = -2(P_2V_2 - P_1V_1)\)",
    r"\(W = 2(P_1V_1 - P_2V_2)\)"))

q(10, "Mechanical Properties of Solids",
  p("With rise in temperature, the Young’s modulus of elasticity:"),
  opts("Decreases", "Remains unchanged", "Increases", "Changes erratically"),
  ["A"],
  p("With rise in temperature, Young’s modulus of elasticity decreases due to the increase in atomic vibrations which leads to decrease in atomic forces."))

q(11, "Kinetic Theory",
  p("Two moles a monoatomic gas is mixed with six moles of a diatomic gas. The molar specific heat of the mixture at constant volume is:"),
  opts(r"\(\frac{3}{2}R\)", r"\(\frac{9}{4}R\)", r"\(\frac{7}{4}R\)", r"\(\frac{5}{2}R\)"),
  ["B"],
  p(r"\(C_{v_{mix}} = \frac{n_1C_{v_1} + n_2C_{v_2}}{n_1 + n_2} = \frac{\frac{2 \times 3R}{2} + \frac{6 \times 5R}{2}}{2 + 6}\)",
    r"\(C_{v_{mix}} = \frac{9R}{4}\)"))

q(12, "Work, Energy and Power",
  p(r"A simple pendulum of length 1 m has a wooden bob of mass 1 kg. It is struck by a bullet of mass \(10^{-2}\) kg moving with a speed of \(2 \times 10^2\ \text{ms}^{-1}\). The bullet gets embedded into the bob. The height to which the bob rises before swinging back is (use g = 10 m/s<sup>2</sup>)"),
  opts("0.20 m", "0.35 m", "0.30 m", "0.40 m"),
  ["A"],
  p("Linear momentum conservation:",
    r"\(10^{-2} \times 2 \times 10^2 = (1 + 0.01)v\)",
    r"\(v = 2\ \text{m/s}\)",
    "Energy conservation:",
    r"\(\frac{1}{2} \times 1 \times 2^2 = 1 \times 10 \times h\)",
    r"\(h = 0.20\ \text{m}\)"))

at(4)

q(13, "Electromagnetic Waves",
  p(r"A parallel plate capacitor has a capacitance C = 200 pF. It is connected to 230 V ac supply with an angular frequency 300 rad/s. The rms value of conduction current in the circuit and displacement current in the capacitor respectively are:"),
  opts(r"14.3 μA and 143 μA", r"13.8 μA and 138 μA", r"13.8 μA and 13.8 μA", r"1.38 μA and 1.38 μA"),
  ["C"],
  p(r"\(i_{displacement} = \frac{C\,dv}{dt}\); \((i_{displacement})_{rms} = C \cdot \omega E_{rms}\)",
    r"\(= 230 \times 200 \times 10^{-12} \times 300\)",
    r"\(= 13.8 \times 10^{-6}\ \text{A} = 13.8\ \mu\text{A}\)",
    r"\((i_{conduction})_{rms} = E_{rms} \cdot \omega C = 230 \times 200 \times 10^{-12} \times 300\)",
    r"\(= 13.8 \times 10^{-6}\ \text{A} = 13.8\ \mu\text{A}\)"))

q(14, "Dual Nature of Radiation and Matter",
  p(r"The de Broglie wavelengths of a proton and an α particle are λ and 2λ respectively. The ratio of the velocities of proton and α particle will be :"),
  opts("4 : 1", "1 : 8", "8 : 1", "1 : 2"),
  ["C"],
  p(r"\(\therefore \lambda = \frac{h}{mv} \Rightarrow v = \frac{h}{m\lambda}\) : \(v \propto \frac{1}{m\lambda}\)",
    r"\(\frac{V_p}{V_\alpha} = \frac{m_\alpha\lambda_\alpha}{m_p\lambda_p} = \frac{4m_p \cdot 2\lambda}{m_p \cdot \lambda} = \frac{8}{1}\)"))

q(15, "Alternating Current",
  p("In series LCR circuit, the capacitance is changed from C to 4C. To keep the resonance frequency unchanged, the new inductance should be:"),
  opts("Increased to 4L", "Increased by 2L", r"Reduced by \(\frac{1}{4}L\)", r"Reduced by \(\frac{3}{4}L\)"),
  ["D"],
  p(r"\(\omega_i = \frac{1}{\sqrt{LC}};\ \omega_f = \frac{1}{\sqrt{4C \cdot L'}}\)",
    r"For \(\omega_i = \omega_f\): \(L' = \frac{L}{4}\) (reduced by \(\frac{3L}{4}\))"))

q(16, "Gravitation",
  p(r"If R is the radius of the earth and the acceleration due to gravity on the surface of earth is \(g = \pi^2\ \text{m/s}^2\), then the length of the second’s pendulum at a height h = 2R from the surface of earth will be :"),
  opts(r"\(\frac{4}{9}\) m", r"\(\frac{8}{9}\) m", r"\(\frac{1}{9}\) m", r"\(\frac{2}{9}\) m"),
  ["C"],
  p(r"\(g' = \frac{GM}{(R + 2R)^2} = \frac{GM}{9R^2} = \frac{g}{9}\)",
    r"\(2 = 2\pi\sqrt{\frac{\ell \times 9}{g}} \Rightarrow \ell = \frac{1}{9}\ \text{m}\)"))

at(5)

q(17, "Wave Optics",
  p(r"A monochromatic light of wavelength 6000Å is incident on the single slit of width 0.01 mm. If the diffraction pattern is formed at the focus of the convex lens of focal length 20 cm, the linear width of the central maximum is :"),
  opts("12 mm", "120 mm", "60 mm", "24 mm"),
  ["D"],
  p(r"Linear width \(= \frac{2\lambda_0 f}{d} = \frac{2(6000 \times 10^{-10})(20 \times 10^{-2})}{0.01 \times 10^{-3}} = 24 \times 10^{-3}\ \text{m} = 24\ \text{mm}\)"))

q(18, "Experimental Skills",
  p("10 divisions on the main scale of a Vernier caliper coincide with 11 divisions on the Vernier scale. If each division on the main scale is of 5 units, the least count of the instrument is :"),
  opts(r"\(\frac{10}{11}\)", r"\(\frac{1}{2}\)", r"\(\frac{5}{11}\)", r"\(\frac{50}{11}\)"),
  ["C"],
  p(r"\(10M = 11v \Rightarrow 1v = \frac{10}{11};\ v' = \frac{10}{11} \times 5 = \frac{50}{11}\)",
    r"Least count \(= M - v' = 5 - \frac{50}{11} = \frac{5}{11}\)"))

q(19, "Experimental Skills",
  p(r"The radius (r), length (ℓ) and resistance (R) of a metal wire was measured in the laboratory as",
    r"\(r = (0.35 \pm 0.05)\) cm",
    r"\(R = (100 \pm 10)\) ohm",
    r"\(\ell = (15 \pm 0.2)\) cm",
    "The percentage error in resistivity of the material of the wire is:"),
  opts("35.6%", "39.9%", "25.6%", "37.3%"),
  ["B"],
  p(r"\(\rho = \frac{RA}{\ell} = \frac{R \cdot \pi r^2}{\ell}\)",
    r"\(\therefore \frac{d\rho}{\rho} \times 100 = \frac{2dr}{r} \times 100 + \frac{dR}{R} \times 100 + \frac{d\ell}{\ell} \times 100\)",
    r"\(= 2 \times \frac{0.05}{0.35} \times 100 + \frac{10}{100} \times 100 + \frac{0.2}{15} \times 100 = 39.9\%\)"))

q(20, "Laws of Motion",
  p(r"Consider a block and trolley system as shown in figure. If the coefficient of kinetic friction between the trolley and the surface is 0.04, the acceleration of the system in ms<sup>–2</sup> is:",
    "(Consider that the string is massless and unstretchable and the pulley is also massless and frictionless):",
    img(20, 5, (470, 1076, 800, 1295), "a 20 kg trolley on a horizontal table, joined by a string over a pulley at the table edge to a 6 kg block hanging with weight 60 N; kinetic friction f_k acts on the trolley opposite to its motion")),
  opts("4", "3", "2", "1.2"),
  ["C"],
  p(r"\(60 - f_k = (20 + 6)a\)",
    r"\(60 - 200 \times 0.04 = 26a \Rightarrow a = 2\ \text{m/s}^2\)"))

at(6)

q(21, "Electromagnetic Induction",
  p(r"A rectangular loop of sides 12 cm and 5 cm, with its sides parallel to the x-axis and y-axis respectively, moves with a velocity of 5 cm/s in the positive x-axis direction, in a space containing a variable magnetic field in the positive z direction. The field has a gradient of \(10^{-3}\) T/cm along the negative x direction and it is decreasing with time at the rate of \(10^{-3}\) T/s. If the resistance of the loop is 6 mΩ, the power dissipated by the loop as heat is _______ \(\times 10^{-9}\) W."),
  [],
  {"value": 216, "tolerance": 0},
  p(r"\(I_1 = \frac{-dB}{dx} \times \frac{dx}{dt} \times A\)",
    r"\(= 30 \times 10^{-6}\ \text{V}\)",
    r"\(I_2 = \frac{-dB}{dt}A\)",
    r"\(= 6 \times 10^{-6}\ \text{V}\)",
    r"\(P = \frac{(I_1 + I_2)^2}{R} = 216 \times 10^{-9}\ \text{W}\)"))

q(22, "Mechanical Properties of Fluids",
  p(r"A plane is in level flight at constant speed and each of its two wings has an area of 40 m<sup>2</sup>. If the speed of the air is 180 km/h over the lower wing surface and 252 km/h over the upper wing surface, the mass of the plane is _______ kg. (Take air density to be 1 kg m<sup>–3</sup> and g = 10 ms<sup>–2</sup>)"),
  [],
  {"value": 9600, "tolerance": 0},
  p(r"\(P_1 - P_2 = \frac{1}{2}\rho(V_2^2 - V_1^2)\)",
    r"\(\Rightarrow P_1 - P_2 = \frac{1}{2} \times 1 \times (70^2 - 50^2)\)",
    r"\(P_1 - P_2 = 1200\ \text{N/m}^2\)",
    r"\(\therefore F = mg = (P_1 - P_2)A\)",
    r"\(\Rightarrow m = \frac{(P_1 - P_2)A}{g} = \frac{1200 \times (2 \times 40)}{10} = 9600\ \text{kg}\)"))

q(23, "Electric Charges and Fields",
  p(r"Two identical charged spheres are suspended by strings of equal lengths. The strings make an angle θ with each other. When suspended in water the angle remains the same. If density of the material of the sphere is 1.5 g/cc, the dielectric constant of water will be __________ (Take density of water = 1 g/cc)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\therefore \tan\theta = \frac{qE}{mg} = \frac{qE}{mg - F_B} \Rightarrow \frac{E}{g} = \frac{E/K}{mg - 1.vg}\)",
    r"\(\frac{E}{mg} = \frac{E/K}{mg/3} \Rightarrow 1 = \frac{3}{K} \Rightarrow K = 3\)"))

q(24, "Motion in a Straight Line",
  p(r"A particle is moving in one dimension (along x-axis) under the action of a variable force. It’s initial position was 16 m right of origin. The variation of its position (x) with time (t) is given as \(x = -3t^3 + 18t^2 + 16t\), where x is in m and t is in s. The velocity of the particle when its acceleration becomes zero is _______ m/s."),
  [],
  {"value": 52, "tolerance": 0},
  p(r"\(x = -3t^3 + 18t^2 + 16t \Rightarrow v = -9t^2 + 36t + 16\)",
    r"\(a = -18t + 36 = 0 \Rightarrow t = 2\ \text{sec}\)",
    r"\(v_{(t=2)} = -9(2)^2 + 36(2) + 16 = 52\ \text{m/s}\)"))

at(7)

q(25, "Current Electricity",
  p(r"The current in a conductor is expressed as \(I = 3t^2 + 4t^3\), where I is in Ampere and t is in second. The amount of electric charge that flows through a section of the conductor during t = 1 s to t = 2 s is _______ C."),
  [],
  {"value": 22, "tolerance": 0},
  p(r"\(\int dq = \int i \cdot dt \Rightarrow q = \int_1^2 (3t^2 + 4t^3)\,dt\)",
    r"\(q = \left[t^3 + t^4\right]_1^2 = [8 + 16 - 2] = 22\,\text{C}\)"))

q(26, "Ray Optics and Optical Instruments",
  p("The distance between object and its 3 times magnified virtual image as produced by a convex lens is 20 cm. The focal length of the lens used is _______ cm."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(|m| = \frac{v}{u} \Rightarrow v = 3u;\ |v| - |u| = 20\ \text{cm}\)",
    r"\(u = -10\ \text{cm},\ v = 30\ \text{cm}\)",
    r"\(\therefore \frac{1}{f} = \frac{1}{v} - \frac{1}{u} \Rightarrow \frac{1}{f} = \frac{-1}{30} + \frac{1}{10} \Rightarrow f = 15\ \text{cm}\)"))

q(27, "System of Particles and Rotational Motion",
  p(r"The identical spheres each of mass 2M are placed at the corners of a right angled triangle with mutually perpendicular sides equal to 4 m each. Taking point of intersection of these two sides as origin, the magnitude of position vector of the centre of mass of the system is \(\frac{4\sqrt{2}}{x}\) where the value of x is _______ ."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(27, 7, (180, 715, 400, 890), "right-angled triangle with a mass 2M at each corner; the two perpendicular sides are each 4 m, with the right-angle corner at the origin"),
    r"\(\vec{r}_{com} = \frac{2M(0) + 2M4\hat{i} + 2M4\hat{j}}{6M}\)",
    r"\(\vec{r} = \frac{4}{3}\hat{i} + \frac{4}{3}\hat{j} \Rightarrow |\vec{r}| = \frac{4\sqrt{2}}{3}\)",
    r"\(x = 3\)"))

q(28, "Waves",
  p("A tuning fork resonates with a sonometer wire of length 1 m stretched with a tension of 6 N. When the tension in the wire is changed to 54 N, the same tuning fork produces 12 beats per second with it. The frequency of the tuning fork is _______ Hz."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"Let \(f_0\) = tuning fork frequency.",
    r"\(\therefore f_0 = \frac{1}{2\ell}\sqrt{\frac{6}{\mu}}\)",
    r"And \(\frac{1}{2\ell}\sqrt{\frac{54}{\mu}} - \frac{1}{2\ell}\sqrt{\frac{6}{\mu}} = 12\)",
    r"\(\therefore \frac{1}{2\ell}\sqrt{\frac{6}{\mu}} = 6\)",
    r"\(\therefore f_0 = 6\)"))

at(8)

q(29, "Nuclei",
  p(r"The radius of a nucleus of mass number 64 is 4.8 fermi. Then the mass number of another nucleus having radius of 4 fermi is \(\frac{1000}{x}\), where x is _______."),
  [],
  {"value": 27, "tolerance": 0},
  p(r"\(R = R_0(A)^{1/3} \Rightarrow \frac{R_1}{R_2} = \left(\frac{A_1}{A_2}\right)^{\frac{1}{3}} \Rightarrow \frac{4.8}{4} = \left(\frac{64}{A_2}\right)^{\frac{1}{3}}\)",
    r"\(1.2 = \frac{4}{(A_2)^{\frac{1}{3}}} \Rightarrow A_2^{1/3} = \frac{10}{3} \Rightarrow A_2 = \frac{1000}{27}\)",
    r"\(\Rightarrow x = 27\)"))

q(30, "Moving Charges and Magnetism",
  p(r"A regular polygon of 6 sides is formed by bending a wire of length 4π meter. If an electric current of \(4\pi\sqrt{3}\) A is flowing through the sides of the polygon, the magnetic field at the centre of the polygon would be \(x \times 10^{-7}\) T. The value of x is _______."),
  [],
  {"value": 72, "tolerance": 0},
  p(r"\(B = 6 \times \left(\frac{\mu_0(4\pi\sqrt{3})}{4\pi \times \left(\frac{\pi}{\sqrt{3}}\right)}(\sin 30 + \sin 30)\right)\)",
    r"\(B = 6 \times \frac{\mu_0 \times 3}{\pi} = \frac{6 \times 4\pi \times 10^{-7} \times 3}{\pi} = 72 \times 10^{-7}\ \text{T}\)"))

paper.save()
