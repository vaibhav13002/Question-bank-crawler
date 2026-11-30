"""JEE Advanced 2011 Paper 1, Physics (Q24 - Q46 as printed), from the archived official paper with printed answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(10)

q(24, "Waves",
  p("A police car with a siren of frequency 8 kHz is moving with uniform velocity 36 km/hr towards a tall building which reflects the sound waves. The speed of sound in air is 320 m/s. The frequency of the siren heard by the car driver is"),
  opts("8.50 kHz", "8.25 kHz", "7.75 kHz", "7.50 kHz"),
  ["A"], None)

q(25, "Thermodynamics",
  p(r"5.6 liter of helium gas at STP is adiabatically compressed to 0.7 liter. Taking the initial temperature to be \(T_1\), the work done in the process is"),
  opts(r"\(\frac{9}{8}RT_1\)", r"\(\frac{3}{2}RT_1\)", r"\(\frac{15}{8}RT_1\)", r"\(\frac{9}{2}RT_1\)"),
  ["A"], None)

q(26, "Electric Charges and Fields",
  p(r"Consider an electric field \(\vec{E} = E_0\,\hat{x}\), where \(E_0\) is a constant. The flux through the shaded area (as shown in the figure) due to this field is",
    img(26, 10, (400, 895, 860, 1175), "a shaded parallelogram with corners (0,0,0), (0,a,0), (a,a,a) and (a,0,a) drawn in x, y, z axes")),
  opts(r"\(2E_0a^2\)", r"\(\sqrt{2}E_0a^2\)", r"\(E_0a^2\)", r"\(\frac{E_0a^2}{\sqrt{2}}\)"),
  ["C"], None)

at(11)

q(27, "Atoms",
  p(r"The wavelength of the first spectral line in the Balmer series of hydrogen atom is 6561 &Aring;. The wavelength of the second spectral line in the Balmer series of singly-ionized helium atom is"),
  opts("1215 &Aring;", "1640 &Aring;", "2430 &Aring;", "4687 &Aring;"),
  ["A"], None)

q(28, "Laws of Motion",
  p("A ball of mass (m) 0.5 kg is attached to the end of a string having length (L) 0.5 m. The ball is rotated on a horizontal circular path about vertical axis. The maximum tension that the string can bear is 324 N. The maximum possible value of angular velocity of ball (in radian/s) is",
    img(28, 11, (530, 465, 780, 780), "a ball of mass m on a string of length L hanging from a ceiling, moving on a horizontal circle about the vertical dashed axis")),
  opts("9", "18", "27", "36"),
  ["D"], None)

at(12)

q(29, "Current Electricity",
  p("A meter bridge is set-up as shown, to determine an unknown resistance 'X' using a standard 10 ohm resistor. The galvanometer shows null point when tapping-key is at 52 cm mark. The end-corrections are 1 cm and 2 cm respectively for the ends A and B. The determined value of 'X' is",
    img(29, 12, (370, 295, 880, 545), "a meter bridge with unknown resistance X and a 10 ohm resistor in the gaps, a battery across the ends A and B, and a galvanometer connected to the tapping key")),
  opts("10.2 ohm", "10.6 ohm", "10.8 ohm", "11.1 ohm"),
  ["B"], None)

q(30, "Electrostatic Potential and Capacitance",
  p(r"A 2 &mu;F capacitor is charged as shown in figure. The percentage of its stored energy dissipated after the switch S is turned to position 2 is",
    img(30, 12, (430, 740, 840, 1030), "a battery V and a 2 microfarad capacitor connected through a switch S; in position 2 the switch connects the capacitor to an uncharged 8 microfarad capacitor")),
  opts("0%", "20%", "75%", "80%"),
  ["D"], None)

at(13)

q(31, "Electrostatic Potential and Capacitance",
  p(r"A spherical metal shell A of radius \(R_A\) and a solid metal sphere B of radius \(R_B\) (\(\lt R_A\)) are kept far apart and each is given charge '+Q'. Now they are connected by a thin metal wire. Then"),
  opts(r"\(E_A^{inside} = 0\)", r"\(Q_A \gt Q_B\)", r"\(\frac{\sigma_A}{\sigma_B} = \frac{R_B}{R_A}\)", r"\(E_A^{on\ surface} \lt E_B^{on\ surface}\)"),
  ["A", "B", "C", "D"], None, multi=True)

q(32, "Moving Charges and Magnetism",
  p("An electron and a proton are moving on straight parallel paths with same velocity. They enter a semi-infinite region of uniform magnetic field perpendicular to the velocity. Which of the following statement(s) is/are true?"),
  opts("They will never come out of the magnetic field region.", "They will come out travelling along parallel paths.", "They will come out at the same time.", "They will come out at different times."),
  ["B", "C", "D"], None, multi=True, status="NEEDS_REVIEW",
  note="The paper prints three alternative answers: BC, BD, BCD. The fuller set BCD is stored. Check which the official key accepts (C and D contradict each other, so a single set cannot be right for both).")

at(14)

q(33, "Thermal Properties of Matter",
  p("A composite block is made of slabs A, B, C, D and E of different thermal conductivities (given in terms of a constant K) and sizes (given in terms of length, L) as shown in the figure. All slabs are of same width. Heat 'Q' flows only from left to right through the blocks. Then in steady state",
    img(33, 14, (370, 275, 900, 575), "a composite block: slab A (conductivity 2K) on the left from 0 to 1L and 4L tall, slabs B (3K), C (4K) and D (5K) stacked in the middle from 1L to 5L, slab E (6K) on the right from 5L to 6L; heat enters from the left")),
  opts("heat flow through A and E slabs are same.", "heat flow through slab E is maximum.", "temperature difference across slab E is smallest.", "heat flow through C = heat flow through B + heat flow through D."),
  ["A", "C", "D"], None, multi=True)

q(34, "Oscillations",
  p("A metal rod of length 'L' and mass 'm' is pivoted at one end. A thin disk of mass 'M' and radius 'R' (&lt; L) is attached at its center to the free end of the rod. Consider two ways the disc is attached: (case A) The disc is not free to rotate about its center and (case B) the disc is free to rotate about its center. The rod-disc system performs SHM in vertical plane after being released from the same displaced position. Which of the following statement(s) is (are) true?",
    img(34, 14, (530, 975, 740, 1195), "a rod pivoted at the top with a disc attached at its free end, displaced from the vertical dotted line")),
  opts("Restoring torque in case A = Restoring torque in case B", "Restoring torque in case A &lt; Restoring torque in case B", "Angular frequency for case A &gt; Angular frequency for case B.", "Angular frequency for case A &lt; Angular frequency for case B."),
  ["A", "D"], None, multi=True)

at(15)

PARA_35 = ("Phase space diagrams are useful tools in analyzing all kinds of dynamical problems. They are especially useful in studying the changes in motion as initial position and momentum are changed. Here we consider some simple dynamical systems in one-dimension. For such systems, phase space is a plane in which position is plotted along horizontal axis and momentum is plotted along vertical axis. The phase space diagram is x(t) vs. p(t) curve in this plane. The arrow on the curve indicates the time flow. For example, the phase space diagram for a particle moving with constant velocity is a straight line as shown in the figure. We use the sign convention in which position or momentum upwards (or to right) is positive and downwards (or to left) is negative.")
def para35(no):
    return p(PARA_35, img(no, 15, (340, 900, 780, 1230), "a phase space plot with position on the horizontal axis and momentum on the vertical axis; a horizontal straight line above the position axis with an arrow pointing right"))

at(16)

q(35, "Motion in a Straight Line",
  para35(35) + p("The phase space diagram for a ball thrown vertically up from ground is"),
  opts(img(35, 16, (210, 215, 500, 475), "a curve above the position axis, an arch from a point left of the origin up to a maximum on the momentum axis and down to a point right of the origin, with arrows pointing up on the left and down on the right"),
       img(35, 16, (650, 225, 980, 510), "a curve below the position axis, a trough, with arrows pointing down on the left and up on the right"),
       img(35, 16, (210, 555, 480, 850), "a half-ellipse to the left of the momentum axis, with arrows pointing up and to the left on the upper part and down and to the left on the lower part"),
       img(35, 16, (650, 535, 960, 850), "a half-ellipse to the right of the momentum axis, with arrows pointing right on the upper part and left on the lower part")),
  ["D"], None)

at(17)

q(36, "Oscillations",
  para35(36) + p("The phase space diagram for simple harmonic motion is a circle centered at the origin. In the figure, the two circles represent the same oscillator but for different initial conditions, and \\(E_1\\) and \\(E_2\\) are the total mechanical energies respectively. Then",
                 img(36, 17, (660, 145, 1100, 535), "two concentric circles in a momentum-position plane: the inner circle E2 has radius a and the outer circle E1 has radius 2a")),
  opts(r"\(E_1 = \sqrt{2}\,E_2\)", r"\(E_1 = 2E_2\)", r"\(E_1 = 4E_2\)", r"\(E_1 = 16E_2\)"),
  ["C"], None)

q(37, "Oscillations",
  para35(37) + p("Consider the spring-mass system, with the mass submerged in water, as shown in the figure. The phase space diagram for one cycle of this system is",
                 img(37, 17, (890, 625, 1050, 890), "a mass hanging from a spring fixed to the ceiling, submerged in a beaker of water")),
  opts(img(37, 17, (190, 785, 460, 1005), "a nearly circular curve in the momentum-position plane that with an arrow pointing up and left on its upper right part"),
       img(37, 17, (570, 780, 850, 1005), "a nearly circular curve in the momentum-position plane that with an arrow pointing down and left on its lower right part, the lower part drawn outside the upper part"),
       img(37, 17, (200, 1025, 470, 1240), "a nearly circular curve in the momentum-position plane with a small arrow pointing down and left on its lower right part, the lower part drawn inside"),
       img(37, 17, (570, 1010, 860, 1240), "a nearly circular curve in the momentum-position plane with an arrow pointing up and left on its upper right part, the lower part drawn outside")),
  ["B"], None)

at(18)

PARA_38 = ("A dense collection of equal number of electrons and positive ions is called neutral plasma. Certain solids containing fixed positive ions surrounded by free electrons can be treated as neutral plasma. Let 'N' be the number density of free electrons, each of mass 'm'. When the electrons are subjected to an electric field, they are displaced relatively away from the heavy positive ions. If the electric field becomes zero, the electrons begin to oscillate about the positive ions with a natural angular frequency '\\(\\omega_p\\)', which is called the plasma frequency. To sustain the oscillations, a time varying electric field needs to be applied that has an angular frequency \\(\\omega\\), where a part of the energy is absorbed and a part of it is reflected. As \\(\\omega\\) approaches \\(\\omega_p\\), all the free electrons are set to resonance together and all the energy is reflected. This is the explanation of high reflectivity of metals.")

q(38, "Units and Measurement",
  p(PARA_38, r"Taking the electronic charge as '\(e\)' and the permittivity as '\(\varepsilon_0\)', use dimensional analysis to determine the correct expression for \(\omega_p\)."),
  opts(r"\(\sqrt{\frac{Ne}{m\varepsilon_0}}\)", r"\(\sqrt{\frac{m\varepsilon_0}{Ne}}\)", r"\(\sqrt{\frac{Ne^2}{m\varepsilon_0}}\)", r"\(\sqrt{\frac{m\varepsilon_0}{Ne^2}}\)"),
  ["C"], None)

q(39, "Electromagnetic Waves",
  p(PARA_38, r"Estimate the wavelength at which plasma reflection will occur for a metal having the density of electrons \(N \approx 4 \times 10^{27}\ \mathrm{m^{-3}}\). Take \(\varepsilon_0 \approx 10^{-11}\) and \(m \approx 10^{-30}\), where these quantities are in proper SI units."),
  opts("800 nm", "600 nm", "300 nm", "200 nm"),
  ["B"], None)

at(19)

q(40, "System of Particles and Rotational Motion",
  p(r"A boy is pushing a ring of mass 2 kg and radius 0.5 m with a stick as shown in the figure. The stick applies a force of 2 N on the ring and rolls it without slipping with an acceleration of 0.3 m/s<sup>2</sup>. The coefficient of friction between the ground and the ring is large enough that rolling always occurs and the coefficient of friction between the stick and the ring is (P/10). The value of P is",
    img(40, 19, (430, 595, 830, 960), "a ring resting on the ground with a vertical stick touching it on its right side")),
  [], {"value": 4, "tolerance": 0}, None)

q(41, "Laws of Motion",
  p(r"A block is moving on an inclined plane making an angle \(45^\circ\) with the horizontal and the coefficient of friction is \(\mu\). The force required to just push it up the inclined plane is 3 times the force required to just prevent it from sliding down. If we define \(N = 10\mu\), then N is"),
  [], {"value": 5, "tolerance": 0}, None)

at(20)

q(42, "Electric Charges and Fields",
  p(r"Four point charges, each of +q, are rigidly fixed at the four corners of a square planar soap film of side '\(a\)'. The surface tension of the soap film is \(\gamma\). The system of charges and planar film are in equilibrium, and \(a = k\left[\frac{q^2}{\gamma}\right]^{1/N}\), where '\(k\)' is a constant. Then \(N\) is"),
  [], {"value": 3, "tolerance": 0}, None)

q(43, "Mechanical Properties of Solids",
  p(r"Steel wire of length 'L' at 40&deg;C is suspended from the ceiling and then a mass 'm' is hung from its free end. The wire is cooled down from 40&deg;C to 30&deg;C to regain its original length 'L'. The coefficient of linear thermal expansion of the steel is \(10^{-5}\)/&deg;C, Young's modulus of steel is \(10^{11}\) N/m<sup>2</sup> and radius of the wire is 1 mm. Assume that L &gt;&gt; diameter of the wire. Then the value of 'm' in kg is nearly"),
  [], {"value": 3, "tolerance": 0}, None)

q(44, "Nuclei",
  p(r"The activity of a freshly prepared radioactive sample is \(10^{10}\) disintegrations per second, whose mean life is \(10^9\) s. The mass of an atom of this radioisotope is \(10^{-25}\) kg. The mass (in mg) of the radioactive sample is"),
  [], {"value": 1, "tolerance": 0}, None)

at(21)

q(45, "Electromagnetic Induction",
  p(r"A long circular tube of length 10 m and radius 0.3 m carries a current \(I\) along its curved surface as shown. A wire-loop of resistance 0.005 ohm and of radius 0.1 m is placed inside the tube with its axis coinciding with the axis of the tube. The current varies as \(I = I_0\cos(300t)\) where \(I_0\) is constant. If the magnetic moment of the loop is \(N\mu_0 I_0 \sin(300t)\), then 'N' is",
    img(45, 21, (540, 340, 720, 710), "a long circular tube with a small wire loop inside, on the axis of the tube, and the current I along the curved surface")),
  [], {"value": 6, "tolerance": 0}, None)

q(46, "System of Particles and Rotational Motion",
  p(r"Four solid spheres each of diameter \(\sqrt{5}\) cm and mass 0.5 kg are placed with their centers at the corners of a square of side 4 cm. The moment of inertia of the system about the diagonal of the square is N &times; \(10^{-4}\) kg-m<sup>2</sup>, then N is"),
  [], {"value": 9, "tolerance": 0}, None)

paper.save()
