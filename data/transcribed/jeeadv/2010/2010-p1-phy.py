"""JEE Advanced 2010 Paper 1, Physics (Q57 - Q84 as printed), from the archived official paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(16)

q(57, "Current Electricity",
  p(r"Consider a thin square sheet of side L and thickness t, made of a material of resistivity \(\rho\). The resistance between two opposite faces, shown by the shaded areas in the figure is",
    img(57, 16, (790, 300, 1000, 450), "a thin square sheet of side L and thickness t, with two opposite faces (shaded) forming the contacts")),
  opts("directly proportional to L", "directly proportional to t", "independent of L", "independent of t"),
  ["C"], None)

q(58, "Kinetic Theory",
  p("A real gas behaves like an ideal gas if its"),
  opts("pressure and temperature are both high", "pressure and temperature are both low",
       "pressure is high and temperature is low", "pressure is low and temperature is high"),
  ["D"], None)

q(59, "Current Electricity",
  p(r"Incandescent bulbs are designed by keeping in mind that the resistance of their filament increases with the increase in temperature. If at room temperature, 100 W, 60 W and 40 W bulbs have filament resistances \(R_{100}\), \(R_{60}\) and \(R_{40}\), respectively, the relation between these resistances is"),
  opts(r"\(\frac{1}{R_{100}} = \frac{1}{R_{40}} + \frac{1}{R_{60}}\)", r"\(R_{100} = R_{40} + R_{60}\)",
       r"\(R_{100} \gt R_{60} \gt R_{40}\)", r"\(\frac{1}{R_{100}} \gt \frac{1}{R_{60}} \gt \frac{1}{R_{40}}\)"),
  ["D"], None)

at(17)

q(60, "Current Electricity",
  p(r"To verify Ohm's law, a student is provided with a test resistor \(R_T\), a high resistance \(R_1\), a small resistance \(R_2\), two identical galvanometers \(G_1\) and \(G_2\), and a variable voltage source V. The correct circuit to carry out the experiment is"),
  opts(img(60, 17, (290, 235, 590, 470), "circuit A: G1 in parallel with R2, in series with R_T; then G2 in series with R1, connected to the variable source V"),
       img(60, 17, (780, 235, 1040, 470), "circuit B: G1 in parallel with R1, in series with R_T; then G2 in series with R2, connected to the variable source V"),
       img(60, 17, (290, 480, 590, 720), "circuit C: G1 in series with R1 as a branch across R_T; then G2 in parallel with R2, connected to the variable source V"),
       img(60, 17, (770, 490, 1050, 720), "circuit D: G1 in series with R2 as a branch across R_T; then G2 in parallel with R1, connected to the variable source V")),
  ["C"], None)

q(61, "Alternating Current",
  p(r"An AC voltage source of variable angular frequency \(\omega\) and fixed amplitude \(V_0\) is connected in series with a capacitance C and an electric bulb of resistance R (inductance zero). When \(\omega\) is increased"),
  opts("the bulb glows dimmer", "the bulb glows brighter", "total impedance of the circuit is unchanged", "total impedance of the circuit increases"),
  ["B"], None)

at(18)

q(62, "Moving Charges and Magnetism",
  p(r"A thin flexible wire of length L is connected to two adjacent fixed points and carries a current I in the clockwise direction, as shown in the figure. When the system is put in a uniform magnetic field of strength B going into the plane of the paper, the wire takes the shape of a circle. The tension in the wire is",
    img(62, 18, (180, 240, 510, 375), "a flexible wire carrying current I clockwise between two adjacent fixed points, and the same wire forming a circle in a uniform magnetic field directed into the page")),
  opts(r"IBL", r"\(\frac{IBL}{\pi}\)", r"\(\frac{IBL}{2\pi}\)", r"\(\frac{IBL}{4\pi}\)"),
  ["C"], None)

q(63, "Laws of Motion",
  p(r"A block of mass m is on an inclined plane of angle \(\theta\). The coefficient of friction between the block and the plane is \(\mu\) and \(\tan\theta \gt \mu\). The block is held stationary by applying a force P parallel to the plane. The direction of force pointing up the plane is taken to be positive. As P is varied from \(P_1 = mg(\sin\theta - \mu\cos\theta)\) to \(P_2 = mg(\sin\theta + \mu\cos\theta)\), the frictional force f versus P graph will look like",
    img(63, 18, (885, 625, 1040, 725), "a block on an incline of angle theta with a force P applied up the plane")),
  opts(img(63, 18, (225, 790, 500, 990), "graph A: f falls linearly from a positive value at P1 to a negative value at P2, crossing zero in between"),
       img(63, 18, (640, 800, 870, 990), "graph B: f constant and positive between P1 and P2"),
       img(63, 18, (225, 1010, 500, 1240), "graph C: f rises linearly from a negative value at P1 to a positive value at P2, crossing zero in between"),
       img(63, 18, (640, 1040, 870, 1220), "graph D: f constant and negative between P1 and P2")),
  ["A"], None)

at(19)

q(64, "Gravitation",
  p(r"A thin uniform annular disc (see figure) of mass M has outer radius 4R and inner radius 3R. The work required to take a unit mass from point P on its axis to infinity is",
    img(64, 19, (600, 90, 880, 265), "an annular disc with outer radius 4R and inner radius 3R; point P on its axis at height 4R above the centre")),
  opts(r"\(\frac{2GM}{7R}(4\sqrt{2} - 5)\)", r"\(-\frac{2GM}{7R}(4\sqrt{2} - 5)\)", r"\(\frac{GM}{4R}\)", r"\(\frac{2GM}{5R}(\sqrt{2} - 1)\)"),
  ["A"], None)

q(65, "Electric Charges and Fields",
  p(r"A few electric field lines for a system of two charges \(Q_1\) and \(Q_2\) fixed at two different points on the x-axis are shown in the figure. These lines suggest that",
    img(65, 19, (850, 720, 1110, 880), "electric field lines between charges Q1 (left) and Q2 (right) on the x-axis; more lines leave Q1 and several lines spread outwards on the far sides of both charges")),
  opts(r"\(|Q_1| \gt |Q_2|\)", r"\(|Q_1| \lt |Q_2|\)",
       r"at a finite distance to the left of \(Q_1\) the electric field is zero",
       r"at a finite distance to the right of \(Q_2\) the electric field is zero"),
  ["A", "D"], None, multi=True)

q(66, "Units and Measurement",
  p(r"A student uses a simple pendulum of exactly 1 m length to determine g, the acceleration due to gravity. He uses a stop watch with the least count of 1 sec for this and records 40 seconds for 20 oscillations. For this observation, which of the following statement(s) is (are) true ?"),
  opts(r"Error \(\Delta T\) in measuring T, the time period, is 0.05 seconds",
       r"Error \(\Delta T\) in measuring T, the time period, is 1 second",
       "Percentage error in the determination of g is 5%",
       "Percentage error in the determination of g is 2.5%"),
  ["A", "C"], None, multi=True)

at(20)

q(67, "System of Particles and Rotational Motion",
  p(r"A point mass of 1 kg collides elastically with a stationary point mass of 5 kg. After their collision, the 1 kg mass reverses its direction and moves with a speed of 2 ms<sup>&minus;1</sup>. Which of the following statement(s) is (are) correct for the system of these two masses ?"),
  opts(r"Total momentum of the system is 3 kg ms<sup>&minus;1</sup>",
       r"Momentum of 5 kg mass after collision is 4 kg ms<sup>&minus;1</sup>",
       "Kinetic energy of the centre of mass is 0.75 J",
       "Total kinetic energy of the system is 4 J"),
  ["A", "C"], None, multi=True)

q(68, "Ray Optics and Optical Instruments",
  p(r"A ray OP of monochromatic light is incident on the face AB of prism ABCD near vertex B at an incident angle of \(60^\circ\) (see figure). If the refractive index of the material of the prism is \(\sqrt{3}\), which of the following is (are) correct ?",
    img(68, 20, (870, 480, 1130, 770), "prism ABCD with angle B = 60 degrees, C = 135 degrees, D = 75 degrees and A = 90 degrees; ray OP strikes face AB near B")),
  opts("The ray gets totally internally reflected at face CD", "The ray comes out through face AD",
       r"The angle between the incident ray and the emergent ray is \(90^\circ\)",
       r"The angle between the incident ray and the emergent ray is \(120^\circ\)"),
  ["A", "B", "C"], None, multi=True)

q(69, "Thermodynamics",
  p(r"One mole of an ideal gas in initial state A undergoes a cyclic process ABCA, as shown in the figure. Its pressure at A is \(P_0\). Choose the correct option(s) from the following",
    img(69, 20, (820, 1020, 1170, 1260, ), "V-T diagram of the cycle ABCA: A at (T0, V0), B at (T0, 4V0), C at V0 at a lower temperature; AB is vertical, BC a straight line towards the origin, CA horizontal")),
  opts("Internal energies at A and B are the same", r"Work done by the gas in process AB is \(P_0V_0 \ln 4\)",
       r"Pressure at C is \(\frac{P_0}{4}\)", r"Temperature at C is \(\frac{T_0}{4}\)"),
  ["A", "B", "C", "D"], None, multi=True)

at(21)

def para1(no):
    return (r"Paragraph for Questions 70 to 72",
             r"When a particle of mass m moves on the x-axis in a potential of the form \(V(x) = kx^2\), it performs simple harmonic motion. The corresponding time period is proportional to \(\sqrt{\frac{m}{k}}\), as can be seen easily using dimensional analysis. However, the motion of a particle can be periodic even when its potential energy increases on both sides of x = 0 in a way different from \(kx^2\) and its total energy is such that the particle does not escape to infinity. Consider a particle of mass m moving on the x-axis. Its potential energy is \(V(x) = \alpha x^4\) (\(\alpha \gt 0\)) for \(|x|\) near the origin and becomes a constant equal to \(V_0\) for \(|x| \ge X_0\) (see figure).",
             img(no, 21, (790, 310, 1100, 500), "graph of V(x) against x: V is zero at the origin, rises on both sides and levels off at the constant value V0 for |x| greater than X0"))


q(70, "Oscillations",
  p(*para1(70), r"If the total energy of the particle is E, it will perform periodic motion only if"),
  opts(r"\(E \lt 0\)", r"\(E \gt 0\)", r"\(V_0 \gt E \gt 0\)", r"\(E \gt V_0\)"),
  ["B", "C"], None,
  note="The official key accepts B, or C, or both (option C implies option B).")

q(71, "Oscillations",
  p(*para1(71), r"For periodic motion of small amplitude A, the time period T of this particle is proportional to"),
  opts(r"\(A\sqrt{\frac{m}{\alpha}}\)", r"\(\frac{1}{A}\sqrt{\frac{m}{\alpha}}\)", r"\(A\sqrt{\frac{\alpha}{m}}\)", r"\(\frac{1}{A}\sqrt{\frac{\alpha}{m}}\)"),
  ["B"], None)

q(72, "Oscillations",
  p(*para1(72), r"The acceleration of this particle for \(|x| \gt X_0\) is"),
  opts(r"proportional to \(V_0\)", r"proportional to \(\frac{V_0}{mX_0}\)", r"proportional to \(\sqrt{\frac{V_0}{mX_0}}\)", "zero"),
  ["D"], None)

at(22)


def para2(no):
    return (r"Paragraph for Questions 73 to 74",
             r"Electrical resistance of certain materials, known as superconductors, changes abruptly from a nonzero value to zero as their temperature is lowered below a critical temperature \(T_c(0)\). An interesting property of superconductors is that their critical temperature becomes smaller than \(T_c(0)\) if they are placed in a magnetic field, i.e., the critical temperature \(T_c(B)\) is a function of the magnetic field strength B. The dependence of \(T_c(B)\) on B is shown in the figure.",
             img(no, 22, (790, 255, 1100, 440), "graph of Tc(B) against B: Tc starts at Tc(0) for B = 0 and decreases with increasing B, reaching zero at a finite B"))


q(73, "Current Electricity",
  p(*para2(73), r"In the graphs below, the resistance R of a superconductor is shown as a function of its temperature T for two different magnetic fields \(B_1\) (solid line) and \(B_2\) (dashed line). If \(B_2\) is larger than \(B_1\), which of the following graphs shows the correct variation of R with T in these fields ?"),
  opts(img(73, 22, (260, 680, 540, 860), "graph A: R drops to zero at a lower temperature for B2 (dashed) than for B1 (solid)"),
       img(73, 22, (790, 680, 1020, 860), "graph B: dashed B2 curve above the solid B1 curve, both dropping to zero at the same temperature"),
       img(73, 22, (260, 880, 540, 1060), "graph C: R drops to zero at a lower temperature for B1 (solid) than for B2 (dashed)"),
       img(73, 22, (790, 880, 1020, 1060), "graph D: solid B1 curve above the dashed B2 curve, both dropping to zero at the same temperature")),
  ["A"], None)

q(74, "Current Electricity",
  p(*para2(74), r"A superconductor has \(T_c(0) = 100\) K. When a magnetic field of 7.5 Tesla is applied, its \(T_c\) decreases to 75 K. For this material one can definitely say that when"),
  opts(r"B = 5 Tesla, \(T_c(B) = 80\) K", r"B = 5 Tesla, \(75\ \mathrm{K} \lt T_c(B) \lt 100\ \mathrm{K}\)",
       r"B = 10 Tesla, \(75\ \mathrm{K} \lt T_c(B) \lt 100\ \mathrm{K}\)", r"B = 10 Tesla, \(T_c(B) = 70\) K"),
  ["B"], None)

at(23)

q(75, "Ray Optics and Optical Instruments",
  p(r"The focal length of a thin biconvex lens is 20 cm. When an object is moved from a distance of 25 cm in front of it to 50 cm, the magnification of its image changes from \(m_{25}\) to \(m_{50}\). The ratio \(\frac{m_{25}}{m_{50}}\) is"),
  [], {"value": 6, "tolerance": 0}, None)

q(76, "Dual Nature of Radiation and Matter",
  p(r"An \(\alpha\)-particle and a proton are accelerated from rest by a potential difference of 100 V. After this, their de Broglie wavelengths are \(\lambda_\alpha\) and \(\lambda_p\) respectively. The ratio \(\frac{\lambda_p}{\lambda_\alpha}\), to the nearest integer, is"),
  [], {"value": 3, "tolerance": 0}, None)

q(77, "Current Electricity",
  p(r"When two identical batteries of internal resistance \(1\ \Omega\) each are connected in series across a resistor R, the rate of heat produced in R is \(J_1\). When the same batteries are connected in parallel across R, the rate is \(J_2\). If \(J_1 = 2.25\,J_2\) then the value of R in \(\Omega\) is"),
  [], {"value": 4, "tolerance": 0}, None)

q(78, "Thermal Properties of Matter",
  p(r"Two spherical bodies A (radius 6 cm) and B (radius 18 cm) are at temperatures \(T_1\) and \(T_2\), respectively. The maximum intensity in the emission spectrum of A is at 500 nm and in that of B is at 1500 nm. Considering them to be black bodies, what will be the ratio of the rate of total energy radiated by A to that of B ?"),
  [], {"value": 9, "tolerance": 0}, None)

q(79, "Waves",
  p(r"When two progressive waves \(y_1 = 4\sin(2x - 6t)\) and \(y_2 = 3\sin\left(2x - 6t - \frac{\pi}{2}\right)\) are superimposed, the amplitude of the resultant wave is"),
  [], {"value": 5, "tolerance": 0}, None)

at(24)

q(80, "Mechanical Properties of Solids",
  p(r"A 0.1 kg mass is suspended from a wire of negligible mass. The length of the wire is 1 m and its cross-sectional area is \(4.9\times10^{-7}\ \mathrm{m^2}\). If the mass is pulled a little in the vertically downward direction and released, it performs simple harmonic motion of angular frequency \(140\ \mathrm{rad\,s^{-1}}\). If the Young's modulus of the material of the wire is \(n\times10^{9}\ \mathrm{N\,m^{-2}}\), the value of n is"),
  [], {"value": 4, "tolerance": 0}, None)

q(81, "System of Particles and Rotational Motion",
  p(r"A binary star consists of two stars A (mass \(2.2M_s\)) and B (mass \(11M_s\)), where \(M_s\) is the mass of the sun. They are separated by distance d and are rotating about their centre of mass, which is stationary. The ratio of the total angular momentum of the binary star to the angular momentum of star B about the centre of mass is"),
  [], {"value": 6, "tolerance": 0}, None)

q(82, "Gravitation",
  p(r"Gravitational acceleration on the surface of a planet is \(\frac{\sqrt{6}}{11}g\), where g is the gravitational acceleration on the surface of the earth. The average mass density of the planet is \(\frac{2}{3}\) times that of the earth. If the escape speed on the surface of the earth is taken to be 11 km s<sup>&minus;1</sup>, the escape speed on the surface of the planet in km s<sup>&minus;1</sup> will be"),
  [], {"value": 3, "tolerance": 0}, None)

q(83, "Thermal Properties of Matter",
  p(r"A piece of ice (heat capacity = \(2100\ \mathrm{J\,kg^{-1}\,{}^\circ C^{-1}}\) and latent heat = \(3.36\times10^{5}\ \mathrm{J\,kg^{-1}}\)) of mass m grams is at \(-5^\circ\)C at atmospheric pressure. It is given 420 J of heat so that the ice starts melting. Finally when the ice-water mixture is in equilibrium, it is found that 1 gm of ice has melted. Assuming there is no other heat exchange in the process, the value of m is"),
  [], {"value": 8, "tolerance": 0}, None)

q(84, "Waves",
  p(r"A stationary source is emitting sound at a fixed frequency \(f_0\), which is reflected by two cars approaching the source. The difference between the frequencies of sound reflected from the cars is 1.2% of \(f_0\). What is the difference in the speeds of the cars (in km per hour) to the nearest integer ? The cars are moving at constant speeds much smaller than the speed of sound which is 330 m s<sup>&minus;1</sup>."),
  [], {"value": 7, "tolerance": 0}, None)

paper.save()
