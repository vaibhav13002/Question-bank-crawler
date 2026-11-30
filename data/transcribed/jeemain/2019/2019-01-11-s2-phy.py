"""11 Jan 2019 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-11-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Moving Charges and Magnetism",
  p(r"The region between y = 0 and y = d contains a magnetic field \(\vec{B} = B\hat{z}\). A particle of mass m and charge q enters the region with a velocity \(\vec{v} = v\hat{i}\). If \(d = \frac{mv}{2qB}\), the acceleration of the charged particle at the point of its emergence at the other side is :"),
  opts(r"\(\frac{qvB}{m}\left(\frac{\sqrt{3}}{2}\hat{i} + \frac{1}{2}\hat{j}\right)\)",
       r"\(\frac{qvB}{m}\left(\frac{1}{2}\hat{i} - \frac{\sqrt{3}}{2}\hat{j}\right)\)",
       r"\(\frac{qvB}{m}\left(\frac{-\hat{j} + \hat{i}}{\sqrt{2}}\right)\)",
       r"\(\frac{qvB}{m}\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\)"),
  ["A"],
  p("In question entry point of particle is not given",
    "Assuming particle enters from (0, d)",
    r"\(r = \frac{mv}{qB};\ d = \frac{r}{2}\)",
    img(1, 1, (185, 905, 475, 1135), "a particle entering at (0, d) on the upper line y = d moving to the right and curving down through the field region of width r/2 into the lower line y = 0; the radius r to the entry point makes 30 degrees with the lines, the particle leaves at 60 degrees to the boundary, and its acceleration a points back along the radius toward the centre"),
    r"\(\vec{a} = a\cos 30°(-\hat{i}) + a\sin 30°(-\hat{j})\)",
    r"\(\Rightarrow a\frac{\sqrt{3}}{2}(-\hat{i}) - \frac{a}{2}\hat{j}\)",
    r"\(\Rightarrow \frac{qvB}{m}\left(\frac{-\sqrt{3}}{2}\hat{i} - \frac{1}{2}\hat{j}\right)\)",
    "this option also not given in above choices."),
  status="BONUS",
  key="Career Point answer: Bonus (marks to all)",
  note="The source gives the answer as Bonus: the entry point is not given in the question, and with the assumed entry point (0, d) the acceleration works out to qvB/m (-(sqrt3/2) i - (1/2) j), which is not among the options. The option 1 stored as the answer is a placeholder only.")

at(2)

q(2, "Wave Optics",
  p(r"In a double-slit experiment, green light (5303Å) falls on a double slit having a separation of 19.44 µm and a width of 4.05 µm. The number of bright fringes between the first and the second diffraction minima is :"),
  opts("04", "05", "10", "09"),
  ["A"],
  p(img(2, 2, (505, 265, 830, 465), "a screen on the right seen from the slits on the left; the angle between the central axis and the first diffraction minimum is marked lambda/a, and the angular width of one bright fringe is marked lambda/d"),
    r"Angle subtended by first and second diffraction minima on the screen \(= \frac{\lambda}{a}\)",
    r"angular fringe width \(= \frac{\lambda}{d}\)",
    r"no. of bright fringes \(= \frac{(\lambda/a)}{(\lambda/d)} = \frac{d}{a} = \frac{19.44}{4.05} = 4.81\)"))

q(3, "Oscillations",
  p(r"A simple pendulum of length 1 m is oscillating with an angular frequency 10 rad/s. The support of the pendulum starts oscillating up and down with a small angular frequency of 1 rad/s and an amplitude of \(10^{-2}\) m. The relative change in the angular frequency of the pendulum is best given by :"),
  opts(r"1 rad/s", r"\(10^{-3}\) rad/s", r"\(10^{-1}\) rad/s", r"\(10^{-5}\) rad/s"),
  ["B"],
  p(r"\(\omega = \sqrt{\frac{g}{\ell}}\)",
    r"\(\frac{\Delta\omega}{\omega} = \frac{1}{2}\frac{\Delta g}{g}\)",
    r"\(\Delta g\) is due to oscillation of support",
    r"\(\Delta g = 2\omega_1^2 A_1\)",
    r"where \(\omega_1\) is the angular frequency of oscillation of support, \(A_1\) amplitude of oscillation",
    r"\(\frac{\Delta\omega}{\omega} = \frac{1}{2}\frac{2\omega_1^2 A_1}{g}\)",
    r"\(\Rightarrow \frac{1}{2} \times \frac{2 \times 1 \times 10^{-2}}{10} = 10^{-3}\)"))

q(4, "Electric Charges and Fields",
  p(r"An electric field of 1000 V/m is applied to an electric dipole at angle of 45°. The value of electric dipole moment is \(10^{-29}\) C.m. What is the potential energy of the electric dipole?"),
  opts(r"\(-7 \times 10^{-27}\) J", r"\(-9 \times 10^{-20}\) J", r"\(-10 \times 10^{-29}\) J", r"\(-20 \times 10^{-18}\) J"),
  ["A"],
  p("Electric potential energy of dipole is",
    r"\(U = -PE\cos\theta\)",
    r"\(U = -10^{-29} \times 1000\cos 45°\)",
    r"\(\Rightarrow -\frac{1}{\sqrt{2}} \times 10^{-26} = -5\sqrt{2} \times 10^{-27} = -7 \times 10^{-27}\) J"))

at(3)

q(5, "System of Particles and Rotational Motion",
  p(r"A circular disc \(D_1\) of mass M and radius R has two identical discs \(D_2\) and \(D_3\) of the same mass M and radius R attached rigidly at its opposite ends (see figure). The moment of inertia of the system about the axis OO' passing through the centre of \(D_1\) as shown in the figure, will be :",
    img(5, 3, (480, 380, 750, 545), "disc D1 lying flat at the centre with the vertical axis OO' through its centre O, and identical discs D2 on the left and D3 on the right standing upright and attached to its two opposite ends")),
  opts(r"\(3MR^2\)", r"\(MR^2\)", r"\(\frac{2}{3}MR^2\)", r"\(\frac{4}{5}MR^2\)"),
  ["A"],
  p(r"\(I = \) (M.I. of \(D_2\) and \(D_3\)) + M.I of \(D_1\)",
    r"\(\Rightarrow \left[\frac{mR^2}{4} + MR^2\right] \times 2 + \frac{mR^2}{2}\)",
    r"\(\Rightarrow \frac{5}{4}mR^2 \times 2 + \frac{mR^2}{2}\)",
    r"\(\Rightarrow \frac{6mR^2}{2} = 3mR^2\)"))

q(6, "Thermal Properties of Matter",
  p(r"Two rods A and B of identical dimensions are at temperature 30°C. If A is heated upto 180°C and B upto T°C, then the new lengths are the same. If the ratio of the coefficients of linear expansion of A and B is 4 : 3, then the value of T is"),
  opts("200°C", "270°C", "230°C", "250°C"),
  ["C"],
  p("Changing in length in both rods are same",
    r"\(\Delta\ell = \alpha\ell\Delta\theta\)",
    r"\(\therefore \alpha_1\ell_1\Delta\theta_1 = \alpha_2\ell_2\Delta\theta_2\)",
    r"\(4 \times (180 - 30) = (T - 30) \times 3\)",
    r"\(600 = (T - 30) \times 3\)",
    r"\(T = 230°\)C"))

q(7, "Thermal Properties of Matter",
  p(r"When 100 g of a liquid A at 100°C is added to 50 g of a liquid B at temperature 75°C, the temperature of the mixture becomes 90°C. The temperature of the mixture, if 100 g of liquid A at 100°C is added to 50 g of liquid B at 50°C, will be :"),
  opts("60°C", "70°C", "85°C", "80°C"),
  ["D"],
  p("<b>Case-I</b>",
    r"\(100 \times S_A \times (100 - 90) = 50 \times S_B(90 - 75)\) ... (1)",
    "<b>Case-II</b>",
    r"\(100 \times S_A(100 - \theta) = 50 \times S_B(\theta - 50)\) ... (2)",
    r"By \(\frac{(2)}{(1)}\)",
    r"\(\frac{(100 - \theta)}{10} = \frac{\theta - 50}{15}\)",
    r"\(1500 - 15\theta = 10\theta - 500\)",
    r"\(2000 = 25\theta\)",
    r"\(\theta = 80°\)C"))

at(4)

q(8, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("An amplitude modulated signal is plotted below :",
    img(8, 4, (380, 560, 835, 795), "graph of an amplitude modulated signal V(t) against t: the envelope has a maximum of 10 V and a minimum of 8 V; one period of the envelope is marked as 100 microseconds and one period of the carrier as 8 microseconds", level=215),
    "Which one of the following best describes the above signal ?"),
  opts(r"\((1 + 9\sin(2\pi \times 10^4 t))\sin(2.5\pi \times 10^5 t)\) V",
       r"\((9 + \sin(4\pi \times 10^4 t))\sin(5\pi \times 10^5 t)\) V",
       r"\((9 + \sin(2\pi \times 10^4 t))\sin(2.5\pi \times 10^5 t)\) V",
       r"\((9 + \sin(2.5\pi \times 10^4 t))\sin(2\pi \times 10^4 t)\) V"),
  ["C"],
  p(r"\(\omega_s = \frac{2\pi}{100 \times 10^{-6}} = 2\pi \times 10^4\ \text{s}^{-1}\)",
    r"\(\omega_C = \frac{2\pi}{8 \times 10^{-6}} = 2.5\pi \times 10^5\ \text{s}^{-1}\)",
    r"\(V_{max} = V_C + V_s = 10\)",
    r"\(V_{min} = V_C - V_s = 8\)",
    r"\(V_c = 9\) mV",
    r"\(V_s = 1\) mV",
    "Equation of AM wave",
    r"\(V_{AM} = (V_C + V_s\sin\omega_s t)\sin\omega_C t\)",
    r"\(= \{9 + \sin(2\pi \times 10^4)t\}\sin(2.5\pi \times 10^5 t)\) (in mV)"))

at(5)

q(9, "Electrostatic Potential and Capacitance",
  p(r"Seven capacitors, each of capacitance 2 µF, are to be connected in a configuration to obtain an effective capacitance of \(\left(\frac{6}{13}\right)\) µF. Which of the combinations, shown in figures below, will achieve the desired value"),
  opts(img(9, 5, (215, 205, 420, 285), "three capacitors in parallel followed in series by four capacitors in a row"),
       img(9, 5, (725, 205, 940, 285), "two capacitors in parallel followed in series by five capacitors in a row"),
       img(9, 5, (215, 290, 420, 405), "four capacitors in parallel followed in series by three capacitors in a row"),
       img(9, 5, (725, 290, 895, 405), "five capacitors in parallel followed in series by two capacitors in a row")),
  ["A"],
  p(img(9, 5, (185, 475, 640, 592), "three capacitors in parallel between points 1 and 2, followed by four capacitors in series between points 2 and 3"),
    r"\(C_{12} = 6\ \mu\)F",
    r"\(C_{23} = \frac{2}{4} = \frac{1}{2}\ \mu\)F",
    r"\(C_{13} = \frac{6 \times \frac{1}{2}}{6 + \frac{1}{2}} = \frac{3}{\frac{13}{2}} = \frac{6}{13}\ \mu\)F"))

q(10, "Current Electricity",
  p("In the circuit shown, the potential difference between A and B is :",
    img(10, 5, (410, 860, 810, 1075), "a circuit with a 5 ohm resistor from A to node D, three parallel branches between D and C each with a 1 ohm resistor in series with a cell (1 V, 2 V and 3 V respectively), and a 10 ohm resistor from C to B")),
  opts("6 V", "3 V", "2 V", "1 V"),
  ["C"],
  p(r"\(V_{AB} = \frac{\frac{1}{1} + \frac{2}{1} + \frac{3}{1}}{\frac{1}{1} + \frac{1}{1} + \frac{1}{1}} = \frac{6}{3} = 2\) volt"))

q(11, "Thermal Properties of Matter",
  p(r"A thermometer graduated according to a linear scale reads a value \(x_0\) when in contact with boiling water, and \(x_0/3\) when in contact with ice. What is the temperature of an object in °C, if this thermometer in the contact with the object reads \(x_0/2\) ?"),
  opts("60", "35", "25", "40"),
  ["C"],
  p(r"\(\frac{\frac{x_0}{2} - \frac{x_0}{3}}{x_0 - \frac{x_0}{3}} = \frac{C - 0}{100 - 0}\)",
    r"\(\frac{1}{4} = \frac{C}{10}\)",
    r"\(C = 25°\)C"))

at(6)

q(12, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The circuit shown below contains two ideal diodes, each with a forward resistance of 50 Ω. If the battery voltage is 6 V, the current through the 100 Ω resistance (in Amperes) is :",
    img(12, 6, (505, 440, 720, 625), "three parallel branches: diode D1 in series with 150 ohm, diode D2 (pointing the opposite way) in series with 75 ohm, and a 6 V battery in series with 100 ohm")),
  opts("0.027", "0.030", "0.036", "0.020"),
  ["D"],
  p("Since the second diode is reverse biased the simplified circuit is as shown in the figure",
    img(12, 6, (515, 725, 710, 900), "a single loop with the forward-biased diode of 50 ohm resistance and a 150 ohm resistor in series with the 6 V battery and the 100 ohm resistor"),
    r"\(i = \frac{6}{300} = 0.02\) A"))

q(13, "Dual Nature of Radiation and Matter",
  p(r"In a photoelectric experiment, the wavelength of the light incident on a metal is changed from 300 nm to 400 nm. The decrease in the stopping potential is close to: \(\left(\frac{hc}{e} = 1240\ \text{nm–V}\right)\)"),
  opts("0.5 V", "1.0 V", "2.0 V", "1.5 V"),
  ["B"],
  p(r"\(V_{s1} = \frac{1240}{300} - \phi\)",
    r"\(V_{s2} = \frac{1240}{400} - \phi\)",
    r"\(V_{s1} - V_{s2} = \frac{1240}{300} - \frac{1240}{400}\)",
    r"\(= 4.13 - 3.1\)",
    r"\(= 1.03\)",
    r"\(= 1\)"))

at(7)

q(14, "Oscillations",
  p(r"A pendulum is executing simple harmonic motion and its maximum kinetic energy is \(K_1\). If the length of the pendulum is doubled and it performs simple harmonic motion with the same amplitude as in the first case, its maximum kinetic energy is \(K_2\). Then :"),
  opts(r"\(K_2 = \frac{K_1}{2}\)", r"\(K_2 = 2K_1\)", r"\(K_2 = K_1\)", r"\(K_2 = \frac{K_1}{4}\)"),
  ["B"],
  p(r"Maximum kinetic energy \(= \frac{1}{2}m\omega^2A^2\)",
    r"\(\omega = \sqrt{\frac{g}{\ell}}\)",
    r"\(A = L\theta\)",
    r"\(KE = \frac{1}{2}m\left(\frac{g}{\ell}\right) \times L^2\theta^2 = \frac{1}{2}mgL\theta^2\)",
    r"\(K_1 = \frac{1}{2}mgL\theta_1^2\)",
    "if length is doubled",
    r"\(K_2 = \frac{1}{2}mg(2L)\theta_2^2\) (here we assuming angular amplitude is same)",
    r"\(\Rightarrow mgL\theta_2^2\)",
    r"\(\frac{K_1}{K_2} = \frac{\frac{1}{2}mgL\theta_1^2}{\frac{1}{2}mg(2L)\theta_2^2} = \frac{1}{2}\) (\(\because \theta_1 = \theta_2\))",
    r"\(K_2 = 2K_1\)"))

q(15, "Gravitation",
  p("The mass and the diameter of a planet are three times the respective values for the Earth. The period of oscillation of simple pendulum on the Earth is 2 s. The period of oscillation of the same pendulum on the planet would be :"),
  opts(r"\(\frac{\sqrt{3}}{2}\) s", r"\(\frac{3}{2}\) s", r"\(\frac{2}{\sqrt{3}}\) s", r"\(2\sqrt{3}\) s"),
  ["D"],
  p(r"\(g = \frac{Gm}{R^2}\)",
    r"\(\frac{g_p}{g_e} = \frac{m_p}{m_e} \times \left(\frac{R_e}{R_p}\right)^2 = 3 \times \frac{1}{9} = \frac{1}{3}\)",
    r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\)",
    r"\(\frac{T_p}{T_e} = \sqrt{\frac{g_e}{g_p}} = \sqrt{3}\)",
    r"\(T_p = \sqrt{3}\,T_e\)",
    "Time period at earth for seconds pendulum = 2 sec",
    r"\(T_p = 2\sqrt{3}\) sec"))

at(8)

q(16, "Magnetism and Matter",
  p(r"A paramagnetic substance in the form of a cube with sides 1 cm has a magnetic dipole moment of \(20 \times 10^{-6}\) J/T when a magnetic intensity of \(60 \times 10^3\) A/m is applied. Its magnetic susceptibility is"),
  opts(r"\(3.3 \times 10^{-4}\)", r"\(2.3 \times 10^{-2}\)", r"\(4.3 \times 10^{-2}\)", r"\(3.3 \times 10^{-2}\)"),
  ["A"],
  p(r"\(I = \chi H\)",
    r"\(\frac{20 \times 10^{-6}}{10^{-6}} = \chi(60 \times 10^3)\)",
    r"\(\chi = \frac{1}{3} \times 10^{-3} = 3.3 \times 10^{-4}\)"))

q(17, "System of Particles and Rotational Motion",
  p(r"A string is wound around a hollow cylinder of mass 5 kg and radius 0.5m. If the string is now pulled with a horizontal force of 40 N, and the cylinder is rolling without slipping on a horizontal surface (see figure), then the angular acceleration of the cylinder will be (Neglect the mass and thickness of the string) :",
    img(17, 8, (470, 680, 700, 794), "a cylinder (circle) resting on a horizontal rough surface, with a string leaving from its top and pulled to the right by a horizontal force of 40 N")),
  opts(r"16 rad/s\(^2\)", r"20 rad/s\(^2\)", r"10 rad/s\(^2\)", r"12 rad/s\(^2\)"),
  ["A"],
  p("Taking torque about the point of contact",
    r"\(40 \times 1 = (mr^2 + mr^2)\alpha\)",
    r"\(40 = 2m \times \frac{1}{4}\alpha\)",
    r"\(40 = 2 \times 5 \times \frac{1}{4}\alpha\)",
    r"\(\alpha = 16\) rad/s\(^2\)"))

q(18, "Thermal Properties of Matter",
  p(r"A metal ball of mass 0.1 kg is heated upto 500°C and dropped into a vessel of heat capacity 800 JK\(^{-1}\) and containing 0.5 kg water. The initial temperature of water and vessel is 30°C. What is the approximate percentage increment in the temperature of the water? [Specific Heat Capacities of water and metal are, respectively, 4200 Jkg\(^{-1}\) and 400 Jkg\(^{-1}\) K\(^{-1}\)]"),
  opts("20%", "25%", "15%", "30%"),
  ["A"],
  p(r"\(\Delta Q_{ball} = (\Delta Q)_{water} + (\Delta Q)_{vessel}\)",
    r"\(0.1 \times 400(500 - T) = 0.5 \times 4200 \times (T - 30) + 800(T - 30)\)",
    "After solving",
    r"\(T = 36.4°\)C",
    r"% rise in temp \(\Rightarrow \frac{6.4}{30} \times 100\% = 21\%\)",
    "Approx. 20%"))

at(9)

q(19, "Current Electricity",
  p(r"In the experimental set up of metre bridge shown in the figure, the null point is obtained at a distance of 40 cm from A. If a 10 Ω resistor is connected in series with \(R_1\), the null point shifts by 10 cm. The resistance that should be connected in parallel with \((R_1 + 10)\) Ω such that the null point shifts back to its initial position is :",
    img(19, 9, (475, 385, 755, 590), "a metre bridge: resistors R1 and R2 in the two gaps of the bridge above the wire AB, a galvanometer G connected from the middle terminal to a jockey on the wire, and a cell with a key connected across A and B")),
  opts(r"40 Ω", r"30 Ω", r"20 Ω", r"60 Ω"),
  ["D"],
  p(img(19, 9, (185, 688, 475, 845), "the metre bridge redrawn as a Wheatstone bridge with R1 on the left, R2 on the right and the galvanometer G between them, the null point at 40 cm from the left end"),
    r"\(\frac{R_1}{R_2} = \frac{40}{60} = \frac{2}{3}\)",
    r"\(\frac{R_1 + 10}{R_2} = \frac{50}{50} = 1\)",
    r"\(R_1 + 10 = R_2\)",
    r"\(R_1 + 10 = \frac{3}{2}R_1\)",
    r"\(R_1 = 20\)",
    r"\(R_2 = 30\)",
    r"\(\frac{\left(\frac{(R_1 + 10)R}{R_1 + 10 + R}\right)}{R_2} = \frac{2}{3}\)",
    r"\(\frac{\left(\frac{30R}{30 + R}\right)}{30} = \frac{2}{3}\)",
    r"\(\frac{30R}{30 + R} = 20\)",
    r"\(30R = 600 + 20R\)",
    r"\(10R = 600\)",
    r"\(R = 60\)"))

q(20, "Laws of Motion",
  p(r"A particle of mass m is moving in a straight line with momentum p. Starting at time t = 0, a force F = kt acts in the same direction on the moving particle during time interval T so that its momentum changes from p to 3p. Here k is a constant. The value of T is :"),
  opts(r"\(2\sqrt{\frac{k}{p}}\)", r"\(2\sqrt{\frac{p}{k}}\)", r"\(\sqrt{\frac{2p}{2}}\)", r"\(\sqrt{\frac{2k}{p}}\)"),
  ["B"],
  p(r"\(F = \frac{dP}{dt}\)",
    r"\(kt = \frac{dP}{dt}\)",
    r"\(\int_P^{3P} dP = \int_0^t kt\,dt\)",
    r"\(2P = \frac{kt^2}{2}\)",
    r"\(t = \sqrt{\frac{4P}{k}} = 2\sqrt{\frac{P}{k}}\)"))

at(10)

q(21, "Electromagnetic Waves",
  p(r"A 27 mW laser beam has a cross-sectional area of 10 mm\(^2\). The magnitude of the maximum electric field in this electromagnetic wave is given by :",
    r"[Given permittivity of space \(\epsilon_0 = 9 \times 10^{-12}\) SI units, Speed of light c = \(3 \times 10^8\) m/s]"),
  opts("2 kV/m", "1 kV/m", "1.4 kV/m", "0.7 kV/m"),
  ["C"],
  p(r"\(I = \frac{P}{A} = \frac{1}{2}\epsilon_0E_0^2C\)",
    r"\(E_0 = \sqrt{\frac{2P}{\epsilon_0CA}}\)",
    r"\(\Rightarrow \sqrt{\frac{2 \times 27 \times 10^{-3} \times 36\pi \times 10^9}{3 \times 10^8 \times 10 \times 10^{-6}}}\)",
    r"\(\Rightarrow 1.4\) kV/m"))

q(22, "Ray Optics and Optical Instruments",
  p(r"A monochromatic light is incident at a certain angle on an equilateral triangular prism and suffers minimum deviation. If the refractive index of the material of the prism is \(\sqrt{3}\), then the angle of incidence is:"),
  opts("60°", "45°", "90°", "30°"),
  ["A"],
  p(img(22, 10, (485, 1125, 740, 1335), "an equilateral triangular prism with all angles 60 degrees and refractive index root 3; a ray strikes the left face at angle of incidence i measured from the dotted normal"),
    r"\(n = \frac{\sin\left(\frac{A + \delta_m}{2}\right)}{\sin\left(\frac{A}{2}\right)}\)",
    r"\(\sqrt{3} = \frac{\sin\left(\frac{60 + \delta_m}{2}\right)}{\sin\left(\frac{60}{2}\right)}\)",
    r"\(\frac{\sqrt{3}}{2} = \sin\left(\frac{60 + \delta_m}{2}\right)\)",
    r"\(60 = \left(\frac{60 + \delta_m}{2}\right)\)",
    r"\(\delta_m = 60°\)",
    r"\(i = \frac{60 + \delta_m}{2} = 60°\)"))

at(11)

q(23, "Atoms",
  p(r"In a hydrogen like atom, when an electron jumps from the M-shell to the L-shell, the wavelength of emitted radiation is \(\lambda\). If an electron jumps from N-shell to the L-shell, the wavelength of emitted radiation will be:"),
  opts(r"\(\frac{25}{16}\lambda\)", r"\(\frac{27}{20}\lambda\)", r"\(\frac{16}{25}\lambda\)", r"\(\frac{20}{27}\lambda\)"),
  ["D"],
  p("from M orbit to L orbit",
    r"\(\frac{hc}{\lambda_1} = (13.6\ \text{eV})\,z^2\left(\frac{1}{4} - \frac{1}{9}\right)\) .........(i)",
    "From N orbit to L orbit",
    r"\(\frac{hc}{\lambda_2} = (13.6\ \text{eV})\,z^2\left(\frac{1}{4} - \frac{1}{16}\right)\) .........(ii)",
    "dividing (i) by (ii)",
    r"\(\frac{\lambda_2}{\lambda_1} = \frac{5}{36} \times \frac{64}{12} = \frac{20}{27}\)",
    r"\(\lambda_2 = \frac{20}{27}\lambda_1\)"))

q(24, "Moving Charges and Magnetism",
  p(r"A galvanometer having a resistance of 20 Ω and 30 divisions on both sides has figure of merit 0.005 ampere/division. The resistance that should be connected in series such that it can be used as a voltmeter upto 15 volt, is:"),
  opts(r"120 Ω", r"125 Ω", r"80 Ω", r"100 Ω"),
  ["C"],
  p("Full deflection current",
    r"\(i_g = nk\)",
    r"\(= 30 \times 0.005\)",
    r"\(15 = 0.005 \times 30 \times 20 + 30 \times 0.005 \times R\)",
    r"\(R = 80\ \Omega\)"))

at(12)

q(25, "Electrostatic Potential and Capacitance",
  p(r"A particle of mass m and charge q is in an electric and magnetic field given by",
    r"\(\vec{E} = 2\hat{i} + 3\hat{j};\ \vec{B} = 4\hat{j} + 6\hat{k}\).",
    r"The charged particle is shifted from the origin to the point P(x = 1; y = 1) along a straight path. The magnitude of the total work done is :"),
  opts(r"(2.5) q", r"(0.35) q", r"(0.15) q", r"5q"),
  ["D"],
  p("Work done by magnetic force = 0",
    r"work done by electric force \(= [(2 \times 1) + (3 \times 1)]q\)",
    r"\(= 5q\)"))

q(26, "Motion in a Plane",
  p(r"A particle moves from the point \((2.0\hat{i} + 4.0\hat{j})\) m, at t = 0, with an initial velocity \((5.0\hat{i} + 4.0\hat{j})\) ms\(^{-1}\). It is acted upon by a constant force which produces a constant acceleration \((4.0\hat{i} + 4.0\hat{j})\) ms\(^{-2}\). What is the distance of the particle from the origin at time 2 s?"),
  opts("15 m", r"\(20\sqrt{2}\) m", r"\(10\sqrt{2}\) m", "5 m"),
  ["B"],
  p(r"\(r_2 - r_1 = ut + \frac{1}{2}at^2\)",
    r"\(r_2 = \vec{r}_1 + ut + \frac{1}{2}at^2\)",
    r"\(= (2\hat{i} + 4\hat{j}) + (5\hat{i} + 4\hat{j}) \times 2 + \frac{1}{2}(4\hat{i} + 4\hat{j})2^2\)",
    r"\(\Rightarrow 2\hat{i} + 4\hat{j} + 10\hat{i} + 8\hat{j} + 8\hat{i} + 8\hat{j}\)",
    r"\(\Rightarrow 20\hat{i} + 20\hat{j}\)",
    r"\(|\vec{r}_2| = 20\sqrt{2}\)"))

q(27, "Units and Measurement",
  p(r"If speed (V), acceleration (A) and force (F) are considered as fundamental units, the dimension of Young's modulus will be:"),
  opts(r"\(V^{-2}A^2F^2\)", r"\(V^{-4}A^{-2}F\)", r"\(V^{-4}A^2F\)", r"\(V^{-2}A^2F^{-2}\)"),
  ["C"],
  p(r"\(Y = K\,v^xF^yA^z\); K is dimension less constant",
    r"\(ML^{-1}T^{-2} = [LT^{-1}]^x[MLT^{-2}]^y[LT^{-2}]^z\)",
    r"\(ML^{-1}T^{-2} = L^{x+y+z}T^{-x-2y-2z}M^y\)",
    r"\(y = 1;\ x + y + z = -1;\ x + z = -2\)",
    r"and \(-x - 2y - 2z = -2\)",
    r"\(-x - 2z = 0;\ x + 2z = 0\);",
    r"so \(x = -4,\ y = 1,\ z = 2\)",
    r"\(Y = V^{-4}A^2F\)"))

at(13)

q(28, "Electromagnetic Induction",
  p(r"A copper wire is wound on a wooden frame, whose shape is that of an equilateral triangle. If the linear dimension of each side of the frame is increased by a factor of 3, keeping the number of turns of the coil per unit length of the frame the same, then the self inductance of the coil:"),
  opts(r"decreases by a factor of \(9\sqrt{3}\)", "increases by a factor of 27", "decreases by a factor of 9", "increases by a factor of 3"),
  ["B"],
  p(img(28, 13, (185, 335, 555, 545), "a long coil of wire wound on a frame whose cross-section is an equilateral triangle, with its length marked as l"),
    r"\(L = \frac{\rho N^2A}{\ell}\)",
    r"\(\frac{N}{\ell} = \) constant",
    r"\(N \propto \ell\)",
    r"\(L \propto \ell A\)",
    r"\(L \propto \ell a^2 \qquad A = \frac{\sqrt{3}}{4}a^2\)",
    "All dimensions becomes 3 times",
    "Hence L become 27 times"))

q(29, "System of Particles and Rotational Motion",
  p(r"The magnitude of torque on a particle of mass 1 kg is 2.5 Nm about the origin. If the force acting on it is 1 N, and the distance of the particle from the origin is 5m, the angle between the force and the position vector is (in radians) :"),
  opts(r"\(\frac{\pi}{8}\)", r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{3}\)"),
  ["B"],
  p(r"\(\vec{\tau} = \vec{r} \times \vec{F}\)",
    r"\(\tau = rF\sin\theta\)",
    r"\(2.5 = 5 \times 1 \times \sin\theta\)",
    r"\(\theta = 30°\)"))

at(14)

q(30, "Thermodynamics",
  p(r"In a process, temperature and volume of one mole of an ideal monoatomic gas are varied according to the relation VT = K, where K is a constant. In this process the temperature of the gas is increased by \(\Delta T\). The amount of heat absorbed by gas is (R is gas constant) :"),
  opts(r"\(\frac{1}{2}KR\Delta T\)", r"\(\frac{1}{2}R\Delta T\)", r"\(\frac{3}{2}R\Delta T\)", r"\(\frac{2K}{3}\Delta T\)"),
  ["B"],
  p("VT = K",
    "From ideal gas equation PV = nRT",
    r"\(PV^2\) = constant",
    r"For polytropic \(W = \frac{P_1V_1 - P_2V_2}{x - 1}\)",
    r"\(W = \frac{nR(T_1 - T_2)}{x - 1}\)",
    r"\(W = \frac{-nR(\Delta T)}{2 - 1} = -nR\Delta T\)",
    r"\(\Delta Q = \Delta U + \Delta W\)",
    r"\(= \frac{3}{2}R\Delta T - nR\Delta T\)",
    r"\(\Delta Q = \frac{1}{2}R\Delta T\)"))

paper.save()
