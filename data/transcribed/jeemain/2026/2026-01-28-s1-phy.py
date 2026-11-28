"""28 Jan 2026 Shift 1, Physics (Q26-Q50), from Career Point's whole-paper PDF (Physics on pages 16-25)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-28-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(16)

q(26, "Thermal Properties of Matter",
  p(r"10 kg of ice at \(-10^\circ\)C is added to 100 kg of water to lower its temperature from \(25^\circ\)C. Consider no heat exchange to surroundings. The decrement to the temperature of water is ____ \(^\circ\)C.",
    r"(specific heat of ice = 2100 J/Kg.\(^\circ\)C, specific heat of water = 4200 J/Kg.\(^\circ\)C, latent heat of fusion of ice \(= 3.36 \times 10^{5}\) J/Kg )"),
  opts("10", "15", "6.67", "11.6"),
  ["A"],
  p(r"\(10 \times 3.36 \times 10^{5} + 10 \times 2100 \times 10 + 10 \times 4200 \times (T - 0)\)",
    r"\(= 100 \times 4200 \times (25 - T)\)",
    r"\(\Rightarrow T = 15^\circ\)C",
    r"\(\Delta T = 25 - 15 = 10^\circ\)C"))

q(27, "Alternating Current",
  p(r"The electric current in the circuit is given as \(i = i_0 (t/T)\). The r.m.s current for the period \(t = 0\) to \(t = T\) is ____"),
  opts(r"\(\frac{i_0}{\sqrt{2}}\)", r"\(i_0\)", r"\(\frac{i_0}{\sqrt{6}}\)", r"\(\frac{i_0}{\sqrt{3}}\)"),
  ["D"],
  p(r"\(i_{rms}^2 = \frac{\int_0^T \left(i_0^2 t^2 / T^2\right) dt}{\int_0^T dt} = \frac{i_0^2}{T^3} \cdot \frac{T^3}{3} = \frac{i_0^2}{3}\)",
    r"\(i_{rms} = \frac{i_0}{\sqrt{3}}\)"))

q(28, "Current Electricity",
  p(r"In the potentiometer, when the cell in the secondary circuit is shunted with 4Ω resistance, the balance is obtained at the length 120 cm of wire. Now when the same cell in shunted with 12Ω resistance, the balance is shifted to a length of 180 cm. The internal resistance of cell is ____ Ω."),
  opts("3", "4", "12", "6"),
  ["B"],
  p("Let E is emf and r is internal resistance of cell.",
    img(28, 17, (185, 195, 405, 440), "potentiometer: the cell E with internal resistance r, shunted by r_s, connected through a galvanometer G to the wire L, which is driven by a battery and rheostat"),
    r"\(\frac{E \cdot 4}{r + 4} = 120\,K\)",
    r"\(\frac{E \cdot 12}{r + 12} = 180\,K\)",
    r"\(\Rightarrow \frac{1}{3}\frac{r + 12}{r + 4} = \frac{2}{3}\)",
    r"\(r + 12 = 2(r + 4)\)",
    r"\(\Rightarrow r = 4\)"))

at(17)

q(29, "System of Particles and Rotational Motion",
  p(r"Two circular discs of radius each 10 cm are joined at their centres by a rod of length 30 cm and mass 600 gm as shown in figure. If the mass of each disc is 600 gm and applied torque between two discs is \(43 \times 10^{5}\) dyne cm, the angular acceleration of the discs about the given axis AB is ____ rad/s\(^2\).",
    img(29, 17, (470, 832, 765, 1075), "two discs of radius 10 cm on the ends of a rod; the vertical axis AB crosses the rod 10 cm from the left disc's centre and 20 cm from the right disc's centre")),
  opts("22", "11", "100", "27"),
  ["B"],
  p(r"\(\alpha = \frac{\tau}{I}\)",
    r"\(I = \frac{1}{4}mR^2 + mR^2 + \frac{1}{4}mR^2 + m(2R)^2 + \frac{m(3R)^2}{12} + m\left(\frac{R}{2}\right)^2\)",
    r"\(= \left(\frac{3}{2} + 4 + 1\right)mR^2 = \frac{13}{2}mR^2 = \frac{13}{2} \times 600 \times 10^2 = 39 \times 10^4\)",
    r"\(\alpha = \frac{43 \times 10^{5}}{39 \times 10^{4}}\) rad/s\(^2\) \(= \frac{430}{39}\) rad/s\(^2\) \(\approx 11\) rad/s\(^2\)"))

at(18)

q(30, "Motion in a Straight Line",
  p(r"Water drops fall from a tap on the floor, 5 m below, at regular intervals of time, the first drop strikes the floor when the sixth drop begins to fall. The height at which the fourth drop will be from ground, at the instant when the first drop strikes the ground is ____ m.",
    r"\(\left(g = 10\text{ m/s}^2\right)\)"),
  opts("2.5", "4.0", "4.2", "3.8"),
  ["C"],
  p(r"Time to reach ground \(= \sqrt{\frac{2h}{g}} = \sqrt{\frac{2 \times 5}{10}} = 1\) sec",
    "Five drops per second",
    "Time between each drop = 0.2 sec.",
    r"Time of fall for 4<sup>th</sup> drop is \(1 - 0.6 = 0.4\) sec",
    r"Height fall of 4<sup>th</sup> drop is \(= \frac{1}{2} \times 10 \times 0.4^2 = 0.8\) m",
    r"Height from ground \(= 5 - 0.8 = 4.2\) m"))

q(31, "Nuclei",
  p(r"An atom \({}_{3}^{8}X\) is bombarded by shower of fundamental particles and in 10 s this atom absorbed 10 electrons, 10 protons and 9 neutrons. The percentage growth in the surface area of the nucleons is recorded by :"),
  opts("250%", "150%", "225%", "900%"),
  ["C"],
  p(r"Surface area \(x \propto A^{2/3}\)",
    r"\(X_i = 8^{2/3}\,K = 4K\)",
    r"\(X_f = (8 + 10 + 9)^{2/3}\,K = 9K\)",
    "% increase in surface area of nucleus",
    r"\(x_i = \frac{9K - 4K}{4K} \times 100 = 125\%\)",
    r"Note : \(\rightarrow\) Total surface area after increment will be 225 %. The increment will be 125 %"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point (Career Point's own answer: option 3)",
  note="NTA's key and Career Point both give option (3), 225%, but the working shows the growth is 125% (the new area is 225% of the old one); no option says 125%. Check whether NTA dropped or changed this question.")

q(32, "Electromagnetic Waves",
  p(r"The electric field of an electromagnetic wave travelling through a medium is given by \(\vec{E}(x,t) = 25\sin\left(2.0 \times 10^{15} t - 10^{7} x\right)\hat{n}\) then the refractive index of the medium is ____ .",
    "(All given measurement are in SI units)"),
  opts("1.2", "2", "1.5", "1.7"),
  ["C"],
  p(r"\(\omega = 2 \times 10^{15}\) rad/s",
    r"\(k = 10^{7}\) m\(^{-1}\)",
    r"\(V = \frac{2\pi}{k} \cdot \frac{\omega}{2\pi} = \frac{\omega}{k} = \frac{2 \times 10^{15}}{10^{7}} = 2 \times 10^{8} = \frac{C}{1.5}\)",
    r"\(\Rightarrow \mu = 1.5\)"))

at(19)

q(33, "Thermal Properties of Matter",
  p(r"Which of the following best represents the temperature versus heat supplied graph for water, in the range of \(-20^\circ\)C to \(120^\circ\)C ?"),
  opts(img(33, 19, (213, 178, 440, 368), "T rises from −20 to 100, stays flat at 100, then rises to 120"),
       img(33, 19, (648, 178, 870, 368), "T rises from the origin to 0, flat at 0, rises to 100, flat at 100, then rises"),
       img(33, 19, (213, 378, 440, 568), "T rises steadily in a straight line from below 0 past 100, with a small bend near 0"),
       img(33, 19, (648, 378, 870, 568), "T rises to 0, flat, rises, flat at a level below 100, rises, flat at 100, then rises: three plateaus")),
  ["B"],
  p("2"))

q(34, "Moving Charges and Magnetism",
  p(r"Three long straight wires carrying current are arranged mutually parallel as shown in the figure. The force experienced by 15 cm length of wire Q is ____ . ( \(\mu_0 = 4\pi \times 10^{-7}\) T.m/A )",
    img(34, 19, (475, 728, 745, 965), "three vertical wires P, Q, R; P carries 3 A upward, Q 1 A downward, R 2 A downward; P to Q is 3 cm and Q to R is 2 cm")),
  opts(r"\(6 \times 10^{-7}\) N towards P", r"\(6 \times 10^{-6}\) N towards R",
       r"\(6 \times 10^{-7}\) N towards R", r"\(6 \times 10^{-6}\) N towards P"),
  ["B"],
  p(r"\(F_{net} = \frac{\mu_0}{2\pi} I_0 \left(\frac{I_1}{d_1} + \frac{I_2}{d_2}\right)\ell\)",
    r"\(F_{net} = 2 \times 10^{-7} \times 1\left(\frac{3}{3} + \frac{2}{2}\right) \times \frac{15 \times 10^{-2}}{10^{-2}}\)",
    r"\(= 4 \times 15 \times 10^{-7}\)",
    r"\(F_{net} = 6 \times 10^{-6}\) N"))

at(20)

q(35, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Assuming in forward bias condition there is a voltage drop of 0.7 V across a silicon diode, the current through diode D<sub>1</sub> in the circuit is ____ mA. (Assume all diodes in the given circuit are identical)",
    img(35, 20, (420, 165, 805, 362), "12 V source through R1 = 0.3 kΩ to three Si diodes D1, D2, D3 in parallel to ground; D1 and D3 point down (forward biased), D2 points up (reverse biased)")),
  opts("20.15", "11.7", "17.6", "18.8"),
  ["D"],
  p(r"\(12 - 0.3 \times 10^{3} I - 0.7 = 0\)",
    r"\(\frac{11.3}{0.3 \times 10^{3}} = I\)",
    r"\(37.66 \times 10^{-3}\) A \(= I\)",
    r"Current through diode D<sub>1</sub>, \(I_1 = I/2\)",
    r"\(I_1 = 18.83\) mA"))

q(36, "Ray Optics and Optical Instruments",
  p(r"The magnitudes of power of a biconvex lens (refractive index 1.5) and that of a plano-concave lens (refractive index = 1.7) are same. If the curvature of plano-concave lens exactly matches with the curvature of back surface of the biconvex lens, then ratio of radius of curvature of front and back surface of the biconvex lens is ____ ."),
  opts("5 : 2", "5 : 12", "12 : 5", "2 : 5"),
  ["A"],
  p(img(36, 20, (185, 775, 395, 902), "biconvex lens with surfaces R1 and R2, μ = 1.5; plano-concave lens with curved surface R2, μ' = 1.7"),
    r"\(|P_A| = |P_B|\)",
    r"\(0.5\left(\frac{1}{R_1} + \frac{1}{R_2}\right) = \frac{0.7}{R_2}\)",
    r"\(\frac{5}{R_1} = \frac{2}{R_2}\)",
    r"\(\frac{R_1}{R_2} = \frac{5}{2}\)"))

q(37, "Thermodynamics",
  p(r"In the following p − V diagram the equation of state along the curved path is given by \((V - 2)^2 = 4ap\) where a is a constant. The total work done in the closed path is",
    img(37, 20, (460, 1200, 765, 1347), "p (N/m²) against V (m³): a parabola from A at V = 1 down through B at V = 2 on the V axis and up to C at V = 3; the cycle returns from C to A along a horizontal line")),
  opts(r"\(-\frac{1}{a}\)", r"\(+\frac{1}{3a}\)", r"\(\frac{1}{2a}\)", r"\(-\frac{1}{3a}\)"),
  ["D"],
  p(r"w = Area of parabola",
    r"\(= \frac{2}{3}\)( Area of rectangle AC31 A)",
    r"\(= \frac{2}{3}P_0(3 - 1) = \frac{4P_0}{3}\)",
    r"When \(V = 1\)",
    r"\((1 - 2)^2 = 4aP_0\)",
    r"\(P_0 = \frac{1}{4a}\)",
    r"\(W = \frac{4}{3}P_0 = \frac{4}{3}\frac{1}{4a} = \frac{1}{3a}\)",
    r"\(W_{gas} = \frac{-1}{3a}\)"))

at(21)

q(38, "Current Electricity",
  p(r"For the two cells having same EMF E and internal resistance r, the current passing through the external resistor 6Ω is same when both the cells are connected either in parallel or in series. The value of internal resistance r is ____ Ω."),
  opts("3", "4", "9", "6"),
  ["D"],
  p(r"In series, \(i_1 = \frac{2E}{6 + 2r}\)",
    r"In parallel, \(i_2 = \frac{E}{6 + \frac{r}{2}}\)",
    r"\(i_1 = i_2 \Rightarrow \frac{2E}{6 + 2r} = \frac{E}{6 + \frac{r}{2}}\)",
    r"\(12 + r = 6 + 2r\)",
    r"\(r = 6\Omega\)"))

q(39, "Mechanical Properties of Solids",
  p(r"Two wires A and B made of different materials of length 6.0 cm and 5.4 cm, respectively and area of cross sections \(3.0 \times 10^{-5}\) m\(^2\) and \(4.5 \times 10^{-5}\) m\(^2\), respectively are stretched by the same magnitude under a given load. The ratio of the Young's modulus of A to that of B is x : 3. The value of x is ____ ."),
  opts("1", "4", "2", "5"),
  ["D"],
  p(r"\(Y = \frac{F/A}{\Delta\ell/\ell} \Rightarrow Y = \frac{F\ell}{A\Delta\ell}\)",
    r"\(\frac{Y_A}{Y_B} = \frac{\ell_A}{\ell_B}\left(\frac{A_B}{A_A}\right)\)",
    r"\(= \frac{6}{5.4}\left(\frac{4.5 \times 10^{-5}}{3 \times 10^{-5}}\right) = \frac{9}{5.4} = \frac{5}{3} \Rightarrow \frac{x}{3} = \frac{5}{3}\)",
    r"\(x = 5\)"))

at(22)

q(40, "Laws of Motion",
  p(r"A block of mass 5 kg is moving on an inclined plane which makes an angle of \(30^\circ\) with the horizontal. Friction coefficient between the block and inclined plane surface is \(\frac{\sqrt{3}}{2}\). The force to be applied on the block so that the block will move down without acceleration is ____ N."),
  opts("25", "12.5", "7.5", "15"),
  ["B"],
  p(img(40, 22, (176, 300, 442, 422), "block on a 30° incline: mg sin 30° down the slope, F and μmg cos 30° up the slope"),
    r"\(mg\sin 30^\circ = F + \mu mg\cos 30^\circ\)",
    r"\(F = 5 \times 10 \times \frac{1}{2} - \frac{\sqrt{3}}{2} \times 5 \times 10 \times \frac{\sqrt{3}}{2}\)",
    r"\(F = 25 - \frac{75}{2} = 25 - 37.5\)",
    r"\(F = -12.5\) N",
    r"\(\therefore\) force will be downward on incline of magnitude 12.5 N"))

q(41, "Wave Optics",
  p(r"Given below are two statements :",
    r"<b>Statement-I :</b> A plane wave after passing through prism remains as plane wave but passing through small pin hole may become spherical wave.",
    r"<b>Statement-II :</b> The curvature of a spherical wave emerging from a slit will increase for increasing slit width.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Both Statement-I and Statement-II are false.", "Both Statement-I and Statement-II are true.",
       "Statement-I is true but Statement-II is false.", "Statement-I is false but Statement-II is true."),
  ["C"],
  p(r"Increasing the slit width 'a' decreases the diffraction angle ( \(\theta = \lambda/a\) ) and reduces the spreading of the wave. A narrower slit produces a more pronounced spherical wave (high curvature) while a wider slit leads to a flatter, less curved wave."))

q(42, "Units and Measurement",
  p(r"When both jaws of vernier callipers touch each other, zero mark of the vernier scale is right to zero mark of main scale, 4<sup>th</sup> mark on vernier scale coincides with certain mark on the main scale. While measuring the length of a cylinder, observer observes 15 divisions on main scale and 5<sup>th</sup> division of vernier scale coincides with a main scale division. Measured length of cylinder is ____ mm.",
    "(Least count of Vernier calliper = 0.1 mm )"),
  opts("15.4", "15.1", "15.5", "15.9"),
  ["B"],
  p(r"Reading = MSR + (VSR × LC) − (zero Error)",
    r"\(= 15\text{ mm} + (5 \times 0.1\text{ mm}) - (4 \times 0.1\text{ mm})\)",
    "Reading = 15.1 mm",
    r"\(\therefore \ell = 15.1\) mm"))

at(23)

q(43, "Moving Charges and Magnetism",
  p(r"The magnetic field at the centre of a current carrying circular loop of radius R is 16μ T. The magnetic field at a distance \(x = \sqrt{3}R\) on its axis from the centre is ____ μT."),
  opts(r"\(2\sqrt{2}\)", "4", "2", "8"),
  ["C"],
  p(r"\(\frac{\mu_0 I}{2R} = 16\mu\) T",
    r"\(\frac{\mu_0 IR^2}{2\left(x^2 + R^2\right)^{3/2}} = \frac{\mu_0 IR^2}{2 \times 8R^3} = 2\mu\) T"))

q(44, "Electrostatic Potential and Capacitance",
  p(r"Two point charges of 1 nC and 2 nC are placed at the two corners of equilateral triangle of side 3 cm. The work done in bringing a charge of 3 nC from infinity to the third corner of the triangle is ____ μJ.",
    r"\(\frac{1}{4\pi\epsilon_0} = 9 \times 10^{9}\) N.m\(^2\)/C\(^2\)"),
  opts("2.7", "5.4", "3.3", "27"),
  ["A"],
  p(img(44, 23, (185, 560, 435, 730), "equilateral triangle of side ℓ = 3 cm with q1 = 1 nC at the top, q2 = 2 nC at the bottom left and q3 = 3 nC brought to the bottom right"),
    r"\(W = \left(\frac{kq_1}{\ell} + \frac{kq_2}{\ell}\right)q_3\)",
    r"\(= \frac{9 \times 10^{9}}{3 \times 10^{-2}}\left(3 \times 10^{-9}\right) \times 3 \times 10^{-9}\)",
    r"\(= 27 \times 10^{-7}\) J \(= 2.7\mu\) J"))

q(45, "Laws of Motion",
  p(r"A particle of mass m falls from rest through a resistive medium having resistive force, \(F = -kv\), where v is the velocity of the particle and k is a constant. Which of the following graphs represents velocity (v) versus time(t) ?"),
  opts(img(45, 23, (215, 958, 412, 1147), "v rises in a straight line from (0,0)"),
       img(45, 23, (447, 983, 648, 1147), "v rises from (0,0) and levels off, concave down"),
       img(45, 23, (680, 983, 878, 1147), "v starts high and decays towards zero"),
       img(45, 23, (907, 968, 1105, 1147), "v rises from the origin ever more steeply, concave up")),
  ["B"],
  p(r"\(m \cdot \frac{dv}{dt} = mg - kv\)",
    r"\(\int_0^v \frac{dv}{mg - kv} = \int_0^t \frac{dt}{m}\)",
    r"\(\frac{-1}{k}\ln\left(\frac{mg - kv}{mg}\right) = \frac{t}{m}\)",
    r"\(v = \frac{mg}{k}\left(1 - e^{-kt/m}\right)\)"))

at(24)

q(46, "Oscillations",
  p(r"The displacement of a particle, executing simple harmonic motion with time period T, is expressed as \(x(t) = A\sin\omega t\), where A is the amplitude. The maximum value of potential energy of this oscillator is found at \(t = T/2\beta\). The value of \(\beta\) is ____ ."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Potential energy is maximum at extreme position. The particle starting at mean position reaches extreme position in time \(\frac{T}{4}\)."))

q(47, "Dual Nature of Radiation and Matter",
  p(r"The ratio of de Broglie wavelength of a deutron with kinetic energy E to that of an alpha particle with kinetic energy 2E, is n : 1. The value of n is ____ .",
    "(Assume mass of proton = mass of neutron) :"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\lambda = \frac{h}{mv} = \frac{h}{\sqrt{2m \cdot KE}}\)",
    r"\(\frac{\lambda_d}{\lambda_\alpha} = \sqrt{\frac{m_\alpha \cdot KE_\alpha}{m_d \cdot KE_d}} = \sqrt{\frac{4m \cdot 2E}{2m \cdot E}} = 2 : 1\)"))

q(48, "System of Particles and Rotational Motion",
  p(r"A solid sphere of radius 10 cm is rotating about an axis which is at a distance 15 cm from its centre. The radius of gyration about this axis is \(\sqrt{n}\) cm. The value of n is"),
  [],
  {"value": 265, "tolerance": 0},
  p("Let radius of gyration is k",
    r"\(\Rightarrow mk^2 = \frac{2}{5}mR^2 + md^2\)",
    r"\(k^2 = \frac{2}{5} \times 10^2 + 15^2 = 265\)",
    r"\((\sqrt{n})^2 = 265 \Rightarrow n = 265\)"))

q(49, "Ray Optics and Optical Instruments",
  p(r"A convex lens of refractive index 1.5 and focal length f = 18 cm is immersed in water. The difference in focal lengths of the given lens when it is in water and in air is \(\alpha \times f\). The value of \(\alpha\) is ____ .",
    "(refractive index of water = 4/3)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\frac{1}{f_{Air}} = \left(\frac{1.5 - 1}{1}\right)\left(\frac{1}{R_1} + \frac{1}{R_2}\right)\)",
    r"\(\frac{1}{f_{water}} = \left(\frac{1.5 - 4/3}{4/3}\right)\left(\frac{1}{R_1} + \frac{1}{R_2}\right)\)",
    r"\(\Rightarrow \frac{f_{water}}{f_{air}} = \frac{0.5}{0.5/4} = 4\)",
    r"\(\Rightarrow f_{water} - f_{air} = 3f\)"))

at(25)

q(50, "Current Electricity",
  p(r"The equivalent resistance between the points A and B in the following circuit is \(\frac{x}{5}\Omega\). The value of x is ____ .",
    img(50, 25, (505, 190, 720, 337), "A to B: top branch 6 Ω then 3 Ω, bottom branch 3 Ω then 6 Ω, with a 3 Ω resistor joining the middle points of the two branches")),
  [],
  {"value": 21, "tolerance": 0},
  p(img(50, 25, (185, 415, 575, 757), "the network drawn as a Wheatstone bridge across a 1 V cell: currents i1 through 6 Ω and i − i1 through 3 Ω from A, 2i1 − i through the middle 3 Ω"),
    r"\(6i_1 + 3(2i_1 - i) = 3(i - i_1)\)",
    r"\(\Rightarrow 15i_1 = 6i \Rightarrow i_1 = \frac{2}{5}i\) ________(1)",
    r"\(3(i - i_1) + 6i_1 = 1\)",
    r"\(3i + 3i_1 = 1\)",
    r"\(\left(3 + \frac{6}{5}\right)i = 1\)",
    r"\(\Rightarrow i = \frac{5}{21}\) A \(= \frac{1\text{ V}}{R_{eq}} \Rightarrow R_{eq} = \frac{21}{5}\Omega\)"))

paper.save()
