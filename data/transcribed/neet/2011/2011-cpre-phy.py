"""AIPMT (NEET) 2011 Preliminary, Code A, Physics (Q1 - Q50 as printed), from the original paper with hints and solutions (Aakash Institute)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-cpre-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"The dimensions of \((\mu_0\varepsilon_0)^{-\frac{1}{2}}\) are"),
  opts(r"\(\left[L^{-\frac{1}{2}}T^{\frac{1}{2}}\right]\)", r"\(\left[L^{\frac{1}{2}}T^{-\frac{1}{2}}\right]\)", r"\([L^{-1}T]\)", r"\([LT^{-1}]\)"),
  ["D"],
  p("Given expression is that of speed of light."))

q(2, "System of Particles and Rotational Motion",
  p(r"The moment of inertia of a thin uniform rod of mass \(M\) and length \(L\) about an axis passing through its midpoint and perpendicular to its length is \(I_0\). Its moment of inertia about an axis passing through one of its ends and perpendicular to its length is"),
  opts(r"\(I_0 + ML^2\)", r"\(I_0 + \frac{ML^2}{2}\)", r"\(I_0 + \frac{ML^2}{4}\)", r"\(I_0 + 2ML^2\)"),
  ["C"],
  p(r"\(I = I_{CM} + Mh^2\)", "(Parallel axis theorem)"))

q(3, "Motion in a Straight Line",
  p(r"A boy standing at the top of a tower of 20 m height drops a stone. Assuming \(g = 10\ \mathrm{ms^{-2}}\), the velocity with which it hits the ground is"),
  opts("5.0 m/s", "10.0 m/s", "20.0 m/s", "40.0 m/s"),
  ["C"],
  p(r"\(v = \sqrt{2gh} = \sqrt{2 \times 10 \times 20} = 20\) m/s"))

at(3)

q(4, "Laws of Motion",
  p(r"A person of mass 60 kg is inside a lift of mass 940 kg and presses the button on control panel. The lift starts moving upwards with an acceleration 1.0 m/s<sup>2</sup>. If \(g = 10\ \mathrm{ms^{-2}}\), the tension in the supporting cable is"),
  opts("1200 N", "8600 N", "9680 N", "11000 N"),
  ["D"],
  p(r"\(T = (M + m)(g + a) = (940 + 60)(10 + 1) = 11000\) N"))

q(5, "Work, Energy and Power",
  p("A body projected vertically from the earth reaches a height equal to earth's radius before returning to the earth. The power exerted by the gravitational force is greatest"),
  opts("At the instant just after the body is projected", "At the highest position of the body",
       "At the instant just before the body hits the earth", "It remains constant all through"),
  ["C"],
  p(r"\(P = \vec{F}\cdot\vec{v} = Fv\cos\theta\)", r"Just before hitting \(\theta\) is zero and both \(F\), \(v\) are maximum."))

q(6, "System of Particles and Rotational Motion",
  p(r"The instantaneous angular position of a point on a rotating wheel is given by the equation \(\theta(t) = 2t^3 - 6t^2\). The torque on the wheel becomes zero at"),
  opts(r"\(t = 2\) s", r"\(t = 1\) s", r"\(t = 0.2\) s", r"\(t = 0.25\) s"),
  ["B"],
  p(r"Torque zero means \(\alpha\) is zero", r"\(\therefore \frac{d^2\theta}{dt^2} = 0 \Rightarrow 12t - 12 = 0 \therefore t = 1\) second"))

q(7, "Motion in a Plane",
  p(r"A particle moves in a circle of radius 5 cm with constant speed and time period \(0.2\pi\) s. The acceleration of the particle is"),
  opts(r"5 m/s<sup>2</sup>", r"15 m/s<sup>2</sup>", r"25 m/s<sup>2</sup>", r"36 m/s<sup>2</sup>"),
  ["A"],
  p(r"\(a = \omega^2 R = \left(\frac{2\pi}{0.2\pi}\right)^2 (5 \times 10^{-2}) = 5\) m/s<sup>2</sup>"))

q(8, "Laws of Motion",
  p(r"A body of mass \(M\) hits normally a rigid wall with velocity \(V\) and bounces back with the same velocity. The impulse experienced by the body is"),
  opts("Zero", r"\(MV\)", r"\(1.5\,MV\)", r"\(2\,MV\)"),
  ["D"],
  p(r"Impulse \(= MV - (-MV) = 2MV\)"))

at(4)

q(9, "Gravitation",
  p(r"A planet moving along an elliptical orbit is closest to the sun at a distance \(r_1\) and farthest away at a distance of \(r_2\). If \(v_1\) and \(v_2\) are the linear velocities at these points respectively. Then the ratio \(\frac{v_1}{v_2}\) is"),
  opts(r"\(\frac{r_1}{r_2}\)", r"\(\left(\frac{r_1}{r_2}\right)^2\)", r"\(\frac{r_2}{r_1}\)", r"\(\left(\frac{r_2}{r_1}\right)^2\)"),
  ["C"],
  p(r"\(v_1 r_1 = v_2 r_2\) (\(\because\) angular momentum is constant)"))

q(10, "Nuclei",
  p(r"A radioactive nucleus of mass \(M\) emits a photon of frequency \(\nu\) and the nucleus recoils. The recoil energy will be"),
  opts(r"\(h\nu\)", r"\(Mc^2 - h\nu\)", r"\(\frac{h^2\nu^2}{2Mc^2}\)", "Zero"),
  ["C"],
  p(r"\(E = \frac{(\text{momentum})^2}{2M} = \frac{\left(\frac{h\nu}{c}\right)^2}{2M}\)"))

q(11, "Work, Energy and Power",
  p("The potential energy of a system increases if work is done"),
  opts("Upon the system by a conservative force", "Upon the system by a non-conservative force",
       "By the system against a conservative force", "By the system against a non-conservative force"),
  ["C"],
  p("By definition"))

q(12, "Motion in a Plane",
  p("A body is moving with velocity 30 m/s towards east. After 10 seconds its velocity becomes 40 m/s towards north. The average acceleration of the body is"),
  opts(r"5 m/s<sup>2</sup>", r"1 m/s<sup>2</sup>", r"7 m/s<sup>2</sup>", r"\(\sqrt{7}\) m/s<sup>2</sup>"),
  ["A"],
  p(r"\(a = \frac{|\vec{v}_f - \vec{v}_i|}{t} = \frac{\sqrt{30^2 + 40^2}}{10} = 5\) m/s<sup>2</sup>"))

q(13, "Motion in a Plane",
  p(r"A missile is fired for maximum range with an initial velocity of 20 m/s. If \(g = 10\ \mathrm{m/s^2}\), the range of the missile is"),
  opts("20 m", "40 m", "50 m", "60 m"),
  ["B"],
  p(r"\(R_{max} = \frac{u^2}{g} = \frac{(20)^2}{10} = 40\) m"))

at(5)

q(14, "Work, Energy and Power",
  p(r"Force \(F\) on a particle moving in a straight line varies with distance \(d\) as shown in the figure. The work done on the particle during its displacement of 12 m is",
    img(14, 5, (400, 120, 780, 320), "graph of force F in newtons against distance d in metres: F is 0 up to 3 m, 2 N from 3 m to 7 m, then falls linearly to zero at 12 m")),
  opts("13 J", "18 J", "21 J", "26 J"),
  ["A"],
  p(r"Work = Area under \((F - d)\) graph", "= 8 + 5 = 13 J"))

q(15, "Electric Charges and Fields",
  p(r"A charge \(Q\) is enclosed by a Gaussian spherical surface of radius \(R\). If the radius is doubled, then the outward electric flux will"),
  opts("Be doubled", "Increase four times", "Be reduced to half", "Remain the same"),
  ["D"],
  p(r"\(\phi_E = \frac{Q_{enclosed}}{\varepsilon_0}\), \(Q_{enclosed}\) remains unchanged"))

q(16, "Electrostatic Potential and Capacitance",
  p(r"Four electric charges \(+q\), \(+q\), \(-q\) and \(-q\) are placed at the corners of a square of side \(2L\) (see figure). The electric potential at point \(A\), midway between the two charges \(+q\) and \(+q\), is",
    img(16, 5, (470, 950, 740, 1140), "a square of side 2L with charges +q at the top left and bottom left corners and -q at the top right and bottom right corners; point A is midway between the two +q charges on the left side")),
  opts("Zero", r"\(\frac{1}{4\pi\varepsilon_0}\frac{2q}{L}(1 + \sqrt{5})\)", r"\(\frac{1}{4\pi\varepsilon_0}\frac{2q}{L}\left(1 + \frac{1}{\sqrt{5}}\right)\)",
       r"\(\frac{1}{4\pi\varepsilon_0}\frac{2q}{L}\left(1 - \frac{1}{\sqrt{5}}\right)\)"),
  ["D"],
  p(r"\(V = \frac{2Q}{4\pi\varepsilon_0 L} - \frac{2Q}{4\pi\varepsilon_0 L\sqrt{5}} = \frac{2Q}{4\pi\varepsilon_0 L}\left[1 - \frac{1}{\sqrt{5}}\right]\) volt"))

at(6)

q(17, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate condenser has a uniform electric field \(E\) (V/m) in the space between the plates. If the distance between the plates is \(d\) (m) and area of each plate is \(A\) (m<sup>2</sup>) the energy (joules) stored in the condenser is"),
  opts(r"\(\frac{1}{2}\varepsilon_0 E^2 Ad\)", r"\(E^2 Ad/\varepsilon_0\)", r"\(\frac{1}{2}\varepsilon_0 E^2\)", r"\(\varepsilon_0 EAd\)"),
  ["A"],
  p(r"Direct formula : (energy density = \(\frac{1}{2}\varepsilon_0 E^2\)) \(\times\) volume"))

q(18, "Current Electricity",
  p(r"If power dissipated in the 9 \(\Omega\) resistor in the circuit shown is 36 Watt, the potential difference across the 2 \(\Omega\) resistor is",
    img(18, 6, (470, 375, 720, 610), "a circuit with a battery V in series with a 2 ohm resistor and a parallel combination of a 9 ohm and a 6 ohm resistor")),
  opts("2 Volt", "4 Volt", "8 Volt", "10 Volt"),
  ["D"],
  p(r"Current in 9 \(\Omega\) is 2 A, so that in 6 \(\Omega\) is 3 A. Total current is 2 + 3 = 5 A. Potential drop = 5 \(\times\) 2 = 10 V"))

q(19, "Current Electricity",
  p(r"A current of 2 A flows through a 2 \(\Omega\) resistor when connected across a battery. The same battery supplies a current of 0.5 A when connected across a 9 \(\Omega\) resistor. The internal resistance of the battery is"),
  opts(r"1 \(\Omega\)", r"0.5 \(\Omega\)", r"1/3 \(\Omega\)", r"1/4 \(\Omega\)"),
  ["C"],
  p(r"\(2 = \frac{\varepsilon}{2 + r}\)", r"\(0.5 = \frac{\varepsilon}{9 + r}\)", r"or, \(\frac{2}{0.5} = \frac{9 + r}{2 + r}\) \(\therefore r = \frac{1}{3}\ \Omega\)"))

q(20, "Current Electricity",
  p("The rate of increase of thermo e.m.f. with temperature at the neutral temperature of a thermocouple"),
  opts("Is negative", "Is positive", "Is zero", "Depends upon the choice of the two materials of the thermocouple"),
  ["C"],
  p("Slope is zero at neutral temperature."),
  note="Syllabus: Thermoelectric effects (not in the NEET 2026 syllabus)")

at(7)

q(21, "Moving Charges and Magnetism",
  p(r"A current carrying closed loop in the form of a right angle isosceles triangle \(ABC\) is placed in a uniform magnetic field acting along \(AB\). If the magnetic force on the arm \(BC\) is \(\vec{F}\), the force on the arm \(AC\) is",
    img(21, 7, (460, 115, 740, 350), "right angled isosceles triangle ABC with the right angle at B, A above B and C to the right of B")),
  opts(r"\(\sqrt{2}\,\vec{F}\)", r"\(-\sqrt{2}\,\vec{F}\)", r"\(-\vec{F}\)", r"\(\vec{F}\)"),
  ["C"],
  p(r"\(\vec{F} = I\vec{L} \times \vec{B}\)"))

q(22, "Nuclei",
  p(r"The power obtained in a reactor using U<sup>235</sup> disintegration is 1000 kW. The mass decay of U<sup>235</sup> per hour is"),
  opts("1 microgram", "10 microgram", "20 microgram", "40 microgram"),
  ["D"],
  p(r"\(E = mc^2\)", r"\(1000 \times 10^3 \times 3600 = m(3 \times 10^8)^2\)"))

q(23, "Magnetism and Matter",
  p("There are four light-weight-rod samples, A, B, C, D separately suspended by threads. A bar magnet is slowly brought near each sample and the following observations are noted",
    "(i) A is feebly repelled", "(ii) B is feebly attracted", "(iii) C is strongly attracted", "(iv) D remains unaffected",
    "Which one of the following is true?"),
  opts("A is of a non-magnetic material", "B is of a paramagnetic material", "C is of a diamagnetic material", "D is of a ferromagnetic material"),
  ["B"],
  p("Diamagnetic will be feebly repelled. Paramagnetic will be feebly attracted. Ferromagnetic will be strongly attracted."))

q(24, "Electromagnetic Waves",
  p(r"The electric and the magnetic field, associated with an e.m. wave, propagating along the \(+z\)-axis, can be represented by"),
  opts(r"\(\left[\vec{E} = E_0\hat{j},\ \vec{B} = B_0\hat{k}\right]\)", r"\(\left[\vec{E} = E_0\hat{i},\ \vec{B} = B_0\hat{j}\right]\)",
       r"\(\left[\vec{E} = E_0\hat{k},\ \vec{B} = B_0\hat{i}\right]\)", r"\(\left[\vec{E} = E_0\hat{j},\ \vec{B} = B_0\hat{i}\right]\)"),
  ["B"],
  p(r"\(\vec{E} \times \vec{B}\) points in the direction of wave propagation."))

at(8)

q(25, "Moving Charges and Magnetism",
  p("A uniform electric field and a uniform magnetic field are acting along the same direction in a certain region. If an electron is projected in the region such that its velocity is pointed along the direction of fields, then the electron"),
  opts("Will turn towards left of direction of motion", "Will turn towards right of direction of motion", "Speed will decrease", "Speed will increase"),
  ["C"],
  p(r"\(B\) field will not apply any force. \(E\) field will apply a force opposite to velocity of the electron hence, speed will decrease."))

q(26, "Electromagnetic Induction",
  p(r"The current \(i\) in a coil varies with time as shown in the figure. The variation of induced emf with time would be",
    img(26, 8, (400, 375, 790, 535), "graph of current i against time t: i rises linearly from 0 to a maximum at T/4, stays constant until T/2, falls linearly to zero at 3T/4, and stays zero until T")),
  opts(img(26, 8, (165, 585, 495, 775), "emf against time graph: positive constant from 0 to T/4, zero from T/4 to T/2, negative constant from T/2 to 3T/4, zero until T"),
       img(26, 8, (635, 585, 965, 775), "emf against time graph: negative constant from 0 to T/4, zero from T/4 to T/2, positive constant from T/2 to 3T/4, zero until T"),
       img(26, 8, (165, 825, 495, 1010), "emf against time graph: two rising sawtooth ramps, each from zero up to a maximum then dropping, in 0 to T/4 and T/2 to 3T/4"),
       img(26, 8, (635, 825, 965, 1010), "emf against time graph: two falling sawtooth ramps, each from zero down to a minimum then returning, in 0 to T/4 and T/2 to 3T/4")),
  ["B"],
  p(r"\(\varepsilon \propto -\frac{di}{dt}\)"))

q(27, "Alternating Current",
  p(r"In an ac circuit an alternating voltage \(e = 200\sqrt{2}\sin 100t\) volts is connected to capacitor of capacity 1 \(\mu\)F. The r.m.s. value of the current in the circuit is"),
  opts("20 mA", "10 mA", "100 mA", "200 mA"),
  ["A"],
  p(r"\(I_{RMS} = \frac{\varepsilon_0/\sqrt{2}}{1/\omega C} = 200 \times 100 \times 10^{-6}\) A"))

at(9)

q(28, "Alternating Current",
  p(r"A ac voltage is applied to a resistance \(R\) and inductor \(L\) in series. If \(R\) and the inductive reactance are both equal to 3 \(\Omega\), the phase difference between the applied voltage and the current in the circuit is"),
  opts("Zero", r"\(\pi/6\)", r"\(\pi/4\)", r"\(\pi/2\)"),
  ["C"],
  p(r"\(\tan\theta = \frac{X_L}{R} = 1\) \(\therefore \phi = 45^\circ\) or \(\pi/4\)"))

q(29, "Thermodynamics",
  p(r"When 1 kg of ice at 0\(^\circ\)C melts to water at 0\(^\circ\) C, the resulting change in its entropy, taking latent heat of ice to be 80 cal/\(^\circ\)C is"),
  opts("293 cal/K", "273 cal/K", r"\(8 \times 10^4\) cal/K", "80 cal/K"),
  ["A"],
  p(r"\(\Delta S = \frac{\Delta Q}{T} = \frac{80 \times 1000}{273} \approx 293\) cal/K"))

q(30, "Thermodynamics",
  p("During an isothermal expansion, a confined ideal gas does −150 J of work against its surroundings. This implies that"),
  opts("150 J of heat has been added to the gas", "150 J of heat has been removed from the gas", "300 J of heat has been added to the gas",
       "No heat is transferred because the process is isothermal"),
  ["B"],
  p(r"\(\Delta Q = \Delta U + \Delta W\)", r"\(\Delta Q = 0 - 150\) J", "So, heat has been given by the system"))

q(31, "Oscillations",
  p("A particle of mass m is released from rest and follows a parabolic path as shown. Assuming that the displacement of the mass from the origin is small, which graph correctly depicts the position of the particle as a function of time?",
    img(31, 9, (420, 925, 780, 1090), "graph of v(x) against x: an upward-opening parabola with its minimum at the origin, and a particle of mass m on its right branch")),
  opts(img(31, 9, (170, 1095, 430, 1245), "x(t) against t: a sine curve starting at the origin, first rising to a maximum then falling below zero then rising again"),
       img(31, 9, (635, 1095, 900, 1245), "x(t) against t: a sine curve starting at the origin, first falling below zero then rising to a maximum"),
       img(31, 9, (170, 1250, 430, 1395), "x(t) against t: a triangular wave starting at the origin, rising linearly to a peak then falling linearly below zero"),
       img(31, 9, (635, 1255, 900, 1400), "x(t) against t: a triangular wave starting above zero, falling linearly to a minimum then rising to a peak")),
  ["B"],
  p("Motion given here is SHM starting from rest."))

at(10)

q(32, "Waves",
  p(r"Two waves are represented by the equations \(y_1 = a\sin(\omega t + kx + 0.57)\) m and \(y_2 = a\cos(\omega t + kx)\) m, where \(x\) is in meter and \(t\) in s. The phase difference between them is"),
  opts("0.57 radian", "1.0 radian", "1.25 radian", "1.57 radian"),
  ["B"],
  p(r"\(y_2 = a\sin\left(\omega t + kx + \frac{\pi}{2}\right)\)", r"\(y_1 = a\sin(\omega t + kx + 0.57)\)", r"Phase difference \(= \frac{\pi}{2} - 0.57 = 1\) radian"))

q(33, "Oscillations",
  p("Out of the following functions representing motion of a particle which represents SHM?",
    r"(A) \(y = \sin\omega t - \cos\omega t\)",
    r"(B) \(y = \sin^3\omega t\)",
    r"(C) \(y = 5\cos\left(\frac{3\pi}{4} - 3\omega t\right)\)",
    r"(D) \(y = 1 + \omega t + \omega^2 t^2\)"),
  opts("Only (A) and (B)", "Only (A)", "Only (D) does not represent SHM", "Only (A) and (C)"),
  ["D"],
  p(r"For SHM, \(\frac{d^2y}{dt^2} \propto -y\)"))

q(34, "Waves",
  p("Sound waves travel at 350 m/s through a warm air and at 3500 m/s through brass. The wavelength of a 700 Hz acoustic wave as it enters brass from warm air"),
  opts("Decreases by a factor 20", "Decreases by a factor 10", "Increases by a factor 20", "Increases by a factor 10"),
  ["D"],
  p(r"\(\because\) frequency is same in both the medium", r"\(\therefore \lambda \propto\) speed"))

q(35, "Electromagnetic Waves",
  p("The decreasing order of wavelength of infrared, microwave, ultraviolet and gamma rays is"),
  opts("Infrared, microwave, ultraviolet, gamma rays", "Microwave, infrared, ultraviolet, gamma rays",
       "Gamma rays, ultraviolet, infrared, microwaves", "Microwaves, gamma rays, infrared, ultraviolet"),
  ["B"],
  p("Fact based question"))

q(36, "Atoms",
  p(r"The wavelength of the first line of Lyman series for hydrogen atom is equal to that of the second line of Balmer series for a hydrogen like ion. The atomic number \(Z\) of hydrogen like ion is"),
  opts("2", "3", "4", "1"),
  ["A"],
  p(r"\(\left(1 - \frac{1}{4}\right) = Z^2\left[\frac{1}{4} - \frac{1}{16}\right]\)", r"\(\therefore Z = 2\)"))

at(11)

q(37, "Ray Optics and Optical Instruments",
  p("Which of the following is not due to total internal reflection?"),
  opts("Brilliance of diamond", "Working of optical fibre", "Difference between apparent and real depth of a pond", "Mirage on hot summer days"),
  ["C"],
  p("Real & apparent depth are explained on the basis of refraction only. TIR not involved here."))

q(38, "Ray Optics and Optical Instruments",
  p("A biconvex lens has a radius of curvature of magnitude 20 cm. Which one of the following options describe best the image formed of an object of height 2 cm placed 30 cm from the lens?"),
  opts("Real, inverted, height = 1 cm", "Virtual, upright, height = 1 cm", "Virtual, upright, height = 0.5 cm", "Real, inverted, height = 4 cm"),
  ["D"],
  p(r"In general we have assumed \(\mu = 1.5\) so, \(f = 20\) cm and calculate \(v = 60\) cm",
    r"so, magnification is \(\frac{v}{u} = -2\)", r"\(\frac{|h_i|}{|h_o|} = 2\)", r"\(|h_i| = 2 \times |h_o|\)"))

q(39, "Dual Nature of Radiation and Matter",
  p("In photoelectric emission process from a metal of work function 1.8 eV, the kinetic energy of most energetic electrons is 0.5 eV. The corresponding stopping potential is"),
  opts("2.3 V", "1.8 V", "1.3 V", "0.5 V"),
  ["D"],
  p(r"\(eV = KE_{max}\)"))

q(40, "Dual Nature of Radiation and Matter",
  p("Electrons used in an electron microscope are accelerated by a voltage of 25 kV. If the voltage is increased to 100 kV then the de-Broglie wavelength associated with the electrons would"),
  opts("Increase by 4 times", "Increase by 2 times", "Decrease by 2 times", "Decrease by 4 times"),
  ["C"],
  p(r"\(\lambda \propto \frac{1}{\sqrt{\text{volt}}}\)"))

q(41, "Dual Nature of Radiation and Matter",
  p("Light of two different frequencies whose photons have energies 1 eV and 2.5 eV respectively illuminate a metallic surface whose work function is 0.5 eV successively. Ratio of maximum speeds of emitted electrons will be"),
  opts("1 : 5", "1 : 4", "1 : 2", "1 : 1"),
  ["C"],
  p(r"\(\frac{v_1}{v_2} = \sqrt{\frac{1 - 0.5}{2.5 - 0.5}} = \frac{1}{2}\)"))

at(12)

q(42, "Dual Nature of Radiation and Matter",
  p("In Davisson and Germer experiment, the velocity of electrons emitted from the electron gun can be increased by"),
  opts("Decreasing the potential difference between the anode and filament", "Increasing the potential difference between the anode and filament",
       "Increasing the filament current", "Decreasing the filament current"),
  ["B"],
  p("Fact"))

q(43, "Nuclei",
  p("The half life of a radioactive isotope X is 50 years. It decays to another element Y which is stable. The two elements X and Y were found to be in the ratio of 1 : 15 in a sample of a given rock. The age of the rock was estimated to be"),
  opts("100 years", "150 years", "200 years", "250 years"),
  ["C"],
  p(r"After \(t\) second fractional amount of X left is \(\frac{1}{16}\) or \(\left(\frac{1}{2}\right)^4\)", r"\(\therefore t = 4 \times T_{1/2}\)", r"\(t = 4 \times 50 = 200\) years"))

q(44, "Dual Nature of Radiation and Matter",
  p("Photoelectric emission occurs only when the incident light has more than a certain minimum"),
  opts("Frequency", "Power", "Wavelength", "Intensity"),
  ["A"],
  p("Concept of threshold frequency"))

q(45, "Nuclei",
  p("Fusion reaction takes place at high temperature because"),
  opts("Molecules break up at high temperature", "Nuclei break up at high temperature", "Atoms get ionised at high temperature",
       "Kinetic energy is high enough to overcome the coulomb repulsion between nuclei"),
  ["D"],
  p("Fact"))

q(46, "Nuclei",
  p(r"A nucleus \({}^{m}_{n}X\) emits one \(\alpha\) particle and two \(\beta\)-particles. The resulting nucleus is"),
  opts(r"\({}^{m-4}_{n-2}Y\)", r"\({}^{m-6}_{n-4}Z\)", r"\({}^{m-6}_{n}Z\)", r"\({}^{m-4}_{n}X\)"),
  ["D"],
  p(r"\(\alpha\) emission decreases mass number by 4 and atomic number by 2. One \(\beta^-\) emission increases atomic number by one but leaves mass number unchanged."))

at(13)

q(47, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A transistor is operated in common emitter configuration at \(V_C = 2\) V such that a change in the base current from 100 \(\mu\)A to 300 \(\mu\)A produces a change in the collector current from 10 mA to 20 mA. The current gain is"),
  opts("25", "50", "75", "100"),
  ["B"],
  p(r"Current gain \(\beta = \frac{(20 - 10) \times 10^{-3}}{(300 - 100) \times 10^{-6}} = 50\)"))

q(48, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("If a small amount of antimony is added to germanium crystal"),
  opts("Its resistance is increased", "It becomes a p-type semiconductor", "The antimony becomes an acceptor atom",
       "There will be more free electrons than hole in the semiconductor"),
  ["D"],
  p("Addition of antimony will make it an N-type semiconductor"))

q(49, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In forward biasing of the p-n junction"),
  opts("The positive terminal of the battery is connected to p-side and the depletion region becomes thin",
       "The positive terminal of the battery is connected to p-side and the depletion region becomes thick",
       "The positive terminal of the battery is connected to n-side and the depletion region becomes thin",
       "The positive terminal of the battery is connected to n-side and the depletion region becomes thick"),
  ["A"],
  p("Fact"))

q(50, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Symbolic representation of four logic gates are shown as",
    img(50, 13, (130, 1075, 800, 1235), "four logic gate symbols: (i) an OR gate, (ii) an AND gate, (iii) a NOT gate (triangle with a bubble), (iv) a NAND gate (AND gate with a bubble)"),
    "Pick out which ones are for AND, NAND and NOT gates, respectively :"),
  opts("(ii), (iv) and (iii)", "(ii), (iii) and (iv)", "(iii), (ii) and (i)", "(iii), (ii) and (iv)"),
  ["A"],
  p("Fact"))

paper.save()
