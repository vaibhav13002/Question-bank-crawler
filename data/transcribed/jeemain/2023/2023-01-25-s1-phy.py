"""25 Jan 2023 Shift 1, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-25-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Wave Optics",
  p(r"In Young's double slits experiment, the position of 5<sup>th</sup> bright fringe from the central maximum is 5 cm. The distance between slits and screen is 1 m and wavelength of used monochromatic light is 600 nm. The separation between the slits is :"),
  opts(r"12 \(\mu\)m", r"60 \(\mu\)m", r"36 \(\mu\)m", r"48 \(\mu\)m"),
  ["B"],
  p(r"For bright fringe \(x = \frac{n\lambda D}{d}\)",
    r"\(5 \times 10^{-2} = \frac{5 \times 600 \times 10^{-9} \times 1}{d}\)",
    r"\(d = 600 \times 10^{-7}\)",
    r"\(d = 60 \times 10^{-6} = 60\ \mu\mathrm{m}\)"))

q(2, "Laws of Motion",
  p(r"A car is moving with a constant speed of 20 m/s in a circular horizontal track of radius 40m. A bob is suspended from the roof of the car by a massless string. The angle made by the string with the vertical will be ; (Take g = 10m/s<sup>2</sup>)"),
  opts(r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{2}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{3}\)"),
  ["C"],
  p(r"Forces on the bob: \(T\cos\theta\) upwards, \(mg\) downwards, \(T\sin\theta\) towards the centre, balanced by \(\frac{mV^2}{R}\).",
    r"\(T\sin\theta = \frac{mV^2}{R}\ \ \ldots\)(i)",
    r"\(T\cos\theta = mg\ \ \ldots\)(ii)",
    r"(i) &amp; (ii) \(\Rightarrow \tan\theta = \frac{V^2}{Rg}\)",
    r"\(\theta = \tan^{-1}\left(\frac{V^2}{Rg}\right)\)",
    r"\(\theta = \tan^{-1}\left(\frac{(20)^2}{40 \times 10}\right) = \tan^{-1}(1)\)",
    r"\(\theta = \frac{\pi}{4}\)"))

at(3)

q(3, "Electromagnetic Waves",
  p("An electromagnetic wave is transporting energy in the negative z direction. At certain point and certain time the direction of electric field of the wave is along positive y direction. What will be the direction of the magnetic field of the wave at that point and instant?"),
  opts("Positive direction of z", "Negative direction of y", "Positive direction of x", "Negative direction of x"),
  ["C"],
  p(r"As K (propagation constant), E (Electric field) &amp; B (Magnetic field) are mutually perpendicular to each other.",
    r"\(\hat{B} = \hat{k} \times \hat{E}\) or right hand thumb rule",
    r"\(\hat{B} = -\hat{z} \times \hat{y}\)",
    r"\(\hat{B} = -(-\hat{x}) = \hat{x}\)",
    r"direction of \(\vec{B}\) is along x-axis."))

q(4, "Kinetic Theory",
  p("The root mean square velocity of molecules of gas is"),
  opts(r"Inversely proportional to square root of temperature \(\left(\sqrt{\frac{1}{T}}\right)\)",
       r"Proportional to square root of temperature \(\left(\sqrt{T}\right)\)",
       r"Proportional to square of temperature (\(T^2\))",
       "Proportional to temperature (T)"),
  ["B"],
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{m}}\)",
    r"\(V_{rms} \propto T^{1/2}\)"))

q(5, "Dual Nature of Radiation and Matter",
  p(r"Electron beam used in an electron microscope. When accelerated by a voltage of 20 kV, has a de-Broglie wavelength of \(\lambda_0\). If the voltage is increased 40kV, then the de-Broglie wavelength associated with the electron beam would be :"),
  opts(r"\(\frac{\lambda_0}{2}\)", r"\(3\lambda_0\)", r"\(\frac{\lambda_0}{\sqrt{2}}\)", r"\(\lambda_0\)"),
  ["C"],
  p(r"\(\lambda_0 = \frac{h}{\sqrt{2m \times E}} = \frac{h}{\sqrt{2m \times 20}}\)",
    r"\(\lambda_2 = \frac{h}{\sqrt{2m \times 40}}\)",
    r"\(\lambda_2 = \frac{\lambda_0}{\sqrt{2}}\)"))

at(4)

q(6, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Given below are two statements : one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion A :</strong> Photodiodes are used in forward bias usually for measuring the light intensity.",
    r"<strong>Reason R :</strong> For a p-n junction diode, at applied voltage V the current in the forward bias is more than the current in the reverse bias for \(|V_z| \gt \pm V \geq |V_0|\) where \(V_0\) is the threshold voltage and \(V_z\) is the breakdown voltage.",
    "In the light of the above statements, choose the correct answer from the option given below"),
  opts("A is true but R is false", "A is false but R is true",
       "Both A and R are true but R is NOT the correct explanation A",
       "Both A and R are true and R is correct explanation A"),
  ["B"],
  None)

q(7, "Nuclei",
  p(r"The ratio of the density of oxygen nucleus (\({}^{16}_{8}\mathrm{O}\)) and helium nucleus (\({}^{4}_{2}\mathrm{He}\)) is"),
  opts("4 : 1", "1 : 1", "8 : 1", "2 : 1"),
  ["B"],
  None)

q(8, "System of Particles and Rotational Motion",
  p("An object of mass 8 kg is hanging from one end of a uniform rod CD of mass 2 kg and length 1m pivoted at its end C on a vertical wall as shown in figure. It is supported by a cable AB such that the system is in equilibrium. The tension in the cable is : (Take g = 10 m/s<sup>2</sup>)",
    img(8, 4, (420, 650, 720, 848), "rod CD pivoted at C on a vertical wall; cable from A on the wall to B on the rod at 30 degrees to the rod; B is 60 cm from the wall; the 8 kg mass hangs from the end D, 40 cm beyond B")),
  opts("240 N", "30 N", "300 N", "90 N"),
  ["C"],
  p("FBD of ROD CD",
    img(8, 4, (170, 950, 480, 1138), "free body diagram of the rod: Fx and Fy at C, T cos30 and T sin30 at B, weight 2g at the middle (50 cm from C) and 8g at D (100 cm from C)"),
    "As system is in equilibrium, net torque about point C = 0",
    r"\(T\sin\frac{\pi}{6} \times 60 - 8g \times 100 - 2g \times 50 = 0\)",
    r"\(T = 300\) N"))

q(9, "Current Electricity",
  p(r"A uniform metallic wire carries a current 2 A, when 3.4 V battery is connected across it. The mass of uniform metallic wire is \(8.92 \times 10^{-3}\) kg, density is \(8.92 \times 10^{3}\) kg / m<sup>3</sup> and resistivity is \(1.7 \times 10^{-8}\ \Omega\) – m. The length of wire is :"),
  opts(r"\(\ell = 10\) m", r"\(\ell = 100\) m", r"\(\ell = 5\) m", r"\(\ell = 6.8\) m"),
  ["A"],
  p(r"Given \(m = 8.92 \times 10^{-3}\) kg, \(I = 2\)A, \(V = 3.4\) Volt, \(\rho' = 8.92 \times 10^{3}\) kg/m<sup>3</sup> and \(\rho = 1.7 \times 10^{-8}\ \Omega\)–m",
    r"\(R = \frac{V}{i} = \frac{3.4}{2}\)",
    r"\(R = \rho\frac{\ell}{A}\)",
    r"\(\therefore\ m = \rho'(\text{Volume}) = \rho' \times A \times \ell\)",
    r"\(A = \frac{m}{\rho'\ell}\ \ \ldots\)(1)",
    "From equation (1)",
    r"\(R = \rho\frac{\rho'\ell^2}{m}\)",
    r"\(\frac{3.4}{2} = \frac{1.7 \times 10^{-8} \times 8.92 \times 10^{3} \times \ell^2}{8.92 \times 10^{-3}}\)",
    r"\(\ell^2 = 100 \Rightarrow \ell = 10\)"))

at(5)

q(10, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A message signal of frequency 5 kHz is used to modulate a carrier signal of frequency 2 MHz. The bandwidth for amplitude modulation is :"),
  opts("10 kHz", "2.5 kHz", "20 kHz", "5 kHz"),
  ["A"],
  p(r"\(\Delta\omega = 2\omega_m\)",
    r"\(\Delta f = 2f_m = 2 \times 5\) kHz",
    r"\(\Delta f = 10\) kHz"))

q(11, "Gravitation",
  p("T is the time period of simple pendulum on the earth's surface. Its time period becomes x T when taken to a height R (equal to earth's radius) above the earth's surface. Then, the value of x will be :"),
  opts(r"\(\frac{1}{4}\)", "4", r"\(\frac{1}{2}\)", "2"),
  ["D"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\)",
    "When pendulum at height R",
    r"\(T' = 2\pi\sqrt{\frac{\ell}{g'}}\)",
    r"\(g' = \frac{g}{\left(1 + \frac{h}{R}\right)^2} = \frac{g}{\left(1 + \frac{R}{R}\right)^2} = \frac{g}{2^2} = \frac{g}{4}\)",
    r"\(T' = 2\pi\sqrt{\frac{\ell}{g/4}} = 2\pi\sqrt{\frac{4\ell}{g}} = 4\pi\sqrt{\frac{\ell}{g}}\) ; \(\frac{T'}{T} = 4\pi\sqrt{\frac{\ell}{g}} \times \frac{1}{2\pi}\sqrt{\frac{g}{\ell}} = 2\) ; \(T' = 2T\).",
    r"\(x = 2\)"))

at(6)

q(12, "Moving Charges and Magnetism",
  p("Match List - I with List -II",
    img(12, 6, (173, 170, 640, 742), "List-I, four current configurations through which a current I flows, with point O marked: A, a wire with a circular loop of radius r around O; B, a semicircular bend of radius r joining two antiparallel straight wires, with O at the centre; C, a quarter-circle bend of radius r joining a vertical wire to a horizontal wire; D, a semicircular dip of radius r between two collinear straight wires, with O above the dip"),
    "List-II (Magnitude of Magnetic Field at point O)",
    r"I. \(B_0 = \frac{\mu_0 I}{4\pi r}[\pi + 2]\)",
    r"II. \(B_0 = \frac{\mu_0}{4}\frac{I}{r}\)",
    r"III. \(B_0 = \frac{\mu_0 I}{2\pi r}[\pi - 1]\)",
    r"IV. \(B_0 = \frac{\mu_0 I}{4\pi r}[\pi + 1]\)"),
  opts("A – I, B– III, C– IV, D– II", "A – III, B– IV, C– I, D– II",
       "A – II, B– I, C– IV, D– III", "A – III, B– I, C– IV, D– II"),
  ["D"],
  None)

q(13, "Thermodynamics",
  p("A Carnot engine with efficiency 50% takes heat from a source at 600 K, In order to increase the efficiency to 70 %, keeping the temperature of sink same, the new temperature of the source will be."),
  opts("900 K", "300 K", "1000 K", "360 K"),
  ["C"],
  p(r"\(\eta = 1 - \frac{T_{sink}}{T_{source}}\)",
    r"\(\frac{50}{100} = 1 - \frac{T_{sink}}{600}\)",
    r"\(\Rightarrow T_{sink} = 300\)",
    r"\(\frac{70}{100} = 1 - \frac{300}{T'}\)",
    r"\(\frac{300}{T'} = \frac{7}{10} - 1 = \frac{3}{10}\)",
    r"\(T' = 1000\) K"))

at(7)

q(14, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor has plate area 40 cm<sup>2</sup> and plates separation 2mm. The space between the plates is filled with a dielectric medium of a thickness 1 mm and dielectric constant 5. The capacitance of the system is :"),
  opts(r"\(\frac{10}{3}\epsilon_0\)F", r"\(\frac{3}{10}\epsilon_0\)F", r"\(24\ \epsilon_0\) F", r"\(10\epsilon_0\) F"),
  ["A"],
  p(r"Let us \(C_1\) is capacitance due to dielectric",
    img(14, 7, (170, 318, 600, 585), "parallel plates 2 mm apart; a dielectric slab of K = 5 and thickness 1 mm fills half the gap, plate area A = 40 x 10^-4 m^2"),
    r"\(C_1 = \frac{\epsilon_0 \times K \times 40 \times 10^{-4}}{1 \times 10^{-3}} = 20\epsilon_0\)",
    r"\(C_2\) due to remaining",
    r"\(C_2 = \frac{\epsilon_0 \times 40 \times 10^{-4}}{1 \times 10^{-3}} = 4\epsilon_0\)",
    r"Here \(C_1\) and \(C_2\) are in series.",
    r"So that \(\frac{1}{C_{eq}} = \frac{1}{C_1} + \frac{1}{C_2} = \frac{1}{20\epsilon_0} + \frac{1}{4\epsilon_0}\)",
    r"\(C_{eq} = \frac{20}{6}\epsilon_0 = \frac{10}{3}\epsilon_0\)F"))

q(15, "Thermal Properties of Matter",
  p(r"A bowl filled with very hot soup cools from 98\({}^\circ\)C to 86\({}^\circ\)C in 2 minutes when the room temperature is 22\({}^\circ\)C. How long it will take to cool from 75\({}^\circ\)C to 69\({}^\circ\)C ?"),
  opts("2 minutes", "1 minute", "1.4 minutes", "0.5 minute"),
  ["C"],
  p(r"Using Newton's law of cooling, Rate of change in temperature, \(R = \frac{dT}{dt} = -k(T - T_S)\), \(T = \frac{T_i + T_f}{2}\)",
    r"Initially, \(R_1 = \frac{dT}{dt} = \frac{(98 - 86)^\circ\mathrm{C}}{2\ \mathrm{min}} = \frac{12}{2}\ {}^\circ\mathrm{C}\) / minute",
    r"\(R_1 = 6^\circ\mathrm{C/m} = -K(92^\circ - 22^\circ\mathrm{C})\ \ \ldots\ldots\)(i)",
    r"\(R_2 = \frac{(75^\circ\mathrm{C} - 69^\circ\mathrm{C})}{t} = -k(72^\circ\mathrm{C} - 22^\circ\mathrm{C})\ \ \ldots\ldots\)(ii)",
    "Divide (i) &amp; (ii)",
    r"\(\frac{6t}{6} = \frac{-k(70)}{-k(50)} \Rightarrow t = \frac{7}{5}\) minute \(= 1.4\) minute."))

at(8)

q(16, "Units and Measurement",
  p("Match List -I with List -II",
    "List-I: A. Surface tension; B. Pressure; C. viscosity; D. Impulse",
    r"List-II: I. kg m<sup>-1</sup>s<sup>-1</sup>; II. kg ms<sup>-1</sup>; III. kg m<sup>-1</sup> s<sup>-2</sup>; IV. kg s<sup>-2</sup>",
    "Choose the correct answer from the options given below :"),
  opts("A- III, B-IV, C-II, D-I", "A- IV, B-III, C-II, D-I", "A- IV, B-III, C-I, D-II", "A- II, B-I, C-III, D-IV"),
  ["C"],
  None)

q(17, "Gravitation",
  p(r"Assume that the earth is a solid sphere of uniform density and a tunnel is dug along its diameter throughout the earth. It is found that when a particle is released in this tunnel, it executes a simple harmonic motion. The mass of the particle is 100 g. The time period of the motion of the particle will be (approximately) (Take g = 10 m s<sup>-2</sup>, radius of earth = 6400 km)"),
  opts("1 hour 24 minutes", "1 hour 40 minutes", "12 hour", "24 hour"),
  ["A"],
  p(r"At the mean position \(F_{net} = 0\), \(g = 0\)",
    r"we know that \(\left[g' = \frac{gx}{R}\right]\)",
    r"\(F_{net} = mg' = -mg\frac{x}{R}\)",
    r"\(T = 2\pi\sqrt{\frac{m}{k}}\) \(\left[\because\ k = -\frac{mg}{R}\right]\)",
    r"\(T = 2\pi\sqrt{\frac{mR}{mg}}\)",
    r"\(T = 2\pi\sqrt{\frac{R}{g}} \approx 84\) min ; \(T = 1\) hour 24 minutes",
    r"[R \(\to\) Radius of earth \(6.4 \times 10^6\) m, g \(\to\) 9.81 m/s<sup>2</sup>]"))

q(18, "Alternating Current",
  p(r"In an LC oscillator, if values of inductance and capacitance become twice and eight times, respectively, then the resonant frequency of oscillator becomes x times its initial resonant frequency \(\omega_0\). The value of x is."),
  opts("1/4", "4", "16", "1/16"),
  ["A"],
  p(r"\(\omega_1 = \frac{1}{\sqrt{LC}}\) ; \(\omega_2 = \frac{1}{\sqrt{2L \times 8C}} = \frac{1}{\sqrt{16LC}} = \frac{1}{4\sqrt{LC}} = \frac{\omega_1}{4}\)",
    r"\(\frac{\omega_2}{\omega_1} = \frac{1}{4}\)"))

at(9)

q(19, "Moving Charges and Magnetism",
  p("A solenoid of 1200 turns is wound uniformly in a single layer on a glass tube 2 m long and 0.2 m in diameter. The magnetic intensity at the centre of the solenoid when a current of 2 A flows through it is."),
  opts(r"\(2.4 \times 10^{3}\) A m<sup>-1</sup>", r"\(1.2 \times 10^{3}\) A m<sup>-1</sup>", r"1 A m<sup>-1</sup>", r"\(2.4 \times 10^{-3}\) A m<sup>-1</sup>"),
  ["B"],
  p("Magnetic intensity equal",
    r"\(B = \mu H = \mu ni\)",
    r"\(H = ni\)",
    r"\(= \left(\frac{N}{\ell}\right) \times i = \frac{1200}{2} \times 2\)",
    r"\(H = 1200\)",
    r"\(= 1.2 \times 10^{3}\ \mathrm{Am^{-1}}\)"))

q(20, "Motion in a Straight Line",
  p(r"A car travels a distance of 'x' with speed \(v_1\) and then same distance 'x' with speed \(v_2\) in the same direction. The average speed of the car is :"),
  opts(r"\(\frac{v_1 v_2}{2(v_1 + v_2)}\)", r"\(\frac{2x}{v_1 + v_2}\)", r"\(\frac{2v_1 v_2}{v_1 + v_2}\)", r"\(\frac{v_1 + v_2}{2}\)"),
  ["C"],
  p(r"Average Speed \(= \frac{x + x}{\frac{x}{v_1} + \frac{x}{v_2}} = \frac{2x}{x\left(\frac{v_1 + v_2}{v_1 v_2}\right)}\)",
    r"Average Speed \(= \frac{2v_1 v_2}{v_1 + v_2}\)"))

q(21, "Electric Charges and Fields",
  p(r"A uniform electric field of 10 N/C is created between two parallel charged plates (as shown in figure). An electron enters the field symmetrically between the plates with a kinetic energy 0.5 eV. The length of each plate is 10 cm. The angle (\(\theta\)) of deviation of the path of electron as it comes out of the field is ______ (in degree).",
    img(21, 9, (440, 1080, 760, 1215), "two parallel plates 10 cm long, the upper positively charged and the lower negatively charged, field E between them; an electron enters midway between the plates and leaves deflected upwards at angle theta to its original direction")),
  [],
  {"value": 45, "tolerance": 0},
  p(img(21, 10, (170, 140, 520, 280), "electron path between the plates, leaving with velocity components Vx = ux and Vy at angle theta, plate length 10 cm"),
    r"acceleration due to electric field on electron \(a = \frac{eE}{m}\)",
    r"Given \(\frac{1}{2}mu_x^2 = \frac{1}{2}\), \(\therefore\ u_x^2 = \frac{1}{m}\)",
    "equation of motion in y direction",
    r"\(V_y = U_y + a_y t\)",
    r"\(V_y = 0 + \frac{eE}{m}\cdot t\ \ \ldots\)(i)",
    "equation of motion in x direction",
    r"\(t \times u_x = 10 \times 10^{-2}\)",
    r"\(t = \frac{10 \times 10^{-2}}{u_x}\ \ \ldots\)(ii)",
    "From equation (i) &amp; (ii)",
    r"\(V_y = \frac{eE}{m}\left(\frac{10 \times 10^{-2}}{u_x}\right)\)",
    r"\(\tan\theta = \frac{V_y}{V_x} = \frac{eE}{m}\left(\frac{10 \times 10^{-2}}{u_x^2}\right) = \frac{10 \times 10^{-1}}{m \times \frac{1}{m}}\)",
    r"\(\tan\theta = 1,\ \theta = 45^\circ\)"))

at(10)

q(22, "Current Electricity",
  p(r"In the given circuit, the equivalent resistance between the terminal A and B is________\(\Omega\).",
    img(22, 10, (380, 900, 800, 1090), "terminal A, then 3 ohm, 2 ohm and 4 ohm in series along the top; a 2 ohm resistor from the node after 3 ohm down to the bottom wire, another 2 ohm from the node after the second 2 ohm down to the bottom wire at D, a wire joining the top and bottom at the 4 ohm junction, a 4 ohm in the top and a 4 ohm in the bottom branch joined on the right; the bottom wire runs through 6 ohm to terminal B")),
  [],
  {"value": 10, "tolerance": 0},
  p(r"Point C &amp; D are short-circuited so \(2\Omega\) resistance parallel to CD have no significance.",
    img(22, 10, (240, 1140, 970, 1320), "the circuit redrawn: A, 3 ohm to node E, 2 ohm to C, with the vertical 2 ohm resistors between the top and bottom wires and the 2 ohm and 4 ohm branches shorted by CD; equivalent circuit with 3 ohm, E, a 2 ohm vertical resistor and 2 ohm, F and 6 ohm to B"),
    r"\(R_{EF} = 2\Omega\) &amp; \(2\Omega\) are parallel \(= 1\Omega\)",
    r"\(R_{AB} = 3\Omega + 1\Omega + 6\Omega = 10\ \Omega\)"))

at(11)

q(23, "Motion in a Plane",
  p(r"If \(\vec{p} = 3\hat{i} + \sqrt{3}\hat{j} + 2\hat{k}\) and \(\vec{Q} = 4\hat{i} + \sqrt{3}\hat{j} + 2.5\hat{k}\) then, the unit vector in the direction of \(\vec{P} \times \vec{Q}\) is \(\frac{1}{x}\left(\sqrt{3}\hat{i} + \hat{j} - 2\sqrt{3}\hat{k}\right)\). The value of x is"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\vec{p} = 3\hat{i} + \sqrt{3}\hat{j} + 2\hat{k}\)",
    r"\(\vec{Q} = 4\hat{i} + \sqrt{3}\hat{j} + 2.5\hat{k}\)",
    r"From Direction of unit vector is along \(\vec{P} \times \vec{Q}\)",
    r"then \(\vec{P} \times \vec{Q} = \begin{vmatrix}\hat{i} &amp; \hat{j} &amp; \hat{k} \\ 3 &amp; \sqrt{3} &amp; 2 \\ 4 &amp; \sqrt{3} &amp; \frac{5}{2}\end{vmatrix}\)",
    r"\(\vec{a} = \vec{P} \times \vec{Q} = \hat{i}\left(\frac{5\sqrt{3}}{2} - 2\sqrt{3}\right) - \hat{j}\left(\frac{15}{2} - 8\right) + \hat{k}\left(3\sqrt{3} - 4\sqrt{3}\right)\)",
    r"\(\vec{P} \times \vec{Q} = \frac{\sqrt{3}}{2}\hat{i} + \frac{\hat{j}}{2} - \sqrt{3}\hat{k}\)",
    r"\(\vec{r} = \lambda(\vec{a})\) For parallel vector",
    r"\(\vec{r} = \lambda\left(\frac{\sqrt{3}}{2}\hat{i} + \frac{\hat{j}}{2} - \sqrt{3}\hat{k}\right)\)",
    r"\(\vec{r}\) is a unit vector then \(|\vec{r}| = 1\)",
    r"then \(\lambda = \frac{1}{2}\)",
    r"\(\vec{r} = \frac{1}{2}\left(\frac{\sqrt{3}}{2}\hat{i} + \frac{\hat{j}}{2} - \sqrt{3}\hat{k}\right) \Rightarrow \frac{1}{4}\left(\sqrt{3}\hat{i} + \hat{j} - 2\sqrt{3}\hat{k}\right)\) then \(x = 4\)"))

q(24, "Work, Energy and Power",
  p(r"An object of mass 'm' initially at rest on a smooth horizontal plane starts moving under the action of force F = 2N. In the process of its linear motion, the angle \(\theta\) (as shown in figure) between the direction of force and horizontal varies as \(\theta = kx\), where k is a constant and x is the distance covered by the object from its initial position. The expression of kinetic energy of the object will be \(E = \frac{n}{k}\sin\theta\). The value of n is",
    img(24, 11, (440, 1150, 730, 1280), "block of mass m on a smooth horizontal surface acted on by a force F directed at angle theta above the horizontal")),
  [],
  {"value": 2, "tolerance": 0},
  p("FBD",
    img(24, 12, (270, 140, 500, 270), "free body diagram of the block: F at angle theta to the horizontal, with components F sin theta upwards and F cos theta along the horizontal"),
    r"\(w = -\int F \cdot dx\)",
    r"\(E = \frac{1}{2}mv^2 - 0 = \int_0^x F\cos\theta\,dx \Rightarrow E = 2\int_0^x F\cos(kx)\,dx\)",
    r"\(E = 2\left[\frac{\sin(kx)}{k}\right]_0^x = \frac{2}{k}\sin\theta\)",
    r"\(E = \frac{2}{k}\sin\theta\) So \(n = 2\)"),
  key="Verified on review (Resonance's printed answer: 0)",
  note="Resonance prints 0, but the work-energy theorem gives E = ∫2cos(kx)dx = (2/k) sin θ, as its own working shows, so n = 2.")

q(25, "Alternating Current",
  p(r"An LCR series circuit of capacitance 62.5 nF and resistance of 50\(\Omega\), is connected to an A.C. source of frequency 2.0 kHz. For maximum value of amplitude of current in circuit, the value of inductance is ______ mH. (Take \(\pi^2 = 10\))"),
  [],
  {"value": 100, "tolerance": 0},
  p("For maximum current in LCR circuit at resonance",
    r"\(X_C = X_L\)",
    r"\(L = \frac{1}{\omega^2 C}\)",
    r"\(L = \frac{1}{(2\pi \times 2 \times 1000)^2 \times 62.5 \times 10^{-9}}\)",
    r"\(L = \frac{1}{4\pi^2 \times 4 \times 10^{-6} \times 62.5 \times 10^{-9}} = \frac{100}{1000} = 100\) mH"))

q(26, "Mechanical Properties of Solids",
  p(r"As shown in the figure, in an experiment to determine Young's modulus of a wire, the extension-load curve is plotted. The curve is a straight line passing through the origin and makes an angle of 45\({}^\circ\) with the load axis. The length of wire is 62.8 cm and its diameter is 4 mm. The young's modulus is found to be x \(\times\) 10<sup>4</sup> Nm<sup>-2</sup>. The value of x is ........",
    img(26, 12, (500, 1070, 700, 1250), "graph of extension (m) against load (N): a straight line through the origin at 45 degrees to the load axis")),
  [],
  {"value": 5, "tolerance": 0},
  p("We have",
    r"\(Y = \frac{F}{A}\frac{L}{\Delta L}\ \ \ldots\)(1)",
    r"\(F = \left(\frac{YA}{L}\right)\Delta L\)",
    r"By graph \(\tan 45^\circ = \frac{\Delta L}{F}\)",
    r"\(1 = \frac{\Delta L}{F} \Rightarrow \frac{F}{\Delta L} = 1\ \ \ldots\)(2)",
    r"\(F = \Delta L\)",
    "Put in equation (1)",
    r"\(Y \cdot \frac{A}{L} = 1 \Rightarrow Y = \frac{L}{A} = \frac{62.8 \times 10^{-2}}{\pi(2 \times 10^{-3})^2} = \frac{62.8 \times 10^{4}}{4 \times \pi} = 5 \times 10^{4}\ \mathrm{Nm^{-2}}\)"))

at(13)

q(27, "Waves",
  p("The distance between two consecutive points with phase difference of 60\\(^\\circ\\) in a wave of frequency 500 Hz is 6.0 m. The velocity with which wave is a traveling is_______ km/s"),
  [],
  {"value": 18, "tolerance": 0},
  p(r"Given Data \(\Delta x = 6\) m, \(\delta = 60^\circ = \frac{\pi}{3}\), \(\upsilon = 500\) Hz,",
    r"\(\lambda = \frac{v}{\upsilon} = \frac{v}{500}\)",
    r"\(\Delta x = \frac{\lambda}{2\pi} \times \delta\)",
    r"\(6 = \frac{v/500}{2 \times \pi} \times \frac{\pi}{3}\)",
    r"\(v = 18 \times 1000\) m/sec.",
    r"\(v = 18\) km/sec."))

q(28, "Ray Optics and Optical Instruments",
  p(r"A ray of light is incident from air on a glass plate having thickness \(\sqrt{3}\) cm and refractive index \(\sqrt{2}\). The angle of incidence of a ray is equal to the critical angle for glass-air interface. The lateral displacement of the ray when it passes through the plate is -------- \(\times 10^{-2}\) cm. (given sin 15\({}^\circ\) = 0.26)"),
  [],
  {"value": 52, "tolerance": 0},
  p(r"Given incident angle \(i_c = \sin^{-1}\left(\frac{1}{\mu}\right) \to\) (glass air interface)",
    img(28, 13, (190, 1075, 470, 1290), "ray incident from air at 45 degrees on a glass slab of thickness sqrt3 cm and index sqrt2, refracted at 30 degrees, emerging parallel to the incident ray with a lateral displacement shown"),
    r"\(i_c = 45^\circ = i\)",
    "From snell's law",
    r"\(\mu_1\sin(i) = \mu_2\sin(r)\)",
    r"\(1\sin(45) = \sqrt{2}\sin(r)\)",
    r"\(r = 30^\circ\)",
    r"Then lateral displacement \(= \frac{t\sin(i - r)}{\cos(r)}\) \(\therefore\) Given \(\sin(15^\circ) = 0.26\)",
    r"\(= \frac{\sqrt{3}\sin(45 - 30)}{\cos(30)} = 0.52 = 52 \times 10^{-2}\) cm"))

at(14)

q(29, "System of Particles and Rotational Motion",
  p(r"\(I_{CM}\) is the moment of inertia of a circular disc about an axis (CM) passing through its centre and perpendicular to the plane of disc. \(I_{AB}\) is it's moment of inertia about an axis AB perpendicular to plane and parallel to axis CM at a distance \(\frac{2}{3}\) R from centre. Where R is the radius of the disc. The ratio of \(I_{AB}\) and \(I_{CM}\) is x : 9. The value of x is ------.",
    img(29, 14, (520, 495, 690, 780), "circular disc of radius R with its centre C (axis CM) and a second axis D at distance 2/3 R from the centre")),
  [],
  {"value": 17, "tolerance": 0},
  p(r"\(I_{CM}\) of Disc \(= \frac{1}{2}mR^2\)",
    r"For \(I_{AB}\) using parallel axis theorem",
    r"\(I_{AB} = I_{CM} + m\left(\frac{2R}{3}\right)^2 = \frac{17}{18}MR^2\)",
    r"\(\frac{I_{AB}}{I_{CM}} = \frac{17MR^2}{18 \times \frac{MR^2}{2}} = \frac{17}{9}\)",
    r"then \(x = 17\)"))

at(15)

q(30, "Atoms",
  p(r"The wavelength of the radiation emitted is \(\lambda_0\) when an electron jumps from the second excited state to the first excited state of hydrogen atom. If the electron jumps from the third excited state to the second orbit of the hydrogen atom, the wavelength of the radiation emitted will be \(\frac{20}{x}\lambda_0\). The value of x is______."),
  [],
  {"value": 27, "tolerance": 0},
  p(r"From question electron jumps from n = 3 to n = 2",
    r"\(\frac{1}{\lambda_0} = R_H\left(\frac{1}{4} - \frac{1}{9}\right)\)",
    r"\(\lambda_0 = \frac{36}{5R}\ \ \ldots\)(i)",
    "electron jumps from n = 4 to n = 2",
    r"\(\frac{1}{\lambda} = R_h\left[\frac{1}{4} - \frac{1}{16}\right]\)",
    r"\(\lambda = \frac{16}{3R}\)",
    r"\(\lambda = \frac{20}{x}\lambda_0 = \frac{16}{3R}\)",
    r"\(x = 27\)"))

paper.save()
