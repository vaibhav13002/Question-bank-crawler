"""AIPMT (NEET) 2010 Preliminary, code A, Physics (Q1 - Q50 as printed), from Easy Biology Class's paper with hints and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-cpre-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"The dimension of \(\frac{1}{2}\varepsilon_0 E^2\), where \(\varepsilon_0\) is permittivity of free space and E is electric field, is"),
  opts(r"\(\mathrm{MLT^{-1}}\)", r"\(\mathrm{ML^2T^{-2}}\)", r"\(\mathrm{ML^{-1}T^{-2}}\)", r"\(\mathrm{ML^2T^{-1}}\)"),
  ["C"],
  p(r"Energy density = \(\frac{M^1L^2T^{-2}}{L^3} = M^1L^{-1}T^{-2}\)"))

q(2, "Motion in a Straight Line",
  p(r"A particle moves a distance x in time t according to equation \(x = (t + 5)^{-1}\). The acceleration of particle is proportional to"),
  opts(r"\((\text{Velocity})^{2/3}\)", r"\((\text{Velocity})^{3/2}\)", r"\((\text{Distance})^{2}\)", r"\((\text{Distance})^{-2}\)"),
  ["B"],
  p(r"\(x = (t+5)^{-1}\)", r"\(v = -(t+5)^{-2}\)", r"\(a = 2(t+5)^{-3} = 2v^{3/2}\)"))

q(3, "Motion in a Plane",
  p(r"Six vectors, \(\vec{a}\) through \(\vec{f}\) have the magnitudes and directions indicated in the figure. Which of the following statements is true?",
    img(3, 2, (430, 1235, 760, 1405), "six vectors: a and c point right, b points down, d points up, e points left and f points up and to the left")),
  opts(r"\(\vec{b} + \vec{e} = \vec{f}\)", r"\(\vec{b} + \vec{c} = \vec{f}\)", r"\(\vec{d} + \vec{c} = \vec{f}\)", r"\(\vec{d} + \vec{e} = \vec{f}\)"),
  ["D"],
  p(img(3, 3, (125, 95, 390, 335), "vector d pointing up and vector e pointing left, joined head to tail, with their resultant f")))

at(3)

q(4, "Motion in a Plane",
  p(r"A particle has initial velocity \((3\hat{i} + 4\hat{j})\) and has acceleration \((0.4\hat{i} + 0.3\hat{j})\). Its speed after 10 s is"),
  opts("10 units", "7 units", r"\(7\sqrt{2}\) units", "8.5 units"),
  ["C"],
  p(r"\(\vec{v} = \vec{u} + \vec{a}t = 7\hat{i} + 7\hat{j}\)", r"\(v = 7\sqrt{2}\)"))

q(5, "Laws of Motion",
  p(r"A block of mass m is in contact with the cart C as shown in the figure.",
    img(5, 3, (440, 730, 740, 905), "a cart C accelerating to the right with acceleration alpha, with a block of mass m pressed against its front face"),
    r"The coefficient of static friction between the block and the cart is \(\mu\). The acceleration \(\alpha\) of the cart that will prevent the block from falling satisfies"),
  opts(r"\(\alpha < \frac{g}{\mu}\)", r"\(\alpha > \frac{mg}{\mu}\)", r"\(\alpha > \frac{g}{\mu m}\)", r"\(\alpha \geq \frac{g}{\mu}\)"),
  ["D"],
  p(r"\(\mu m\alpha \geq mg\)", r"\(\alpha \geq \frac{g}{\mu}\)"))

q(6, "System of Particles and Rotational Motion",
  p("A man of 50 kg mass is standing in a gravity free space at a height of 10 m above the floor. He throws a stone of 0.5 kg mass downwards with a speed 2 m/s. When the stone reaches the floor, the distance of the man above the floor will be"),
  opts("20 m", "9.9 m", "10.1 m", "10 m"),
  ["C"],
  p(r"\(m_1x_1 = m_2x_2\)", r"\(\Rightarrow x_2 = \frac{m_1x_1}{m_2} = \frac{0.5 \times 10}{50} = 0.1\)", "Total height = 10 + 0.1 = 10.1 m"))

at(4)

q(7, "Work, Energy and Power",
  p("An engine pumps water through a hose pipe. Water passes through the pipe and leaves it with a velocity of 2 m/s. The mass per unit length of water in the pipe is 100 kg/m. What is the power of the engine?"),
  opts("800 W", "400 W", "200 W", "100 W"),
  ["A"],
  p(r"\(P = dv^3\rho = \mu v^3 = 100 \times 8 = 800\) W"),
  status="NEEDS_REVIEW",
  note="Printed answer (1) 800 W (P = mu v^3, force times velocity). Kinetic energy given to the water per second is (1/2) mu v^3 = 400 W, option (2), so the key is open to doubt; kept the printed answer.")

q(8, "Work, Energy and Power",
  p("A ball moving with velocity 2 m/s collides head on with another stationary ball of double the mass. If the coefficient of restitution is 0.5 then their velocities (in m/s) after collision will be"),
  opts("0, 2", "0, 1", "1, 1", "1, 0.5"),
  ["B"],
  p(r"\(m \times 2 = m \times v_1 + 2mv_2\)", r"\(2 = v_1 + 2v_2\)", r"\(0.5 \times 2 = v_2 - v_1\)", r"Adding \(v_2 = 1, v_1 = 0\)"))

q(9, "Laws of Motion",
  p(r"A gramophone record is revolving with an angular velocity \(\omega\). A coin is placed at a distance r from the centre of the record. The static coefficient of friction is \(\mu\). The coin will revolve with the record if"),
  opts(r"\(r \geq \frac{\mu g}{\omega^2}\)", r"\(r = \mu g\omega^2\)", r"\(r < \frac{\omega^2}{\mu g}\)", r"\(r \leq \frac{\mu g}{\omega^2}\)"),
  ["D"],
  p(r"\(\mu mg \geq mr\omega^2\)", r"\(\Rightarrow r \leq \frac{\mu g}{\omega^2}\)"))

q(10, "System of Particles and Rotational Motion",
  p(r"A circular disk of moment of inertia \(I_t\) is rotating in a horizontal plane, about its symmetry axis, with a constant angular speed \(\omega_i\). Another disk of moment of inertia \(I_b\) is dropped coaxially onto the rotating disk. Initially the second disk has zero angular speed. Eventually both the disks rotate with a constant angular speed \(\omega_f\). The energy lost by the initially rotating disc to friction is"),
  opts(r"\(\frac{1}{2}\frac{I_bI_t}{(I_t + I_b)}\omega_i^2\)", r"\(\frac{1}{2}\frac{I_b^2}{(I_t + I_b)}\omega_i^2\)", r"\(\frac{1}{2}\frac{I_t^2}{(I_t + I_b)}\omega_i^2\)", r"\(\frac{I_b - I_t}{(I_t + I_b)}\omega_i^2\)"),
  ["A"],
  p("Loss of energy,",
    r"\(\Delta E = \frac{1}{2}I_t\omega_i^2 - \frac{I_t^2\omega_i^2}{2(I_t + I_b)} = \frac{I_bI_t\omega_i^2}{2(I_t + I_b)}\)"))

at(5)

q(11, "System of Particles and Rotational Motion",
  p("Two particles which are initially at rest, move towards each other under the action of their internal attraction. If their speeds are v and 2v at any instant, then the speed of centre of mass of the system will be"),
  opts("v", "2 v", "Zero", "1.5 v"),
  ["C"],
  None)

q(12, "Gravitation",
  p("The radii of circular orbits of two satellites A and B of the earth, are 4R and R, respectively. If the speed of satellite A is 3 V, then the speed of satellite B will be"),
  opts(r"\(\frac{3V}{2}\)", r"\(\frac{3V}{4}\)", "6 V", "12 V"),
  ["C"],
  p(r"\(V \propto \frac{1}{\sqrt{r}}\)", r"\(\Rightarrow \frac{V_2}{V_1} = \sqrt{\frac{r_1}{r_2}}\)", r"\(\Rightarrow V_2 = 2V_1 = 6V\)"))

q(13, "Gravitation",
  p(r"A particle of mass M is situated at the centre of a spherical shell of same mass and radius a. The gravitational potential at a point situated at \(\frac{a}{2}\) distance from the centre, will be"),
  opts(r"\(-\frac{4GM}{a}\)", r"\(-\frac{3GM}{a}\)", r"\(-\frac{2GM}{a}\)", r"\(-\frac{GM}{a}\)"),
  ["B"],
  p(r"\(\frac{-GM}{a} - \frac{GM}{a/2} = -\frac{3GM}{a}\)"))

at(6)

q(14, "Motion in a Straight Line",
  p(r"A ball is dropped from a high rise platform at t = 0 starting from rest. After 6 seconds another ball is thrown downwards from the same platform with a speed v. The two balls meet at t = 18 s. What is the value of v? (Take g = 10 m/s<sup>2</sup>)"),
  opts("60 m/s", "75 m/s", "55 m/s", "40 m/s"),
  ["B"],
  p(r"\(\frac{1}{2}g \times 18^2 = v \times 12 + \frac{1}{2}g \times 12^2\)", "v = 75 m/s"))

q(15, "Thermal Properties of Matter",
  p("A cylindrical metallic rod in thermal contact with two reservoirs of heat at its two ends conducts an amount of heat Q in time t. The metallic rod is melted and the material is formed into a rod of half the radius of the original rod. What is the amount of heat conducted by the new rod, when placed in thermal contact with the two reservoirs in time t?"),
  opts(r"\(\frac{Q}{2}\)", r"\(\frac{Q}{4}\)", r"\(\frac{Q}{16}\)", "2Q"),
  ["C"],
  p(r"\(A' = \frac{A}{4}\)", r"\(\Rightarrow L' = 4L\)", r"\(\Rightarrow \frac{Q'}{Q} = \frac{A'}{A}\frac{L}{L'} = \frac{1}{16}\)", r"\(\Rightarrow Q' = \frac{Q}{16}\)"))

q(16, "Thermal Properties of Matter",
  p(r"The total radiant energy per unit area, normal to the direction of incidence, received at a distance R from the centre of a star of radius r, whose outer surface radiates as a black body at a temperature T K is given by"),
  opts(r"\(\frac{4\pi\sigma r^2T^4}{R^2}\)", r"\(\frac{\sigma r^2T^4}{R^2}\)", r"\(\frac{\sigma r^2T^4}{4\pi r^2}\)", r"\(\frac{\sigma r^4T^4}{r^4}\)"),
  ["B"],
  None)

q(17, "Thermodynamics",
  p(r"If \(\Delta U\) and \(\Delta W\) represent the increase in internal energy and work done by the system respectively in a thermodynamical process, which of the following is true?"),
  opts(r"\(\Delta U = -\Delta W\), in a isothermal process", r"\(\Delta U = -\Delta W\), in a adiabatic process", r"\(\Delta U = \Delta W\), in a isothermal process", r"\(\Delta U = \Delta W\), in a adiabatic process"),
  ["B"],
  None)

at(7)

q(18, "Oscillations",
  p(r"The displacement of a particle along the x-axis is given by \(x = a\sin^2\omega t\). The motion of the particle corresponds to"),
  opts(r"Simple harmonic motion of frequency \(\frac{\omega}{2\pi}\)", r"Simple harmonic motion of frequency \(\frac{\omega}{\pi}\)", r"Simple harmonic motion of frequency \(\frac{3\omega}{2\pi}\)", "Non simple harmonic motion"),
  ["D"],
  p(r"\(\frac{d^2x}{dt^2} = -\omega^2x\), for S.H.M. is not satisfied."))

q(19, "Oscillations",
  p("The period of oscillation of a mass M suspended from a spring of negligible mass is T. If along with it another mass M is also suspended, the period of oscillation will now be"),
  opts(r"\(\sqrt{2}T\)", "T", r"\(\frac{T}{\sqrt{2}}\)", "2 T"),
  ["A"],
  p(r"\(T \propto \sqrt{M}\)", r"\(\frac{T_2}{T_1} = \sqrt{\frac{M + M}{M}}\)", r"\(T_2 = \sqrt{2}T_1\)"))

q(20, "Waves",
  p(r"A transverse wave is represented by \(y = A\sin(\omega t - kx)\). For what value of the wavelength is the wave velocity equal to the maximum particle velocity?"),
  opts("A", r"\(\frac{\pi A}{2}\)", r"\(\pi A\)", r"\(2\pi A\)"),
  ["D"],
  p(r"\(\frac{\omega}{k} = A\omega\)", r"\(\Rightarrow \frac{\lambda}{2\pi} = A\)", r"\(\Rightarrow \lambda = 2\pi A\)"))

q(21, "Waves",
  p("A tuning fork of frequency 512 Hz makes 4 beats per second with the vibrating string of a piano. The beat frequency decreases to 2 beats per sec when the tension in the piano string is slightly increased. The frequency of the piano string before increasing the tension was"),
  opts("508 Hz", "510 Hz", "514 Hz", "516 Hz"),
  ["A"],
  p("Number of beats decreases so frequency of unknown f = 512 – 4 = 508 Hz"))

at(8)

q(22, "Electromagnetic Waves",
  p("Which of the following statement is false for the properties of electromagnetic waves?"),
  opts("These waves do not require any material medium for propagation",
       "Both electric and magnetic field vectors attains the maxima and minima at the same place and same time",
       "The energy in electromagnetic wave is divided equally between electric and magnetic vectors",
       "Both electric and magnetic field vectors are parallel to each other and perpendicular to the direction of propagation of wave"),
  ["D"],
  None)

q(23, "Ray Optics and Optical Instruments",
  p(r"A lens having focal length f and aperture of diameter d forms an image of intensity I. Aperture of diameter \(\frac{d}{2}\) in central region of lens is covered by a black paper. Focal length of lens and intensity of image now will be respectively"),
  opts(r"\(\frac{f}{2}\) and \(\frac{I}{2}\)", r"f and \(\frac{I}{4}\)", r"\(\frac{3f}{4}\) and \(\frac{I}{2}\)", r"f and \(\frac{3I}{4}\)"),
  ["D"],
  p(r"Focal length remains same. \(I \propto d^2\), Intensity of image will be \(I - \frac{I}{4} = \frac{3I}{4}\)."))

q(24, "Ray Optics and Optical Instruments",
  p(r"A ray of light travelling in a transparent medium of refractive index \(\mu\), falls on a surface separating the medium from air at an angle of incidence of \(45^\circ\). For which of the following value of \(\mu\) the ray can undergo total internal reflection?"),
  opts(r"\(\mu = 1.25\)", r"\(\mu = 1.33\)", r"\(\mu = 1.40\)", r"\(\mu = 1.50\)"),
  ["D"],
  p(r"\(\mu > \sqrt{2}\)"))

q(25, "Electric Charges and Fields",
  p("Two positive ions, each carrying a charge q, are separated by a distance d. If F is the force of repulsion between the ions, the number of electrons missing from each ion will be (e being the charge on an electron)"),
  opts(r"\(\frac{4\pi\varepsilon_0Fd^2}{q^2}\)", r"\(\frac{4\pi\varepsilon_0Fd^2}{e^2}\)", r"\(\sqrt{\frac{4\pi\varepsilon_0Fe^2}{d^2}}\)", r"\(\sqrt{\frac{4\pi\varepsilon_0Fd^2}{e^2}}\)"),
  ["D"],
  p(r"\(F = \frac{1}{4\pi\varepsilon_0} \times \frac{e^2n^2}{d^2}\)", r"\(n = \sqrt{\frac{4\pi\varepsilon_0Fd^2}{e^2}}\)"))

at(9)

q(26, "Electric Charges and Fields",
  p(r"A square surface of side L meter in the plane of the paper is placed in a uniform electric field E (volt/m) acting along the same plane at an angle \(\theta\) with the horizontal side of the square as shown in figure. The electric flux linked to the surface, in units of volt-m, is",
    img(26, 9, (495, 122, 700, 290), "a square in the plane of the paper with parallel field lines E drawn in the same plane at angle theta to its horizontal side")),
  opts("Zero", r"\(EL^2\)", r"\(EL^2\cos\theta\)", r"\(EL^2\sin\theta\)"),
  ["A"],
  p(r"\(\phi = \vec{E} \cdot \vec{S}\), here \(\vec{E} \perp \vec{S} \Rightarrow \phi = 0\)"))

q(27, "Electrostatic Potential and Capacitance",
  p(r"A series combination of \(n_1\) capacitors, each of value \(C_1\), is charged by a source of potential difference 4 V. When another parallel combination of \(n_2\) capacitors, each of value \(C_2\), is charged by a source of potential difference V, it has the same (total) energy stored in it, as the first combination has. The value of \(C_2\), in terms of \(C_1\), is then"),
  opts(r"\(\frac{16C_1}{n_1n_2}\)", r"\(\frac{2C_1}{n_1n_2}\)", r"\(16\frac{n_2}{n_1}C_1\)", r"\(2\frac{n_2}{n_1}C_1\)"),
  ["A"],
  None)

q(28, "Current Electricity",
  p(r"A potentiometer circuit is set up as shown. The potential gradient, across the potentiometer wire, is k volt/cm and the ammeter, present in the circuit, reads 1.0 A when two way key is switched off. The balance points, when the key between the terminals (i) 1 and 2 (ii) 1 and 3, is plugged in, are found to be at lengths \(l_1\) cm and \(l_2\) cm respectively. The magnitudes, of the resistors R and X, in ohms, are then, equal, respectively, to",
    img(28, 9, (470, 875, 730, 1170), "a potentiometer wire AB with a driving cell, a galvanometer G with jockey, a two-way key with terminals 1, 2 and 3, resistors R and X in series with an ammeter and a second cell")),
  opts(r"\(kl_1\) and \(kl_2\)", r"\(k(l_2 - l_1)\) and \(kl_2\)", r"\(kl_1\) and \(k(l_2 - l_1)\)", r"\(k(l_2 - l_1)\) and \(kl_1\)"),
  ["C"],
  p(r"Resistance per unit length = \(k\ \frac{\Omega}{cm}\)", r"\(R \propto l_1 \Rightarrow R = kl_1\)", r"\(x \propto (l_2 - l_1) \Rightarrow x = k(l_2 - l_1)\)"))

at(10)

q(29, "Moving Charges and Magnetism",
  p("A galvanometer has a coil of resistance 100 ohm and gives a full scale deflection for 30 mA current. If it is to work as a voltmeter of 30 volt range, the resistance required to be added will be"),
  opts(r"1000 \(\Omega\)", r"900 \(\Omega\)", r"1800 \(\Omega\)", r"500 \(\Omega\)"),
  ["B"],
  p(r"\(R = \frac{V}{I_g} - G\)"))

q(30, "Current Electricity",
  p("Consider the following two statements",
    "(A) Kirchhoff's junction law follows from the conservation of charge.",
    "(B) Kirchhoff's loop law follows from the conservation of energy.",
    "Which of the following is correct?"),
  opts("Both (A) and (B) are correct", "Both (A) and (B) are wrong", "(A) is correct and (B) is wrong", "(A) is wrong and (B) is correct"),
  ["A"],
  None)

q(31, "Current Electricity",
  p(r"In producing chlorine by electrolysis 100 kW power at 125 V is being consumed. How much chlorine per minute is liberated (E.C.E. of chlorine is \(0.367 \times 10^{-6}\) kg/C)"),
  opts(r"\(3.67 \times 10^{-3}\) kg", r"\(1.76 \times 10^{-3}\) kg", r"\(9.67 \times 10^{-3}\) kg", r"\(17.61 \times 10^{-3}\) kg"),
  ["D"],
  p(r"\(I = \frac{P}{V}\)", "m = ZIt"),
  note="Syllabus: Chemical effects of current / electrolysis (not in the NEET 2026 syllabus)")

q(32, "Moving Charges and Magnetism",
  p(r"A square current carrying loop is suspended in a uniform magnetic field acting in the plane of the loop. If the force on one arm of the loop is \(\vec{F}\), the net force on the remaining three arms of the loop is"),
  opts(r"\(\vec{F}\)", r"\(3\vec{F}\)", r"\(-\vec{F}\)", r"\(-3\vec{F}\)"),
  ["C"],
  p(r"\(\vec{F}_1 + \vec{F}_2 = 0\)", r"\(\vec{F}_1 = -\vec{F}_2\)"))

q(33, "Moving Charges and Magnetism",
  p(r"A thin ring of radius R meter has charge q coulomb uniformly spread on it. The ring rotates about its axis with a constant frequency of f revolutions/s. The value of magnetic induction in Wb/m<sup>2</sup> at the centre of the ring is"),
  opts(r"\(\frac{\mu_0qf}{2R}\)", r"\(\frac{\mu_0qf}{2\pi R}\)", r"\(\frac{\mu_0q}{2\pi fR}\)", r"\(\frac{\mu_0q}{2fR}\)"),
  ["A"],
  p(r"\(I = qf\)", r"\(B = \frac{\mu_0I}{2R} = \frac{\mu_0qf}{2R}\)"))

at(11)

q(34, "Magnetism and Matter",
  p("Electromagnets are made of soft iron because soft iron has"),
  opts("High retentivity and low coercive force", "Low retentivity and high coercive force", "High retentivity and high coercive force", "Low retentivity and low coercive force"),
  ["D"],
  None)

q(35, "Magnetism and Matter",
  p("A vibration magnetometer placed in magnetic meridian has a small bar magnet. The magnet executes oscillations with a time period of 2 sec in earth's horizontal magnetic field of 24 microtesla. When a horizontal field of 18 microtesla is produced opposite to the earth's field by placing a current carrying wire, the new time period of magnet will be"),
  opts("4 s", "1 s", "2 s", "3 s"),
  ["A"],
  p(r"\(T \propto \frac{1}{\sqrt{B}}\)", r"\(\frac{T_2}{T_1} = \sqrt{\frac{B_1}{B_2}} = \sqrt{\frac{24}{6}} = 2\)"))

q(36, "Electromagnetic Induction",
  p(r"A conducting circular loop is placed in a uniform magnetic field, B = 0.025 T with its plane perpendicular to the loop. The radius of the loop is made to shrink at a constant rate of 1 mms<sup>–1</sup>. The induced emf when the radius is 2 cm is".replace(r"–1", "–1")),
  opts(r"2 \(\mu\)V", r"2\(\pi\mu\)V", r"\(\pi\mu\)V", r"\(\frac{\pi}{2}\mu\)V"),
  ["C"],
  p(r"\(\phi = B\pi r^2\)", r"\(|\varepsilon| = \frac{d\phi}{dt} = B\pi 2r\frac{dr}{dt}\)", r"\(= 0.025 \times \pi \times 2 \times 10^{-2} \times 1 \times 10^{-3}\)", r"\(= \pi\mu\)V"))

q(37, "Alternating Current",
  p("In the given circuit the reading of voltmeter V<sub>1</sub> and V<sub>2</sub> are 300 volts each. The reading of the voltmeter V<sub>3</sub> and ammeter A are respectively",
    img(37, 11, (410, 1195, 790, 1380), "an AC source of 220 V, 50 Hz in series with an ammeter A, an inductor L, a capacitor C and a resistor R = 100 ohm, with voltmeters V1, V2 and V3 across L, C and R")),
  opts("100 V, 2.0 A", "150 V, 2.2 A", "220 V, 2.2 A", "220 V, 2.0 A"),
  ["C"],
  None)

at(12)

q(38, "Alternating Current",
  p("A 220-volt input is supplied to a transformer. The output circuit draws a current of 2.0 ampere at 440 volts. If the efficiency of the transformer is 80%, the current drawn by the primary windings of the transformer is"),
  opts("5.0 ampere", "3.6 ampere", "2.8 ampere", "2.5 ampere"),
  ["A"],
  p(r"\(I_1 = \frac{E_2I_2}{\eta E_1} = \frac{440 \times 2}{220} \times \frac{100}{80} = 5\) A"))

q(39, "Dual Nature of Radiation and Matter",
  p(r"A source S<sub>1</sub> is producing \(10^{15}\) photons per second of wavelength 5000 Å. Another source S<sub>2</sub> is producing \(1.02 \times 10^{15}\) photons per second of wavelength 5100 Å".replace(r"Å", "Å"),
    "Then (power of S<sub>2</sub>)/(power of S<sub>1</sub>) is equal to"),
  opts("0.98", "1.00", "1.02", "1.04"),
  ["B"],
  p(r"\(\frac{P_1}{P_2} = \frac{n_1\frac{hc}{\lambda_1}}{n_2\frac{hc}{\lambda_2}}\)",
    "⇒ " + r"\(\frac{P_2}{P_1} = \frac{n_2\lambda_1}{n_1\lambda_2} = \frac{1.02 \times 10^{15} \times 5000}{10^{15} \times 5100} = 1\)"))

q(40, "Moving Charges and Magnetism",
  p("A beam of cathode rays is subjected to crossed Electric (E) and Magnetic field (B). The fields are adjusted such that the beam is not deflected. The specific charge of the cathode rays is given by (where V is the potential difference between cathode and anode)"),
  opts(r"\(\frac{E^2}{2VB^2}\)", r"\(\frac{B^2}{2VE^2}\)", r"\(\frac{2VB^2}{E^2}\)", r"\(\frac{2VE^2}{B^2}\)"),
  ["A"],
  p(r"\(qV = \frac{1}{2}mv^2\)", r"\(\Rightarrow \frac{q}{m} = \frac{v^2}{2V}\), \(v = \frac{E}{B}\)", r"\(= \frac{E^2}{2VB^2}\)"))

at(13)

q(41, "Dual Nature of Radiation and Matter",
  p(r"The potential difference that must be applied to stop the fastest photo electrons emitted by a nickel surface, having work function 5.01 eV, when ultraviolet light of 200 nm falls on it, must be"),
  opts("1.2 V", "2.4 V", "–1.2 V", "–2.4 V"),
  ["C"],
  p(r"\(eV_0 = \frac{hc}{\lambda} - \phi\)", r"\(= \frac{1240\ \text{eV nm}}{200\ \text{nm}} - 5.01\) eV", "= (6.2 – 5.01) eV = 1.2 eV"))

q(42, "Nuclei",
  p(r"The activity of a radioactive sample is measured as \(N_0\) counts per minute at t = 0 and \(N_0/e\) counts per minute at t = 5 minutes. The time (in minutes) at which the activity reduces to half its value is"),
  opts(r"\(5\log_e 2\)", r"\(\log_e\frac{2}{5}\)", r"\(\frac{5}{\log_e 2}\)", r"\(5\log_{10}5\)"),
  ["A"],
  p(r"Mean life = \(T_{av}\) = 5 minute", r"\(\Rightarrow \lambda = \frac{1}{5}\) /minute", r"\(T_{1/2} = \frac{\log_e 2}{\lambda} = 5\log_e 2\)"))

q(43, "Atoms",
  p(r"The energy of a hydrogen atom in the ground state is –13.6 eV. The energy of a He<sup>+</sup> ion in the first excited state will be".replace(r"–", "–")),
  opts("–6.8 eV", "–13.6 eV", "–27.2 eV", "–54.4 eV"),
  ["B"],
  p(r"\(E_n = \frac{z^2}{n^2}(-13.6\ \text{eV}) = \frac{4}{4}(-13.6\ \text{eV}) = -13.6\) eV"))

q(44, "Nuclei",
  p(r"The mass of a \(^{7}_{3}\mathrm{Li}\) nucleus is 0.042 u less than the sum of the masses of all its nucleons. The binding energy per nucleon of \(^{7}_{3}\mathrm{Li}\) nucleus is nearly"),
  opts("23 MeV", "46 MeV", "5.6 MeV", "3.9 MeV"),
  ["C"],
  p(r"\(BE = \Delta Mc^2 = 0.042 \times 931\) MeV", r"\(\frac{BE}{A} = \frac{0.042 \times 931}{7}\) MeV = 5.6 MeV"))

at(14)

q(45, "Atoms",
  p(r"A alpha nucleus of energy \(\frac{1}{2}mv^2\) bombards a heavy nuclear target of charge Ze. Then the distance of closest approach for the alpha nucleus will be proportional to"),
  opts(r"\(\frac{1}{v^4}\)", r"\(\frac{1}{Ze}\)", r"\(v^2\)", r"\(\frac{1}{m}\)"),
  ["D"],
  p(r"\(r_0 = \frac{1}{4\pi\varepsilon_0}\frac{ze^2}{\frac{1}{2}mv^2}\)"))

q(46, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A common emitter amplifier has a voltage gain of 50, an input impedance of 100 \(\Omega\) and an output impedance of 200 \(\Omega\). The power gain of the amplifier is"),
  opts("50", "500", "1000", "1250"),
  ["D"],
  p(r"\(A_V = \frac{I_C}{I_B}\frac{R_{out}}{R_{in}} \Rightarrow \frac{I_C}{I_B} = \frac{50 \times 100}{200} = 25\)", r"\(P_{out} = \frac{V_{out}}{V_{in}}\left(\frac{I_C}{I_B}\right)\)"))

q(47, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which one of the following bonds produces a solid that reflects light in the visible region and whose electrical conductivity decreases with temperature and has high melting point?"),
  opts("Covalent bonding", "Metallic bonding", "van der Waal's bonding", "Ionic bonding"),
  ["B"],
  None,
  note="Syllabus: Solids and bonding / metals (not in the NEET 2026 syllabus)")

q(48, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The device that can act as a complete electronic circuit is"),
  opts("Zener diode", "Junction diode", "Integrated circuit", "Junction transistor"),
  ["C"],
  None)

at(15)

q(49, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which of the following statement is False?"),
  opts("The resistance of intrinisic semiconductor decreases with increase of temperature",
       "Pure Si doped with trivalent impurities gives a p-type semiconductor",
       "Majority carries in a n-type semiconductors are holes",
       "Minority carries in a p-type semiconductor are electrons"),
  ["C"],
  None)

q(50, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("To get an output Y = 1 from the circuit shown below, the input must be",
    img(50, 15, (440, 355, 750, 435), "logic circuit: inputs A and B feed an OR gate, whose output and input C feed an AND gate giving output Y")),
  opts("A = 1, B = 0, C = 0", "A = 0, B = 1, C = 0", "A = 0, B = 0, C = 1", "A = 1, B = 0, C = 1"),
  ["D"],
  None)

paper.save()
