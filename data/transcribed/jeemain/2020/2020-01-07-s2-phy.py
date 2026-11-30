"""7 Jan 2020 Shift 2, Physics (Q1-Q25), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-07-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Moving Charges and Magnetism",
  p(r"A particle of mass m and charge q has an initial velocity \(\vec{v} = v_0\hat{j}\). If an electric field \(\vec{E} = E_0\hat{i}\) and magnetic field \(\vec{B} = B_0\hat{i}\) act on the particle, its speed will double after a time :"),
  opts(r"\(\frac{3mv_0}{qE_0}\)", r"\(\frac{\sqrt{2}mv_0}{qE_0}\)", r"\(\frac{\sqrt{3}mv_0}{qE_0}\)", r"\(\frac{2mv_0}{qE_0}\)"),
  ["C"],
  p(r"\(\Rightarrow V_x^2 + V_y^2 = V^2\)",
    r"\(\Rightarrow V_0^2 + V^2 = 4V_0^2\)",
    r"\(\Rightarrow V = \sqrt{3}V_0\)",
    r"Velocity in the direction of \(\vec{E}\) will change",
    r"\(u_x = 0\)",
    r"\(v_x = \sqrt{3}V_0\)",
    r"\(a_x = \frac{qE_0}{m}\)",
    r"\(t = \frac{\sqrt{3}mV_0}{qE_0}\)"))

q(2, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the figure, potential difference between A and B is :",
    img(2, 1, (455, 995, 780, 1170), "circuit: a 30 V battery in series with a 10 kilo-ohm resistor, then at A a diode in the top wire leading to a 10 kilo-ohm resistor on the right; a second 10 kilo-ohm resistor is connected between A and B in the middle branch; B is on the bottom wire")),
  opts("10 V", "zero", "5 V", "15 V"),
  ["A"],
  p(img(2, 1, (455, 1220, 780, 1380), "the same circuit with the diode replaced by a plain wire (diode conducting): current i1 leaves the 30 V battery through the 10 kilo-ohm resistor to A, where it splits, current i going down through the middle 10 kilo-ohm resistor"),
    r"\(i_1 = \frac{30}{15 \times 10^3}\)",
    r"\(i_1 = 2 \times 10^{-3}\)",
    r"\(i = \frac{i_1}{2} = 10^{-3}\)",
    r"\(\Delta V = iR = 10^{-3} \times 10 \times 10^3 = 10\,\text{V}\)"))

at(2)

q(3, "Electromagnetic Induction",
  p(r"An emf of 20 V is applied at time t = 0 to a circuit containing in series 10 mH inductor and \(5\,\Omega\) resistor. The ratio of the currents at time t = \(\infty\) and at t = 40 s is close to: (Take \(e^2 = 7.389\))"),
  opts("1.15", "1.06", "1.46", "0.84"),
  ["B"],
  p(r"\(i = i_0(1 - e^{-Rt/L})\)",
    r"\(i = i_0\left(1 - e^{\frac{-5 \times 40}{10 \times 10^{-3}}}\right)\)",
    r"\(\frac{i_0}{i} \approx 1\)",
    "Then most appropriate option is 1.06"),
  status="NEEDS_REVIEW",
  key="Printed key: option 2 (1.06)",
  note="Please decide by hand against NTA's final key. As printed (L = 10 mH, R = 5 ohm, t = 40 s) Rt/L = 20000 and the ratio is exactly 1, which is no option; 1.06 is merely the nearest option, as the source argues. The hint e^2 = 7.389 suggests intended data with Rt/L = 2 (e.g. t = 4 ms), giving 1/(1 - e^-2) = 1.156, option 1 (1.15). If NTA's key is 1.06 keep B; if it is 1.15, restore the intended data and set A; if NTA dropped it, mark BONUS.")

q(4, "Wave Optics",
  p(r"In a Young's double slit experiment, the separation between the slits is 0.15 mm. In the experiment, a source of light of wavelength 589 nm is used and the interference pattern is observed on a screen kept 1.5 m away. The separation between the successive bright fringes on the screen is -"),
  opts("6.9 mm", "4.9 mm", "3.9 mm", "5.9 mm"),
  ["D"],
  p(r"\(\beta = \frac{\lambda D}{d}\)",
    r"\(= \frac{1.5 \times 589 \times 10^{-9}}{0.15 \times 10^{-3}}\)",
    r"\(= 5.9\) mm"))

q(5, "Gravitation",
  p(r"A box weighs 196 N on a spring balance at the north pole. Its weight recorded on the same balance if it is shifted to the equator is close to (Take g = 10 ms<sup>&minus;2</sup> at the north pole and the radius of the earth = 6400 km)"),
  opts("194.32 N", "195.66 N", "195.32 N", "194.66 N"),
  ["C"],
  p(r"\(W = Mg - M\omega^2 R\)",
    r"\(= 196 - (19.6)\left(\frac{2\pi}{24 \times 3600}\right)^2 \times 6400 \times 10^3\)",
    r"\(W = 195.32\)"))

at(3)

q(6, "System of Particles and Rotational Motion",
  p(r"Mass per unit area of a circular disc of radius a depends on the distance r from its centre as \(\sigma(r) = A + Br\). The moment of inertia of the disc about the axis, perpendicular to the plane and passing through its centre is-"),
  opts(r"\(2\pi a^4\left(\frac{A}{4} + \frac{aB}{5}\right)\)", r"\(\pi a^4\left(\frac{A}{4} + \frac{aB}{5}\right)\)",
       r"\(2\pi a^4\left(\frac{aA}{4} + \frac{B}{5}\right)\)", r"\(2\pi a^4\left(\frac{A}{4} + \frac{B}{5}\right)\)"),
  ["A"],
  p(img(6, 3, (180, 270, 365, 450), "a circular disc with a thin concentric ring of radius r and thickness dr marked by dashed circles"),
    r"\(dI = dm\,r^2\)",
    r"\(= \sigma 2\pi r(dr)r^2\)",
    r"\(\int dI = \int_0^a 2\pi r^3 (A + Br)\,dr\)",
    r"\(I = 2\pi a^4\left(\frac{A}{4} + \frac{aB}{5}\right)\)"))

q(7, "Current Electricity",
  p(r"In a building there are 15 bulbs of 45 W, 15 bulbs of 100 W, 15 small fans of 10 W and 2 heaters of 1 kW. The voltage of electric main is 220 V. The minimum fuse capacity (rated value) of the building will be -"),
  opts("15 A", "10 A", "25 A", "20 A"),
  ["D"],
  p(r"Total Power \(= 15 \times 45 + 15 \times 100 + 15 \times 10 + 2 \times 10^3 = VI\)",
    r"\(I = \frac{4325}{V} = \frac{4325}{220}\)",
    r"\(= 19.66\)",
    r"\(I \approx 20\) A"))

q(8, "Waves",
  p(r"A stationary observer receives sound from two identical tuning forks, one of which approaches and the other one recedes with the same speed (much less than the speed of sound). The observer hears 2 beats/sec. The oscillation frequency of each tuning fork is \(\nu_0 = 1400\) Hz and the velocity of sound in air is 350 m/s. The speed of each tuning fork is close to -"),
  opts(r"\(\frac{1}{4}\) m/s", r"\(\frac{1}{2}\) m/s", r"\(\frac{1}{8}\) m/s", "1 m/s"),
  ["A"],
  p(img(8, 3, (430, 1250, 780, 1395), "an observer standing between two tuning forks of frequency f0, each moving with speed v to the right, so that the left fork approaches the observer and the right fork recedes"),
    r"\(f_1 = \left(\frac{c}{c - v}\right)f_0\)",
    r"\(f_2 = \left(\frac{c}{c + v}\right)f_0\)",
    r"beat frequency \(= f_1 - f_2\)",
    r"\(= cf_0\left(\frac{1}{c - v} - \frac{1}{c + v}\right)\)",
    r"\(= cf_0\left(\frac{2v}{c^2 - v^2}\right)\)",
    r"\(c \gg v\)",
    r"\(= \frac{2f_0 v}{c} = 2\)",
    r"\(v = \frac{1}{4}\) m/s"))

at(4)

q(9, "Thermodynamics",
  p(r"Two ideal Carnot engines operate in cascade (all heat given up by one engine is used by the other engine to produce work) between temperature, \(T_1\) and \(T_2\). The temperature of the hot reservoir of the first engine is \(T_1\) and the temperature of the cold reservoir of the second engine is \(T_2\). T is temperature of the sink of first engine which is also the source for the second engine. How is T related to \(T_1\) and \(T_2\), if both the engines perform equal amount of work ?"),
  opts(r"\(T = \sqrt{T_1 T_2}\)", r"\(T = \frac{T_1 + T_2}{2}\)", r"\(T = \frac{2T_1 T_2}{T_1 + T_2}\)", r"\(T = 0\)"),
  ["B"],
  p(img(9, 4, (540, 840, 680, 1170), "two Carnot engines H in cascade: the first takes heat Q1 from the reservoir at T1, does work W and gives Q2 to the reservoir at T; the second takes Q2 from T, does work W and gives Q3 to the reservoir at T2"),
    r"\(\frac{Q_2}{Q_1} = \frac{T}{T_1}\) ......... (i)",
    r"\(\frac{Q_3}{Q_1} = \frac{T_2}{T}\) ......... (ii)",
    r"\(\frac{Q_3}{Q_1} = \frac{T_2}{T_1}\) ......... (iii)",
    "work is same",
    r"\(Q_1 - Q_2 = Q_2 - Q_3\)",
    r"\(\Rightarrow Q_1 + Q_3 = 2Q_2\)",
    r"\(\Rightarrow \frac{T_1}{T} + \frac{T_2}{T} = 2\)",
    r"\(T = \frac{T_1 + T_2}{2}\)"))

at(5)

q(10, "Nuclei",
  p(r"The activity of a radioactive sample falls from \(700\ \text{s}^{-1}\) to \(500\ \text{s}^{-1}\) in 30 minutes. Its half life is close to -"),
  opts("66 min", "52 min", "62 min", "72 min"),
  ["C"],
  p(r"\(A = A_0 e^{-\lambda t}\)",
    r"\(500 = 700\,e^{-\lambda \times 30}\)",
    r"\(\ln\frac{7}{5} = \lambda \times 30\)",
    r"\(T = \frac{\ln 2}{\lambda} = \frac{30}{\ln\frac{7}{5}} \times \ln 2\)",
    r"\(T_{Half} \approx 62\) min"))

q(11, "Magnetism and Matter",
  p(img(11, 5, (450, 660, 760, 945), "B-H hysteresis loop of a ferromagnetic material: B axis in tesla marked at 1.0, 2.0, -1.0, -2.0 and H axis in A/m marked at -150, -50, 50, 150; the virgin curve rises from the origin to saturation and the dashed loop crosses the B axis near 1.0 and the H axis near -50 and 50"),
    "The figure gives experimentally measured B vs. H variation in a ferromagnetic material. The retentivity, co-ercivity and saturation, respectively, of the material are -"),
  opts("1.0 T, 50 A/m and 1.5 T", "1.5 T, 50 A/m and 1.0 T", "1.5 T, 50 A/m and 1.0 T", "150 A/m, 1.0 T and 1.5 T"),
  ["A"],
  p(img(11, 5, (190, 1065, 600, 1300), "hysteresis loop with arrows marking the retentivity (B-axis intercept), the co-ercivity (H-axis intercept) and the saturation magnetization (height at the top of the loop)"),
    "Retentivity = 1.0 T",
    "Co-ercivity = 50 A/m",
    "Saturation = 1.5 T"))

at(6)

q(12, "Electromagnetic Waves",
  p(r"The electric field of a plane electromagnetic wave is given by &ndash;",
    r"\(\vec{E} = E_0\frac{\hat{i} + \hat{j}}{\sqrt{2}}\cos(kz + \omega t)\)",
    r"At t = 0, a positively charged particle is at the point (x,y,z) = \(\left(0, 0, \frac{\pi}{k}\right)\). If its instantaneous velocity at (t = 0) is \(v_0\hat{k}\), the force acting on it due to the wave is -"),
  opts(r"parallel to \(\hat{k}\)", r"antiparallel to \(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\)", "zero", r"parallel to \(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\)"),
  ["B"],
  p(r"\(\vec{E} = +E_0\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\cos\pi\) (at t = 0)",
    r"Force due to magnetic field is in direction \(q(\vec{v} \times \vec{B})\) &amp; \(\vec{v} \parallel \hat{k}\)",
    "hence",
    r"\(\vec{F} = q(\vec{E} + \vec{V} \times \vec{B})\)",
    r"F is in direction of \(\vec{E}\)",
    r"i.e. \(-\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\)"))

q(13, "Work, Energy and Power",
  p(r"An elevator in a building can carry a maximum of 10 person, with the average mass of each person being 68 kg. The mass of the elevator itself is 920 kg and it moves with a constant speed of 3 m/s. The frictional force opposing the motion is 6000 N. If the elevator is moving up with its full capacity, the power delivered by the motor to the elevator (g = 10 m/s<sup>2</sup>) must be at least :"),
  opts("56300 W", "48000 W", "66000 W", "62360 W"),
  ["C"],
  p(img(13, 6, (180, 1000, 420, 1220), "free-body diagram of the elevator: tension T upward, the opposing friction force 6000 downward, and the weights 6800 (persons) and 9200 (elevator) downward"),
    r"\(T = 6800 + 9200 + 6000\)",
    r"\(= 22000\) N",
    r"Power \(= TV = 22000 \times 3\)",
    r"\(= 66000\) W"))

at(7)

q(14, "Electromagnetic Induction",
  p(r"A planar loop of wire rotates in a uniform magnetic field. Initially, at t = 0, the plane of the loop is perpendicular to the magnetic field. If it rotates with a period of 10s about an axis in its plane then the magnitude of induced emf will be maximum and minimum, respectively at -"),
  opts("2.5 s and 7.5 s", "2.5 s and 5.0 s", "5.0 s and 7.5 s", "5.0 s and 10.0 s"),
  ["B"],
  p(r"\(\phi = \vec{B} \cdot \vec{A} = BA\cos\omega t\)",
    r"\(|\varepsilon| = BA\omega\sin\omega t\)",
    r"\(\varepsilon_{max}\) when \(\omega t = \frac{\pi}{2} \Rightarrow t = 2.5\) sec",
    r"\(\varepsilon_{min}\) when \(\omega t = \pi \Rightarrow t = 5\) sec"))

q(15, "Dual Nature of Radiation and Matter",
  p(r"An electron (of mass m) and a photon have the same energy E in the range of a few eV. The ratio of the de-Broglie wavelength associated with the electron and the wavelength of the photon is (c = speed of light in vaccum)"),
  opts(r"\(\frac{1}{c}\left(\frac{2E}{m}\right)^{\frac{1}{2}}\)", r"\(\frac{1}{c}\left(\frac{E}{2m}\right)^{\frac{1}{2}}\)",
       r"\(\left(\frac{E}{2m}\right)^{\frac{1}{2}}\)", r"\(c(2mE)^{\frac{1}{2}}\)"),
  ["B"],
  p(r"\(\lambda_{De-broglie} = \frac{h}{p} = \frac{h}{\sqrt{2mE}}\)",
    r"\(\lambda_{Photon} = \frac{hc}{E}\)",
    r"Ratio \(= \frac{1}{c}\sqrt{\frac{E}{2m}}\)"))

q(16, "Mechanical Properties of Fluids",
  p(r"An ideal fluid flows (laminar flow) through a pipe of non-uniform diameter. The maximum and minimum diameters of the pipes are 6.4 cm and 4.8 cm, respectively. The ratio of the minimum and the maximum velocity of fluid in this pipe is :"),
  opts(r"\(\frac{9}{16}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{3}{4}\)", r"\(\frac{81}{256}\)"),
  ["A"],
  p(r"\(A_1 v_1 = A_2 v_2\)",
    r"\(\frac{v_{min}}{v_{max}} = \frac{A_{min}}{A_{max}}\)",
    r"\(\frac{v_{min}}{v_{max}} = \left(\frac{4.8}{6.4}\right)^2\)",
    r"\(= \frac{9}{16}\)"))

at(8)

q(17, "Units and Measurement",
  p(r"The dimension of \(\frac{B^2}{2\mu_0}\), where B is magnetic field and \(\mu_0\) is the magnetic permeability of vaccum, is :"),
  opts(r"\(ML^2T^{-2}\)", r"\(MLT^{-2}\)", r"\(ML^{-1}T^{-2}\)", r"\(ML^2T^{-1}\)"),
  ["C"],
  p(r"\(\frac{B^2}{2\mu_0}\) = Energy per unit volume",
    r"Dimension \(\Rightarrow \frac{ML^2T^{-2}}{L^3}\)",
    r"\(\Rightarrow ML^{-1}T^{-2}\)"))

q(18, "Ray Optics and Optical Instruments",
  p(r"A thin lens made of glass (refractive index = 1.5) of focal length f = 16 cm is immersed in a liquid of refractive index 1.42. If its focal length in liquid is \(f_l\), then the ratio \(f_l / f\) is closed to the integer"),
  opts("1", "17", "9", "5"),
  ["C"],
  p(r"\(\frac{1}{f} = \left(\frac{\mu_2 - \mu_1}{\mu_1}\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\frac{1}{f} = \left(\frac{1.5 - 1}{1}\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\) .... (i)",
    r"\(\frac{1}{f_1} = \left(\frac{1.5 - 1.42}{1.42}\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\) .... (ii)",
    r"\(\frac{f_1}{f} = \frac{0.5}{0.056} \approx 9\)"))

q(19, "Laws of Motion",
  p(r"A mass of 10 kg is suspended by a rope of length 4m, from the ceiling. A force F is applied horizontally at the mid-point of the rope such that the top half of the rope makes an angle of 45&deg; with the vertical. Then F equals : (Take g = 10 ms<sup>&minus;2</sup> and the rope to be massless) -"),
  opts("90 N", "100 N", "70 N", "75 N"),
  ["B"],
  p(img(19, 8, (185, 1085, 380, 1245), "a mass m = 10 kg hanging from the ceiling by a rope whose top half makes 45 degrees with the vertical, with tension T along the top half and a horizontal force F applied at the mid-point"),
    r"\(T\cos 45^\circ = 100\)",
    r"\(T\sin 45^\circ = 100 = F\)",
    r"\(F = 100\) N"))

at(9)

q(20, "Kinetic Theory",
  p(r"Under an adiabatic process, the volume of an ideal gas gets doubled. Consequently the mean collision time between the gas molecule changes from \(\tau_1\) to \(\tau_2\). If \(\frac{C_P}{C_V} = \gamma\) for this gas then a good estimate for \(\frac{\tau_2}{\tau_1}\) is given by -"),
  opts(r"\(\left(\frac{1}{2}\right)^{\frac{\gamma + 1}{2}}\)", r"\(\frac{1}{2}\)", r"\(\left(\frac{1}{2}\right)^{\gamma}\)", "2"),
  ["A"],
  p(r"\(\tau \propto \frac{V}{\sqrt{T}}\) ..... (i)",
    r"\(TV^{\gamma - 1}\) = constant ..... (ii)",
    r"\(\tau \propto \frac{V}{V^{\frac{-\gamma + 1}{2}}}\)",
    r"\(\tau \propto V^{\frac{1 + \gamma}{2}}\)",
    r"\(\frac{\tau_2}{\tau_1} = (2)^{\frac{\gamma + 1}{2}}\)"),
  status="BONUS",
  note="The PDF gives the answer as [BONUS] (NTA answer is [1]). The working gives tau2/tau1 = 2^((gamma+1)/2), which is not among the options (option 1 is its reciprocal form). Option A, NTA's answer, is entered.")

q(21, "Current Electricity",
  p(r"The balancing length for a cell is 560 cm in a potentiometer experiment. When an external resistance of \(10\,\Omega\) is connected in parallel to the cell, the balancing length changes by 60 cm. If the internal resistance of the cell is \(\frac{N}{10}\,\Omega\), where N is an integer then value of N is ................ ."),
  [],
  {"value": 12, "tolerance": 0},
  p(img(21, 9, (180, 890, 440, 1135), "potentiometer circuit: driver cell E0 with resistance R0 across the wire, balance point at 560 cm from the left end, a galvanometer G connected to the cell E0 of internal resistance r = N/10"),
    r"\(E = 560\,x\) ...... (i)",
    r"\(x \to\) potential gradient",
    r"\(E - ir = 500x\)",
    r"\(\frac{10E}{10 + r} = 500x\) ...... (ii)",
    r"(i) \(\div\) (ii)",
    img(21, 10, (180, 105, 440, 355), "the same potentiometer circuit with a 10 ohm resistor connected in parallel with the cell of internal resistance r, balance point at 500 cm"),
    r"\(r = 1.2\,\Omega\)",
    r"\(\frac{N}{10} = 1.2\)",
    r"\(N = 12\)"))

at(10)

q(22, "Electrostatic Potential and Capacitance",
  p(r"A 60 pF capacitor is fully charged by a 20 V supply. It is then disconnected from the supply and is connected to another uncharged 60pF capacitor in parallel. The electrostatic energy that is lost in this process by the time the charge is redistributed between them is (in nJ) .................... ."),
  [],
  {"value": 6, "tolerance": 0},
  p(img(22, 10, (180, 635, 400, 830), "two circuits: a capacitor C with one plate at potential V0 and the other at 0; then the same capacitor connected in parallel with a second uncharged capacitor C, both at potential V0/2 on one side and 0 on the other"),
    r"\(\Delta E = \frac{1}{2}CV_0^2 - 2\left(\frac{1}{2}C\left(\frac{V_0}{2}\right)^2\right)\)",
    r"\(= \frac{CV_0^2}{4}\)",
    r"\(= 6 \times 10^{-9} = 6\) nJ"))

q(23, "Motion in a Plane",
  p(r"The sum of two forces \(\vec{P}\) and \(\vec{Q}\) is \(\vec{R}\) such that \(|\vec{R}| = |\vec{P}|\). The angle \(\theta\) (in degrees) that the resultant of \(2\vec{P}\) and \(\vec{Q}\) will make with \(\vec{Q}\) is, .............. ."),
  [],
  {"value": 90, "tolerance": 0},
  p(img(23, 10, (180, 1210, 580, 1360), "two vector triangles: P and Q adding to give R; and 2P and Q adding to give R', with the angle alpha between R' and Q"),
    r"\(\vec{P} + \vec{Q} = \vec{R}\)",
    r"\(P^2 + Q^2 + 2PQ\cos\theta = R^2 = P^2\)",
    r"\(2P\cos\theta + Q = 0\) ...(1)",
    r"\(\tan\alpha = \frac{2P\sin\theta}{2P\cos\theta + Q}\) ...(2)",
    r"From (1) &amp; (2)",
    r"\(\alpha = 90^\circ\)"))

at(11)

q(24, "Thermal Properties of Matter",
  p(r"M grams of steam at \(100^\circ\) C is mixed with 200 g of ice at its melting point in a thermally insulated container. If it produces liquid water at \(40^\circ\) C [heat of vaporization of water is 540 cal/g and heat of fusion of ice is 80 cal/g], the value of M is ................ ."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"M gm steam at \(100^\circ\)C gives out M \(\times\) 540 to become M gm water at \(100^\circ\)C, then \(MS\Delta T = M \times 1 \times 60 = 60M\) to become M gm water at \(40^\circ\)C.",
    r"M gm ice at \(0^\circ\)C absorbs \(200 \times 80 = 16000\) to become 200 gm water at \(0^\circ\)C, then \(200 \times 1 \times 40 = 8000\) to become 200 gm water at \(40^\circ\)C.",
    r"Total heat = 600 M",
    r"Total heat = 24000 M",
    r"\(600\,M = 240000\)",
    r"\(M = 40\) gm"))

q(25, "Laws of Motion",
  p(img(25, 11, (180, 1065, 410, 1230), "a uniform cubical box on a rough floor with a horizontal force F applied at a point on its right face, a distance b above the centre of mass"),
    r"Consider a uniform cubical box of side a on a rough floor that is to be moved by applying minimum possible force F at a point b above its centre of mass (see figure). If the coefficient of friction is \(\mu = 0.4\), the maximum possible value of \(100 \times \frac{b}{a}\) for box not to topple before moving is .................. ."),
  [],
  {"value": 50, "tolerance": 0},
  p(img(25, 12, (215, 140, 530, 380), "free-body diagram of the cube of side a: normal force N upward and force F horizontal at the right edge at height b above the centre, friction f to the left at the bottom left, weight Mg downward through the centre"),
    "Torque about C.O.M.",
    r"\(Fb + f\frac{a}{2} = N\frac{a}{2}\) ...(1)",
    r"\(F \le f = \mu N\) ...(2)",
    r"\(N = Mg\) ...(3)",
    r"\(\mu N\left(b + \frac{a}{2}\right) = Mg\,\frac{a}{2}\)",
    r"\(\frac{b}{a} = 0.75\)",
    "which is not possible",
    r"Hence, answer should be \(\frac{b}{a} = 0.5\) (maximum possible)",
    r"Ans. 50 \(\left(\because 100\frac{b}{a} = 50\right)\)"))

paper.save()
