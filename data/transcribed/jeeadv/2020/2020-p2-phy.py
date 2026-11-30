"""JEE Advanced 2020 Paper 2, Physics (Q1 - Q18 as printed), from Resonance's official-paper solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Ray Optics and Optical Instruments",
  p(r"A large square container with thin transparent vertical walls and filled with water (refractive index \(\frac{4}{3}\)) is kept on a horizontal table. A student holds a thin straight wire vertically inside the water 12 cm from one of its corners, as shown schematically in the figure. Looking at the wire from this corner, another student sees two images of the wire, located symmetrically on each side of the line of sight as shown. The separation (in cm) between these images is ____________.",
    img(1, 3, (285, 572, 900, 800), "a square container seen from above with a wire inside, 12 cm from the corner nearest the eye; the line of sight passes through the corner and the diagonal, and two images of the wire lie symmetrically on either side of it")),
  [], {"value": 3, "tolerance": 0},
  p(r"\(P_1O = \frac{12}{\sqrt{2}}\)",
    img(1, 3, (205, 895, 435, 1105), "the wire at P1 seen from the corner O, with its two images I1 and I2 and a right angle at P1"),
    r"\(P_1I_1 = \frac{12}{\sqrt{2} \times \frac{4}{3}} = \frac{9}{\sqrt{2}}\)",
    r"\(OI_1 = \frac{12}{\sqrt{2}} - \frac{9}{\sqrt{2}} = \frac{3}{\sqrt{2}}\); \(OI_2 = \frac{3}{\sqrt{2}}\)",
    r"\(I_1I_2 = \frac{3}{\sqrt{2}} \times \frac{1}{\sqrt{2}} \times 2 = 3\).",
    "The above solution is assumed according to the normal incidence. If we consider the actual angle of incidence, i.e., 45&deg; the answer comes to be 12."),
  status="NEEDS_REVIEW",
  note="Resonance's answer: 3 or Bonus. Its solution assumes normal incidence (giving 3) and says the true 45 degree incidence gives 12; check which answer is accepted.")

at(4)

q(2, "Mechanical Properties of Fluids",
  p(r"A train with cross-sectional area \(S_t\) is moving with speed \(v_t\) inside a long tunnel of cross-sectional area \(S_0\) (\(S_0 = 4S_t\)). Assume that almost all the air (density \(\rho\)) in front of the train flows back between its sides and the walls of the tunnel. Also, the air flow with respect to the train is steady and laminar. Take the ambient pressure and that inside the train to be \(p_0\). If the pressure in the region between the sides of the train and the tunnel walls is p, then \(p_0 - p = \frac{7}{2N}\rho v_t^2\). The value of N is ________."),
  [], {"value": 9, "tolerance": 0},
  p(img(2, 4, (170, 350, 625, 515), "a train of speed V_t moving left in a tunnel with air at pressure P_0 inside the train and air speed V flowing back between the train and the walls"),
    r"\(4S_tV_t = (3S_t)V\)",
    r"\(V = \frac{4}{3}V_t\)",
    "Apply Bernoulli's theorem",
    r"\(P_0 + \frac{1}{2}\rho V_t^2 = P + \frac{1}{2}\rho\left(\frac{4}{3}V_t\right)^2\)",
    r"\(P_0 - P = \frac{7}{18}\rho V_t^2\)",
    r"\(\Rightarrow N = 9\)."))

q(3, "Electric Charges and Fields",
  p(r"Two large circular discs separated by a distance of 0.01 m are connected to a battery via a switch as shown in the figure. Charged oil drops of density 900 kg m<sup>&minus;3</sup> are released through a tiny hole at the center of the top disc. Once some oil drops achieve terminal velocity, the switch is closed to apply a voltage of 200 V across the discs. As a result, an oil drop of radius \(8 \times 10^{-7}\) m stops moving vertically and floats between the discs. The number of electrons present in this oil drop is ________. (neglect the buoyancy force, take acceleration due to gravity = 10 ms<sup>&minus;2</sup> and charge on an electron (e) = \(1.6 \times 10^{-19}\) C)",
    img(3, 4, (350, 1060, 845, 1330), "two large horizontal discs 0.01 m apart joined to a 200 V battery through a switch, with oil drops falling through a hole in the top disc")),
  [], {"value": 6, "tolerance": 0},
  p(r"\(qE = mg\)",
    r"\(q = \frac{mg}{E} = \frac{900 \times \frac{4}{3}\pi(8 \times 10^{-7})^3 \times 10}{\left(\frac{200}{0.01}\right)}\)",
    r"\(= \frac{900 \times \frac{4}{3}\pi \times 512 \times 10^{-21} \times 10}{2 \times 10^4}\)",
    r"\(N = \frac{900 \times \frac{4}{3}\pi \times 512 \times 10^{-21} \times 10}{2 \times 10^4 \times 1.6 \times 10^{-19}}\)",
    r"\(N \approx 6\)"))

at(5)

q(4, "Mechanical Properties of Fluids",
  p(r"A hot air balloon is carrying some passengers, and a few sandbags of mass 1 kg each so that its total mass is 480 kg. Its effective volume giving the balloon its buoyancy is V. The balloon is floating at an equilibrium height of 100 m. When N number of sandbags are thrown out, the balloon rises to a new equilibrium height close to 150 m with its volume V remaining unchanged. If the variation of the density of air with height h from the ground is \(\rho(h) = \rho_0 e^{-\frac{h}{h_0}}\), where \(\rho_0 = 1.25\) kg m<sup>&minus;3</sup> and \(h_0 = 6000\) m, the value of N is ________."),
  [], {"value": 4, "tolerance": 0},
  p("Initially",
    r"\(mg = F_b\)",
    r"\(480 \times g = V\left(\rho_0 e^{-\frac{100}{6000}}\right)g\) ......(1)",
    r"Finally \((480 - m)g = V\left(\rho_0 e^{-\frac{150}{6000}}\right)g\) ......(2)",
    r"dividing \(\frac{480 - m}{480} = e^{\frac{1}{40} - \frac{1}{60}}\)",
    r"\(m = 480\,(1 - e^{-1/120})\)",
    r"Hence \(e^{-1/120} \approx 1 - \frac{1}{120}\)",
    r"\(1 - e^{-1/120} = \frac{1}{120}\)",
    r"\(m = 4\) kg",
    r"\(\therefore\) 4 sand bag is thrown."))

at(6)

q(5, "Electrostatic Potential and Capacitance",
  p(r"A point charge \(q\) of mass m is suspended vertically by a string of length \(\ell\). A point dipole of dipole moment \(\vec{p}\) is now brought towards \(q\) from infinity so that the charge moves away. The final equilibrium position of the system including the direction of the dipole, the angles and distances is shown in the figure below. If the work done in bringing the dipole to this position is \(N \times (mgh)\), where g is the acceleration due to gravity, then the value of N is ________. (Note that for three coplanar forces keeping a point mass in equilibrium, \(\frac{F}{\sin\theta}\) is the same for all forces, where F is any one of the forces and \(\theta\) is the angle between the other two forces)",
    img(5, 6, (440, 405, 760, 705), "a charge q hanging from a string of length l at angle alpha to the vertical, with a dipole p at a distance 2 l sin(alpha/2) from it along a line making the charge rise by height h")),
  [], {"value": 2, "tolerance": 0},
  p(img(5, 6, (170, 770, 520, 1075), "the equilibrium of the charge: string at angle alpha/2 to the vertical, force qE, weight mg, dipole p at distance x, angle beta = 180 degrees minus alpha"),
    r"\(W = q \cdot v + mgh = q \cdot \frac{kp}{x^2} + mgh\) ...(1)",
    "For equilibrium",
    r"\(\frac{qE}{\sin\beta} = \frac{mg}{\sin\left(90 - \frac{\alpha}{2}\right)}\)",
    r"\(\frac{qE}{\sin(180 - \alpha)} = \frac{mg}{\cos\frac{\alpha}{2}}\); \(\frac{qE}{\sin\alpha} = \frac{mg}{\cos\frac{\alpha}{2}}\)",
    r"\(\frac{qE}{2\sin\frac{\alpha}{2}\cos\frac{\alpha}{2}} = \frac{mg}{\cos\frac{\alpha}{2}}\); \(qE = mg\,2\sin\left(\frac{\alpha}{2}\right)\)",
    r"\(q\left(\frac{kp}{x^2}\right) = mg \times x\sin\frac{\alpha}{2} = mg\sin\left(\frac{\alpha}{2}\right)\cdot\frac{h}{\sin\frac{\alpha}{2}}\)",
    r"\(q\frac{kp}{x^2} = mgh\) ...(ii)",
    "From (i) and (ii)",
    r"\(W = 2mgh\)",
    r"\(x = 2\)"))

at(7)

q(6, "Kinetic Theory",
  p(r"A thermally isolated cylindrical closed vessel of height 8 m is kept vertically. It is divided into two equal parts by a diathermic (perfect thermal conductor) frictionless partition of mass 8.3 kg. Thus the partition is held initially at a distance of 4 m from the top, as shown in the schematic figure below. Each of the two parts of the vessel contains 0.1 mole of an ideal gas at temperature 300 K. The partition is now released and moves without any gas leaking from one part of the vessel to the other. When equilibrium is reached, the distance of the partition from the top (in m) will be ________ (take the acceleration due to gravity = 10 ms<sup>&minus;2</sup> and the universal gas constant = 8.3 J mol<sup>&minus;1</sup>K<sup>&minus;1</sup>).",
    img(6, 7, (480, 700, 710, 910), "a closed vertical cylinder of height 8 m divided by a partition into two equal parts")),
  [], {"value": 6, "tolerance": 0},
  p(r"Initially \(PA(4) = 0.1 \times R \times 300\) ..........(i) for both part",
    "Let final distance of piston from top is 'y'",
    r"\(0.1 \times R \times 300 = P_1 \times A \cdot y = P_2 A(8 - y)\) ................(ii)",
    r"\(P_1A + 8.3g = P_2A\)",
    r"\(\frac{30R}{y} + 8.3g = \frac{30R}{8 - y}\)",
    r"\(\frac{30}{y} + 10 = \frac{30}{8 - y}\); \(\frac{3 + y}{y} = \frac{3}{8 - y}\)",
    r"\(24 + 8y - 3y - y^2 = 3y\)",
    r"\(y^2 - 2y - 24 = 0\); \(y = \frac{2 \pm \sqrt{4 + 96}}{2 \times 1} = \frac{2 \pm 10}{2} = 6\) m."))

at(8)

q(7, "Ray Optics and Optical Instruments",
  p(r"A beaker of radius r is filled with water (refractive index \(\frac{4}{3}\)) up to a height H as shown in the figure on the left. The beaker is kept on a horizontal table rotating with angular speed \(\omega\). This makes the water surface curved so that the difference in the height of water level at the center and at the circumference of the beaker is h (h &lt;&lt; H, h &lt;&lt; r), as shown in the figure on the right. Take this surface to be approximately spherical with a radius of curvature R. Which of the following is/are correct ? (g is acceleration due to gravity)",
    img(7, 8, (300, 675, 890, 945), "on the left a beaker filled with water to height H; on the right the same beaker rotating with angular speed omega, the water surface dipping by h at the centre")),
  opts(r"\(R = \frac{h^2 + r^2}{2h}\)",
       r"\(R = \frac{3r^2}{2h}\)",
       r"Apparent of depth of the bottom of the beaker is close to \(\frac{3H}{2}\left(1 + \frac{\omega^2 H}{2g}\right)^{-1}\)",
       r"Apparent depth of the bottom of the beaker is close to \(\frac{3H}{4}\left(1 + \frac{\omega^2 H}{4g}\right)^{-1}\)"),
  ["A", "D"],
  p(img(7, 9, (170, 170, 860, 440), "the beaker at rest with water height H and the rotating beaker with a spherical surface of radius R, dip h and radius r, with origin O at the centre"),
    r"\(r^2 + (R - h)^2 = R^2\)",
    r"\(r^2 = R^2 - (R - h)^2 = (2R - h)h\)",
    r"\(r^2 = 2Rh - h^2\)",
    r"\(\therefore R = \frac{r^2 + h^2}{2h}\) ........option (A)",
    "For apparent depth, now",
    r"As \(r \ll h\)",
    r"\(R = \frac{r^2}{2h} = \frac{g}{\omega^2}\)",
    r"\(\frac{1}{v} - \frac{4}{3(H - h)} = \frac{1 - 4/3}{R}\)",
    r"\(\left|\frac{1}{v}\right| = \frac{1}{3R} + \frac{4}{3(H - h)}\)",
    r"\(H \gg h\)",
    r"\(\left|\frac{1}{v}\right| = \frac{\omega^2}{3g} + \frac{4}{3H} = \frac{4}{3H}\left[1 + \frac{3H}{4} \times \frac{\omega^2}{3g}\right]\)",
    r"\(|V| = \frac{3H}{4}\left[1 + \frac{\omega^2 H}{4g}\right]^{-1}\) .......option (D)"),
  multi=True)

at(10)

q(8, "Laws of Motion",
  p(r"A student skates up a ramp that makes an angle 30&deg; with the horizontal. He/she starts (as shown in the figure) at the bottom of the ramp with speed \(v_0\) and wants to turn around over a semicircular path xyz of radius R during which he/she reaches a maximum height h (at point \(y\)) from the ground as shown in the figure. Assume that the energy loss is negligible and the force required for this turn at the highest point is provided by his/her weight only. Then (g is the acceleration due to gravity)",
    img(8, 10, (255, 325, 950, 580), "a ramp inclined at 30 degrees; the skater starts at the bottom with speed v0 and follows a semicircular path x, y, z of radius R on the ramp, point y being at height h")),
  opts(r"\(v_0^2 - 2gh = \frac{1}{2}gR\)",
       r"\(v_0^2 - 2gh = \frac{\sqrt{3}}{2}gR\)",
       "the centripetal force required at points x and z is zero",
       "the centripetal force required is maximum at points x and z"),
  ["A", "D"],
  p("Speed at x and z is equal and also maximum in circular track",
    "From Energy conservation",
    r"\(\frac{1}{2}mv_0^2 = mgh + \frac{1}{2}mv^2\) ...(1)",
    r"at y \(mg\sin 30^\circ = \frac{mv^2}{R}\)",
    r"\(v^2 = \frac{gR}{2}\)",
    r"\(\therefore\) From equation (1)",
    r"\(v_0^2 - 2gh = \frac{Rg}{2}\)."),
  multi=True)

at(11)

q(9, "System of Particles and Rotational Motion",
  p(r"A rod of mass m and length L, pivoted at one of its ends, is hanging vertically. A bullet of the same mass moving at speed v strikes the rod horizontally at a distance x from its pivoted end and gets embedded in it. The combined system now rotates with angular speed \(\omega\) about the pivot. The maximum angular speed \(\omega_M\) is achieved for \(x = x_M\). Then",
    img(9, 11, (480, 230, 800, 480), "a bullet of speed v moving horizontally towards a vertical rod pivoted at the top; the strike point is a distance x from the pivot and the rod has length L")),
  opts(r"\(\omega = \frac{3vx}{L^2 + 3x^2}\)",
       r"\(\omega = \frac{12vx}{L^2 + 12x^2}\)",
       r"\(x_M = \frac{L}{\sqrt{3}}\)",
       r"\(\omega_M = \frac{v}{2L}\sqrt{3}\)"),
  ["A", "C", "D"],
  p("From angular momentum conservation",
    r"\(mvx = \left(\frac{ML^2}{3} + mx^2\right)\omega\)",
    r"\(\omega = \frac{3vx}{L^2 + 3x^2}\)",
    "For maximum angular velocity",
    r"\(\frac{d\omega}{dx} = 0\)",
    r"\(\frac{d}{dx}\left(\frac{L^2}{x} + 3x\right) = 0\); \(\frac{-L^2}{x^2} + 3 = 0\); \(x = \frac{L}{\sqrt{3}}\)",
    r"\(\omega_{max} = \frac{\sqrt{3}v}{2L}\)"),
  multi=True)

q(10, "Dual Nature of Radiation and Matter",
  p(r"In an X-ray tube, electrons emitted from a filament (cathode) carrying current I hit a target (anode) at a distance d from the cathode. The target is kept at a potential V higher than the cathode resulting in emission of continuous and characteristic X-rays. If the filament current I is decreased to \(\frac{I}{2}\), the potential difference V is increased to 2V, and the separation distance d is reduced to \(\frac{d}{2}\), then"),
  opts("the cut-off wavelength will reduce to half, and the wavelengths of the characteristic X-rays will remain the same",
       "the cut-off wavelength as well as the wavelengths of the characteristic X-rays will remain the same",
       "the cut-off wavelength will reduce to half, and the intensities of all the X-rays will decrease",
       "the cut-off wavelength will become two times larger, and the intensity of all the X-rays will decrease"),
  ["A", "C"],
  p(r"Cut off wavelength \(\lambda_C \propto \frac{1}{V}\)",
    "So cut-off wavelength becomes half",
    "Characteristic x-ray depends on target atomic number so it remains same",
    "On decreasing filament current number of electron decrease so intensity of x-ray decreases."),
  multi=True)

at(12)

q(11, "Electric Charges and Fields",
  p(r"Two identical non-conducting solid spheres of same mass and charge are suspended in air from a common point by two non-conducting, massless strings of same length. At equilibrium, the angle between the strings is \(\alpha\). The spheres are now immersed in a dielectric liquid of density 800 kg m<sup>&minus;3</sup> and dielectric constant 21. If the angle between the strings remains the same after the immersion, then"),
  opts("electric force between the spheres remains unchanged",
       "electric force between the spheres reduces",
       r"mass density of the spheres is 840 kg m<sup>&minus;3</sup>",
       "the tension in the strings holding the spheres remains unchanged"),
  ["A", "C"],
  p(img(11, 12, (170, 625, 490, 830), "two charged spheres hanging by strings from a point; for the right sphere the tension components T cos theta and T sin theta, the electric force F and the weight mg are marked"),
    r"\(T\sin\theta = F\); \(T\cos\theta = mg\)",
    "Divide",
    r"\(\tan\theta = \frac{F}{mg}\) ...(1)",
    "As force between two charge bodies don't upon medium hence, the force between them remain same because the distance spheres is same.",
    r"When it is submerged in liquid then \(T'\sin\theta = \frac{F}{\epsilon_r}\)",
    r"\(T'\cos\theta = mg\left(1 - \frac{\rho_\ell}{\rho_s}\right)\)",
    "Divide",
    r"\(\tan\theta = \frac{F}{mg\left(1 - \frac{\rho_\ell}{\rho_s}\right)\epsilon_r}\) ...(2)",
    "Equating (1) &amp; (2)",
    r"\(1 - \frac{\rho_\ell}{\rho_s} = \frac{1}{\epsilon_r}\); \(1 - \frac{800}{\rho_s} = \frac{1}{21}\)",
    r"\(\rho_s = 840\) kg/m<sup>3</sup>",
    r"\(T' = \frac{T}{\epsilon_r} = \frac{T}{21}\)"),
  multi=True)

at(13)

q(12, "Motion in a Plane",
  p(r"Starting at time t = 0 from the origin with speed 1 ms<sup>&minus;1</sup>, a particle follows a two-dimensional trajectory in the x-y plane so that its coordinates are related by the equation \(y = \frac{x^2}{2}\). The \(x\) and \(y\) components of its acceleration are denoted by \(a_x\) and \(a_y\), respectively. Then"),
  opts(r"\(a_x = 1\) ms<sup>&minus;2</sup> implies that when the particle is at the origin, \(a_y = 1\) ms<sup>&minus;2</sup>",
       r"\(a_x = 0\) implies \(a_y = 1\) ms<sup>&minus;2</sup> at all times",
       r"at \(t = 0\), the particle's velocity points in the \(x\)-direction",
       r"\(a_x = 0\) implies that at t = 1 s, the angle between the particle's velocity and the x axis is 45&deg;"),
  ["B", "C", "D"],
  p(r"\(y = \frac{x^2}{2}\)",
    img(12, 13, (175, 520, 400, 740), "the parabola y = x squared over 2 with the particle at the origin at t = 0 moving along the x-axis with v_x = 1 m/s"),
    r"\(\frac{dy}{dt} = \frac{1}{2} \times 2x\frac{dx}{dt}\)",
    r"\(v_y = xv_x\)",
    r"\(\frac{dv_y}{dt} = \frac{dx}{dt} \times \frac{dx}{dt} + x\left(\frac{d^2 v_x}{dt^2}\right)\)",
    r"\(a_y = v_x^2 + xa_x\)",
    r"If \(x = 0\), \(a_y = v_x^2 = 1\), No matters what is the value of \(a_x\) hence, Option A is incorrect.",
    r"If \(a_x = 0\) then \(x = v_x t = t\)",
    r"at \(t = 1\); \(x = 1\) m",
    r"then angle made by velocity vector with x-axis",
    r"\(\tan\theta = \frac{v_y}{v_x} = x = 1 \Rightarrow \theta = 45\)"),
  multi=True)

at(14)

q(13, "Thermodynamics",
  p(r"A spherical bubble inside water has radius \(R\). Take the pressure inside the bubble and the water pressure to be \(p_0\). The bubble now gets compressed radially in an adiabatic manner so that its radius becomes \((R - a)\). For \(a \ll R\) the magnitude of the work done in the process is given by \((4\pi p_0 R a^2)X\), where X is a constant and \(\gamma = C_p/C_V = 41/30\). The value of X is ________."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(dW = P_0 dV = P_0 4\pi r^2 dr\)",
    r"\(\Rightarrow\) \(r = R\), \(dr = a\).",
    r"Here answer appears \((4\pi p_0 R^2 a)\).",
    "If we consider the expression exactly in the question, it should be a Bonus.",
    "Considering this error as printing error,",
    "Ans. X = 1 is be acceptable."),
  status="NEEDS_REVIEW",
  note="Resonance's answer: 1 or Bonus. The printed work expression has \\(a^2\\) where the solution gets \\(R^2 a\\) (a printing error, it says), so the question as printed has no correct value; check whether to treat it as a bonus.")

q(14, "Current Electricity",
  p(r"In the balanced condition, the values of the resistances of the four arms of a Wheatstone bridge are shown in the figure below. The resistance \(R_3\) has temperature coefficient 0.0004 &deg;C<sup>&minus;1</sup>. If the temperature of \(R_3\) is increased by 100 &deg;C, the voltage developed between S and T will be ___________ volt.",
    img(14, 14, (365, 725, 825, 965), "a Wheatstone bridge with R1 = 60 ohm, R2 = 100 ohm, R3 = 300 ohm, R4 = 500 ohm, a 50 V battery between P and Q and a voltmeter between S and T")),
  [], {"value": 0.27, "tolerance": 0.01},
  p(r"\(R_3 = 300(1 + \alpha\Delta T) = 300\left(1 + \frac{4}{10000} \times 100\right) = 312\)",
    img(14, 14, (180, 1120, 650, 1320), "the bridge redrawn with 60 ohm, 100 ohm, 312 ohm and 500 ohm resistors, 50 V across P and Q, and the potentials V1 = 41.94 and V2 = 41.67 at S and T"),
    r"\(V_1 = 41.9354 = 41.94\)",
    r"\(V_2 = 41.666 = 41.67\)",
    r"\(V_1 - V_2 = 41.94 - 41.67 = 0.27\)"))

at(15)

q(15, "Units and Measurement",
  p(r"Two capacitors with capacitance values \(C_1 = 2000 \pm 10\) pF and \(C_2 = 3000 \pm 15\) pF are connected in series. The voltage applied across this combination is \(V = 5.00 \pm 0.02\) V. The percentage error in the calculation of the energy stored in this combination of capacitors is ________."),
  [], {"value": 2.30, "tolerance": 0.01},
  p("For the purpose of calculation of error, fundamental formula is considered",
    r"\(\frac{1}{C} = \frac{1}{C_1} + \frac{1}{C_2} \Rightarrow C = 1200\) pF",
    r"\(-\frac{dC}{C^2} = -\frac{dC_1}{C_1^2} - \frac{dC_2}{C_2^2}\)",
    r"\(dC = 6\) pF",
    r"Equivalent capacitance = \(1200 \pm 6\) (pF)",
    r"\(E = 1/2\,CV^2\)",
    r"\((dE/E = dC/C + 2dv/v) \times 100\)",
    r"\(= 1.3\%\)"),
  status="NEEDS_REVIEW",
  note="Resonance's printed answer is 2.30, but its own working gives 1.3%: dC/C = 6/1200 = 0.5% and 2dV/V = 2 x 0.02/5 = 0.8%, total 1.30%. Check the official answer (1.30 expected).")

q(16, "Mechanical Properties of Solids",
  p(r"A cubical solid aluminium (bulk modulus \(= -V\frac{dp}{dV} = 70\) GPa) block has an edge length of 1 m on the surface of the earth. It is kept on the floor of a 5 km deep ocean. Taking the average density of water and the acceleration due to gravity to be \(10^3\) kg m<sup>&minus;3</sup> and 10 ms<sup>&minus;2</sup>, respectively, the change in the edge length of the block in mm is _____."),
  [], {"value": 0.24, "tolerance": 0.01},
  p(r"\(B = \frac{P}{\left(-\frac{dv}{v}\right)}\); \(\frac{dv}{v} = -\frac{P}{B} \Rightarrow 3\frac{d\ell}{\ell} = \frac{-P}{B}\)",
    r"\(d\ell = \left(\frac{-P}{B}\right)\frac{\ell}{3} = \frac{10^3\,\frac{\text{kg}}{\text{m}^3} \times 10\,\frac{\text{m}}{\text{s}^2} \times 5 \times 10^3}{70 \times 10^9} \times \frac{1\,\text{m}}{3}\)",
    r"\(d\ell = 0.238 \times 10^{-3}\)",
    r"\(\Rightarrow d\ell = 0.238\) mm",
    r"\(= 0.24\)."))

at(15)

q(17, "Electromagnetic Induction",
  p(r"The inductors of two \(LR\) circuits are placed next to each other, as shown in the figure. The values of the self-inductance of the inductors, resistances, mutual-inductance and applied voltages are specified in the given circuit. After both the switches are closed simultaneously, the total work done by the batteries against the induced \(EMF\) in the inductors by the time the currents reach their steady state values is ________ mJ.",
    img(17, 15, (345, 1110, 965, 1365), "two LR circuits side by side: the first with R1 = 5 ohm, V1 = 5 V and L1 = 10 mH, the second with R2 = 10 ohm, V2 = 20 V and L2 = 20 mH, the inductors coupled with mutual inductance M = 5 mH, each with a switch and a current I1 or I2")),
  [], {"value": 55, "tolerance": 0},
  p(img(17, 16, (170, 180, 930, 430), "the two circuits with each inductor's induced EMF drawn as a battery: L1 dI1/dt and M dI2/dt in the first, L2 dI2/dt and M dI1/dt in the second"),
    r"\(\varepsilon_1 = L_1\frac{di_1}{dt} + M\frac{di_2}{dt}\)",
    r"\(dW_1 = \varepsilon_1 i_1 dt = L_1(di_1)\,i_1 + M(di_2)i_1\)",
    r"\(dW_2 = L_2(di_2)i_2 + M(di_1)i_2\)",
    r"\(dW_1 + dW_2 = L_1i_1(di_1) + L_2i_2(di_2) + Md(i_1.i_2)\)",
    r"\(W = \frac{1}{2}L_1i_1^2 + \frac{1}{2}L_2i_2^2 + Mi_1i_2\)",
    r"\(= 55\) mJ",
    "Note : If mutual induction is taken in opposite direction then W = 35 mJ"),
  status="NEEDS_REVIEW",
  note="Resonance's answer: 55 or 35. The result depends on the sign of the mutual inductance (the figure does not show the winding sense); check which value is accepted.")

at(16)

q(18, "Thermal Properties of Matter",
  p(r"A container with 1 kg of water in it is kept in sunlight, which causes the water to get warmer than the surroundings. The average energy per unit time per unit area received due to the sunlight is 700 Wm<sup>&minus;2</sup> and it is absorbed by the water over an effective area of 0.05 m<sup>2</sup>. Assuming that the heat loss from the water to the surroundings is governed by Newton's law of cooling, the difference (in &deg;C) in the temperature of water and the surroundings after a long time will be ______________. (Ignore effect of the container, and take constant for Newton's law of cooling = 0.001 s<sup>&minus;1</sup>, Heat capacity of water = 4200 J kg<sup>&minus;1</sup> K<sup>&minus;1</sup>)"),
  [], {"value": 8.33, "tolerance": 0.01},
  p(r"\(P_i = 700 \times 0.05 = 35\) watts",
    r"\(P_i = P_r\)",
    r"\(35 = e\sigma A 4T_0^3\,(\Delta T)\) ...(1)",
    r"\(\therefore K = \frac{4e\sigma AT_0^3}{mC} = 0.0001\)",
    r"\(4e\sigma AT_0^3 = 0.001 \times mC = 4.2\)",
    "from equation (1)",
    r"\(\Delta T = \frac{35}{4.2} = \frac{50}{6} = \frac{25}{3} = 8.33\)"))

paper.save()
