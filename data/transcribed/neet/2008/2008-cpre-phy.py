"""AIPMT 2008 Preliminary, Physics (Q1 - Q50 as printed), from the Easy Biology Class paper with printed answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2008-cpre-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Motion in a Plane",
  p(r"A particle of mass m is projected with velocity v making an angle of \(45^\circ\) with the horizontal from level ground. When the particle lands on the level ground the magnitude of the change in its momentum will be -"),
  opts(r"\(mv\sqrt{2}\)", "zero", "2 mv", r"\(mv/\sqrt{2}\)"),
  ["A"], None)

q(2, "Electromagnetic Induction",
  p(r"A long solenoid has 500 turns. When a current of 2 ampere is passed through it, the resulting magnetic flux linked with each turn of the solenoid is \(4 \times 10^{-3}\) Wb. The self-inductance of the solenoid is -"),
  opts("1.0 henry", "4.0 henry", "2.5 henry", "2.0 henry"),
  ["A"], None)

q(3, "Moving Charges and Magnetism",
  p(r"A particle of mass m, charge Q and kinetic energy T enters a transverse uniform magnetic field of induction \(\vec{B}\). After 3 seconds the kinetic energy of the particle will be -"),
  opts("T", "4 T", "3 T", "2 T"),
  ["A"], None)

q(4, "Motion in a Straight Line",
  p(r"The distance travelled by a particle starting from rest and moving with an acceleration \(\frac{4}{3}\) ms<sup>-2</sup>, in the third second is -"),
  opts(r"\(\frac{10}{3}\) m", r"\(\frac{19}{3}\) m", "6 m", "4 m"),
  ["A"], None)

q(5, "Dual Nature of Radiation and Matter",
  p(r"A particle of mass 1 mg has the same wavelength as an electron moving with a velocity of \(3 \times 10^6\) ms<sup>-1</sup>. The velocity of the particle is : (mass of electron = \(9.1 \times 10^{-31}\) kg)"),
  opts(r"\(3 \times 10^{-31}\) ms<sup>-1</sup>", r"\(2.7 \times 10^{-21}\) ms<sup>-1</sup>", r"\(2.7 \times 10^{-18}\) ms<sup>-1</sup>", r"\(9 \times 10^{-2}\) ms<sup>-1</sup>"),
  ["C"], None)

q(6, "Laws of Motion",
  p("Sand is being dropped on a conveyor belt at the rate of M kg/s. The force necessary to keep the belt moving with a constant velocity of v m/s will be -"),
  opts(r"\(\frac{Mv}{2}\) newton", "zero", "Mv newton", "2 Mv newton"),
  ["C"], None)

q(7, "Electric Charges and Fields",
  p("A thin conducting ring of radius R is given a charge + Q. The electric field at the centre O of the ring due to the charge on the part AKB of the ring is E. The electric field at the centre due to the charge on the part ACDB of the ring is -",
    img(7, 2, (745, 355, 965, 540), "a circular ring with points A at the top, B at the right, C at the left, D at the bottom, K on the arc between A and B, and centre O")),
  opts("E along KO", "3E along OK", "3 E along KO", "E along OK"),
  ["D"], None)

q(8, "Nuclei",
  p("Two nuclei have their mass numbers in the ratio of 1 : 3. The ratio of their nuclear densities would be -"),
  opts(r"\((3)^{1/3} : 1\)", "1 : 1", "1 : 3", "3 : 1"),
  ["B"], None)

q(9, "Nuclei",
  p(r"If M (A, Z), \(M_p\) and \(M_n\) denote the masses of the nucleus \({}^{A}_{Z}X\), proton and neutron respectively in units of u (1u = 931.5 MeV/\(C^2\)) and BE represents its bonding energy in MeV, then -"),
  opts(r"\(M(A, Z) = ZM_p + (A - Z)M_n - BE\)",
       r"\(M(A, Z) = ZM_p + (A - Z)M_n + BE/C^2\)",
       r"\(M(A, Z) = ZM_p + (A - Z)M_n - BE/C^2\)",
       r"\(M(A, Z) = ZM_p + (A - Z)M_n + BE\)"),
  ["C"], None)

q(10, "Motion in a Straight Line",
  p(r"A particle moves in a straight line with a constant acceleration. It changes its velocity from 10 ms<sup>-1</sup> to 20 ms<sup>-1</sup> while passing through a distance 135 m in t second. The value of t is -"),
  opts("12", "9", "10", "1.8"),
  ["B"], None)

q(11, "Motion in a Straight Line",
  p("A particle shows distance-time curve as given in this figure. The maximum instantaneous velocity of the particle is around the point :",
    img(11, 2, (765, 1250, 955, 1385), "distance against time curve with points A, B, C and D, rising slowly near A, steeply between B and C, and flattening towards D")),
  opts("D", "A", "B", "C"),
  ["D"], None)

at(3)

q(12, "Current Electricity",
  p(r"An electric kettle takes 4 A current at 220 V. How much time will it take to boil 1 kg of water from temperature \(20^\circ\)C ? The temperature of boiling water is \(100^\circ\)C."),
  opts("12.6 min", "4.2 min", "6.3 min", "8.4 min"),
  ["C"], None)

q(13, "Current Electricity",
  p("In the phenomenon of electric discharge through gases at low pressure, the coloured glow in the tube appears as a result of -"),
  opts("collisions between the charged particles emitted from the cathode and the atoms of the gas",
       "collision between different electrons of the atoms of the gas",
       "excitation of electrons in the atoms",
       "collision between the atoms of the gas"),
  ["C"], None,
  note="Syllabus: Electric discharge through gases (not in the NEET 2026 syllabus)")

q(14, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The circuit is equivalent to -",
    img(14, 3, (185, 660, 490, 765), "a NOR gate followed by a NAND gate and a NOT gate in series")),
  opts("NOR gate", "OR gate", "AND gate", "NAND gate"),
  ["A"], None)

q(15, "Units and Measurement",
  p("If the error in the measurement of radius of a sphere is 2 % then the error in the determination of volume of the sphere will be -"),
  opts("8 %", "2 %", "4 %", "6 %"),
  ["D"], None)

q(16, "System of Particles and Rotational Motion",
  p("A thin rod of length L and mass M is bent at its midpoint into two halves so that the angle between them is \\(90^\\circ\\). The moment of inertia of the bent rod about an axis passing through the bending point and perpendicular to the plane defined by the two halves of the rod is -"),
  opts(r"\(\frac{ML^2}{6}\)", r"\(\frac{\sqrt{2}ML^2}{24}\)", r"\(\frac{ML^2}{24}\)", r"\(\frac{ML^2}{12}\)"),
  ["D"], None)

q(17, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A p-n photodiode is made of a material with a band gap of 2.0 eV. The minimum frequency of the radiation that can be absorbed by the material is nearly :"),
  opts(r"\(1 \times 10^{14}\) Hz", r"\(20 \times 10^{14}\) Hz", r"\(10 \times 10^{14}\) Hz", r"\(5 \times 10^{14}\) Hz"),
  ["D"], None)

q(18, "Waves",
  p(r"Two periodic waves of intensities \(I_1\) and \(I_2\) pass through a region at the same time in the same direction. The sum of the maximum and minimum intensities is -"),
  opts(r"\((\sqrt{I_1} - \sqrt{I_2})^2\)", r"\(2(I_1 + I_2)\)", r"\(I_1 + I_2\)", r"\((\sqrt{I_1} + \sqrt{I_2})^2\)"),
  ["B"], None)

q(19, "Thermodynamics",
  p("If Q, E and W denote respectively the heat added, change in internal energy and the work done in a closed cycle process, then :"),
  opts("E = 0", "Q = 0", "W = 0", "Q = W = 0"),
  ["A"], None)

q(20, "Current Electricity",
  p(r"In the circuit shown, the current through the \(4\,\Omega\) resistor is 1 amp when the points P and M are connected to a D.C. voltage source. The potential difference between the points M and N is -",
    img(20, 3, (705, 640, 1055, 885), "a circuit between P and M: a 4 ohm and a 3 ohm resistor in parallel in the top branch, and below them two 0.5 ohm resistors in parallel in series with a 1 ohm resistor through point N")),
  opts("0.5 volt", "3.2 volt", "1.5 volt", "1.0 volt"),
  ["B"], None,
  note=r"Answer: the printed key gives (1) 0.5 volt; (2) 3.2 volt is correct because the \(4\,\Omega\) resistor carrying 1 A puts 4 V across P-M, the lower branch has \(0.25 + 1 = 1.25\,\Omega\) so it carries 3.2 A, and the potential difference across the \(1\,\Omega\) between N and M is 3.2 V.")

q(21, "Thermal Properties of Matter",
  p(r"On a new scale of temperature (which is linear) and called the W scale, the freezing and boiling points of water are \(39^\circ\) W and \(239^\circ\) W respectively. What will be the temperature on the new scale, corresponding to a temperature of \(39^\circ\)C on the Celsius scale ?"),
  opts(r"\(200^\circ\)W", r"\(139^\circ\)W", r"\(78^\circ\)W", r"\(117^\circ\)W"),
  ["D"], None)

q(22, "Waves",
  p(r"The wave described by y = 0.25 sin (10 \(\pi\)x \(-\) 2\(\pi\)t), where x and y are in metres and t in seconds, is a wave travelling along the -"),
  opts(r"+ ve x direction with frequency 1 Hz and wavelength \(\lambda\) = 0.2 m",
       r"\(-\)ve x direction with amplitude 0.25 m and wavelength \(\lambda\) = 0.2 m",
       r"\(-\) ve x direction with frequency 1 Hz",
       r"+ ve x direction with frequency \(\pi\) Hz and wavelength \(\lambda\) = 0.2m"),
  ["A"], None)

at(4)

q(23, "Electrostatic Potential and Capacitance",
  p(r"The electric potential at a point in free space due to a charge Q coulomb is \(Q \times 10^{11}\) volts. The electric field at that point is -"),
  opts(r"\(4\pi\varepsilon_0 Q \times 10^{20}\) volt/m", r"\(12\pi\varepsilon_0 Q \times 10^{22}\) volt/m",
       r"\(4\pi\varepsilon_0 Q \times 10^{22}\) volt/m", r"\(12\pi\varepsilon_0 Q \times 10^{20}\) volt/m"),
  ["C"], None)

q(24, "Electromagnetic Waves",
  p(r"The velocity of electromagnetic radiation in a medium of permittivity \(\varepsilon_0\) and permeability \(\mu_0\) is given by :"),
  opts(r"\(\frac{1}{\sqrt{\mu_0\varepsilon_0}}\)", r"\(\sqrt{\frac{\mu_0}{\varepsilon_0}}\)", r"\(\sqrt{\frac{\varepsilon_0}{\mu_0}}\)", r"\(\sqrt{\mu_0\varepsilon_0}\)"),
  ["A"], None)

q(25, "Waves",
  p("Two points are located at a distance of 10 m and 15 m from the source of oscillation. The period of oscillation is 0.05 sec and the velocity of the wave is 300 m/s. What is the phase difference between the oscillations of two points ?"),
  opts(r"\(\pi\)", r"\(\pi/6\)", r"\(\pi/3\)", r"\(2\pi/3\)"),
  ["D"], None)

q(26, "Oscillations",
  p(r"Two simple Harmonic Motions of angular frequency 100 and 1000 rad s<sup>-1</sup> have the same displacement amplitude. The ratio of their maximum accelerations is -"),
  opts(r"\(1 : 10^3\)", r"\(1 : 10^4\)", "1 : 10", r"\(1 : 10^2\)"),
  ["D"], None)

q(27, "Mechanical Properties of Solids",
  p(r"If the lattice parameter for a crystalline structure is 3.6 \(\mathrm{\AA}\), then the atomic radius in fcc crystal is -"),
  opts(r"2.92 \(\mathrm{\AA}\)", r"1. 27 \(\mathrm{\AA}\)", r"1.81 \(\mathrm{\AA}\)", r"2.10 \(\mathrm{\AA}\)"),
  ["B"], None,
  note="Syllabus: Crystal structure of solids (not in the NEET 2026 syllabus)")

q(28, "Work, Energy and Power",
  p(r"Water falls from a height of 60 m at the rate of 15 kg/s to operate a turbine. The losses due to frictional forces are 10 % of energy. How much power is generated by the turbine ? (g = 10 m/s<sup>2</sup>)"),
  opts("12.3 kW", "7.0 kW", "8.1 kW", "10.2 kW"),
  ["C"], None)

q(29, "Electrostatic Potential and Capacitance",
  p(r"The energy required to charge a parallel plate condenser of plate separation d and plate area of cross-section A such that the uniform electric field between the plates is E, is :"),
  opts(r"\(\varepsilon_0 E^2 Ad\)", r"\(\frac{1}{2}\varepsilon_0 E^2 Ad\)", r"\(\frac{1}{2}\varepsilon_0 E^2/Ad\)", r"\(\varepsilon_0 E^2/Ad\)"),
  ["B"], None,
  note=r"Answer: the printed key gives (1), the correct option is (2) because the energy stored is \(\frac{1}{2}CV^2 = \frac{1}{2}\varepsilon_0 E^2 Ad\) (energy density \(\frac{1}{2}\varepsilon_0 E^2\) times volume Ad).")

q(30, "Ray Optics and Optical Instruments",
  p("A boy is trying to start a fire by focusing Sunlight on a piece of paper using an equiconvex lens of focal length 10 cm. The diameter of the Sun is \\(1.39 \\times 10^9\\) m and its mean distance from the earth is \\(1.5 \\times 10^{11}\\) m. What is the diameter of the Sun's image on the paper ?"),
  opts(r"\(6.5 \times 10^{-5}\) m", r"\(12.4 \times 10^{-4}\) m", r"\(9.2 \times 10^{-4}\) m", r"\(6.5 \times 10^{-4}\) m"),
  ["C"], None)

q(31, "Moving Charges and Magnetism",
  p(r"A closed loop PQRS carrying a current is placed in a uniform magnetic field. If the magnetic forces on segments PS, SR and RQ are \(F_1\), \(F_2\) and \(F_3\) respectively and are in the plane of the paper and along the directions shown, the force on the segment QP is :",
    img(31, 4, (735, 545, 985, 770), "a closed loop PQRS with P and Q at the top, S and R at the bottom, F1 pointing left on PS, F2 pointing down on SR and F3 pointing right on RQ")),
  opts(r"\(\sqrt{(F_3 - F_1)^2 - F_2^2}\)", r"\(F_3 - F_1 - F_2\)", r"\(F_3 - F_1 - F_2\)", r"\(\sqrt{(F_3 - F_1)^2 + F_2^2}\)"),
  ["D"], None)

q(32, "Current Electricity",
  p("A wire of a certain material is stretched slowly by ten percent. Its new resistance and specific resistance become respectively -"),
  opts("both remain the same", "1.1 times, 1.1 times", "1.2 times, 1.1 times", "1.21 times, same"),
  ["D"], None)

q(33, "Magnetism and Matter",
  p("Curie temperature is the temperature above which -"),
  opts("paramagnetic material becomes ferromagnetic material",
       "ferromagnetic material becomes diamagnetic material",
       "ferromagnetic material becomes paramagnetic material",
       "paramagnetic material becomes diamagnetic material"),
  ["C"], None)

q(34, "Units and Measurement",
  p("Which two of the following five physical parameters have the same dimensions ?",
    "(a) Energy density (b) Refractive index", "(c) Dielectric constant (d) Young's modulus", "(e) Magnetic field"),
  opts("(a) and (d)", "(a) and (e)", "(b) and (d)", "(c) and (e)"),
  ["A"], None)

at(5)

q(35, "Atoms",
  p("The ground state energy of hydrogen atom is \\(-13.6\\) eV. When its electron is in the first excited state, its excitation energy is -"),
  opts("10.2 eV", "zero", "3.4 eV", "6.8 eV"),
  ["A"], None)

q(36, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The voltage gain of an amplifier with 9 % negative feedback is 10. The voltage gain without feedback will be -"),
  opts("1.25", "100", "90", "10"),
  ["B"], None,
  note="Syllabus: Feedback in amplifiers (not in the NEET 2026 syllabus)")

q(37, "Moving Charges and Magnetism",
  p(r"A galvanometer of resistance 50 \(\Omega\) is connected to a battery of 3V along with a resistance of 2950 \(\Omega\) in series. A full scale deflection of 30 divisions is obtained in the galvanometer. In order to reduce this deflection to 20 divisions, the resistance in series should be -"),
  opts(r"6050 \(\Omega\)", r"4450 \(\Omega\)", r"5050 \(\Omega\)", r"5550 \(\Omega\)"),
  ["B"], None)

q(38, "Laws of Motion",
  p("A shell of mass 200 g is ejected from a gun of mass 4 kg by an explosion that generates 1.05 kJ of energy. The initial velocity of the shell is -"),
  opts(r"40 ms<sup>-1</sup>", r"120 ms<sup>-1</sup>", r"100 ms<sup>-1</sup>", r"80 ms<sup>-1</sup>"),
  ["C"], None)

q(39, "Alternating Current",
  p(r"In an A.C. circuit the emf (e) and the current (i) at any instant are given respectively by : \(e = E_0 \sin \omega t\), \(i = I_0 \sin (\omega t - \phi)\). The average power in the circuit over one cycle of A.C. is -"),
  opts(r"\(\frac{E_0 I_0}{2}\cos\phi\)", r"\(E_0 I_0\)", r"\(\frac{E_0 I_0}{2}\)", r"\(\frac{E_0 I_0}{2}\sin\phi\)"),
  ["A"], None)

q(40, "Laws of Motion",
  p("Three forces acting on a body are shown in the figure. To have the resultant force only along the y-direction, the magnitude of the minimum additional force needed is -",
    img(40, 5, (205, 1200, 460, 1440), "three forces from the origin: 4 N up-left at 30 degrees to the y-axis, 1 N up-right at 60 degrees to the x-axis and 2 N down-right along the line of the 4 N force")),
  opts(r"\(\frac{\sqrt{3}}{4}\) N", r"\(\sqrt{3}\) N", "0.5 N", "1.5 N"),
  ["C"], None)

q(41, "Current Electricity",
  p(r"A current of 3 amp. flows through the \(2\Omega\) resistor shown in the circuit. The power dissipated in the \(5\Omega\) resistor is -",
    img(41, 5, (725, 360, 985, 545), "a circuit with 2 ohm and 4 ohm resistors in parallel branches and a 1 ohm and a 5 ohm resistor in series, connected to a battery")),
  opts("1 watt", "5 watt", "4 watt", "2 watt"),
  ["B"], None)

q(42, "Nuclei",
  p(r"Two radioactive materials \(X_1\) and \(X_2\) have decay constants \(5\lambda\) and \(\lambda\) respectively. If initially they have the same number of nuclei, then the ratio of the number of nuclei of \(X_1\) to that of \(X_2\) will be \(\frac{1}{e}\) after a time -"),
  opts(r"\(\frac{1}{4\lambda}\)", r"\(\frac{e}{\lambda}\)", r"\(\lambda\)", r"\(\frac{1}{2}\lambda\)"),
  ["A"], None)

q(43, "Dual Nature of Radiation and Matter",
  p("The work function of a surface of a photosensitive material is 6.2 eV. The wavelength of the incident radiation for which the stopping potential is 5 V lies in the :"),
  opts("Infrared region", "X-ray region", "Ultraviolet region", "Visible region"),
  ["C"], None)

q(44, "Oscillations",
  p(r"A point performs simple harmonic oscillation of period T and the equation of motion is given by \(x = a \sin(\omega t + \pi/6)\). After the elapse of what fraction of the time period the velocity of the point will be equal to half of its maximum velocity ?"),
  opts("T/3", "T/12", "T/8", "T/6"),
  ["B"], None)

q(45, "Ray Optics and Optical Instruments",
  p(r"Two thin lenses of focal lengths \(f_1\) and \(f_2\) are in contact and coaxial. The power of the combination is -"),
  opts(r"\(\frac{f_1 + f_2}{2}\)", r"\(\frac{f_1 + f_2}{f_1 f_2}\)", r"\(\sqrt{\frac{f_1}{f_2}}\)", r"\(\sqrt{\frac{f_2}{f_1}}\)"),
  ["B"], None)

at(6)

q(46, "Kinetic Theory",
  p(r"At \(10^\circ\)C the value of the density of a fixed mass of an ideal gas divided by its pressure is x. At \(110^\circ\)C this ratio is -"),
  opts(r"\(\frac{10}{110}\) x", r"\(\frac{283}{383}\) x", "x", r"\(\frac{383}{283}\) x"),
  ["B"], None)

q(47, "Motion in a Plane",
  p("A roller coaster is designed such that riders experience \"weightlessness\" as they go round the top of a hill whose radius of curvature is 20m. The speed of the car at the top of the hill is between -"),
  opts("16 m/s and 17 m/s", "13 m/s and 14 m/s", "14 m/s and 15 m/s", "15 m/s and 16 m/s"),
  ["C"], None)

q(48, "Electromagnetic Induction",
  p(r"A circular disc of radius 0.2 metre is placed in a uniform magnetic field of induction \(\frac{1}{\pi}\left(\frac{\mathrm{Wb}}{\mathrm{m}^2}\right)\) in such a way that its axis makes an angle of \(60^\circ\) with \(\vec{B}\). The magnetic flux linked with the disc is -"),
  opts("0.08 Wb", "0.01 Wb", "0.02 Wb", "0.06 Wb"),
  ["C"], None)

q(49, "System of Particles and Rotational Motion",
  p("The ratio of the radii of gyration of a circular disc to that of a circular ring, each of same mass and radius around their respective axes is -"),
  opts(r"\(\sqrt{2} : 1\)", r"\(\sqrt{2} : \sqrt{3}\)", r"\(\sqrt{3} : \sqrt{2}\)", r"\(1 : \sqrt{2}\)"),
  ["D"], None)

q(50, "Current Electricity",
  p(r"A cell can be balanced against 110 cm and 100 cm of potentiometer wire, respectively with and without being short circuited through a resistance of 10 \(\Omega\). Its internal resistance is -"),
  opts("2.0 ohm", "zero", "1.0 ohm", "0.5 ohm"),
  ["C"], None)

paper.save()
