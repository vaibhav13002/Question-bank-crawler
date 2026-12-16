"""AIPMT (CBSE PMT) 2006 Preliminary, Physics (Q1 - Q50 as printed), from Easy Biology Class's paper with answer key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2006-cpre-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Current Electricity",
  p(r"In producing chlorine through electrolysis 100 W power at 125 V is being consumed. How much chlorine per min is liberated? ECE of chlorine is \(0.367 \times 10^{-6}\) kg/C :"),
  opts("17.6 mg", "34.3 mg", "24.3 mg", "39.6 mg"), ["A"], None)

q(2, "Current Electricity",
  p("In the circuit shown, if a conducting wire is connected between points A and B, the current in this wire will :",
    img(2, 2, (495, 645, 735, 940), "a bridge circuit with 4 ohm and 1 ohm resistors on the left, 4 ohm and 3 ohm resistors on the right, points A (top) and B (bottom) joined by a dotted wire, and a battery of voltage V at the bottom")),
  opts("flow from A to B", "flow in the direction which will be decided by the value of V", "be zero", "flow from B to A"),
  ["D"], None)

q(3, "Mechanical Properties of Fluids",
  p(r"A rectangular block of mass m and area of cross-section A floats in a liquid of density \(\rho\). If it is given a small vertical displacement from equilibrium it undergoes oscillation with a time period T. Then :"),
  opts(r"\(T \propto \sqrt{\rho}\)", r"\(T \propto \frac{1}{\sqrt{A}}\)", r"\(T \propto \frac{1}{\rho}\)", r"\(T \propto \frac{1}{\sqrt{m}}\)"),
  ["B"], None)

q(4, "Thermodynamics",
  p("A Carnot engine whose sink is at 300 K has an efficiency of 40%. By how much should the temperature of source be increased so as to increase its efficiency by 50% of original efficiency ?"),
  opts("275 K", "175 K", "250 K", "225 K"), ["C"], None)

at(3)

q(5, "Moving Charges and Magnetism",
  p(r"When a charged particle moving with velocity \(\vec{v}\) is subjected to a magnetic field of induction \(\vec{B}\), the force on it is non-zero. This implies that :"),
  opts(r"angle between \(\vec{v}\) and \(\vec{B}\) is necessarily \(90^\circ\)",
       r"angle between \(\vec{v}\) and \(\vec{B}\) can have any value other than \(90^\circ\)",
       r"angle between \(\vec{v}\) and \(\vec{B}\) can have any value other than zero and \(180^\circ\)",
       r"angle between \(\vec{v}\) and \(\vec{B}\) is either zero or \(180^\circ\)"),
  ["C"], None)

q(6, "Current Electricity",
  p(r"Two cells, having the same emf, are connected in series through an external resistance R. Cells have internal resistances \(r_1\) and \(r_2\) (\(r_1 > r_2\)) respectively. When the circuit is closed, the potential difference across the first cell is zero. The value of R is :"),
  opts(r"\(r_1 - r_2\)", r"\((r_1 + r_2)/2\)", r"\((r_1 - r_2)/2\)", r"\(r_1 + r_2\)"), ["A"], None)

q(7, "Thermal Properties of Matter",
  p(r"A black body at \(1227^\circ\)C emits radiations with maximum intensity at a wavelength of 5000 Å. If the temperature of the body is increased by \(1000^\circ\)C, the maximum intensity will be observed at :"),
  opts("7500 Å", "1500 Å", "6000 Å", "3000 Å"), ["D"], None)

q(8, "Moving Charges and Magnetism",
  p("Two circular coils 1 and 2 are made from the same wire but the radius of the 1st coil is twice that of the 2nd coil. What is the ratio of potential difference applied across them so that the magnetic field at their centres is the same ?"),
  opts("5", "4", "7", "2"), ["B"], None)

q(9, "Alternating Current",
  p("A transistor-oscillator using a resonant circuit with an inductor L (of negligible resistance) and a capacitor C in series produce oscillations of frequency f. If L is doubled and C is changed to 4C, the frequency will be :"),
  opts(r"\(f/4\)", r"\(8f\)", r"\(f/2\sqrt{2}\)", r"\(2f\)"), ["C"], None)

q(10, "Nuclei",
  p(r"The binding energy of deuteron is 2.2 MeV and that of \({}^4_2\mathrm{He}\) is 28 MeV. If two deuterons are fused to form one \({}^4_2\mathrm{He}\) then the energy released is :"),
  opts("21.6 MeV", "23.6 MeV", "17.2 MeV", "28.2 MeV"), ["B"], None)

at(4)

q(11, "Nuclei",
  p(r"In a radioactive material the activity at time \(t_1\) is \(R_1\) and at a later time \(t_2\), it is \(R_2\). If the decay constant of the material is \(\lambda\), then :"),
  opts(r"\(R_1 = R_2 e^{-\lambda(t_1 - t_2)}\)", r"\(R_1 = R_2 e^{\lambda(t_1 - t_2)}\)", r"\(R_1 = R_2 e^{\lambda(t_2/t_1)}\)", r"\(R_1 = R_2\)"),
  ["A"], None)

q(12, "Atoms",
  p("Ionization potential of hydrogen atom is 13.6 eV. Hydrogen atoms in the ground state are excited by monochromatic radiation of photon energy 12.1 eV. According to Bohr's theory, the spectral lines emitted by hydrogen will be :"),
  opts("two", "three", "four", "one"), ["B"], None)

q(13, "Work, Energy and Power",
  p("The potential energy of a long spring when stretched by 2 cm is U. If the spring is stretched by 8 cm the potential energy stored in it is :"),
  opts("4U", "U/8", "16U", "U/4"), ["C"], None)

q(14, "Motion in a Plane",
  p(r"For angles of projection of a projectile at angles \((45^\circ - \theta)\) and \((45^\circ + \theta)\), the horizontal ranges described by the projectile are in the ratio of :"),
  opts("1 : 1", "2 : 3", "1 : 2", "3 : 2"), ["A"], None)

q(15, "Work, Energy and Power",
  p(r"A body of mass 3 kg is under a constant force which causes a displacement s in metres in it, given by the relation \(s = \frac{1}{3}t^2\), where t is in s. Work done by the force in 2 s is :"),
  opts(r"\((17/3)\) J", r"\((3/8)\) J", r"\((8/3)\) J", r"\((3/17)\) J"), ["C"], None)

q(16, "Motion in a Straight Line",
  p(r"A particle moves along a straight line OX. At a time t (in seconds) the distance x (in metres) of the particle from O is given by \(x = 40 + 12t - t^3\)",
    "How long would the particle travel before coming to rest ?"),
  opts("14 m", "28 m", "56 m", "70 m"), ["C"], None,
  status="NEEDS_REVIEW",
  note="Answer: the printed key gives (3) 56 m, which is the position x at the instant of rest (t = 2 s, x = 40 + 24 - 8 = 56 m), not the distance travelled; v = 12 - 3t^2 = 0 at t = 2 s and the distance travelled from x = 40 is 16 m, which is not among the options. Kept the printed key; needs a decision.")

q(17, "Units and Measurement",
  p(r"The velocity v of a particle at time t is given by \(v = at + \frac{b}{t + c}\), where a, b and c are constants. The dimensions of a, b and c are respectively :"),
  opts(r"\([LT^{-2}]\), \([L]\) and \([T]\)", r"\([L]\), \([T]\) and \([LT^2]\)", r"\([L^2T^2]\), \([LT]\) and \([L]\)", r"\([L]\), \([LT]\) and \([T^2]\)"),
  ["A"], None)

at(5)

q(18, "Ray Optics and Optical Instruments",
  p("A microscope is focussed on a mark on a piece of paper and then a slab of glass of thickness 3 cm and refractive index 1.5 is placed over the mark. How should the microscope be moved to get the mark in focus again ?"),
  opts("1 cm upward", "0.5 cm downward", "1 cm downward", "0.5 cm upward"), ["A"], None)

q(19, "Work, Energy and Power",
  p(r"300 J of work is done in sliding a 2 kg block up an inclined plane of height 10 m. Taking g = 10 m/s<sup>2</sup>, work done against friction is :"),
  opts("50 J", "100 J", "zero", "150 J"), ["B"], None)

q(20, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A transistor is operated in common emitter configuration at constant collector voltage \(V_C\) = 1.5 V such that a change in the base current from 100 \(\mu\)A to 150 \(\mu\)A produces a change in the collector current from 5 mA to 10 mA. The current gain (\(\beta\)) is :"),
  opts("50", "75", "100", "125"), ["C"], None)

q(21, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A forward biased diode is :"),
  opts(img(21, 5, (205, 1128, 485, 1165), "a diode followed by a resistor with -4 V at the diode end and -3 V at the resistor end"),
       img(21, 5, (205, 1168, 485, 1205), "a diode followed by a resistor with 3 V at the diode end and 5 V at the resistor end"),
       img(21, 5, (205, 1208, 485, 1245), "a diode followed by a resistor with -2 V at the diode end and +2 V at the resistor end"),
       img(21, 5, (205, 1248, 485, 1285), "a diode followed by a resistor with 0 V at the diode end and -2 V at the resistor end")),
  ["D"], None)

q(22, "Dual Nature of Radiation and Matter",
  p("A photo-cell employs photoelectric effect to convert :"),
  opts("change in the frequency of light into a change in electric voltage",
       "change in the intensity of illumination into a change in photoelectric current",
       "change in the intensity of illumination into a change in the work function of the photocathode",
       "change in the frequency of light into a change in the electric current"),
  ["B"], None)

at(6)

q(23, "Electromagnetic Induction",
  p("The core of a transformer is laminated because :"),
  opts("energy losses due to eddy currents may be minimised", "the weight of the transformer may be reduced",
       "rusting of the core may be prevented", "ratio of voltage in primary and secondary may be increased"),
  ["A"], None)

q(24, "Electromagnetic Induction",
  p("Two coils of self-inductances 2 mH and 8 mH are placed so close together that the effective flux in one coil is completely linked with the other. The mutual inductance between these coils is :"),
  opts("8 mH", "12 mH", "4 mH", "16 mH"), ["C"], None)

q(25, "Current Electricity",
  p("In a discharge tube ionization of enclosed gas is produced due to collisions between :"),
  opts("positive ions and neutral atoms/molecules", "negative electrons and neutral atoms/molecules",
       "photons and neutral atoms/molecules", "neutral gas atoms/molecules"),
  ["B"], None,
  note="Syllabus: Electrical conduction in gases / discharge tube (not in the NEET 2026 syllabus)")

q(26, "Dual Nature of Radiation and Matter",
  p(r"When photons of energy h\(\nu\) fall on an aluminium plate (of work function \(E_0\)), photoelectrons of maximum kinetic energy K are ejected. If the frequency of the radiation is doubled, the maximum kinetic energy of the ejected photoelectrons will be :"),
  opts(r"\(K + E_0\)", r"\(2K\)", r"\(K\)", r"\(K + h\nu\)"), ["D"], None)

q(27, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The following figure shows a logic gate circuit with two inputs A and B and the output C. The voltage waveforms of A, B and C are as shown below :",
    img(27, 6, (440, 1140, 810, 1460), "a logic gate circuit block with inputs A and B and output C, and the voltage waveforms of A, B and C against time"),
    "The logic circuit gate is :"),
  opts("AND gate", "NAND gate", "NOR gate", "OR gate"), ["A"], None)

at(7)

q(28, "Alternating Current",
  p(r"A coil of inductive reactance 31 \(\Omega\) has a resistance of 8 \(\Omega\). It is placed in series with a condenser of capacitative reactance 25 \(\Omega\). The combination is connected to an a.c. source of 110 V. The power factor of the circuit is :"),
  opts("0.40", "0.128", "0.80", "0.66"), ["C"], None)

q(29, "Laws of Motion",
  p(r"A 0.5 kg ball moving with a speed of 12 m/s strikes a hard wall at an angle of \(30^\circ\) with the wall. It is reflected with the same speed and at the same angle. If the ball is in contact with the wall for 0.25 s, the average force acting on the wall is :",
    img(29, 7, (570, 585, 690, 840), "a ball striking a vertical wall at 30 degrees to the wall and rebounding at 30 degrees on the same side")),
  opts("8 N", "24 N", "16 N", "96 N"), ["B"], None)

q(30, "System of Particles and Rotational Motion",
  p(r"The moment of inertia of a uniform circular disc of radius R and mass M about an axis touching the disc at its diameter and normal to the disc is :"),
  opts(r"\(MR^2\)", r"\((2/5)MR^2\)", r"\((3/5)MR^2\)", r"\((5/6)MR^2\)"), ["C"], None,
  status="NEEDS_REVIEW",
  note="Answer: the printed key gives (3). The moment of inertia about an axis normal to the disc through a point on its rim is MR^2/2 + MR^2 = (3/2)MR^2, but option (3) is printed as (3/5)MR^2 (probably a typo for 3/2) and no other option is right. Kept as printed; needs a decision.")

q(31, "Dual Nature of Radiation and Matter",
  p("The momentum of a photon of energy 1 MeV in kg m/s, will be :"),
  opts(r"\(0.33 \times 10^6\)", r"\(8 \times 10^{-24}\)", r"\(5 \times 10^{-23}\)", r"\(5 \times 10^{-22}\)"), ["D"], None)

q(32, "Nuclei",
  p(r"The radius of germanium (Ge) nuclide is measured to be twice the radius of \({}^9_4\mathrm{Be}\). The number of nucleons in Ge are :"),
  opts("73", "74", "76", "72"), ["D"], None)

at(8)

q(33, "Kinetic Theory",
  p("The molar specific heat at constant pressure of an ideal gas is (7/2)R. The ratio of specific heat at constant pressure to that at constant volume is :"),
  opts("7/5", "6/7", "9/7", "4/7"), ["A"], None)

q(34, "Gravitation",
  p(r"The earth is assumed to be a sphere of radius R. A platform is arranged at a height R from the surface of the earth. The escape velocity of a body from this platform is \(fv_e\), where \(v_e\) is its escape velocity from the surface of the earth. The value of f is :"),
  opts("2", r"\(1/\sqrt{2}\)", "1/3", "1"), ["B"], None)

q(35, "Waves",
  p("Two sound waves with wavelengths 5.0 m and 5.5 m respectively, each propagate in a gas with velocity 330 m/s. We expect the following number of beats per second :"),
  opts("12", "0", "3", "6"), ["D"], None)

q(36, "Current Electricity",
  p(r"Power dissipated across the 8 \(\Omega\) resistor in the circuit shown here is 2 W. The power dissipated in watt units across the 3 \(\Omega\) resistor is :",
    img(36, 8, (440, 590, 790, 745), "a 1 ohm and a 3 ohm resistor in series, connected in parallel with an 8 ohm resistor, with current i entering at the right")),
  opts("6.0", "1.5", "0.45", "3.0"), ["D"], None)

q(37, "Current Electricity",
  p("Kirchhoff's first and second laws for electrical circuits are consequences of :"),
  opts("conservation of energy", "conservation of electric charge and energy respectively",
       "conservation of electric charge", "conservation of energy and electric charge respectively"),
  ["B"], None)

q(38, "Waves",
  p(r"A transverse wave propagating along x-axis is represented by : \(y(x, t) = 8.0 \sin\left(0.5\pi x - 4\pi t - \frac{\pi}{4}\right)\), where x is in metres and t is in seconds. The speed of the wave is :"),
  opts(r"\(8\pi\) m/s", r"\(0.5\pi\) m/s", r"\((\pi/4)\) m/s", "8 m/s"), ["D"], None)

q(39, "Waves",
  p("The time of reverberation of a room A is one second. What will be the time (in seconds) of reverberation of a room, having all the dimensions double of those of room A ?"),
  opts("2", "4", "1/2", "8"), ["A"], None)

at(9)

q(40, "Waves",
  p("Which one of the following statements is true ?"),
  opts("Both light and sound waves in air are transverse", "The sound waves in air are longitudinal while the light waves are transverse",
       "Both light and sound waves in air are longitudinal", "Both light and sound waves can travel in vacuum"),
  ["B"], None)

q(41, "Magnetism and Matter",
  p("Above Curie temperature :"),
  opts("a ferromagnetic substance becomes paramagnetic", "a paramagnetic substance becomes diamagnetic",
       "a diamagnetic substance becomes paramagnetic", "a paramagnetic substance becomes ferromagnetic"),
  ["A"], None)

q(42, "Ray Optics and Optical Instruments",
  p("A convex lens and a concave lens, each having same focal length of 25 cm, are put in contact to form a combination of lenses. The power in diopters of the combination is :"),
  opts("25", "50", "infinite", "zero"), ["D"], None)

q(43, "Electric Charges and Fields",
  p(r"An electric dipole of moment \(\vec{p}\) is lying along a uniform electric field \(\vec{E}\). The work done in rotating the dipole by \(90^\circ\) is :"),
  opts(r"\(\sqrt{2}\,pE\)", r"\(pE/2\)", r"\(2pE\)", r"\(pE\)"), ["D"], None)

q(44, "Electrostatic Potential and Capacitance",
  p("A parallel plate air capacitor is charged to a potential difference of V volts. After disconnecting the charging battery the distance between the plates of the capacitor is increased using an insulating handle. As a result the potential difference between the plates :"),
  opts("decreases", "does not change", "becomes zero", "increases"), ["D"], None)

q(45, "Motion in a Plane",
  p("A car runs at a constant speed on a circular track of radius 100 m, taking 62.8 s for every circular lap. The average velocity and average speed for each circular lap respectively is :"),
  opts("0, 0", "0, 10 m/s", "10 m/s, 20 m/s", "20 m/s, 0"), ["B"], None)

q(46, "Electric Charges and Fields",
  p(r"A square surface of side L m is in the plane of the paper. A uniform electric field \(\vec{E}\) (V/m), also in the plane of the paper, is limited only to the lower half of the square surface, (see figure). The electric flux in SI units associated with the surface is :",
    img(46, 10, (460, 110, 760, 280), "a square surface in the plane of the paper with a uniform electric field E drawn as horizontal arrows pointing right across the lower half of the square")),
  opts(r"\(EL^2/(2\varepsilon_0)\)", r"\(EL^2/2\)", "zero", r"\(EL^2\)"), ["C"], None)

at(10)

q(47, "Laws of Motion",
  p(r"A tube of length L is filled completely with an incompressible liquid of mass M and closed at both the ends. The tube is then rotated in a horizontal plane about one of its ends with a uniform angular velocity \(\omega\). The force exerted by the liquid at the other end is :"),
  opts(r"\((ML\omega^2)/2\)", r"\((ML^2\omega)/2\)", r"\(2ML\omega^2\)", r"\((ML^2\omega^2)/2\)"), ["A"], None)

q(48, "System of Particles and Rotational Motion",
  p(r"A uniform rod of length l and mass m is free to rotate in a vertical plane about A. The rod initially in horizontal position is released. The initial angular acceleration of the rod is : (Moment of inertia of rod about A is \((ml^2/3)\))",
    img(48, 10, (440, 835, 790, 910), "a uniform horizontal rod of length l hinged at end A, with the other end B free")),
  opts(r"\(3g/2l\)", r"\(2l/3g\)", r"\(3g/2l^2\)", r"\(mg(l/2)\)"), ["A"], None)

q(49, "Motion in a Plane",
  p(r"The vectors \(\vec{A}\) and \(\vec{B}\) are such that : \(|\vec{A} + \vec{B}| = |\vec{A} - \vec{B}|\). The angle between the two vectors is :"),
  opts(r"\(90^\circ\)", r"\(60^\circ\)", r"\(30^\circ\)", r"\(0^\circ\)"), ["A"], None)

q(50, "Motion in a Straight Line",
  p("Two bodies, A (of mass 1 kg) and B (of mass 3 kg) are dropped from heights of 16 m and 25 m, respectively. The ratio of the time taken by them to reach the ground is :"),
  opts("5/4", "8/5", "5/8", "4/5"), ["D"], None)

paper.save()
