"""16 Mar 2021 Shift 1, Physics (Q1-Q20 single choice, Q21-Q30 numerical), from Resonance's questions-and-solutions PDF.

The PDF numbers the ten numerical questions 1-10 again, so they are numbered 21-30 here."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-16-s1-phy")
q, at = paper.q, paper.at


def img(no, page, box, alt):
    return paper.img(no, page, box, alt, level=215)


at(2)

q(1, "Gravitation",
  p(r"The maximum and minimum distances of comet from the Sun are \(1.6 \times 10^{12}\) m and \(8.0 \times 10^{10}\) m respectively. If the speed of the comet at the nearest point is \(6 \times 10^4\ \mathrm{ms^{-1}}\), the speed at the farthest point is :"),
  opts(r"\(3.0 \times 10^3\) m/s", r"\(4.5 \times 10^3\) m/s", r"\(1.5 \times 10^3\) m/s", r"\(6.0 \times 10^3\) m/s"),
  ["A"],
  p(img(1, 2, (190, 460, 740, 695), "an elliptical orbit with the Sun near the left end of the major axis; d_min is the distance from the nearest point (left) to the Sun, d_max the distance from the Sun to the farthest point (right), and V_max = 6 x 10^4 is marked as the velocity at the nearest point"),
    r"\(L = mv_1r_1 = mv_2r_2\)",
    r"\(V_2 = \frac{v_1r_1}{r_2} = V_1 \times \frac{8 \times 10^{10}}{160 \times 10^{10}} = \frac{6 \times 10^4}{20} = 3000\) m/s."))

q(2, "Electromagnetic Induction",
  p("A conducting bar of length L is free to slide on two parallel conducting rails as shown in the figure",
    img(2, 2, (305, 897, 735, 1075), "two horizontal parallel rails joined by a resistor R1 on the left and a resistor R2 on the right, with a vertical conducting bar between them; the velocity v points to the left, and the magnetic field B is shown by crosses (into the page)"),
    r"Two resistors \(R_1\) and \(R_2\) are connected across the ends of the rails, there is a uniform magnetic field \(\vec{B}\) pointing into the page. An external agent pulls the bar to the left at a constant speed v.",
    r"The correct statement about the directions of induced currents \(I_1\) and \(I_2\) flowing through \(R_1\) and \(R_2\) respectively is :"),
  opts(r"Both \(I_1\) and \(I_2\) are in anticlockwise direction",
       r"Both \(I_1\) and \(I_2\) are in clockwise direction",
       r"\(I_1\) is in clockwise direction and \(I_2\) is in anticlockwise direction",
       r"\(I_1\) is in anticlockwise direction and \(I_2\) is in clockwise direction"),
  ["C"],
  p("The effective circuit of it is",
    img(2, 3, (455, 170, 825, 345), "the equivalent circuit: a rectangle ABCD with R1 on the left side (between A and B), R2 on the right side (between C and D) and a battery in the middle branch with its negative terminal towards the top and positive towards the bottom; arrows on R1 and R2 point upwards")))

at(3)

q(3, "Electromagnetic Waves",
  p("A 25 m long, antenna is mounted on an antenna tower. The height of the antenna tower is 75 m. The wavelength (in meter) of the signal transmitted by the antenna would be :"),
  opts("300", "400", "100", "200"),
  ["C"],
  p(r"height of antenna \(= \frac{\lambda}{4}\)",
    r"\(25 = \frac{\lambda}{4}\)",
    r"\(\lambda = 100\) m"))

q(4, "Experimental Skills",
  p(r"One main scale division of a vernier callipers is 'a' cm and \(n^{th}\) division of the vernier scale coincide with \((n-1)^{th}\) division of the main scale. The least count of the callipers is mm is :"),
  opts(r"\(\frac{10na}{(n-1)}\)", r"\(\left(\frac{n-1}{10n}\right)a\)", r"\(\frac{10a}{(n-1)}\)", r"\(\frac{10\,a}{n}\)"),
  ["D"],
  p(r"n VSD = (n \(-\) 1) MSD",
    r"1 VSD \(= \frac{(n-1)}{n}\) MSD",
    "least count = 1 MSD − 1VSD",
    r"\(= a - \frac{(n-1)}{n}a\)",
    r"\(= a\left[\frac{n-n+1}{n}\right] = a/n\) cm \(= 10\,\frac{a}{n}\) mm"))

q(5, "Electromagnetic Waves",
  p("For an electromagnetic wave travelling in free space, the relation between average energy densities due to electric (U<sub>e</sub>) and magnetic (U<sub>m</sub>) fields is :"),
  opts(r"\(U_e \lt U_m\)", r"\(U_e \gt U_m\)", r"\(U_e = U_m\)", r"\(U_e \neq U_m\)"),
  ["C"],
  p(r"\(\mu_E = \frac{1}{2}\varepsilon_0E^2\)",
    r"\(\mu_B = \frac{B^2}{2\mu_0}\)",
    "we know",
    r"\(E = cB\)",
    r"\(E = \frac{1}{\sqrt{\mu_0\varepsilon_0}}B\)",
    r"\(\mu_E = \frac{1}{2}\varepsilon_0 \times \frac{1}{\mu_0\varepsilon_0}B^2 = \frac{B^2}{2\mu_0} = \mu_B\)"))

at(4)

q(6, "Motion in a Straight Line",
  p("The velocity displacement graph describing the motion of a bicycle is shown in the figure.",
    img(6, 4, (440, 548, 750, 775), "velocity v (m/s) against displacement x (m): a straight line rising from v = 10 at x = 0 to v = 50 at x = 200 (dashed guide lines), then constant at v = 50 up to x = 400"),
    "The acceleration–displacement graph of the bicycle's motion is best described by :"),
  opts(img(6, 4, (200, 835, 472, 1030), "option 1: a (m/s^2) against x (m); a curve rising with increasing slope from 2 at x = 0 to 18 at x = 200, then constant at 18 up to x = 400"),
       img(6, 4, (630, 825, 915, 1035), "option 2: a (m/s^2) against x (m); a straight line rising from 2 at x = 0 to 18 at x = 200, then zero (on the axis) from 200 to 400"),
       img(6, 4, (200, 1040, 490, 1245), "option 3: a (m/s^2) against x (m); a straight line rising from 2 at x = 0 to 18 at x = 200, then constant at 18 up to x = 400"),
       img(6, 4, (630, 1045, 915, 1245), "option 4: a (m s^-1) against x (m); a curve rising with increasing slope from 2 at x = 0 to 18 at x = 200, then zero (on the axis) from 200 to 400")),
  ["B"],
  p(r"\(a = v\frac{dv}{dx}\)",
    "from 0 to 200",
    r"\(a = v\frac{dv}{dx}\) ( \(\frac{dv}{dx}\) = constant, \(v \propto x\))",
    r"\(a \propto v\)",
    "From 200 to 400",
    r"\(\frac{dv}{dx} = 0\)",
    r"so \(a = 0\)"))

at(5)

q(7, "Motion in a Plane",
  p("A block of 200 g mass moves with a uniform speed in a horizontal circular groove, with vertical side walls of radius 20 cm. If the block takes 40 s to complete one round, the normal force by the side walls of the groove is :"),
  opts(r"\(6.28 \times 10^{-3}\) N", "0.0314 N", r"\(9.859 \times 10^{-2}\) N", r"\(9.859 \times 10^{-4}\) N"),
  ["D"],
  p(r"\(N = f_c\)",
    r"\(\Rightarrow m r\omega^2\)",
    r"\(\Rightarrow 0.2 \times 0.2 \times (\pi/20)^2\)",
    r"\(\Rightarrow 4 \times 10^{-2} \times \frac{\pi^2}{400} \quad \Rightarrow \quad 9.859 \times 10^{-4}\) N"))

q(8, "Alternating Current",
  p("An RC circuit as shown in the figure is driven by a AC source generating a square wave. The output wave pattern monitored by CRO would look close to :",
    img(8, 5, (450, 875, 740, 1025), "a square-wave AC source in series with a resistor R, with a capacitor C and a CRO connected in parallel across the source terminals")),
  opts(img(8, 5, (200, 1040, 520, 1135), "option 1: a sawtooth wave of four straight rising ramps, each dropping vertically back down"),
       img(8, 5, (630, 1038, 1000, 1125), "option 2: a continuous wave of repeated curved arcs, each rising and then falling in curved (exponential) segments joined end to end"),
       img(8, 5, (200, 1135, 520, 1225), "option 3: four curved rising arcs (concave downward), each followed by a vertical dashed drop"),
       img(8, 5, (630, 1135, 930, 1228), "option 4: four curved rising arcs (concave upward), each followed by a vertical dashed drop")),
  ["B"],
  p(r"For charging \(Q_1 = CV_{max}(1 - e^{-t/RC})\)",
    r"For charging \(V_1 = V_{max}(1 - e^{-t/RC})\)",
    r"For Discharging \(Q_2 = Q_{max}(e^{-t/RC}) + CV(1 - e^{-t/RC})\)",
    "Charging and Discharging happens alternatively so correct Answer is two."))

at(6)

q(9, "Thermodynamics",
  p("In thermodynamics, heat and work are :"),
  opts("Extensive thermodynamic state variables", "Point functions", "Path functions", "Intensive thermodynamic state variables"),
  ["C"],
  None)

q(10, "Mechanical Properties of Fluids",
  p(r"The pressure acting on a submarine is \(3 \times 10^5\) Pa at a certain depth. If the depth is doubled, the percentage increase in the pressure acting on the submarine would be :",
    r"(Assume that atmospheric pressure is \(1 \times 10^5\) Pa density of water is \(10^3\ \mathrm{kg\,m^{-3}}\), g = 10 ms<sup>&minus;2</sup>)"),
  opts(r"\(\frac{200}{3}\)%", r"\(\frac{5}{200}\)%", r"\(\frac{3}{200}\)%", r"\(\frac{200}{5}\)%"),
  ["A"],
  p("Pressure at initial Position",
    r"\(P_i = 3 \times 10^5\) Pa",
    r"\(P_0 + \rho gh = 3 \times 10^5\) Pa",
    r"\(\rho gh = 2 \times 10^5\) Pa",
    "Pressure at final Position",
    r"\(P_f = P_0 + \rho g(2h)\)",
    r"\(= 10^5\) Pa \(+ 4 \times 10^5\) Pa \(= 5 \times 10^5\) Pa",
    r"% increase in pressure \(= \frac{2 \times 10^5}{3 \times 10^5} \times 100 = \frac{200}{3}\)%"))

q(11, "Oscillations",
  p(r"Time period of a simple pendulum is T inside a lift when the lift is stationary. If the lift moves upwards with an acceleration g/2, the time period of pendulum will be :"),
  opts(r"\(\sqrt{3}\,T\)", r"\(\sqrt{\frac{3}{2}}\,T\)", r"\(\frac{T}{\sqrt{3}}\)", r"\(\sqrt{\frac{2}{3}}\,T\)"),
  ["D"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\)",
    r"\(T' = 2\pi\sqrt{\frac{\ell}{g_{eff}}} = 2\pi\sqrt{\frac{\ell}{g + \frac{g}{2}}} = 2\pi\sqrt{\frac{2}{3}\frac{\ell}{g}}\)",
    r"\(T' = \sqrt{\frac{2}{3}}\,T\)"))

at(7)

q(12, "Ray Optics and Optical Instruments",
  p("The angle of deviation through a prism is minimum when :",
    img(12, 7, (470, 150, 720, 285), "a triangular prism with a ray entering the left face, refracted inside and leaving the right face; the incident and emergent rays are extended (dashed) to show the angle of deviation δ between them"),
    "(A) Incident ray and emergent ray are symmetric to the prims",
    "(B) The refracted ray inside the prism becomes parallel to its base",
    "(C) Angle of incidence is equal to that of the angle of emergence",
    "(D) When angle of emergence is double the angle of incidence",
    "Choose the correct answer from the options given below :"),
  opts("Only statements (A) and (B) are true", "Statements (B) and (C) are true", "Statements (A), (B) and (C) are true", "Only statement (D) is true"),
  ["C"],
  None)

q(13, "Kinetic Theory",
  p("The volume V of an enclosure contains a mixture of three gases, 16 g of oxygen, 28 g of nitrogen and 44 g of carbon dioxide at absolute temperature T. Consider R as universal gas constant. The pressure the mixture of gases is :"),
  opts(r"\(\frac{3RT}{V}\)", r"\(\frac{4RT}{V}\)", r"\(\frac{88RT}{V}\)", r"\(\frac{5}{2}\frac{RT}{V}\)"),
  ["D"],
  p(r"\(PV = (n_1 + n_2 + n_3)RT\)",
    r"\(P \times V = \left[\frac{16}{32} + \frac{28}{28} + \frac{44}{44}\right]RT\)",
    r"\(PV = \left[\frac{1}{2} + 1 + 1\right]RT\)",
    r"\(P = \frac{5}{2}\frac{RT}{V}\)"))

q(14, "Dual Nature of Radiation and Matter",
  p("The stopping potential in the context of photoelectric effect depends on the following property of incident electromagnetic radiation :"),
  opts("Intensity", "Frequency", "Amplitude", "Phase"),
  ["B"],
  None)

at(8)

q(15, "Laws of Motion",
  p(r"A block of mass m slides along a floor while a force of magnitude F is applied to it at an angle \(\theta\) as shown in figure. The coefficient of kinetic friction is \(\mu_k\). Then, the block's acceleration 'a' is given by : (g is acceleration due to gravity)",
    img(15, 8, (505, 195, 690, 350), "a block on a floor with a force F pulling up and to the right at an angle θ above the horizontal (dashed line)")),
  opts(r"\(\frac{F}{m}\cos\theta - \mu_K\left(g + \frac{F}{m}\sin\theta\right)\)",
       r"\(\frac{F}{m}\cos\theta - \mu_K\left(g - \frac{F}{m}\sin\theta\right)\)",
       r"\(-\frac{F}{m}\cos\theta - \mu_K\left(g - \frac{F}{m}\sin\theta\right)\)",
       r"\(\frac{F}{m}\cos\theta + \mu_K\left(g - \frac{F}{m}\sin\theta\right)\)"),
  ["B"],
  p(img(15, 8, (170, 525, 545, 700), "free-body diagram of the block: F sinθ and the normal force N upwards, mg downwards, F cosθ to the right and friction μ_k N to the left"),
    r"\(N + F\sin\theta = mg\)",
    r"\(a = \frac{F\cos\theta - \mu_k N}{m} = \frac{F\cos\theta - \mu_k(mg - F\sin\theta)}{m} = \frac{F(\cos\theta + \mu_k\sin\theta) - \mu_k mg}{m}\)"))

q(16, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave of frequency 500 MHz is travelling in vacuum along y–direction. At a particular point in space and time \(\vec{B} = 8.0 \times 10^{-8}\,\hat{z}\) T. The value of electric field at this point is : (speed of light = \(3 \times 10^8\ \mathrm{ms^{-1}}\))",
    r"\(\hat{x}, \hat{y}, \hat{z}\) are unit vectors along x, y and z directions."),
  opts(r"\(-2.6\,\hat{y}\) V/m", r"\(24\,\hat{x}\) V/m", r"\(-24\,\hat{x}\) V/m", r"\(26\,\hat{x}\) V/m"),
  ["C"],
  p(r"\(\vec{E} = \vec{B} \times \vec{v}\)",
    r"\(= (8 \times 10^{-8})\hat{k} \times (3 \times 10^8)\hat{j} = -24\hat{i}\)"))

q(17, "Magnetism and Matter",
  p(r"A bar magnet of length 14 cm is placed in the magnetic meridian with its north pole pointing towards the geographic north pole. A neutral point is obtained at a distance of 18 cm from the center of the magnet. If \(B_H = 0.4\) G, the magnetic moment of the magnet is (1G = \(10^{-4}\) T)"),
  opts(r"\(2.880 \times 10^3\) J T<sup>&minus;1</sup>", r"28.80 JT<sup>&minus;1</sup>", r"2.880 JT<sup>&minus;1</sup>", r"\(2.880 \times 10^2\) JT<sup>&minus;1</sup>"),
  ["C"],
  p(r"\(\frac{2\mu_0}{4\pi}\frac{m}{r^2} \times \frac{7}{r} = 0.4 \times 10^{-4}\)",
    r"\(\Rightarrow 2 \times 10^{-7} \times \frac{m \times 7}{(7^2 + 18^2)^{3/2}} \times 10^4 = 0.4 \times 10^{-4}\)",
    r"\(m = \frac{4 \times 10^{-2} \times (373)^{3/2}}{14} \Rightarrow M = m \times 14\) cm \(= m \times \frac{14}{100} = 2.88\) J/T"))

at(9)

q(18, "Current Electricity",
  p(r"A conducting wire of length '\(\ell\)', area of cross–section A and electric resistivity \(\rho\) is connected between the terminals of a battery. A potential difference V is developed between its ends, causing an electric current. If the length of the wire of the same material is doubled and the area of cross–section is halved, the resultant current would be :"),
  opts(r"\(4\frac{VA}{\rho\ell}\)", r"\(\frac{3}{4}\frac{VA}{\rho\ell}\)", r"\(\frac{1}{4}\frac{VA}{\rho\ell}\)", r"\(\frac{1}{4}\frac{\rho\ell}{VA}\)"),
  ["C"],
  p(r"\(R = \frac{\rho\ell}{A}\)",
    r"\(R' = \frac{\rho(2\ell)}{A/2} = 4\frac{\rho\ell}{A}\ ;\ I = \frac{V}{R'} = \frac{V}{4\frac{\rho\ell}{A}} = \frac{VA}{4\rho\ell}\ ;\ I = \frac{VA}{4\rho\ell}\)"))

q(19, "System of Particles and Rotational Motion",
  p(r"Four equal masses, m each are placed at the corners of a square of length (l) as shown in the figure. The moment of inertia of the system about an axis passing through A and parallel to DB would be :",
    img(19, 9, (455, 590, 735, 830), "a square ABCD of side l with A at bottom left, B bottom right, C top right, D top left, a mass m at each corner and the diagonals drawn as dashed lines")),
  opts(r"\(\sqrt{3}\,m\ell^2\)", r"\(3\,m\ell^2\)", r"\(m\ell^2\)", r"\(2\,m\ell^2\)"),
  ["B"],
  p(r"\(I = I_1 + I_2 + I_3 + I_4\)",
    r"\(= 0 + m\left(\frac{\ell}{\sqrt{2}}\right)^2 + m\left(\frac{\ell}{\sqrt{2}}\right)^2 + m\left(\sqrt{2}\ell\right)^2\)",
    r"\(I = 3\,m\ell^2\)"))

q(20, "Electrostatic Potential and Capacitance",
  p(r"For changing the capacitance of a given parallel plate capacitor, a dielectric material of dielectric constant K is used, which has the same area as the plates of the capacitor. The thickness of the dielectric slab is \(\frac{3}{4}d\), where 'd' is the separation between the plates of parallel plate capacitor. The new capacitance (C') in terms of original capacitance (\(C_0\)) is given by the following relation :"),
  opts(r"\(C' = \frac{4+K}{3}C_0\)", r"\(C' = \frac{4K}{K+3}C_0\)", r"\(\frac{4}{3+K}C_0\)", r"\(\frac{3+K}{4K}C_0\)"),
  ["B"],
  p(img(20, 10, (170, 150, 430, 380), "a parallel plate capacitor split into two capacitors in series: C1 is an air gap of width d/4 and C2 is the dielectric slab of width 3d/4 with constant K"),
    r"\(C_1 = \frac{A\varepsilon_0}{d/4} = \frac{4A\varepsilon_0}{d}\)",
    r"\(C_2 = \frac{KA\varepsilon_0}{3d/4} = \frac{4KA\varepsilon_0}{3d}\)",
    r"\(C = \frac{C_1C_2}{C_1 + C_2} = \frac{\frac{4A\varepsilon_0}{d} \times \frac{4KA\varepsilon_0}{3d}}{\frac{4A\varepsilon_0}{d} + \frac{4KA\varepsilon_0}{3d}} = \frac{\frac{4KA\varepsilon_0}{3d}}{1 + \frac{K}{3}}\)",
    r"\(C = \frac{4KA\varepsilon_0}{(3+K)d} \Rightarrow C = \frac{4K}{(3+K)}C_0\)"))

at(10)

q(21, "System of Particles and Rotational Motion",
  p(r"A ball of mass 10 kg, moving with a velocity \(10\sqrt{3}\ \mathrm{ms^{-1}}\) along X–axis, hits another ball of mass 20 kg which is at rest. After collision, the first ball comes to rest and the second one disintegrates into two equal pieces. One of the pieces starts moving along Y–axis at a speed of 10 m/s. The second piece starts moving at a speed of 20 m/s at an angle \(\theta\) (degree) with respect to the X–aixs.",
    "The configuration of pieces after collision is shown in the figure.",
    "The value of θ to the nearest integer is ................",
    img(21, 10, (430, 1018, 762, 1340), "After Collision: X and Y axes; one piece is on the positive Y axis, and the other lies below the X axis to the right of the origin, at an angle θ below the positive X axis")),
  [],
  {"value": 30, "tolerance": 0},
  p("From conservation of momentum along x axis :",
    r"\(\vec{P}_i = \vec{P}_f\)",
    r"\(10 \times 10\sqrt{3} = 200\cos\theta\)",
    r"\(\cos\theta = \frac{\sqrt{3}}{2}\)",
    r"\(\theta = 30^\circ\)"),
  note="The PDF numbers this question 1 of its numerical section (Q1 to Q10 there); numbered 21 here because the single-choice section already uses 1 to 20.")

at(11)

q(22, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the logic circuit shown in the figure, if input A and B are 0 to 1 respectively, the output at Y would be 'x'. The value of x is ..........",
    img(22, 11, (316, 450, 922, 640), "a logic circuit with inputs A and B: A feeds an OR gate directly and through a NOT gate; B feeds a NOT gate and a NAND gate; the OR gate and NAND gate outputs go to an AND gate whose output is Y")),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(Y = \overline{(A+B)}\cdot\left(\overline{\overline{A}\cdot\overline{B}}\right)\)",
    r"\(= \left(\overline{A}\cdot\overline{B}\right)\cdot\left(\overline{\overline{A}\cdot\overline{B}}\right)\) (Let \(C = \overline{A}\cdot\overline{B}\))",
    r"\(= C\cdot\overline{C} = 0\)"),
  note="The PDF numbers this question 2 of its numerical section; numbered 22 here.")

q(23, "System of Particles and Rotational Motion",
  p(r"Consider a 20 kg uniform circular disk of radius 0.2 m. It is pin supported at its center and is at rest initially. The disk is acted upon by a constant force F = 20 N through a mass less string wrapped around its periphery as shown in the figure.",
    img(23, 11, (475, 985, 715, 1245), "a circular disk pinned at its centre C with a string wrapped around its rim, hanging vertically down from the right side of the disk and pulled by a force F = 20 N"),
    r"Suppose the disk makes n number of revolutions to attain an angular speed of 50 rad \(\mathrm{s^{-1}}\), The value of n, to the nearest integer, is .....",
    "[Given : In one complete revolution, the disk rotates by 6.28 rad]"),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(\tau = I\alpha\)",
    r"\(\alpha = \frac{\tau}{I} = \frac{F \times R}{\frac{MR^2}{2}} = \frac{2F}{MR} = \frac{2 \times 20}{20 \times 0.2} = 10\) rad/sec<sup>2</sup>",
    r"\(\Rightarrow \omega^2 = \omega_0^2 + 2\alpha\theta\)",
    r"\(\Rightarrow (50)^2 = 2 \times 10 \times \theta\)",
    r"\(\Rightarrow \frac{2500}{20} \Rightarrow \theta\)",
    r"\(\Rightarrow \theta = 125\) rad",
    r"So number of revolution \(= \frac{\theta}{2\pi} \approx 20\)"),
  note="The PDF numbers this question 3 of its numerical section; numbered 23 here.")

at(12)

q(24, "Alternating Current",
  p(r"A sinusoidal voltage of peak value 250 V is applied to a series LCR circuit, in which R = 8Ω, L = 24 mH and C = 60 \(\mu\)F, The value of power dissipated at resonant condition is 'x' kW. The value of x to the nearest integer is ............"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(P = \frac{V^2}{2R} \Rightarrow \frac{250 \times 250}{2 \times 8} = 3906\)",
    r"\(\Rightarrow\) 4 kW"),
  note="The PDF numbers this question 4 of its numerical section; numbered 24 here.")

q(25, "Current Electricity",
  p(r"In the figure given, the electric current flowing through the 5 kΩ resistor is 'x' mA.",
    img(25, 12, (408, 862, 783, 1105), "a circuit with a 21 V, 1 kilo-ohm battery, a 5 kilo-ohm resistor in series with a parallel combination of three 3 kilo-ohm resistors, current direction arrows on the left and right sides"),
    "The value of x to the nearest integer is :......"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(i = \frac{V}{R_{eq}}\)",
    r"\(i = \frac{21}{7 \times 10^3} \Rightarrow 3\) mA",
    r"\(i = 3\) mA"),
  note="The PDF numbers this question 5 of its numerical section; numbered 25 here.")

at(13)

q(26, "Laws of Motion",
  p(r"Consider a frame that is made up of two thin massless rods AB and AC as shown in the figure. A vertical force \(\vec{P}\) of magnitude 100 N is applied at point A of the frame.",
    img(26, 13, (487, 200, 705, 525), "a frame of two rods AB and AC meeting at A and attached to a vertical wall at B and C, with a downward force P at A; the angle between AB and the wall is marked 70 degrees and the angle between AC and the wall at C is marked 145 degrees"),
    r"Suppose the force is \(\vec{P}\) resolved parallel to the arms AB and AC of the frame. The magnitude of the resolved component along the arm AC is xN.",
    "The value of x, to the nearest integer, is .........",
    r"[Given : \(\sin(35^\circ) = 0.573\), \(\cos(35^\circ) = 0.819\)",
    r"\(\sin(110^\circ) = 0.939\), \(\cos(110^\circ) = -0.342\)]"),
  [],
  {"value": 82, "tolerance": 0},
  p("Component along AC",
    r"\(= 100\cos 35^\circ = 100 \times 0.819 = 82\) N"),
  note="The PDF numbers this question 6 of its numerical section; numbered 26 here.")

q(27, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The value of power dissipated across the zener diode (\(V_z\) = 15V) connected in the circuit as shown in the figure is x \(\times 10^{-1}\) watt.",
    img(27, 13, (428, 888, 764, 1035), "a 22 V source in series with R_S = 35 ohm, with a zener diode (V_z = 15 V) in parallel with a load R_L = 90 ohm"),
    "The value of x, to the nearest integer, is ......"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(VR_1 = 22 - 15 = 7\) v",
    r"\(iR_1 = \frac{7}{35} = \frac{1}{5}\) A",
    r"\(iR_2 = \frac{15}{90} = \frac{1}{6}\) A",
    r"Current through zener diode \(= \frac{1}{5} - \frac{1}{6} = \frac{1}{30}\) A",
    r"Power generated \(= V_zI_z = \frac{1}{30} \times 15 = 5 \times 10^{-1}\) W"),
  note="The PDF numbers this question 7 of its numerical section; numbered 27 here.")

at(14)

q(28, "Experimental Skills",
  p(r"The resistance \(R = \frac{V}{I}\), where V = (50 \(\pm\) 2) V and I = (20 \(\pm\) 0.2)A. The percentage error in R is 'x' %. The value of 'x' to the nearest integer is ........"),
  [],
  {"value": 5, "tolerance": 0},
  p("From ohm's law",
    r"\(R = \frac{V}{I}\quad R = \frac{50}{20} = 2.5\)",
    r"\(\frac{\Delta R}{R} \times 100 = \pm\left(\frac{\Delta V}{V} + \frac{\Delta I}{I}\right) \times 100\)",
    r"\(\frac{\Delta R}{R}\% = \pm\left(\frac{2}{50} + \frac{0.2}{20}\right) \times 100\)",
    r"\(\Delta R\% = 5\%\)"),
  note="The PDF numbers this question 8 of its numerical section; numbered 28 here.")

q(29, "Atoms",
  p(r"The first three spectral lines of H–atom in the Balmer series are given \(\lambda_1, \lambda_2, \lambda_3\) considering the Bohr atomic model, the wave lengths of first and third spectral lines \(\left(\frac{\lambda_1}{\lambda_3}\right)\) are related by a factor of approximately 'x' \(\times 10^{-1}\).",
    "The value of x, to the nearest integer, is ........"),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(\frac{1}{\lambda} = Rz^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"\(\frac{1}{\lambda_3} = Rz^2\left(\frac{1}{2^2} - \frac{1}{5^2}\right)\)",
    r"\(\frac{1}{\lambda_1} = Rz^2\left(\frac{1}{2^2} - \frac{1}{3^2}\right)\ ;\ \frac{\lambda_1}{\lambda_3} = \frac{\frac{21}{4 \times 25}}{\frac{5}{4 \times 9}} = \frac{21 \times 9}{25 \times 5} = 1.512 = 15.12 \times 10^{-1}\)",
    r"So \(x = 15\)"),
  note="The PDF numbers this question 9 of its numerical section; numbered 29 here.")

q(30, "Wave Optics",
  p("A fringe width of 6 mm was produced for two slits separated by 1mm apart. The screen is placed 10 m away. The wavelength of light used is 'x' nm. The value of 'x' to the nearest integer is :"),
  [],
  {"value": 600, "tolerance": 0},
  p(r"\(\beta = \frac{\lambda D}{d}\)",
    r"\(\Rightarrow 6 \times 10^{-3} = \frac{\lambda \times 10}{1 \times 10^{-3}}\)",
    r"\(\lambda = 0.6 \times 10^{-6} = 600\) nm"),
  note="The PDF numbers this question 10 of its numerical section; numbered 30 here.")

paper.save()
