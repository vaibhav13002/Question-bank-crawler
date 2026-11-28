"""30 Jan 2024 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-30-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Dual Nature of Radiation and Matter",
  p(r"For the photoelectric effect, the maximum kinetic energy (E<sub>k</sub>) of the photoelectrons is plotted against the frequency (\(\nu\)) of the incident photons as shown in figure. The slope of the graph gives",
    img(1, 1, (485, 493, 740, 715), "straight line graph of E_k against frequency nu starting from a point on the frequency axis, making angle theta with it")),
  opts("Charge of electron", "Work function of the metal", "Ratio of Planck's constant to electric charge", "Planck's constant"),
  ["D"],
  p("For photoelectric effect",
    r"\(h\nu = k + \phi_0\)",
    r"\(k = h\nu - \phi_0\)",
    r"Compare with \(y = mx \pm c\)",
    "Slope (m) = h"))

q(2, "Alternating Current",
  p(r"An alternating voltage \(V(t) = 220 \sin 100\pi t\) volt is applied to a purely resistive load of 50 Ω. The time taken for the current to rise from half of the peak value to the peak value is:"),
  opts("3.3 ms", "2.2 ms", "5 ms", "7.2 ms"),
  ["A"],
  p(r"\(i = I_0 \sin(100\pi t)\)",
    r"Time taken to reach \(i = \frac{I_0}{2}\) from i = 0",
    r"\(\frac{I_0}{2} = I_0 \sin(100\pi t_1)\)",
    r"\(\Rightarrow t_1 = \frac{1}{600}\) second",
    r"Time taken to reach I<sub>0</sub> from i = 0",
    r"\(t_2 = \frac{T}{4} = \frac{1}{200}\) second",
    r"So, \(\Delta T = 3.3 \times 10^{-3}\) s"))

at(2)

q(3, "Motion in a Plane",
  p(r"Projectiles A and B are thrown at angles of 45° and 60° with vertical respectively from top of a 400 m high tower. If their ranges and times of flight are same, the ratio of their speeds of projection v<sub>A</sub> : v<sub>B</sub> is : [Take g = 10 m/s<sup>2</sup>]"),
  opts(r"\(1 : \sqrt{3}\)", r"\(1 : \sqrt{2}\)", r"\(\sqrt{2} : 1\)", "1 : 2"),
  ["B"],
  p("For same time of flight, vertical component of velocity of projection must be same.",
    r"\(v_A \sin 45° = v_B \sin 30°\)",
    r"\(\Rightarrow \frac{v_A}{v_B} = 1 : \sqrt{2}\)"),
  note="Checked: equal times of flight from the tower need equal vertical components, v_A cos45° = v_B cos60°, giving 1 : √2 (equal ranges cannot also hold exactly; the official key uses the vertical-component condition)")

q(4, "Units and Measurement",
  p(r"If mass is written as \(m = kc^PG^{-1/2}h^{1/2}\) then the value of P will be : (Constant have their usual meaning with k a dimensionless constant)"),
  opts("–1/3", "1/2", "2", "1/3"),
  ["B"],
  p(r"\(m = kc^PG^{-1/2}h^{1/2}\)",
    r"\([M] = [LT^{-1}]^P\,[M^{-1}L^3T^{-2}]^{-1/2}\,[ML^2T^{-1}]^{1/2}\)",
    r"On solving \(P = \frac{1}{2}\)"))

q(5, "Electric Charges and Fields",
  p(r"A particle of charge '–q' and mass 'm' moves in a circle of radius 'r' around an infinitely long line charge of linear charge density '+λ'. Then time period will be given as :",
    "(Consider k as Coulomb's constant)"),
  opts(r"\(T = \frac{1}{2\pi r}\sqrt{\frac{m}{2k\lambda q}}\)",
       r"\(T^2 = \frac{4\pi^2 m}{2k\lambda q}r^3\)",
       r"\(T = 2\pi r\sqrt{\frac{m}{2k\lambda q}}\)",
       r"\(T = \frac{1}{2\pi}\sqrt{\frac{2k\lambda q}{m}}\)"),
  ["C"],
  p("Centrifugal force = Centripetal force",
    r"\(\frac{mv^2}{r} = \frac{\lambda}{2\pi\varepsilon_0 r}q\)",
    r"\(\Rightarrow v = \sqrt{\frac{\lambda q}{2\pi m\varepsilon_0}}\)",
    r"\(\therefore T = \frac{2\pi r}{v} = 2\pi r\sqrt{\frac{m}{2k\lambda q}}\)"))

q(6, "Electromagnetic Waves",
  p("Match List I with List II",
    r'<table><tr><th></th><th>List I</th><th></th><th>List II</th></tr>'
    r'<tr><td>A.</td><td>Gauss&#39;s law of magnetostatics</td><td>I.</td><td>\(\oint \vec{E} \cdot d\vec{a} = \frac{1}{\varepsilon_0}\int \rho\, dv\)</td></tr>'
    r'<tr><td>B.</td><td>Faraday&#39;s law of electro magnetic induction</td><td>II.</td><td>\(\oint \vec{B} \cdot d\vec{a} = 0\)</td></tr>'
    r'<tr><td>C.</td><td>Ampere&#39;s law</td><td>III.</td><td>\(\oint \vec{E} \cdot d\vec{\ell} = \frac{-d}{dt}\int \vec{B} \cdot d\vec{a}\)</td></tr>'
    r'<tr><td>D.</td><td>Gauss&#39;s law of electrostatics</td><td>IV.</td><td>\(\oint \vec{B} \cdot d\vec{\ell} = \mu_0 I\)</td></tr></table>',
    "Choose the correct answer from the options given below."),
  opts("A-I, B-III, C-IV, D-II", "A-III, B-IV, C-I, D-II", "A-IV, B-II, C-III, D-I", "A-II, B-III, C-IV, D-I"),
  ["D"],
  p(r"Gauss's law of magnetostatics \(\Rightarrow \oint \vec{B} \cdot d\vec{a} = 0\)",
    r"Faraday's law of electromagnetic induction \(\Rightarrow \oint \vec{E} \cdot d\vec{\ell} = \frac{-d}{dt}\int \vec{B} \cdot d\vec{a}\)",
    r"Ampere's law \(\Rightarrow \oint \vec{B} \cdot d\vec{\ell} = \mu_0 I\)",
    r"Gauss's law of electrostatics \(\Rightarrow \oint \vec{E} \cdot d\vec{a} = \frac{1}{\varepsilon_0}\int \rho\, dv\)"))

at(3)

q(7, "Wave Optics",
  p(r"A beam of unpolarised light of intensity I<sub>0</sub> is passed through a Polaroid A and then another Polaroid B which is oriented so that its principal plane makes an angle of 45° relative to that of A. The intensity of emergent light is:"),
  opts(r"\(I_0/8\)", r"\(I_0/4\)", r"\(I_0/2\)", r"\(I_0\)"),
  ["B"],
  p(r"\(I_1 = \frac{I_0}{2}\)",
    r"\(I_2 = \frac{I_0}{2}\cos^2(45°)\)",
    r"\(= \frac{I_0}{4}\)"))

q(8, "Atoms",
  p(r"An electron revolving in n<sup>th</sup> Bohr orbit has magnetic moment \(\mu_n\). If \(\mu_n \propto n^x\), the value of x is"),
  opts("1", "3", "0", "2"),
  ["A"],
  p(r"Magnetic moment of electron \(= \frac{ehn}{4\pi m_e}\)",
    "From given value x = 1"))

q(9, "Electromagnetic Waves",
  p(r"If the total energy transferred to a surface in time t is \(6.48 \times 10^5\) J, then the magnitude of the total momentum delivered to this surface for complete absorption will be :"),
  opts(r"\(2.46 \times 10^{-3}\) kg m/s", r"\(4.32 \times 10^{-3}\) kg m/s", r"\(1.58 \times 10^{-3}\) kg m/s", r"\(2.16 \times 10^{-3}\) kg m/s"),
  ["D"],
  p(r"E = PC",
    r"\(\Rightarrow P = \frac{E}{C}\)",
    r"\(= \frac{6.48 \times 10^5}{3 \times 10^8}\)",
    r"\(= 2.16 \times 10^{-3}\) kg m/s"))

q(10, "Nuclei",
  p(r"In a nuclear fission reaction of an isotope of mass M, three similar daughter nuclei of same mass are formed. The speed of a daughter nuclei in terms of mass defect \(\Delta M\) will be :"),
  opts(r"\(c\sqrt{\frac{3\Delta M}{M}}\)", r"\(\sqrt{\frac{2c\Delta M}{M}}\)", r"\(\frac{\Delta Mc^2}{3}\)", r"\(c\sqrt{\frac{2\Delta M}{M}}\)"),
  ["D"],
  p(r"\((M - 3m)c^2 = 3\left(\frac{1}{2}mV^2\right)\)",
    r"\(V = \sqrt{\frac{2\Delta mc^2}{3m}}\)",
    r"Again \(\Delta m = M - 3m\)",
    r"\(m = \frac{M - \Delta m}{3}\)",
    r"\(V = \sqrt{\frac{2\Delta mc^2}{M - \Delta m}}\)",
    r"\(= c\sqrt{\frac{2\Delta M}{M}}\)"))

at(4)

q(11, "Gravitation",
  p("Escape velocity of a body from earth is 11.2 km/s. If the radius of a planet be one third the radius of earth and mass be one-sixth that of earth, the escape velocity from the planet is :"),
  opts("4.2 km/s", "8.4 km/s", "7.9 km/s", "11.2 km/s"),
  ["C"],
  p(r"Escape velocity \((V) = \sqrt{\frac{2GM}{R}}\)",
    r"\(V_e = \sqrt{\frac{2GM_e}{R_e}}\)",
    r"\(V_p = \sqrt{\frac{2GM_e \times 3}{6R_e}}\)",
    r"\(V_p = \frac{1}{\sqrt{2}}V_e\)",
    "= 7.9 km/s"))

q(12, "Thermodynamics",
  p("Choose the correct statement for processes A and B shown in figure.",
    img(12, 4, (505, 885, 715, 1100), "P-V graph with two falling curves, A less steep and B steeper, meeting at a point")),
  opts("PV = k for process B and A",
       r"\(\frac{P^{\gamma-1}}{T^{\gamma}} = k\) for process B and T = k for process A",
       r"\(\frac{T^{\gamma}}{P^{\gamma-1}} = k\) for process A and PV = k for process B",
       r"\(PV^{\gamma} = k\) for process B and PV = k for process A"),
  ["B", "D"],
  p("Slope of curve B > slope of curve A so A is isothermal process while B is adiabatic process.",
    "Curve (B) is adiabatic",
    r"Adiabatic \(\Rightarrow pv^{\gamma}\) = constant",
    r"or \(p\left(\frac{T}{P}\right)^{\gamma}\) = constant",
    r"\(\frac{T^{\gamma}}{P^{\gamma-1}}\) = constant",
    "Curve (A) is isothermal",
    "T = constant",
    "PV = constant"),
  note="Checked: B (steeper) is adiabatic, so PV^γ and T^γ/P^(γ-1) (hence P^(γ-1)/T^γ) are constant; A is isothermal, so T and PV are constant; options 2 and 4 both correct")

at(5)

q(13, "Laws of Motion",
  p(r"A block of mass m is placed on a surface having vertical cross-section given by \(y = \frac{x^2}{4}\). If coefficient of friction is 0.5, the maximum height above the ground at which block can be placed without slipping is:"),
  opts(r"\(\frac{1}{2}\) m", r"\(\frac{1}{6}\) m", r"\(\frac{1}{3}\) m", r"\(\frac{1}{4}\) m"),
  ["D"],
  p(r"at equilibrium, \(\tan\theta = \mu\)",
    r"\(\Rightarrow \frac{dy}{dx} = \frac{x}{2}\)",
    r"\(\Rightarrow \frac{1}{2} = \frac{x}{2}\)",
    r"\(\Rightarrow x = 1\)",
    r"\(\Rightarrow y = \frac{1}{4}\) m"))

q(14, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the given circuit, the voltage across load resistance (R<sub>L</sub>) is",
    img(14, 5, (400, 775, 825, 930), "15 V battery in series with forward biased diodes D1 (Ge) and D2 (Si), a 1.5 kΩ resistor and load R_L = 2.5 kΩ")),
  opts("14.00 V", "9.00 V", "8.50 V", "8.75 V"),
  ["D"],
  p("From KVL",
    r"\(15 - (0.3 + 0.7) = (1.5 + 2.5)\text{ k} \times I\)",
    r"\(I = \frac{7}{2}\) mA",
    r"\(V_L = \left(\frac{7}{2}\text{ m}\right)\left(\frac{5}{2}\text{ k}\right)\)",
    "= 8.75 V"))

q(15, "Kinetic Theory",
  p(r"If three moles of monoatomic gas \(\left(\gamma = \frac{5}{3}\right)\) is mixed with two moles of a diatomic gas \(\left(\gamma = \frac{7}{5}\right)\), the value of adiabatic exponent \(\gamma\) for the mixture is"),
  opts("1.35", "1.52", "1.75", "1.40"),
  ["B"],
  p(r"\(F_{mix} = \frac{3 \times 3 + 2 \times 5}{5} = \frac{19}{5}\)",
    r"\(\therefore \gamma = 1 + \frac{2}{\left(\frac{19}{5}\right)} = 1 + \frac{10}{19}\)",
    r"\(\Rightarrow \gamma = \frac{29}{19}\)",
    r"\(\Rightarrow \gamma = 1.52\)"))

at(6)

q(16, "Work, Energy and Power",
  p(r"A block of mass 1 kg is pushed up a surface inclined to horizontal at an angle of 60° by a force of 10 N parallel to the inclined surface as shown in figure. When the block is pushed up by 10 m along inclined surface, the work done against frictional force is [g = 10 m/s<sup>2</sup>]",
    img(16, 6, (530, 388, 690, 558), "block M on a 60° incline pushed up the incline by 10 N, μs = 0.1")),
  opts("5 J", r"\(5\sqrt{3}\) J", r"\(5 \times 10^3\) J", "10 J"),
  ["A"],
  p(r"Maximum friction force \(= \mu mg\cos\theta = \frac{1}{2}\) N",
    r"Work done against friction \(= \left(\frac{1}{2}\right) \times 10 = 5\) J"))

q(17, "Thermal Properties of Matter",
  p(r"A block of ice at –10°C is slowly heated and converted to steam at 100°C. Which of the following curves represent the phenomenon qualitatively:"),
  opts(img(17, 6, (212, 803, 445, 1025), "temperature against heat supplied: rise, flat, rise without a final flat part"),
       img(17, 6, (648, 803, 880, 1025), "temperature against heat supplied: starts at a positive heat value, rise, flat, vertical jump, flat, rise"),
       img(17, 6, (215, 1028, 445, 1250), "temperature against heat supplied: rise, flat, rise, flat"),
       img(17, 6, (652, 1028, 895, 1250), "temperature against heat supplied: starts at a positive heat value, rise, flat, rise")),
  ["C"],
  p(r"ice (–10°C) → ice (0°C): T-change",
    r"ice (0°C) → water (0°C): T-constant",
    r"water (0°C) → water (100°C): T-changes",
    r"water (100°C) → steam (100°C): T-constant"))

at(7)

q(18, "Laws of Motion",
  p("Three blocks A, B and C are pulled on a horizontal smooth surface by a force of 80 N as shown in figure. The tensions T<sub>1</sub> and T<sub>2</sub> in the string are respectively:",
    img(18, 7, (220, 360, 740, 432), "blocks A 5 kg, B 3 kg, C 2 kg connected by strings T1 and T2, F = 80 N pulling C")),
  opts("80 N, 100 N", "88 N, 96 N", "40 N, 64 N", "60 N, 80 N"),
  ["C"],
  p(r"Acceleration of system \((a) = \frac{80}{10} = 8\) m/s<sup>2</sup>",
    r"\(\Rightarrow T_1 = (5 \times 8)\) N",
    r"and, \(T_2 - T_1 = (3 \times 8)\) N",
    r"\(T_2 = (8 \times 8)\) N"))

q(19, "Experimental Skills",
  p("If 50 Vernier divisions are equal to 49 main scale divisions of a traveling microscope and one smallest reading of main scale is 0.5 mm, the Vernier constant of traveling microscope is"),
  opts("0.01 mm", "0.1 cm", "0.01 cm", "0.1 mm"),
  ["A"],
  p("MSD = 0.5 mm",
    "LC = MSD – VSD",
    r"\(= \frac{MSD}{50} = 0.01\) mm"))

q(20, "Current Electricity",
  p("When a potential difference V is applied across a wire of resistance R, it dissipates energy at a rate W. If the wire is cut into two halves and these halves are connected mutually parallel across the same supply, the energy dissipation rate will become:"),
  opts(r"\(\frac{1}{2}\) W", "4 W", r"\(\frac{1}{4}\) W", "2 W"),
  ["B"],
  p(r"In 1st case : \(W = \frac{V^2}{R}\)",
    r"In 2<sup>nd</sup> case : \(W' = \frac{V^2}{\left(\frac{R}{4}\right)}\)",
    r"\(\Rightarrow W' = 4W\)"))

q(21, "Electric Charges and Fields",
  p(r"Two identical charged spheres are suspended by strings of equal lengths. The strings make an angle of 37° with each other. When suspended in a liquid of density 0.7 g/cm<sup>3</sup>, the angle remains same. If density of material of the sphere is 1.4 g/cm<sup>3</sup>, the dielectric constant of the liquid is _______.",
    r"\(\left(\tan 37° = \frac{3}{4}\right)\)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\frac{F_e}{mg} = \frac{\left(\frac{F_e}{k}\right)}{mg - \sigma vg}\)",
    r"\(k = \frac{\rho}{\rho - \sigma}\)",
    r"\(= \frac{1.4}{1.4 - 0.7}\)",
    r"\(k = \frac{1.4}{0.7}\)",
    "k = 2"))

at(8)

q(22, "Waves",
  p(r"A point source is emitting sound waves of intensity \(16 \times 10^{-8}\) Wm<sup>–2</sup> at the origin. The difference in intensity (magnitude only) at two points located at a distance of 2 m and 4 m from the origin respectively will be _____ \(\times 10^{-8}\) Wm<sup>–2</sup>."),
  [],
  {"value": 3, "tolerance": 0},
  p("Question is not correctly represented, loosely it can be solved as below",
    r"\(I \propto \frac{1}{r^2}\)",
    r"\(\therefore I_1 = \frac{16 \times 10^{-8}}{(2)^2} = 4 \times 10^{-8}\)",
    r"\(I_2 = \frac{16 \times 10^{-8}}{(4)^2} = 1 \times 10^{-8}\)",
    r"\(\therefore \Delta I = I_1 - I_2\)",
    r"\(= 3 \times 10^{-8}\) W/m<sup>2</sup>"),
  note="Checked: reading the given intensity as that at 1 m from the source, I ∝ 1/r² gives 4 – 1 = 3 (×10⁻⁸ W m⁻²)")

q(23, "Alternating Current",
  p("A power transmission line feeds input power at 2.3 kV to a step-down transformer with its primary winding having 3000 turns. The output power is delivered at 230 V by the transformer. The current in the primary of the transformer is 5 A and its efficiency is 90%. The winding of transformer is made of copper. The output current of transformer is _______ A."),
  [],
  {"value": 45, "tolerance": 0},
  p(r"\(V_i = 2.3\) kV, \(N_i = 3000\), \(I_i = 5\) A, \(V_0 = 230\) V",
    r"\(P_0 = 0.9 \times 2.3 \text{ kV} \times 5 \text{ A} = 10.35\) kW",
    r"\(P_0 = I_0V_0\)",
    r"\(I_0 = \frac{P_0}{V_0} = 45\) A"))

q(24, "Ray Optics and Optical Instruments",
  p("In an experiment to measure the focal length (f) of a convex lens, the magnitude of object distance (x) and the image distance (y) are measured with reference to the focal point of the lens. The y-x plot is shown in figure. The focal length of the lens is _______ cm.",
    img(24, 8, (180, 1115, 525, 1405), "y against x curve through points A, B, C, D, E; the line y = 40 – x touches the curve at C (20, 20)")),
  [],
  {"value": 20, "tolerance": 0},
  p("<strong>Method I</strong>",
    r"\(x_1x_2 = f^2\)",
    r"\(\Rightarrow f = 20\) cm",
    "<strong>Method II</strong>",
    r"\(\frac{1}{f + 20} - \frac{1}{-(f + 20)} = \frac{1}{f}\)",
    r"\(\frac{2}{f + 20} = \frac{1}{f}\)",
    r"\(\Rightarrow f = 20\) cm"))

at(9)

q(25, "Moving Charges and Magnetism",
  p(r"The current of 5 A flows in a square loop of sides 1 m is placed in air. The magnetic field at the centre of the loop is \(X\sqrt{2} \times 10^{-7}\) T. The value of X is ______."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"Magnetic field at centre \(= 4\left[\frac{\mu_0 I}{4\pi d}(\sin 45° + \sin 45°)\right]\)",
    r"\(d = \frac{1}{2}\) m",
    r"\(B_c = 4 \times 10^{-7} \times 5 \times 2 \times \frac{2}{\sqrt{2}}\)",
    r"\(= 40\sqrt{2} \times 10^{-7}\) T"))

q(26, "System of Particles and Rotational Motion",
  p(r"Two discs of moment of inertia I<sub>1</sub> = 4 kg m<sup>2</sup> and I<sub>2</sub> = 2 kg m<sup>2</sup>, about their central axes and normal to their planes, rotating with angular speeds 10 rad/s and 4 rad/s respectively are brought into contact face to face with their axes of rotation coincident. The loss in kinetic energy of the system in the process is _______ J."),
  [],
  {"value": 24, "tolerance": 0},
  p("From angular momentum conservation",
    r"\(40 + 8 = 6\omega\)",
    r"\(\omega = 8\) rad/s (common velocity)",
    r"Loss in K.E. \(= \frac{1}{2}[4 \times 100 + 2 \times 16 - 6 \times 64]\)",
    "= 24 J"))

q(27, "Current Electricity",
  p("Two resistance of 100 Ω and 200 Ω are connected in series with a battery of 4 V and negligible internal resistance. A voltmeter is used to measure voltage across 100 Ω resistance, which gives reading as 1 V. The resistance of voltmeter must be ______ Ω."),
  [],
  {"value": 200, "tolerance": 0},
  p("Voltage across 200 Ω = 3 V",
    r"Current in loop \(= \frac{3}{200}\)",
    r"For voltmeter \(= \left(\frac{100R}{100 + R}\right) \times \frac{3}{200} = 1\)",
    "R = 200 Ω"))

q(28, "Motion in a Plane",
  p(r"A vector has magnitude same as that of \(\vec{A} = 3\hat{i} + 4\hat{j}\) and is parallel to \(\vec{B} = 4\hat{i} + 3\hat{j}\). The x and y components of this vector in first quadrant are x and 3 respectively where x = _______."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"The vector \((\vec{C}) = 5\left(\frac{4\hat{i} + 3\hat{j}}{5}\right)\)",
    r"\(= 4\hat{i} + 3\hat{j}\)",
    "x-component = 4"))

at(10)

q(29, "Oscillations",
  p(r"A simple pendulum is placed at a place where its distance from the earth's surface is equal to the radius of the earth. If the length of the string is 4m, then the time period of small oscillations will be _____s. (Take g = \(\pi^2\) ms<sup>–2</sup>)"),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(g' = \frac{g}{4}\)",
    r"\(T' = 2\pi\sqrt{\frac{4\ell}{g}}\)",
    r"\(T' = 2\pi\sqrt{\frac{4 \times 4}{\pi^2}} = \frac{2\pi \times 4}{\pi}\)",
    "= 8 sec"))

q(30, "Mechanical Properties of Fluids",
  p(r"A big drop is formed by coalescing 1000 small identical drops of water. If E<sub>1</sub> be the total surface energy of 1000 small drops of water and E<sub>2</sub> be the surface energy of single big drop of water, then E<sub>1</sub> : E<sub>2</sub> is x : 1 where x = ______."),
  [],
  {"value": 10, "tolerance": 0},
  p("Radius of small drop = r",
    "Radius of big drop = R",
    "R = 10 r",
    r"\(E_1 = 4\pi r^2 \times 1000\)",
    r"\(E_2 = 4\pi(10r)^2\)",
    r"\(\frac{E_1}{E_2} = 10\)"))

paper.save()
