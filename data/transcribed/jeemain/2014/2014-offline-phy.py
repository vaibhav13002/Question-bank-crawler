"""2014 (offline, 6 Apr 2014, Code F) Physics (Q61-Q90), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-offline-phy")
q, img, at = paper.q, paper.img, paper.at

at(25)

q(61, "Mechanical Properties of Solids",
  p(r"The pressure that has to be applied to the ends of a steel wire of length 10 cm to keep its length constant when its temperature is raised by 100°C is : (For steel Young's modules is \(2 \times 10^{11}\ \text{Nm}^{-2}\) and coefficient of thermal expansion is \(1.1 \times 10^{-5}\ \text{K}^{-1}\))"),
  opts(r"\(2.2 \times 10^{9}\) Pa", r"\(2.2 \times 10^{7}\) Pa", r"\(2.2 \times 10^{6}\) Pa", r"\(2.2 \times 10^{8}\) Pa"),
  ["D"],
  p(r"Given \(\ell = 10\) cm",
    r"\(\Delta T = 100^\circ\text{C}\)",
    r"\(Y = 2 \times 10^{11}\ \text{N/m}^2\)",
    r"\(\alpha = 1.1 \times 10^{-5}\ \text{K}^{-1}\)",
    "So stress developed in steel wire is thermal stress",
    r"\(= Y\alpha\Delta T\)",
    r"\(= 2 \times 10^{11} \times 1.1 \times 10^{-5} \times 100\)",
    r"\(= 2.2 \times 10^{13} \times 10^{-5} = 2.2 \times 10^{8}\ \text{N/m}^2\)",
    "Since pressure developed in wire is equal to thermal stress developed",
    r"Pressure applied \(= 2.2 \times 10^{8}\ \text{N/m}^2\)"))

q(62, "Electromagnetic Induction",
  p("In the circuit shown here, the point C is kept connected to point a till the current flowing through the circuit becomes constant. Afterward, suddenly, point C is disconnected from point A and connected to point B at time t = 0. Ratio of the voltage across resistance and the inductor at t = L/R will be equal to -",
    img(62, 25, (715, 395, 985, 540), "a battery connected through a switch to a resistor R in series with an inductor L; the switch point C can be connected either to point A (in series with the battery) or to point B (which shorts the battery out and closes the R-L loop)")),
  opts("1", r"\(-1\)", r"\(\frac{1-e}{e}\)", r"\(\frac{e}{1-e}\)"),
  ["B"],
  p(r"\(V_L + V_R = 0\) (By Kirchhoff's law)",
    r"\(V_L = -V_R\)",
    r"\(\frac{V_R}{V_L} = -1\)"))

q(63, "Atoms",
  p(r"The radiation corresponding to \(3 \rightarrow 2\) transition of hydrogen atom falls on a metal surface to produce photoelectrons. These electrons are made to enter a magnetic field of \(3 \times 10^{-4}\) T. If the radius of the largest circular path followed by these electrons is 10.0 mm, the work function of the metal is close to -"),
  opts("1.1 eV", "0.8 eV", "1.6 eV", "1.8 eV"),
  ["A"],
  p(r"\(E_{photon} = E_3 - E_2 = -1.51 - (-3.4) = 1.89\ \text{eV} \approx 1.9\ \text{eV}\)",
    r"Using \(r = \frac{\sqrt{2mKE}}{qB}\)",
    r"For max radius KE is \(KE_{max}\)",
    r"\(\therefore r_{max} = \frac{\sqrt{2mKE_{max}}}{qB}\)",
    r"\(KE_{max} = \frac{(qBr_{max})^2}{2m}\)",
    r"\(KE_{max} = \frac{(1.6 \times 10^{-19} \times 3 \times 10^{-4} \times 10 \times 10^{-3})^2}{2 \times 9.1 \times 10^{-31}}\ \text{J}\)",
    r"\(KE_{max} = \frac{(1.6 \times 10^{-19}) \times (30 \times 10^{-7})^2}{2 \times 9.1 \times 10^{-31}}\ \text{eV}\)",
    r"\(KE_{max} = \frac{1.6 \times 10^{-19} \times 900 \times 10^{-14}}{2 \times 9.1 \times 10^{-31}}\ \text{eV}\)",
    r"\(KE_{max} = 0.8\ \text{eV}\)",
    r"\(E_{photon} = KE_{max} + \phi\)",
    r"\(1.9 = 0.8 + \phi\)",
    r"\(\phi = 1.1\ \text{eV}\)"))

at(26)

q(64, "Mechanical Properties of Fluids",
  p(r"There is a circular tube in a vertical plane. Two liquids which do not mix and of densities \(d_1\) and \(d_2\) are filled in the tube. Each liquid subtends \(90^\circ\) angle at centre. Radius joining their interface makes an angel \(\alpha\) with vertical. Ratio \(\frac{d_1}{d_2}\) is -",
    img(64, 26, (700, 180, 995, 445), "a circular tube in a vertical plane filled with two liquids, each occupying a quarter of the circle: the lower arc holds the liquid of density d1 and the right-hand arc the liquid of density d2; a radius from the centre to the interface makes an angle alpha with the vertical")),
  opts(r"\(\frac{1+\cos\alpha}{1-\cos\alpha}\)", r"\(\frac{1+\tan\alpha}{1-\tan\alpha}\)",
       r"\(\frac{1+\sin\alpha}{1-\cos\alpha}\)", r"\(\frac{1+\sin\alpha}{1-\sin\alpha}\)"),
  ["B"],
  p(img(64, 26, (700, 690, 995, 970), "the same circular tube with the vertical through the centre, the angle alpha, the 90 degree sector of liquid d2 and the point A at the lowest point of the liquid d1 column, with the radius R and the angle (90 - alpha) marked"),
    "Pressure at A point from both side will be equal.",
    r"\((R - R\sin\alpha)\,d_1 g = (R - R\cos\alpha)\,d_1 g + (R\sin\alpha)\,d_2 g + R\cos\alpha\,d_2 g\)",
    r"\((\cos\alpha - \sin\alpha)\,d_1 = (\sin\alpha + \cos\alpha)\,d_2\)",
    r"\(\frac{d_1}{d_2} = \frac{\sin\alpha + \cos\alpha}{\cos\alpha - \sin\alpha}\)",
    r"\(= \frac{1 + \tan\alpha}{1 - \tan\alpha}\)"))

at(27)

q(65, "System of Particles and Rotational Motion",
  p(r"A bob of mass m attached to an inextensible string of length \(\ell\) is suspended from a vertical support. The bob rotates in a horizontal circle with an angular speed \(\omega\) rad/s about the vertical. About the point of suspension -"),
  opts("angular momentum changes in magnitude but not in direction",
       "angular momentum changes in direction but not in magnitude",
       "angular momentum changes in both direction and magnitude",
       "angular momentum is conserved"),
  ["B"],
  p(img(65, 27, (150, 665, 545, 900), "a conical pendulum: the bob moves in a horizontal circle with angular speed omega about the vertical through the point of suspension; at two opposite positions the position vector r, the velocity v (into the page) and the angular momentum L (perpendicular to the string, tilted away from the vertical) are drawn"),
    r"\(\vec{L} = \vec{r} \times \vec{p}\)",
    r"Since \(|\vec{r}|\) and \(|\vec{v}|\) and angle between them are constant therefore, magnitude of \(\vec{L}\) will constant.",
    r"\(\because\) Direction of \(\vec{r} \times \vec{v}\) is changing hence direction of \(\vec{L}\) will change."))

q(66, "Ray Optics and Optical Instruments",
  p(r"A thin convex lens made from crown glass \(\left(\mu = \frac{3}{2}\right)\) has focal length f. When it is measured in two different liquids having refractive indices \(\frac{4}{3}\) and \(\frac{5}{3}\), it has the focal lengths \(f_1\) and \(f_2\) respectively. The correct relation between the focal lengths is -"),
  opts(r"\(f_1 \gt f\) and \(f_2\) becomes negative", r"\(f_2 \gt f\) and \(f_1\) becomes negative",
       r"\(f_1\) and \(f_2\) becomes negative", r"\(f_1 = f_2 \lt f\)"),
  ["A"],
  p(r"\(\frac{1}{f} = (\mu - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\) lens formula",
    "Case (i)",
    img(66, 28, (350, 175, 565, 325), "a biconvex lens in air with its two surfaces of radii R1 and R2 marked"),
    r"\(\mu_{rel} = \frac{3/2}{1}\)",
    r"\(\frac{1}{f} = \left(\frac{3}{2} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) = \left(\frac{1}{2}\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    "Case (ii)",
    r"\(\mu_{rel} = \frac{3/2}{4/3} = \frac{9}{8}\)",
    r"\(\frac{1}{f_1} = \left(\frac{9}{8} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) = \left(\frac{1}{8}\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    "Case (iii)",
    r"\(\mu_{rel} = \frac{3/2}{5/3} = \frac{9}{10}\)",
    r"\(\frac{1}{f_2} = \left(\frac{9}{10} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) = \left(\frac{-1}{10}\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\Rightarrow f_2\) = negative",
    r"and \(f_1 \gt f\)"))

at(28)

q(67, "Ray Optics and Optical Instruments",
  p(r"A green light is incident from the water to the air- water interface at the critical angle (\(\theta\)). Select the correct statement -"),
  opts("The spectrum of visible light whose frequency is less than that of green light will come out to the air medium",
       "The spectrum of visible light whose frequency is more than that of green light will come out to the air medium",
       "The entire spectrum of visible light will come out of the water at various angles to the normal",
       r"The entire spectrum of visible light will come out of the water at an angle of \(90^\circ\) to the normal"),
  ["A"],
  p(r"According to snell's law \(\sin\theta_C = \frac{1}{\mu}\)",
    r"\(\because \mu = A + \frac{B}{\lambda^2} + \ldots\) (Cauchy equation)",
    r"\(\Rightarrow \lambda \downarrow\ \mu \uparrow\ \theta_C \downarrow\ f \uparrow\)",
    r"\(\Rightarrow\) So freq. is greater, critical angle will be lesser."),
  note="The source gives the answer as option 1 for the English medium and option 2 for the Hindi medium (a Hindi-medium note explains the different wording); the English-medium key is used.")

at(29)

q(68, "Laws of Motion",
  p(r"A block of mass m is placed on a surface with a vertical cross section given by \(y = \frac{x^3}{6}\). If the coefficient of friction is 0.5, then maximum height above the ground at which the block can be placed without slipping is -"),
  opts(r"\(\frac{2}{3}\) m", r"\(\frac{1}{3}\) m", r"\(\frac{1}{2}\) m", r"\(\frac{1}{6}\) m"),
  ["D"],
  p(img(68, 29, (185, 590, 505, 765), "a block on a curved surface (part of a bowl) with the vertical line through the lowest point; at the block the normal N, friction f up the slope, the weight mg and its components mg cos theta and mg sin theta are drawn, theta being the angle of the slope with the horizontal"),
    r"\(N = mg\cos\theta\)",
    r"\(f_{max} = \mu Mg\cos\theta\)",
    "for limiting equilibrium,",
    r"\(\mu mg\cos\theta = mg\sin\theta\)",
    r"\(\mu = \tan\theta\)",
    r"as \(y = \frac{x^3}{6}\) (given) \(\ldots\)(1)",
    r"\(\frac{dy}{dx} = \frac{1}{6}(3x^2)\)",
    r"\(\tan\theta = \frac{x^2}{2}\)",
    r"\(\mu = \tan\theta\)",
    r"\(0.5 = \frac{x^2}{2}\)",
    r"\(x = \pm 1\)",
    "So, from equation (1)",
    r"\(y = \frac{1}{6}\) m"))

q(69, "Magnetism and Matter",
  p(r"The coercivity of a small magnet where the ferromagnet gets demagnetized is \(3 \times 10^3\ \text{Am}^{-1}\). The current required to be passed in a solenoid of length 10 cm and number of turns 100, so that the magnet gets demagnetized when inside the solenoid, is -"),
  opts("60 mA", "3 A", "6 A", "30 mA"),
  ["B"],
  p(r"\(H = 3 \times 10^3\) A/m",
    r"\(H = \frac{B}{\mu_0} = \frac{\mu_0 ni}{\mu_0}\)",
    r"\(H = ni = \frac{N}{\ell}i\)",
    r"\(i = \frac{H\ell}{N} = \frac{3 \times 10^3 \times 10 \times 10^{-2}}{100} = 3\) A"))

q(70, "Moving Charges and Magnetism",
  p(r"A conductor lies along the z-axis at \(-1.5 \le z \lt 1.5\) m and carries a fixed current of 10.0 A in \(-a_z\) direction (see figure). For a field \(\vec{B} = 3.0 \times 10^{-4}\,e^{-0.2x}\,\hat{a}_y\) T, find the power required to move the conductor at constant speed to x = 2.0 m, y = 0 m in \(5 \times 10^{-3}\)s. Assume parallel motion along the x-axis -",
    img(70, 29, (675, 1095, 1010, 1300), "a conductor along the z-axis from z = -1.5 to z = 1.5 carrying current I downward (the minus z direction) with the magnetic field B drawn along the y-axis; the conductor is shown at the origin and moved along the x-axis to x = 2.0")),
  opts("2.97 W", "14.85 W", "29.7 W", "1.57 W"),
  ["A"],
  p(r"\(\vec{F} = i\,(\vec{\ell} \times \vec{B})\)",
    r"\(= 10\,[3\,(-\hat{k}) \times 3 \times 10^{-4} e^{-0.2x}\,\hat{j}]\)",
    r"\(= 10 \times 3 \times 3 \times 10^{-4} e^{-0.2x}\,\hat{i}\)",
    r"\(= 9 \times 10^{-3} e^{-0.2x}\,\hat{i}\)",
    "By work-energy theorem",
    r"\(W_B + W_{ext} = \Delta K = 0\)",
    r"\(\therefore W_{ext} = -W_B\)",
    r"\(= -\int_{x=0}^{x=2} F\,dx\)",
    r"\(= -9 \times 10^{-3}\int_{x=0}^{x=2} e^{-0.2x}\,dx\)",
    r"\(= \frac{-9 \times 10^{-3}}{-0.2}\left[e^{-0.2x}\right]_0^2\)",
    r"\(= 45 \times 10^{-3}\,[e^{-0.2 \times 2} - e^{-0.2 \times 0}]\)",
    r"\(= 45 \times 10^{-3}\,[e^{-0.4} - 1]\)",
    r"\(= 45 \times 10^{-3}\,(0.67 - 1)\)  \([e^{-0.4} = 0.67]\)",
    r"\(= -14.83 \times 10^{-3}\)",
    r"\(P = \frac{W}{t} = \frac{14.83 \times 10^{-3}}{5 \times 10^{-3}}\)",
    r"\(\approx 2.97\) W"))

at(30)

q(71, "Wave Optics",
  p(r"Two beams, A and B, of plane polarized light with mutually perpendicular planes of polarization are seen through a Polaroid. From the position when the beam A and has maximum intensity (and beam B has zero intensity), a rotation of polaroid through \(30^\circ\) makes the two beams appear equally bright. If the initial intensities of the two beams are \(I_A\) and \(I_B\) respectively, then \(\frac{I_A}{I_B}\) equals -"),
  opts(r"\(\frac{3}{2}\)", "1", r"\(\frac{1}{3}\)", "3"),
  ["C"],
  p("Plane of polarization of A is along the transmission axis of Polaroid.",
    r"Polaroid is rotated through angle \(30^\circ\) so.",
    r"Intensity of A and B after passing through the Polaroid is \(I_A\cos^2 30^\circ\) and \(I_B\cos^2 60^\circ\)",
    r"Which is equal \(I_A\cos^2 30^\circ = I_B\cos^2 60^\circ\)",
    r"\(\left(\frac{I_A}{I_B}\right) = \frac{\cos^2 60^\circ}{\cos^2 30^\circ}\)",
    r"\(\left(\frac{I_A}{I_B}\right) = \frac{1}{3}\)"))

at(31)

q(72, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The forward biased diode connection is -"),
  opts(r"A diode in series with a resistor, with the p-side (arrow end) terminal at \(-3\) V and the other end of the resistor at \(-3\) V",
       r"A diode in series with a resistor, with the p-side (arrow end) terminal at \(2\) V and the other end of the resistor at \(4\) V",
       r"A diode in series with a resistor, with the p-side (arrow end) terminal at \(-2\) V and the other end of the resistor at \(+2\) V",
       r"A diode in series with a resistor, with the p-side (arrow end) terminal at \(+2\) V and the other end of the resistor at \(-2\) V"),
  ["D"],
  p("Forward bias.",
    r"A diode in series with a resistor, with the p-side (arrow end) at \(+2\) V and the other end of the resistor at \(-2\) V."))

q(73, "Electrostatic Potential and Capacitance",
  p(r"Assume that an electric field \(\vec{E} = 30x^2\,\hat{i}\) exists in space. Then the potential difference \(V_A - V_O\), where \(V_O\) is the potential at the original and \(V_A\) the potential at x = 2 m is -"),
  opts("–120 J", "– 80 J", "80 J", "120 J"),
  ["B"],
  p(r"\(V_A - V_0 = -\int_{r_0}^{r_A}\vec{E} \cdot d\vec{r}\)",
    r"\(= -\int_{x=0}^{r=2} 30x^2\,dx = -30\left[\frac{x^3}{3}\right]_0^2\)",
    r"\(= -10[2^3 - 0^3] = -80\) V",
    r"[<b>Note :</b> Unit of potential is given wrong in this question. Its unit should be volt not the joule.]"),
  note="The options give the unit joule; the source notes the unit should be volt (answer -80 V = option 2).")

q(74, "Electromagnetic Waves",
  p("Match List-I (Electromagnetic wave type) with List-II (Its association/application) and select the correct option from the choices given below the list:",
    "<b>List-I</b>",
    "(a) Infrared waves",
    "(b) Radio waves",
    "(c) X-rays",
    "(d) Ultraviolet rays",
    "<b>List-II</b>",
    "(i) To treat muscular strain",
    "(ii) For broadcasting",
    "(iii) To detect fracture of bones",
    "(iv) Absorbed by the ozone layer of the atmosphere"),
  opts("(a) (i), (b) (ii), (c) (iv), (d) (iii)", "(a) (iii), (b) (ii), (c) (i), (d) (iv)",
       "(a) (i), (b) (ii), (c) (iii), (d) (iv)", "(a) (iv), (b) (iii), (c) (ii), (d) (i)"),
  ["C"],
  p(r"a \(\rightarrow\) (i)", r"b \(\rightarrow\) (ii)", r"c \(\rightarrow\) (iii)", r"d \(\rightarrow\) (iv)"))

at(32)

q(75, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The current voltage relation of diode is given by \(I = (e^{1000V/T} - 1)\) mA, where the applied voltage V is in volts and the temperature T is in degree Kelvin. If a student makes an error measuring \(\pm\) 0.01 V while measuring the current of 5 mA at 300 K, what will be the error in the value of current in mA ?"),
  opts("0.02 mA", "0.5 mA", "0.05 mA", "0.2 mA"),
  ["D"],
  p(r"\(I = [e^{1000V/T} - 1]\) mA",
    "differentiating on both sides",
    r"\(dI = [e^{1000V/T}]\left[\frac{1000}{T}\right]dV\)",
    r"\(dI = (I + 1)\left(\frac{1000}{T}\right)(dV)\)",
    r"\(dI = (5 + 1)\left(\frac{1000}{300}\right) \times (0.01)\)",
    r"\(dI = 6 \times \frac{10}{3} \times 0.01 = 0.2\) mA"))

q(76, "Thermodynamics",
  p("One mole of diatomic ideal gas undergoes a cyclic process ABC as shown in figure. The process BC is adiabatic. The temperatures at A, B and C are 400 K, 800 K and 600 K respectively. Choose the correct statement -",
    img(76, 32, (710, 705, 985, 945), "a P-V diagram of the cycle ABC: A (400 K) to B (800 K) is a vertical line at constant volume with pressure rising, B to C (600 K) is a falling curve (the adiabatic BC), and C back to A is a horizontal line at constant pressure")),
  opts(r"The change in internal energy in the process CA is 700 R", r"The change in internal energy in the process AB is \(-350\) R",
       r"The change in internal energy in the process BC is \(-500\) R", r"The change in internal energy in whole cyclic process is 250 R"),
  ["C"],
  p(r"\(n = 1\)",
    r"\(C_V = \frac{5}{2}R\)",
    r"\(C_P = \frac{7}{2}R\)",
    "BC – Adiabatic",
    r"\(\Delta U_{CA} = nC_V\Delta T = \frac{5}{2}R \times (-200) = -500R\)",
    r"\(\Delta U_{BC} = nC_V\Delta T = 1 \times \frac{5}{2}R\,(600 - 800)\)",
    r"\(\Delta U_{BC} = -500R\)"))

at(33)

q(77, "Waves",
  p("A pipe length 85 cm is closed from one end. Find the number of possible natural oscillations of air column in the pipe whose frequencies lie below 1250 Hz. The velocity of sound in air is 340 m/s -"),
  opts("8", "6", "4", "12"),
  ["B"],
  p(img(77, 33, (760, 335, 935, 490), "a pipe closed at the bottom and open at the top, of length 85 cm, with a dashed curve showing the standing-wave displacement pattern inside"),
    "Velocity of sound = 340 m/s",
    r"\(f = \frac{(2n+1)v}{4\ell}\)",
    r"\(n = 0, 1, \ldots\)",
    r"\(2n + 1 = \frac{4f \times \ell}{v} = \frac{4 \times 1250 \times 0.85}{340 \times 100} = 12.5\)",
    r"\(2n = 11.5\)",
    r"\(n = \frac{11.5}{2} = 5.7\)",
    "Hence maximum value of n = 5",
    "hence total no. of oscillation = 6"),
  note="The source's working has 4 × 1250 × 0.85 / (340 × 100) = 12.5; the 100 in the denominator is a misprint (it should read 4 × 1250 × 0.85 / 340 = 12.5), the answer 6 is unaffected.")

q(78, "Current Electricity",
  p("In a large building, there are 15 bulbs of 40 W, 5 bulbs of 100 W, 5 fans of 80 W and 1 heater of 1 kW. The voltage of the electric mains is 220 V. The minimum capacity of the main fuse of the building will be -"),
  opts("10 A", "12 A", "14 A", "8 A"),
  ["B"],
  p(r"Using \(i = \frac{P}{V}\)",
    "Total current passing through mains",
    r"\(i = \frac{40}{220} \times 15 + \frac{100}{220} \times 5 + \frac{80}{220} \times 5 + \frac{1000}{220} \times 1\)",
    r"\(= \frac{600 + 500 + 400 + 1000}{220}\)",
    r"\(= \frac{2500}{220}\)",
    r"\(= 11.36\) A",
    r"\(\therefore\) min current capacity of fuse = 12 A"))

at(34)

q(79, "Gravitation",
  p("Four particles, each of mass M and equidistant from each other, move along a circle of radius R under the action of their mutual gravitational attraction. The speed of each particle is -"),
  opts(r"\(\sqrt{2\sqrt{2}\,\frac{GM}{R}}\)", r"\(\sqrt{\frac{GM}{R}(1 + 2\sqrt{2})}\)",
       r"\(\frac{1}{2}\sqrt{\frac{GM}{R}(1 + 2\sqrt{2})}\)", r"\(\sqrt{\frac{GM}{R}}\)"),
  ["C"],
  p(img(79, 34, (700, 265, 990, 490), "four particles of mass M at the corners of a square inscribed in a circle of radius R, each with its velocity v tangent to the circle; the attractive forces F from the two neighbouring particles along the sides and F1 from the opposite particle along the diagonal are drawn on one particle"),
    "Resultant force on any one",
    r"\(F_R = \sqrt{2}F + F_1 = \sqrt{2} \times \frac{GM^2}{(\sqrt{2}R)^2} + \frac{GM^2}{(2R)^2}\)",
    r"\(F_R = \frac{GM^2}{\sqrt{2}R^2} + \frac{GM^2}{4R^2}\)",
    "If they are moving is circle then",
    r"\(\frac{Mv^2}{R} = \frac{GM^2}{R^2}\left(\frac{1}{\sqrt{2}} + \frac{1}{4}\right)\)",
    r"\(v = \sqrt{\frac{GM}{R}\left(\frac{1}{\sqrt{2}} + \frac{1}{4}\right)} = \frac{1}{2}\sqrt{\frac{GM}{R}(2\sqrt{2} + 1)}\)"))

at(35)

q(80, "Motion in a Straight Line",
  p("From a tower of height H, a particle is thrown vertically upwards with a speed u. The time taken by the particle, to hit the ground, is n times that taken by it to reach the highest point of its path. The relation between H, u and n is -"),
  opts(r"\(gH = (n-2)^2u^2\)", r"\(2gH = nu^2(n-2)\)", r"\(gH = (n-2)u^2\)", r"\(2gH = n^2u^2\)"),
  ["B"],
  p(img(80, 35, (225, 675, 430, 955), "a tower of height H with a particle thrown vertically upwards with speed u from its top; the particle rises to the highest point (v = 0, time t1) and then falls to the ground (total time t2); the upward direction is marked positive"),
    "Let time taken upto maximum height and when it hit ground is \\(t_2\\)",
    r"So \(t_1 = \frac{u}{g}\) \(\ldots\)(i)",
    r"by using \(S = ut + \frac{1}{2}at^2\)",
    r"\(-H = ut_2 - \frac{1}{2}gt_2^2\)",
    r"\(t_2 = \frac{u + \sqrt{u^2 + 2gH}}{g}\)",
    r"Given \(t_2 = nt_1\)",
    r"\(\frac{u + \sqrt{u^2 + 2gH}}{g} = n\frac{u}{g}\)",
    r"\(u^2 + 2gH = (n-1)^2u^2\)",
    r"or \(2gH = nu^2(n-2)\)"))

q(81, "Experimental Skills",
  p("A student measured the length of a rod and wrote its as 3.50 cm. Which instrument did he use to measure it ?"),
  opts("A vernier calliper where the 10 divisions in vernier scale matches with 9 division in main scale and main scale has 10 divisions in 1 cm",
       "A screw gauge having 100 divisions in the circular scale and pitch as 1 mm",
       "A screw gauge having 50 divisions in the circular scale and pitch as 1 mm",
       "A meter scale"),
  ["A"],
  p("Vernier caliper",
    "10 divisions is vernier scale",
    "= 9 divisions in main scale",
    r"\(\Rightarrow 10\,V = 9\,S\)",
    r"\(\Rightarrow V = \frac{9}{10}S\)",
    r"\(\Rightarrow\) Least count \(= S - V = \left(\frac{1}{10}\right)(S)\)",
    r"\(\Rightarrow\) Least count \(= \left(\frac{1}{10}\right)(0.1\ \text{cm}) = 0.01\) cm"))

at(36)

q(82, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor is made of two circular plates separated by a distance of 5 mm and with a dielectric of dielectric constant 2.2 between them. When the electric field in the dielectric is \(3 \times 10^4\) V/m, the charge density of the positive plate will be close to -"),
  opts(r"\(3 \times 10^{-7}\ \text{C/m}^2\)", r"\(3 \times 10^{4}\ \text{C/m}^2\)", r"\(6 \times 10^{4}\ \text{C/m}^2\)", r"\(6 \times 10^{-7}\ \text{C/m}^2\)"),
  ["D"],
  p(img(82, 36, (375, 675, 560, 905), "a parallel plate capacitor of two circular plates, positive on the left and negative on the right, separated by a distance d and filled with a dielectric K; the electric field E points from the positive to the negative plate"),
    r"\(E = \frac{\Delta V}{d}\)",
    r"\(\Delta V = Ed\)",
    r"\(q = C\Delta V\)",
    r"\(= \frac{\epsilon_0 KA}{d}Ed\)",
    r"\(\sigma = \frac{q}{A} = \epsilon_0 KE\)",
    r"\(= 8.85 \times 10^{-12} \times 2.2 \times 3 \times 10^4\)",
    r"\(= 6 \times 10^{-7}\ \text{C/m}^2\)"))

q(83, "Mechanical Properties of Fluids",
  p("An open glass tube is immersed in mercury in such a way that a length of 8 cm extends above the mercury level. The open end of the tube is then closed and sealed and tube is raised vertically up by additional 46 cm. What will be length of the air column above mercury in the tube now ?",
    "(Atmospheric pressure = 76 cm of Hg)"),
  opts("22 cm", "38 cm", "6 cm", "16 cm"),
  ["D"],
  p(r"Initially, \(\ell_1 = 8\) cm",
    r"\(P_1 = 76\) cm of Hg",
    img(83, 36, (705, 410, 995, 760), "two sketches of a tube dipping in a mercury bath: first with 8 cm of tube above the mercury level; second, after the tube is sealed and raised so that 46 + 8 = 54 cm of the tube is above the bath level, with an air column of length x at the top of the tube"),
    r"Let length of air column \(= x\) cm",
    r"cross sectional area of tube \(= A\)",
    "Pressure above mercury when tube closed and raised",
    r"\(P_2 = 76 - (54 - x) = (x + 22)\) cm of Hg",
    r"Apply \(P_1V_1 = P_2V_2\) (T = constant)",
    r"\(76 \times 8 \times A = (x + 22) \times (x \times A)\)",
    r"\(x^2 + 22x - 608 = 0\)",
    r"\(x = 16\) cm"))

at(37)

q(84, "Oscillations",
  p(r"A particle moves with simple harmonic motion in a straight line. In first \(\tau\) s, after starting from rest it travels a distance a and in next \(\tau\) s it travels 2a, in same direction, then -"),
  opts(r"time period of oscillations is \(8\tau\)", "amplitude of motion is 4a", r"time period of oscillations is \(6\tau\)", "amplitude of motion is 3a"),
  ["C"],
  p("Starting from rest so equation of S.H.M",
    r"\(x = A\cos(\omega t) = A\cos\left(\frac{2\pi}{T}t\right)\)",
    r"So \((A - a) = A\cos\left(\frac{2\pi}{T}\tau\right)\) \(\ldots\)(i)",
    r"\((A - 3a) = A\cos\left(\frac{2\pi}{T}(2\tau)\right)\) \(\ldots\)(ii)",
    r"From equation (i) &amp; (ii)",
    r"\(A - 3a = A\left\{2\cos^2\left(\frac{2\pi}{T}\tau\right) - 1\right\}\)",
    "By solving \\(A = 2a\\)",
    r"From equation (i) get \(A = 2a \Rightarrow T = 6\tau\)"))

q(85, "Mechanical Properties of Fluids",
  p(r"On heating water, bubbles being formed at the bottom of the vessel detach and rise. Take the bubbles to be spheres of radius R and making a circular contact of radius r with the bottom of the vessel. If \(r \ll R\), and the surface tension of water is T, value of r just before bubbles detach is -",
    r"(density of water is \(\rho_w\))",
    img(85, 37, (790, 175, 905, 330), "a vessel of water with a spherical bubble of radius R resting on the bottom, touching it over a circular patch of radius r (width 2r)")),
  opts(r"\(R^2\sqrt{\frac{\rho_w g}{6T}}\)", r"\(R^2\sqrt{\frac{\rho_w g}{T}}\)",
       r"\(R^2\sqrt{\frac{3\rho_w g}{T}}\)", r"\(R^2\sqrt{\frac{\rho_w g}{3T}}\)"),
  ["A", "B", "C", "D"],
  p("When it detach",
    img(85, 37, (745, 650, 955, 860), "the bubble with its circular contact of radius r at the bottom; the buoyant force B acts upward through the centre, the surface tension forces T act along the surface at the contact circle, making an angle theta with the horizontal, where sin theta = r/R"),
    r"So, \(B = T(2\pi r)\sin\theta\) \(\quad\left(\sin\theta = \frac{r}{R}\right)\)",
    r"\(\frac{4}{3}\pi R^3\rho_w g = T(2\pi r) \times \frac{r}{R}\)",
    r"\(= \frac{2T}{R}(\pi r^2)\)",
    r"\(r = R^2\sqrt{\frac{2\rho_w g}{3T}}\) (None)"),
  status="BONUS",
  key="Career Point: Bonus (none of the options)",
  note="Bonus: the working gives r = R^2 √(2ρ_w g / 3T), which is none of the four options.")

at(38)

q(86, "System of Particles and Rotational Motion",
  p(r"A mass ‘m’ is supported by a massless string wound around a uniform hollow cylinder of mass m and radius R. If the string does not slip on the cylinder, with what acceleration will the mass fall on release ?".replace(r"‘", "‘").replace(r"’", "’"),
    img(86, 38, (255, 335, 435, 520), "a uniform hollow cylinder of mass m and radius R pivoted at its centre with a string wound round it; the string hangs from the right edge and carries a block of mass m")),
  opts(r"\(\frac{g}{2}\)", r"\(\frac{5g}{6}\)", r"\(g\)", r"\(\frac{2g}{3}\)"),
  ["A"],
  p(img(86, 38, (255, 755, 435, 1010), "the free-body diagram: the cylinder with the string tension T acting downward at its right edge, and the block of mass m with tension T upward, its weight mg downward and acceleration a downward"),
    "For translatory motion of block",
    r"\(mg - T = ma\) \(\ldots\)(i)",
    "for cylinder",
    r"\(\tau = T \cdot R = I\alpha\) \(\ldots\)(ii)",
    r"\(TR = (mR^2)\frac{a}{R}\) or \(T = ma\) \(\ldots\)(iii)",
    "By adding equation (i) &amp; (iii)",
    r"\(mg = 2ma\)  \(a = \frac{g}{2}\)"))

q(87, "Electromagnetic Waves",
  p("During the propagation of electromagnetic waves in a medium -"),
  opts("Electric energy density is half of the magnetic energy density",
       "Electric energy density is equal to the magnetic energy density",
       "Both electric and magnetic energy densities are zero",
       "Electric energy density is double of the magnetic energy density"),
  ["B"],
  p(r"\(U_E = \frac{1}{2}\epsilon_0E^2\)",
    r"\(U_B = \frac{B^2}{2\mu_0}\)",
    r"\(\frac{U_E}{U_B} = \frac{\frac{1}{2}\epsilon_0E^2}{\frac{B^2}{2\mu_0}} = \epsilon_0\mu_0\left(\frac{E}{B}\right)^2\)",
    r"\(= \left(\frac{1}{C^2}\right)(C)^2 = 1\)",
    r"\(\therefore U_E = U_B\)"))

at(39)

q(88, "Thermal Properties of Matter",
  p(r"Three rods of Copper, Brass and Steel are welded together to form a Y-shaped structure. Area of cross-section of each rod = 4 cm\(^2\). End of copper rod is maintained at 100°C where as ends of brass and steel are kept at 0°C. Lengths of the copper, brass and steel rods are 46, 13 and 12 cms respectively. The rods are thermally insulated from surroundings except at ends. Thermal conductivities of copper, brass and steel are 0.92, 0.26 and 0.12 CGS units respectively. Rate of heat flow through copper rod is -"),
  opts("2.4 cal/s", "4.8 cal/s", "6.0 cal/s", "1.2 cal/s"),
  ["B"],
  p(img(88, 39, (225, 800, 475, 1055), "a Y-shaped junction O: the copper rod AO at 100 degrees C joins the brass rod OB (end B at 0 degrees C) and the steel rod OC (end C at 0 degrees C); heat flows H_Cu into O and H_B, H_S out of it"),
    r"AO \(\rightarrow\) copper rod;  BO \(\rightarrow\) Brass rod",
    r"OC \(\rightarrow\) Steel rod",
    r"Area of cross section \(A = 4\ \text{cm}^2 = 4 \times 10^{-4}\ \text{m}^2\)",
    r"\(t_A = 100^\circ\text{C},\ t_B = 0^\circ\text{C},\ t_C = 0^\circ\text{C}\)",
    r"\(\ell_{Cu} = 46\) cm, \(\ell_B = 13\) cm, \(\ell_S = 12\) cm",
    r"\(k_{Cu} = 0.92,\ k_B = 0.26,\ k_S = 0.12\)",
    r"Let temperature of junction point \(= t\)",
    r"\(H_{Cu} = H_B + H_S\)",
    r"\(\frac{k_{Cu}A(t_A - t)}{\ell_{Cu}} = \frac{k_BA(t - t_B)}{\ell_B} + \frac{k_SA(t - t_C)}{\ell_S}\)",
    r"\(\frac{0.92(100 - t)}{46} = \frac{0.26(t - 0)}{13} + \frac{0.12(t - 0)}{12}\)",
    r"\(0.02\,(100 - t) = 0.02\,(t) + 0.01\,t\)",
    r"\(2 = 0.05\,t\)",
    r"\(t = \frac{200}{0.05} = 40^\circ\text{C}\)",
    r"\(H_{Cu} = \frac{k_{Cu}A(100 - 40)}{\ell_{Cu}} = \frac{0.92 \times 4 \times 60}{46}\)",
    r"\(H_{Cu} = 4.80\) cal/s"))

q(89, "Atoms",
  p(r"Hydrogen (\(_1\mathrm{H}^1\)), Deuterium (\(_1\mathrm{H}^2\)), singly ionised Helium (\(_2\mathrm{He}^4\))\(^+\) and doubly ionised lithium (\(_3\mathrm{Li}^6\))\(^{++}\) all have one electron around the nucleus. Consider and electron transition from n = 2 to n = 1. If the wavelengths of emitted radiation are \(\lambda_1\), \(\lambda_2\), \(\lambda_3\) and \(\lambda_4\) respectively then approximately which one of the following is correct ?"),
  opts(r"\(\lambda_1 = 2\lambda_2 = 2\lambda_3 = \lambda_4\)", r"\(\lambda_1 = \lambda_2 = 4\lambda_3 = 9\lambda_4\)",
       r"\(\lambda_1 = 2\lambda_2 = 3\lambda_3 = 4\lambda_4\)", r"\(4\lambda_1 = 2\lambda_2 = 2\lambda_3 = \lambda_4\)"),
  ["B"],
  p(r"\(\frac{1}{\lambda} = Rz^2\left[\frac{1}{n_L^2} - \frac{1}{n_H^2}\right]\)",
    r"\(\frac{1}{\lambda z^2} = R\left[\frac{1}{n_L^2} - \frac{1}{n_H^2}\right]\)",
    "For all atoms RHS is same",
    r"So \(\lambda z^2 = \text{constant}\)",
    r"\(\lambda_1(1)^2 = \lambda_2(1)^2 = \lambda_3(2)^2 = \lambda_4(3)^2\)",
    r"\(\lambda_1 = \lambda_2 = 4\lambda_3 = 9\lambda_4\)"))

at(40)

q(90, "Work, Energy and Power",
  p(r"When a rubber-band is stretched by a distance x, it exerts a restoring force of magnitude \(F = ax + bx^2\) where a and b are constants. The work done in stretching the unstretched rubber-band by L is -"),
  opts(r"\(\frac{1}{2}(aL^2 + bL^3)\)", r"\(\frac{aL^2}{2} + \frac{bL^3}{3}\)",
       r"\(\frac{1}{2}\left(\frac{aL^2}{2} + \frac{bL^3}{3}\right)\)", r"\(aL^2 + bL^3\)"),
  ["B"],
  p(r"\(W = \int F\,dx\)",
    r"\(= \int_0^L (ax + bx^2)\,dx\)",
    r"\(= \frac{aL^2}{2} + \frac{bL^3}{3}\)"))

paper.save()
