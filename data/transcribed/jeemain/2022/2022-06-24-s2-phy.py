"""24 Jun 2022 Shift 2, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-24-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p("Identify the pair of physical quantities that have same dimensions :"),
  opts("velocity gradient and decay constant", "wien's constant and Stefan constant",
       "angular frequency and angular momentum", "wave number and Avogadro number"),
  ["A"],
  None)

q(2, "Gravitation",
  p("The distance between Sun and Earth is R. The duration of year if the distance between Sun and Earth becomes 3R will be :"),
  opts(r"\(\sqrt{3}\) years", "3 years", "9 years", r"\(3\sqrt{3}\) years"),
  ["D"],
  p(r"\(\frac{T_2}{T_1} = \left(\frac{r_2}{r_1}\right)^{3/2} = \left(\frac{3r}{r}\right)^{3/2}\)",
    r"\(\frac{T_2}{T_1} = 3\sqrt{3}\)"))

q(3, "Laws of Motion",
  p("A stone of mass m, tied to a string is being whirled in a vertical circle with a uniform speed. The tension in the string is"),
  opts("the same throughout the motion.", "minimum at the highest position of the circular path.",
       "minimum at the lowest position of the circular path.", "minimum when the rope is in the horizontal position."),
  ["B"],
  None)

at(3)

q(4, "Electric Charges and Fields",
  p(r"Two identical charged particles each having a mass 10 g and charge \(2.0 \times 10^{-7}\,C\) are placed on a horizontal table with a separation of L between them such that they stay in limited equilibrium. If the coefficient of friction between each particle and the table is 0.25, find the value of L. [Use \(g = 10\,\mathrm{ms^{-2}}\)]"),
  opts("12 cm", "10 cm", "8 cm", "5 cm"),
  ["A"],
  p(img(4, 3, (190, 530, 545, 665), "two blocks of 10 g, each with charge 2 x 10^-7 C, on a rough horizontal table with coefficient of friction 0.25, a distance l apart"),
    r"\(\frac{kq^2}{\ell^2} = \mu mg\)",
    r"\(\ell = \sqrt{\frac{kq^2}{\mu mg}} = \sqrt{\frac{9\times10^9\times4\times10^{-14}}{0.25\times10\times10^{-3}\times10}} = \sqrt{\frac{36\times10^{-5+3}}{25}} = \frac{6}{5}\times10^{-1}\) m \(= \frac{60}{5}\) cm = 12 cm"))

q(5, "Thermodynamics",
  p(r"A Carnot engine takes 5000 kcal of heat from a reservoir at \(727^\circ C\) and gives heat to a sink at \(127^\circ C\). The work done by the engine is"),
  opts(r"\(3 \times 10^6\,J\)", "Zero", r"\(12.6 \times 10^6\,J\)", r"\(8.4 \times 10^6\,J\)"),
  ["C"],
  p("Given",
    r"\(T_1 = 727 + 273 = 1000\) K",
    r"\(T_2 = 227 + 273 = 400\) K",
    r"\(Q_1 = 3000\) K.cal",
    "Efficiency",
    r"\(\eta = \frac{w}{Q_1} = 1 - \frac{T_2}{T_1}\)",
    r"\(w = Q_1\left(1 - \frac{T_2}{T_1}\right) = 5000\left(1 - \frac{400}{1000}\right)10^3 = 5000\left(\frac{3}{5}\right)10^3\) cal",
    r"\(= 3 \times 10^6\) cal \(= 3 \times 4.2 \times 10^6\) J \(= 12.6 \times 10^6\) J"),
  note="The working prints Q1 = 3000 K.cal, but then uses 5000 kcal (as in the question). The working also uses 227 degrees C for the sink instead of the 127 degrees C in the question, although the question's own 127 degrees C (400 K) gives the same T2 = 400 K. The answer is unaffected.")

at(4)

q(6, "Oscillations",
  p(r"Two massless springs with spring constants 2 k and 9 k, carry 50 g and 100 g masses at their free ends. These two masses oscillate vertically such that their maximum velocities are equal. Then, the ratio of their respective amplitudes will be :"),
  opts("1 : 2", "3 : 2", "3 : 1", "2 : 3"),
  ["B"],
  p(r"\(V_{max} = \omega_1 A_1 = \omega_2 A_2\)",
    r"\(\frac{A_1}{A_2} = \frac{\omega_2}{\omega_1} = \frac{\sqrt{K_2/m_2}}{\sqrt{K_1/m_1}}\)",
    r"\(= \frac{\sqrt{K_2}}{\sqrt{K_1}} \times \frac{\sqrt{m_1}}{\sqrt{m_2}}\)",
    r"\(= \frac{\sqrt{9k}}{\sqrt{2k}} \times \frac{\sqrt{50}}{\sqrt{100}} = \frac{3}{2}\)"))

q(7, "Current Electricity",
  p(r"What will be the most suitable combination of three resistors \(A = 2\Omega, B = 4\Omega, C = 6\Omega\) so that \(\left(\frac{22}{3}\right)\Omega\) is equivalent resistance of combination?"),
  opts("Parallel combination of A and C connected in series with B.", "Parallel combination of A and B connected in series with C.",
       "Series combination of A and C connected in parallel with B.", "Series combination of B and C connected in parallel with A."),
  ["B"],
  p(img(7, 4, (210, 1095, 530, 1215), "the 2 ohm and 4 ohm resistors in parallel, connected in series with the 6 ohm resistor"),
    r"\(R_{eq} = \frac{22}{3}\)"))

at(5)

q(8, "Magnetism and Matter",
  p("The soft-iron is a suitable material for making an electromagnet. This is because soft-iron has"),
  opts("low coercivity and high retentivity.", "low coercivity and low permeability.",
       "high permeability and low retentivity.", "high permeability and high retentivity."),
  ["C"],
  None)

q(9, "Moving Charges and Magnetism",
  p(r"A proton, a deuteron and an \(\alpha\)-particle with same kinetic energy enter into a uniform magnetic field at right angle to magnetic field. The ratio of the radii of their respective circular paths is :"),
  opts(r"\(1 : \sqrt{2} : \sqrt{2}\)", r"\(1 : 1 : \sqrt{2}\)", r"\(\sqrt{2} : 1 : 1\)", r"\(1 : \sqrt{2} : 1\)"),
  ["D"],
  p("For circular path in magnetic field.",
    r"\(r = \frac{\sqrt{2mE}}{qB}\)  (E = kinetic energy)",
    "So",
    "<table><tr><th></th><th>d</th><th>p</th><th>&alpha;</th></tr>"
    "<tr><td>m</td><td>2</td><td>1</td><td>4</td></tr>"
    "<tr><td>q</td><td>e</td><td>+e</td><td>2e</td></tr></table>",
    r"\(r_1 : r_2 : r_3 = \frac{\sqrt{m_1}}{q_1} : \frac{\sqrt{m_2}}{q_2} : \frac{\sqrt{m_3}}{q_3} = \frac{\sqrt{1}}{e} : \frac{\sqrt{2}}{e} : \frac{\sqrt{4}}{2e} = 1 : \sqrt{2} : 1\)"))

at(6)

q(10, "Alternating Current",
  p("Given below are two statements :",
    "Statement-I: The reactance of an ac circuit is zero. It is possible that the circuit contains a capacitor and an inductor.",
    "Statement-II: In ac circuit, the average power delivered by the source never becomes zero.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both Statement I and Statement II are true.", "Both Statement I and Statement II are false.",
       "Statement I is true but Statement II is false.", "Statement I is false but Statement II is true."),
  ["C"],
  None)

q(11, "Work, Energy and Power",
  p(r"Potential energy as a function of \(r\) is given by \(U = \frac{A}{r^{10}} - \frac{B}{r^{5}}\), where r is the interatomic distance, A and B are positive constants. The equilibrium distance between the two atoms will be :"),
  opts(r"\(\left(\frac{A}{B}\right)^{\frac{1}{5}}\)", r"\(\left(\frac{B}{A}\right)^{\frac{1}{5}}\)",
       r"\(\left(\frac{2A}{B}\right)^{\frac{1}{5}}\)", r"\(\left(\frac{B}{2A}\right)^{\frac{1}{5}}\)"),
  ["C"],
  p(r"\(F = -\frac{dU}{dr} = 0\)",
    r"\(\Rightarrow -10r^{-11}A + 5r^{-6}B = 0\)",
    r"\(\Rightarrow r = \left[\frac{2A}{B}\right]^{\frac{1}{5}}\)"))

at(7)

q(12, "Laws of Motion",
  p(r"An object of mass 5 kg is thrown vertically upwards from the ground. The air resistance produces a constant retarding force of 10 N throughout the motion. The ratio of time of ascent to the time of descent will be equal to : [Use \(g = 10\,\mathrm{ms^{-2}}\)]."),
  opts("1 : 1", r"\(\sqrt{2} : \sqrt{3}\)", r"\(\sqrt{3} : \sqrt{2}\)", "2 : 3"),
  ["B"],
  p(r"Let a be the retardation produced by air resistive force \(a = \frac{F_{air}}{M} = \frac{10}{5} = 2\), \(t_a\) and \(t_d\) be the time of ascent and time of descent respectively.",
    "If the particle rises upto a height h",
    r"then \(h = \frac{1}{2}(g + a)t_a^2\) and \(h = \frac{1}{2}(g - a)t_d^2\)",
    r"\(\therefore \frac{t_a}{t_d} = \sqrt{\frac{g - a}{g + a}} = \sqrt{\frac{10 - 2}{10 + 2}} = \sqrt{\frac{2}{3}}\)",
    r"Ans. \(\sqrt{\frac{2}{3}}\)"))

q(13, "System of Particles and Rotational Motion",
  p("A fly wheel is accelerated uniformly from rest and rotates through 5 rad in the first second. The angle rotated by the fly wheel in the next second, will be :"),
  opts("7.5 rad", "15 rad", "20 rad", "30 rad"),
  ["B"],
  p(r"\(\theta = \omega t + \frac{1}{2}\alpha t^2\)",
    r"\(\theta_1 = \frac{1}{2}\alpha(1)^2\)  ...(i)",
    r"\(\theta_1 + \theta_2 = \frac{1}{2}\alpha(2)^2\)  ...(ii)",
    r"so \(\theta_2 = 3\theta_1 = 3 \times 5 = 15\)"))

at(8)

q(14, "Thermal Properties of Matter",
  p(r"A 100 g of iron nail is hit by a 1.5 kg hammer striking at a velocity of 60 \(\mathrm{ms^{-1}}\). What will be the rise in the temperature of the nail if one fourth of energy of the hammer goes into heating the nail ?",
    r"[Specific heat capacity of iron = 0.42 \(\mathrm{Jg^{-1}\,{}^\circ C^{-1}}\)]"),
  opts(r"\(675^\circ C\)", r"\(1600^\circ C\)", r"\(16.07^\circ C\)", r"\(6.75^\circ C\)"),
  ["C"],
  p(r"\(\frac{1}{4}\) kinetic energy of hammer is converted into heat. Which is transfer to the nail.",
    r"\(\frac{1}{4}\left(\frac{1}{2}M_{hammer} \times v^2\right) = M_{nail}\,s\,\Delta\theta\)",
    r"\(\Delta\theta = \frac{1}{8}\frac{M_{hammer}}{M_{nail}}\frac{v^2}{s} = \frac{1 \times 1.5 \times (20)^2}{8 \times 0.1 \times 0.42} = \frac{1.5 \times 20 \times 20}{8 \times 100 \times 0.42} = \frac{15 \times 20 \times 20}{8 \times 42 \times 100} \times 100 = 17.85^\circ\)C"),
  status="NEEDS_REVIEW",
  note="The printed key is (3) 16.07 degrees C, which is correct for the data in the question: (1/4)(1/2)(1.5)(60)^2 = 675 J, divided by (100 g)(0.42) = 42 J per degree C, gives 16.07 degrees C. The printed working uses v = 20 m/s instead of 60 m/s and ends at 17.85 degrees C, which is not an option and does not match the key.")

q(15, "Electrostatic Potential and Capacitance",
  p("If the charge on a capacitor is increased by 2 C, the energy stored in it increases by 44%. The original charge on the capacitor is (in C)"),
  opts("10", "20", "30", "40"),
  ["A"],
  p(r"\(U = \frac{Q^2}{2C}\)",
    r"New charge \(\Rightarrow Q + 2\)",
    r"\(U' = \) new energy \(= \frac{(Q+2)^2}{2C}\)",
    r"\(U' = U + U \times \frac{44}{100} = U \times 1.44\)",
    r"\(\frac{(Q+2)^2}{2C} = \frac{Q^2}{2C} \times 1.44\)",
    r"\(Q + 2 = Q \times \sqrt{1.44}\)",
    r"\(Q + 2 = Q \times 1.2\)",
    r"\(2 = 0.2\,Q\)",
    r"\(Q = 10\) coulomb"))

at(9)

q(16, "Electric Charges and Fields",
  p(r"A long cylindrical volume contains a uniformly distributed charge of density \(\rho\). The radius of cylindrical volume is \(R\). A charge particle \((q)\) revolves around the cylinder in a circular path. The kinetic energy of the particle is :"),
  opts(r"\(\frac{\rho q R^2}{4\varepsilon_o}\)", r"\(\frac{\rho q R^2}{2\varepsilon_o}\)",
       r"\(\frac{q\rho}{4\varepsilon_o R^2}\)", r"\(\frac{4\varepsilon_o R^2}{q\rho}\)"),
  ["A"],
  p(r"Charge \((\lambda)\) per unit length of cylinder \(= \frac{Q}{\ell}\)",
    r"\(= \frac{\rho \times \pi R^2 \ell}{\ell} = \rho\pi R^2\)",
    r"\(E = \frac{\lambda}{2\pi\varepsilon_0 r} = \frac{\rho\pi R^2}{2\pi\varepsilon_0 r} = \frac{\rho R^2}{2\varepsilon_0 r}\)",
    r"\(qE = \frac{mV^2}{r}\)",
    r"\(\frac{q \times \rho R^2}{2\varepsilon_0 r} = \frac{mV^2}{r}\)",
    r"\(mV^2 = \frac{q\rho R^2}{2\varepsilon_0}\)",
    r"\(KE = \frac{1}{2}mV^2 = \frac{q\rho R^2}{4\varepsilon_0}\)",
    img(16, 9, (690, 735, 960, 1000), "a long positively charged cylinder of charge density rho with a particle revolving in a circular path around it; the force qE points towards the axis and the velocity V is along the circle")))

q(17, "Electromagnetic Waves",
  p("An electric bulb is rated as 200 W. What will be the peak magnetic field at 4 m distance produced by the radiations coming from this bulb? Consider this bulb as a point source with 3.5% efficiency."),
  opts(r"\(1.19 \times 10^{-8}\,T\)", r"\(1.71 \times 10^{-8}\,T\)", r"\(0.84 \times 10^{-8}\,T\)", r"\(3.36 \times 10^{-8}\,T\)"),
  ["B"],
  p(r"Power of light = Power \(= 100 \times \frac{3.5}{100}\)",
    r"\(I = \) Intensity \(= \frac{\text{Power}}{4\pi r^2} = \frac{3.5 \times 100}{100 \times 4\pi(4)^2}\ \mathrm{w/m^2} = 0.0173\ \mathrm{w/m^2}\)",
    r"\(I = \frac{B_0^2 C}{2\mu_0}\); \(B_0 = \sqrt{\frac{I \times 2\mu_0}{C}}\); \(B_0 = 1.2 \times 10^{-8}\) T"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: option 1)",
  note="Resonance prints both answers: NTA's is (2) and its own is (1). NTA's answer is used. Resonance's working takes the power as 100 W instead of the 200 W in the question, which gives 1.2 x 10^-8 T (option 1); with 200 W, 3.5% of it is 7 W and B0 = 1.71 x 10^-8 T (option 2), matching NTA.")

at(10)

q(18, "Dual Nature of Radiation and Matter",
  p(r"The light of two different frequencies whose photons have energies 3.8 \(eV\) and 1.4 \(eV\) respectively, illuminate a metallic surface whose work function is 0.6 \(eV\) successively. The ratio of maximum speeds of emitted electrons for the two frequencies respectively will be :"),
  opts("1 : 1", "2 : 1", "4 : 1", "1 : 4"),
  ["B"],
  p(r"\(\frac{V_{1max}}{V_{2max}} = \sqrt{\frac{3.8 - 0.6}{1.4 - 0.6}} = \frac{2}{1}\)"))

q(19, "Wave Optics",
  p("Two light beams of intensities in the ratio of 9 : 4 are allowed to interfere. The ratio of the intensity of maxima and minima will be :"),
  opts("2 : 3", "16 : 81", "25 : 169", "25 : 1"),
  ["D"],
  p("Given",
    r"\(\frac{I_1}{I_2} = \frac{9}{4}\)",
    r"\(\frac{I_{max}}{I_{min}} = \frac{(\sqrt{I_1} + \sqrt{I_2})^2}{(\sqrt{I_1} - \sqrt{I_2})^2} = \frac{\left(\frac{\sqrt{I_1}}{\sqrt{I_2}} + 1\right)^2}{\left(\frac{\sqrt{I_1}}{\sqrt{I_2}} - 1\right)^2} = 25 : 1\)"))

q(20, "Atoms",
  p("In Bohr's atomic model of hydrogen, let K, P and E are the kinetic energy, potential energy and total energy of the electron respectively. Choose the correct option when the electron undergoes transitions to a higher level :"),
  opts("All K, P and E increase.", "K decreases, P and E increase.",
       "P decreases, K and E increase.", "K increases, P and E decrease."),
  ["B"],
  p("Information"))

at(11)

q(21, "Motion in a Plane",
  p(r"A body is projected from the ground at an angle of \(45^\circ\) with the horizontal. Its velocity after 2s is 20 \(\mathrm{ms^{-1}}\). The maximum height reached by the body during its motion is _______ m. (use \(g = 10\,\mathrm{ms^{-2}}\))"),
  [],
  {"value": 20, "tolerance": 0},
  p("Assume initial speed is u",
    r"then \(\vec{u} = \frac{u}{\sqrt{2}}\hat{i} + \frac{u}{\sqrt{2}}\hat{j}\)",
    "at 2 sec",
    r"\(\vec{v} = \frac{u}{\sqrt{2}}\hat{i} + \left(\frac{u}{\sqrt{2}} - g \times 2\right)\hat{j}\)",
    r"given \(\Rightarrow v = 20 = \sqrt{\left(\frac{u}{\sqrt{2}}\right)^2 + \left(\frac{u}{\sqrt{2}} - 2g\right)^2}\)",
    r"\(400 = \frac{u^2}{2} + \frac{u^2}{2} + 400 - \frac{40u}{\sqrt{2}}\); \(u^2 - \frac{40}{\sqrt{2}}u = 0\); \(u\left(u - \frac{40}{\sqrt{2}}\right) = 0\) \(\Rightarrow u = 0\) or \(u = \frac{40}{\sqrt{2}}\) m/s",
    r"Maximum height \(= \frac{u^2(\sin^2\theta)}{2g} = \frac{\left(\frac{40}{\sqrt{2}}\frac{1}{\sqrt{2}}\right)^2}{2g} = \frac{(20)^2}{20} = 20\) m"))

q(22, "Electromagnetic Waves",
  p(r"An antenna is placed in a dielectric medium of dielectric constant 6.25. If the maximum size of that antenna is 5.0 mm, it can radiate a signal of minimum frequency of _______ GHz.",
    r"(Given \(\mu_r = 1\) for dielectric medium)"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"R.I. \(= \sqrt{\varepsilon_r\mu_r} = 2.5\)",
    r"\(v = \frac{c}{2.5}\)",
    r"\(l > \frac{\lambda}{4} \Rightarrow l > \frac{v}{4f}\)",
    r"\(f > \frac{v}{4l} \Rightarrow f > 6\) GHz"))

at(12)

q(23, "Current Electricity",
  p(r"A potentiometer wire of length 10 m and resistance 20 \(\Omega\) is connected in series with a 25 V battery and an external resistance 30 \(\Omega\). A cell of emf E in secondary circuit is balanced by 250 cm long potentiometer wire. The value of E (in volt) is \(\frac{x}{10}\). The value of \(x\) is _______."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(I = \frac{25}{R + R_p} = \frac{25}{20 + 30} = \frac{25}{50} = \frac{1}{2}\) Amp",
    r"\(Y = \) potential gradient \(= \frac{iR}{L} = \frac{1}{2} \times \frac{20}{10} = 1\) V/m",
    "Balance length = 250 cm = 2.5 metre",
    r"\(E = y \times\) Balance length \(= 1 \times 2.5 = 2.5\) volt \(= x/10\)",
    r"\(x = 25\)"))

q(24, "Waves",
  p(r"Two travelling waves of equal amplitudes and equal frequencies move in opposite directions along a string. They interfere to produce a stationary wave whose equation is given by",
    r"\(y = \left(10\cos\pi x \sin\frac{2\pi t}{T}\right)\) cm",
    r"The amplitude of the particle at \(x = \frac{4}{3}\) cm will be _______ cm."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(A = 10\cos\frac{4\pi}{3} = 5\) cm"),
  note="The working prints 10 cos(4 pi/3) = 5 cm; the magnitude is 5 cm (the cosine itself is -1/2).")

q(25, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the given circuit, the value of current \(I_L\) will be _______ mA. (When \(R_L = 1\,\mathrm{k}\Omega\))",
    img(25, 12, (175, 1140, 590, 1285), "a 10 V battery in series with an 800 ohm resistor; a 5 V zener diode in parallel with the load resistor R_L = 1 kilo-ohm, through which the current I_L flows")),
  [],
  {"value": 5, "tolerance": 0},
  p(img(25, 13, (180, 118, 470, 235), "the equivalent circuit: the 10 V battery with the 800 ohm resistor carrying current I, the 5 V zener branch carrying I2, and the 1 kilo-ohm load carrying I1"),
    r"\(-10 + 800I + 5 = 0\)",
    r"\(I = \frac{5}{800}\) Amp",
    r"\(I_1 = \frac{5}{1000}\) Amp",
    r"\(I_2 = I - I_1 = \frac{5}{800} - \frac{5}{1000} = 1.125\) mA"))

at(13)

q(26, "Nuclei",
  p(r"A sample contains \(10^{-2}\) kg each of two substances A and B with half lives 4 s and 8 s respectively. The ratio of their atomic weights is 1 : 2. The ratio of the amounts of A and B after 16 s is \(\frac{x}{100}\). The value of \(x\) is _______."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(m = \frac{m_0}{2^n}\)",
    r"Ratio \(= \frac{1/2^4}{1/2^2} = \frac{1}{4} = x/100\); \(x = 25\)"))

q(27, "Ray Optics and Optical Instruments",
  p(r"A ray of light is incident at an angle of incidence \(60^\circ\) on the glass slab of refractive index \(\sqrt{3}\). After refraction, the light ray emerges out from other parallel faces and lateral shift between incident ray and emergent ray is \(4\sqrt{3}\) cm. The thickness of the glass slab is _______ cm."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"Here \(r = 30^\circ\)",
    r"\(d = \frac{t}{\cos r}\sin(i - r)\)",
    r"\(4\sqrt{3} = \frac{t}{\sqrt{3}/2} \times \frac{1}{2} \Rightarrow t = 12\)"))

q(28, "Electromagnetic Induction",
  p(r"A circular coil of 1000 turns each with area \(1\,\mathrm{m^2}\) is rotated about its vertical diameter at the rate of one revolution per second in a uniform horizontal magnetic field of 0.07T. The maximum voltage generation will be _______ V."),
  [],
  {"value": 440, "tolerance": 0},
  p(r"\(E_{max} = NBA\omega = 1000 \times 0.07 \times 1 \times 2 \times 3.14 = 440\) volt"))

at(14)

q(29, "Thermodynamics",
  p(r"A monoatomic gas performs a work of \(\frac{Q}{4}\) where Q is the heat supplied to it. The molar heat capacity of the gas will be _______ R during this transformation.",
    "Where R is the gas constant."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(W = Q/4\)",
    r"\(Q = Q/4 + \Delta U\)",
    r"\(\Delta U = 3Q/4\)",
    r"\(nC_V\Delta T = \frac{3}{4}Q\)",
    r"\(nC\Delta T = Q\)",
    r"\(C_V/C = 3/4\)",
    r"\(C = 4/3\,C_V\)",
    r"\(= 4/3 \times 3/2\,R\)",
    r"\(= 2R\)"))

q(30, "Thermal Properties of Matter",
  p(r"In an experiment to verify Newton's law of cooling, a graph is plotted between, the temperature difference \((\Delta T)\) of the water and surroundings and time as shown in figure. The initial temperature of water is taken as \(80^\circ C\). The value of \(t_2\) as mentioned in the graph will be _______.",
    img(30, 14, (180, 620, 480, 860), "graph of temperature difference Delta T (degrees C) against time (minute): a decaying curve starting at 60 at time 0, passing 40 at 6 minutes and 20 at t2, levelling off towards zero")),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(\Delta T = T_{water} - T_{surrounding} = T - T_s\)",
    r"At \(t = 0\): \(\Delta T = 60\) and \(T = 80^\circ\)C",
    r"\(80 - T_s = 60\) \(\therefore T_s = 20^\circ\)C",
    "Newton law of cooling",
    r"\(-\frac{(T_f - T_i)}{\Delta t} = k\left(\frac{T_i + T_f}{2} - T_s\right)\)",
    "between 0 to 6 minute",
    r"\(\frac{20}{6\,\mathrm{min}} = k\left[\left(\frac{60 + 40}{2} + 20\right) - 20\right]\)",
    r"between 6 to \(t_2\) minute",
    r"\(\frac{20}{t_2 - 6} = k\left[\left(\frac{40 + 20}{2} + 20\right) - 20\right]\)",
    r"After dividing \(t_2 = 16\) min."))

paper.save()
