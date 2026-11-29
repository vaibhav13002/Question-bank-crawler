"""28 Jul 2022 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-28-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Units and Measurement",
  p(r"Consider the efficiency of carnot's engine is given by \(\eta = \frac{\alpha\beta}{\sin\theta}\log_e \frac{\beta x}{kT}\), where \(\alpha\) and \(\beta\) are constants. If T is temperature, k is Boltzmann constant, \(\theta\) is angular displacement and x has the dimensions of length. Then, choose the incorrect option"),
  opts(r"Dimensions of \(\beta\) is same as that of force.",
       r"Dimensions of \(\alpha^{-1}x\) is same as that of energy.",
       r"Dimensions of \(\eta^{-1}\sin\theta\) is same as that of \(\alpha\beta\).",
       r"Dimensions of \(\alpha\) is same as that of \(\beta\)."),
  ["D"],
  p(r"(1) \([\beta] = \left[\frac{kT}{x}\right] = \left[\frac{E}{x}\right] = [MLT^{-2}]\)",
    r"\(= [F]\)",
    r"(2) \([\alpha, \beta] = [M^0L^0T^0]\)",
    r"\([\alpha]^{-1} = [\beta] = \left[\frac{kT}{x}\right]\)",
    r"so \([\alpha]^{-1}[x] = [kT] = [ML^{-2}T^{-2}]\)",
    r"(3) \(\eta\sin\theta = \alpha\beta\)",
    r"so \([\eta\sin\theta] = [\alpha\beta]\)",
    r"\([\eta] = [M^0L^0T^0]\) it is dimensionless quantity",
    r"(4) \([\alpha] \neq [\beta]\)"))

q(2, "Motion in a Plane",
  p(r"At time t = 0 a particle starts travelling from a height \(7\hat{z}\) cm in a plane keeping z coordinate constant. At any instant of time it's position along the \(\hat{x}\) and \(\hat{y}\) directions are defined at 3t and \(5t^3\) respectively. At t = 1 s acceleration of the particle will be"),
  opts(r"\(-30\hat{y}\)", r"\(30\hat{y}\)", r"\(30\hat{x} + 15\hat{y}\)", r"\(3\hat{x} + 15\hat{y} + 7\hat{z}\)"),
  ["B"],
  p(r"\(x = 3t \Rightarrow a_x = 0\)",
    r"\(y = 5t^3 \Rightarrow a_y = 30t\)",
    r"\(\vec{a}\,(t=1) = 30\hat{y}\)"))

at(2)

q(3, "Mechanical Properties of Fluids",
  p(r"A pressure-pump has a horizontal tube of cross sectional area \(10\ \text{cm}^2\) for the outflow of water at a speed of 20 m/s. The force exerted on the vertical wall just in front of the tube which stops water horizontally flowing out of the tube, is [given: density of water = 1000 kg/m<sup>3</sup>]"),
  opts("300 N", "500 N", "250 N", "400 N"),
  ["D"],
  p(r"\(F_w = \rho A v^2\)",
    r"\(= 10^3 \times 10 \times 10^{-4} \times 20 \times 20\)",
    r"\(= 400\ \text{N}\)"))

q(4, "Laws of Motion",
  p(r"A uniform metal chain of mass m and length 'L' passes over a massless and frictionless pully. It is released from rest with a part of its length '\(\ell\)' is hanging on one side and rest of its length 'L - \(\ell\)' is hanging on the other side of the pully. At a certain point of time, when \(\ell = \frac{L}{x}\), the acceleration of the chain is \(\frac{g}{2}\). The value of x is ______.",
    img(4, 2, (540, 590, 720, 750), "a chain hung over a pulley fixed to the ceiling; the length ℓ hangs on the left side and the length L − ℓ hangs on the right side, each marked with a double-headed arrow")),
  opts("6", "2", "1.5", "4"),
  ["D"],
  p(img(4, 2, (185, 865, 350, 1065), "a pulley fixed to the ceiling with a block m1 hanging on the left string and a block m2 hanging on the right string"),
    r"\(a = \frac{m_2 - m_1}{m_1 + m}\,g = \frac{g}{2}\)",
    r"\(\Rightarrow m_2 = 3m_1\)",
    r"\((L - \ell) = 3\ell\)",
    r"\(L = 4\ell\)",
    r"\(\ell = \frac{L}{4}\)"))

at(3)

q(5, "Work, Energy and Power",
  p(r"A bullet of mass 200 g having initial kinetic energy 90 J is shot inside a long swimming pool as shown in the figure. If it's kinetic energy reduces to 40 J within 1 s, the minimum length of the pool, the bullet has to travel so that it completely comes to rest is",
    img(5, 3, (495, 220, 757, 350), "a bullet at the left end of a long pool of water, moving to the right with a long arrow showing its direction; the pool is labelled Water")),
  opts("45 m", "90 m", "125 m", "25 m"),
  ["A"],
  p(r"\(\frac{1}{2}mx^2 = 90\)",
    r"\(\Rightarrow \frac{1}{2} \times 0.2 \times x^2 = 90\),",
    r"\(x^2 = 900\)",
    r"\(x = 30\ \text{m/s}\)",
    r"\(\frac{1}{2}mv^2 = 40 \Rightarrow v = \frac{2}{3} \times 30 = 20\ \text{m/s}\)",
    r"\(20 = 30 - a \times 1 \Rightarrow a = -10\ \text{m/s}^2\)",
    r"\(0 - x^2 = 2as\)",
    r"\(s = \frac{x^2}{-2a} = \frac{30 \times 30}{2 \times 10}\)",
    r"\(= 45\ \text{m}\)"))

q(6, "Gravitation",
  p(r"Assume there are two identical simple pendulum clocks. Clock - 1 is placed on the earth and Clock - 2 is placed on a space station located at a height h above the earth surface. Clock - 1 and Clock - 2 operate at time periods 4 s and 6 s respectively. Then the value of h is- (consider radius of earth \(R_E\) = 6400 km and g on earth 10 m/s<sup>2</sup>)"),
  opts("1200 km", "1600 km", "3200 km", "4800 km"),
  ["C"],
  p(r"\(T \propto \sqrt{\ell/g}\)",
    r"\(\Rightarrow \frac{T_1}{T_2} = \sqrt{\frac{g_2}{g_1}} = \frac{R}{R+h}\)",
    r"\(\frac{4}{6} = \frac{R}{R+h}\)",
    r"\(\Rightarrow h = R/2\)",
    r"\(= 3200\ \text{km}\)"))

at(4)

q(7, "Mechanical Properties of Fluids",
  p(r"Consider a cylindrical tank of radius 1 m is filled with water. The top surface of water is at 15 m from the bottom of the cylinder. There is a hole on the wall of cylinder at a height of 5 m from the bottom. A force of \(5 \times 10^5\) N is applied an the top surface of water using a piston. The speed of ifflux from the hole will be: (given atmosphere pressure \(P_A = 1.01 \times 10^5\) Pa, density of water \(\rho_w\) = 1000 kg/m<sup>3</sup> and gravitational acceleration g = 10 m/s<sup>2</sup>)",
    img(7, 4, (515, 225, 720, 420), "a cylindrical tank of water with a piston on top pushed down by a force of 5 × 10^5 N; the water is 15 m deep, and a hole in the wall at 5 m above the bottom, 10 m below the top surface, has water flowing out horizontally")),
  opts("11.6 m/s", "10.8 m/s", "17.8 m/s", "14.4 m/s"),
  ["C"],
  p("By Bernoulli's theorem,",
    r"\(\frac{5 \times 10^5}{\pi(1)^2} + \rho g(10) = 1.01 \times 10^5 + \frac{1}{2}\rho (v)^2\)",
    r"\(\Rightarrow v^2 = 200 + \frac{10^6}{1000\pi} - 202\)",
    r"\(\Rightarrow v \simeq 17.8\ \text{m/s}\)"))

q(8, "Kinetic Theory",
  p(r"A vessel contains 14 g of nitrogen gas at a temperature of 27\(^\circ\)C. The amount of heat to be transferred to the gas to double the r.m.s speed of its molecules will be ;",
    r"Take R = 8.32 J mol<sup>-1</sup> K<sup>-1</sup>."),
  opts("2229 J", "5616 J", "9360 J", "13, 104 J"),
  ["C"],
  p(r"\(n = 0.5\)",
    r"\(T = 300\)",
    r"For \(v_{rms}\) to be doubled \(T' = 4 \times 300 = 1200\)",
    r"\(\Rightarrow\) Heat transferred",
    r"\(= (0.5)\left(\frac{5}{2}\right)(8.32)(900)\)",
    r"\(= 9360\ \text{J}\)"))

q(9, "Electrostatic Potential and Capacitance",
  p(r"A slab of dielectric constant K has the same cross-sectional area as the plates of a parallel plate capacitor and thickness \(\frac{3}{4}d\), where d is the separation of the plates. The capacitance of the capacitor when the slab is inserted between the plates will be: (Given \(C_0\) = capacitance of capacitor with air as medium between plates.)"),
  opts(r"\(\frac{4KC_0}{3+K}\)", r"\(\frac{3KC_0}{3+K}\)", r"\(\frac{3+K}{4KC_0}\)", r"\(\frac{K}{4+K}\)"),
  ["A"],
  p(r"\(C_0 = \frac{\varepsilon_0 A}{d}\)",
    r"\(C = \frac{\varepsilon_0 A}{d - \frac{3d}{4} + \frac{3d}{4K}} = \frac{4\varepsilon_0 A K}{3d + Kd}\)",
    r"\(= \frac{4KC_0}{3+K}\)"))

at(5)

q(10, "Electric Charges and Fields",
  p(r"A uniform electric field E = (8m/e) V/m is created between two parallel plates of length 1 m as shown in figure, (where m = mass of electron and e = charge of electron). An electron enters the field symmetrically between the plates with a speed of 2 m/s. The angle of the deviation (\(\theta\)) of the path of the electron as it comes out of the field will be_______.",
    img(10, 5, (430, 205, 795, 335), "two horizontal parallel plates of length 1 m, the upper positive and the lower negative, with the electric field E pointing down; an electron enters at the middle with speed 2 m/s to the right and its dashed path curves upward, leaving the plates at an angle θ above the horizontal")),
  opts(r"\(\tan^{-1}(4)\)", r"\(\tan^{-1}(2)\)", r"\(\tan^{-1}\left(\frac{1}{3}\right)\)", r"\(\tan^{-1}(3)\)"),
  ["B"],
  p(r"\(E = \frac{8m}{e}\ \text{V/m}\)",
    r"\(\ell = 1\ \text{m}\)",
    r"\(v_x = 2\ \text{m/s}\)",
    r"\(a_y = -8\ \text{m/s}^2\)",
    r"\(t = \frac{\ell}{v_x} = \frac{1}{2}\ \text{s}\)",
    r"\(\Rightarrow |v_y| = 4\ \text{m/s}\)",
    r"\(\Rightarrow\) angle of deviation = \(\theta\)",
    r"\(\tan\theta = \frac{v_y}{v_x}\)",
    r"\(\theta = \tan^{-1}\left(\frac{4}{2}\right) = \tan^{-1}(2)\)"))

q(11, "Current Electricity",
  p("Given below are two statements:",
    r"<b>Statement I :</b> A uniform wire of resistance 80 \(\Omega\) is cut into four equal parts. These parts are now connected in parallel. The equivalent resistance of the combination will be 5 \(\Omega\).",
    r"<b>Statement II :</b> Two resistances 2R and 3R are connected in parallel in a electric circuit. The value of thermal energy developed in 3R and 2R will be in the ratio 3 : 2.",
    "In the light of the above statements, choose the <b>most appropriate</b> answer from the option given below."),
  opts("Both statement I and statement II are correct", "Both statement I and statement II are incorrect",
       "Statement I is correct but statement II is incorrect", "Statement I is incorrect but statement II is correct"),
  ["C"],
  p(r"<b>Statement I :</b> \(R_{1\,part} = \frac{80}{4} = 20\ \Omega\)",
    r"\(R_{eff} = \frac{20}{4} = 5\Omega\)",
    r"<b>Statement II</b> = Ratio = \(\frac{\frac{(\Delta V)^2}{3R}}{\frac{(\Delta V)^2}{2R}} = \frac{2}{3}\)"))

at(6)

q(12, "Moving Charges and Magnetism",
  p(r"A triangular shaped wire carrying 10 A current is placed in a uniform magnetic field of 0.5 T, as shown in figure. The magnetic force on segment CD is (Given BC = BD = 5 cm).",
    img(12, 6, (380, 190, 845, 365), "a wire running from A to B along a horizontal line, up from B to the apex C and down to D, then on to E along the same horizontal line, with BC, CD and BD each 5 cm and the current arrows along the wire; a uniform magnetic field points to the right")),
  opts("0.126 N", "0.312 N", "0.216 N", "0.245 N"),
  ["C"],
  p(r"\(\vec{F} = i\vec{\ell} \times \vec{B}\)",
    r"\(= i\ell B\sin 60^\circ\)",
    r"\(= 10 \times \frac{5}{100} \times 0.5 \times \frac{\sqrt{3}}{2}\)",
    r"\(= 0.2165\ \text{N}\)"))

q(13, "Moving Charges and Magnetism",
  p(r"The magnetic field at the center of current carrying circular loop is \(B_1\). The magnetic field at a distance of \(\sqrt{3}\) times radius of the given circular loop from the center on its axis is \(B_2\). The value of \(B_1/B_2\) will be"),
  opts(r"9 : 4", r"12 : \(\sqrt{5}\)", r"8 : 1", r"5 : \(\sqrt{3}\)"),
  ["C"],
  p(r"\(B_1 = \frac{\mu_0 i}{2R}\)",
    r"\(B_2 = \frac{\mu_0 i R^2}{2(R^2 + x^2)^{3/2}}\)",
    r"\(\Rightarrow \frac{B_1}{B_2} = \frac{1}{R^3}(R^2 + x^2)^{\frac{3}{2}}\)",
    r"\(= \frac{1}{R^3}(8R^3)\)",
    r"\(= 8\)"))

q(14, "Alternating Current",
  p(r"A transformer operating at primary voltage 8 kV and secondary voltage 160 V serves a load of 80 kW. Assuming the transformer to be ideal with purely resistive load and working on unity power factor, the loads in the primary and secondary circuit would be"),
  opts(r"800 \(\Omega\) and 1.06 \(\Omega\)", r"10 \(\Omega\) and 500 \(\Omega\)", r"800 \(\Omega\) and 0.32 \(\Omega\)", r"1.06 \(\Omega\) and 500 \(\Omega\)"),
  ["C"],
  p(r"\(V_1 i_1 = V_2 i_2 = 80\ \text{kW}\)",
    r"\(\Rightarrow i_1 = 10\ \text{A}\) and \(i_2 = \frac{80 \times 1000}{160} = 500\ \text{A}\)",
    r"\(\Rightarrow R_1 = \frac{V_1}{i_1} = 800\ \Omega\) and \(R_2 = \frac{160}{500} = 0.32\ \Omega\)"))

at(7)

q(15, "Electromagnetic Waves",
  p(r"Sun light falls normally on a surface of area \(36\ \text{cm}^2\) and exerts an average force of \(7.2 \times 10^{-9}\) N within a time period of 20 minutes. Considering a case of complete absorption, the energy flux of incident light is"),
  opts(r"\(25.92 \times 10^2\ \text{W/cm}^2\)", r"\(8.64 \times 10^{-6}\ \text{W/cm}^2\)", r"\(6.0\ \text{W/cm}^2\)", r"\(0.06\ \text{W/cm}^2\)"),
  ["D"],
  p(r"Pressure \(= \frac{I}{c}\)",
    r"\(\Rightarrow \frac{F}{A} = \frac{I}{c}\)",
    r"\(\Rightarrow I = \frac{7.2 \times 10^{-9} \times 3 \times 10^8}{36 \times 10^{-4}}\ \text{W/m}^2\)",
    r"\(= 600\ \text{W/m}^2\)",
    r"\(\Rightarrow I = 0.06\ \text{W/cm}^2\)"))

q(16, "Ray Optics and Optical Instruments",
  p(r"The power of a lens (biconvex) is \(1.25\ \text{m}^{-1}\) in particular medium. Refractive index of the lens is 1.5 and radii of curvature are 20 cm and 40 cm respectively. The refractive index of surrounding medium"),
  opts("1.0", r"\(\frac{9}{7}\)", r"\(\frac{3}{2}\)", r"\(\frac{4}{3}\)"),
  ["B"],
  p(r"\(\because \frac{1}{f} = \left(\frac{\mu_2}{\mu_1} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\Rightarrow \frac{1.25}{100} = \left(\frac{1.5}{\mu_1} - 1\right)\left(\frac{1}{20} + \frac{1}{40}\right)\)",
    r"\(\Rightarrow \frac{1}{80} = \left(\frac{1.5}{\mu_1} - 1\right) \times \left(\frac{4+2}{80}\right)\)",
    r"\(\Rightarrow \frac{1.5}{\mu_1} - 1 = \frac{1}{6}\)",
    r"\(\Rightarrow \frac{1.5}{\mu_1} = \frac{7}{6}\)",
    r"\(\Rightarrow \mu_1 = \frac{1.5 \times 6}{7} = \frac{9}{7}\)"))

q(17, "Dual Nature of Radiation and Matter",
  p("Two streams of photons, possessing energies equal to five and ten times the work function of metal are incident on the metal surface successively. The ratio of maximum velocities of the photoelectron emitted, in the two cases respectively, will be"),
  opts("1 : 2", "1 : 3", "2 : 3", "3 : 2"),
  ["C"],
  p(r"\(\frac{1}{2}mv_1^2 = 5\phi - \phi\)",
    r"And, \(\frac{1}{2}mv_2^2 = 10\phi - \phi\)",
    r"\(\Rightarrow \left(\frac{v_1}{v_2}\right)^2 = \frac{4}{9}\)",
    r"\(\Rightarrow \frac{v_1}{v_2} = \frac{2}{3}\)"))

at(8)

q(18, "Nuclei",
  p(r"A radioactive sample decays \(\frac{7}{8}\) times its original quantity in 15 minutes. The half life of the sample is"),
  opts("5 min", "7.5 min", "15 min.", "30 min."),
  ["A"],
  p(r"\(N = \frac{N_0}{2^{t/T_{1/2}}}\)",
    r"\(\Rightarrow 2^{t/T_{1/2}} = \frac{N_0}{N} = \frac{N_0}{\left(\frac{N_0}{N}\right)} = 8\)",
    r"\(\Rightarrow \frac{t}{T_{1/2}} = 3\)",
    r"\(\Rightarrow T_{1/2} = \frac{15}{3} = 5\ \text{min.}\)"))

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"An n.p.n. transistor with current gain \(\beta\) = 100 in common emitter configuration is shown in figure. The output voltage of the amplifier will be",
    img(19, 8, (395, 630, 835, 815), "common-emitter amplifier circuit with an npn transistor: a 1 mV AC source in series with a capacitor C drives the base, which has a 1 kΩ resistor and a battery in its bias branch; the collector has a 10 kΩ resistor and a battery, and the output Vout is taken across the collector through a capacitor")),
  opts("0.1 V", "1.0 V", "10 V", "100 V"),
  ["B"],
  p(r"\(\frac{V_0}{V_i} = \beta \times \left(\frac{R_C}{R_B}\right)\)",
    r"\(\Rightarrow V_0 = 100 \times \left(\frac{10}{1}\right) \times 10^{-3}\)",
    r"\(= 1.0\ \text{V}\)"))

q(20, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("A FM broad cast transmitter, using modulating signal of frequency 20 kHz has a deviation ratio of 10. The Banwidth required for transmission is"),
  opts("220 kHz", "180 kHz", "360 kHz", "440 kHz"),
  ["D"],
  p(r"Band width of FM wave = \(2(\Delta f \times f_m)\)",
    r"\(\frac{\Delta f}{f_m} = 10\) (Given)",
    r"\(\Delta f = f_m(10) = 20 \times 10 = 200\ \text{kHz}\)",
    r"BW = 2 (200 + 20) kHz",
    r"= 440 kHz"))

at(9)

q(21, "Motion in a Straight Line",
  p(r"A ball is thrown vertically upwards with a velocity of \(19.6\ \text{ms}^{-1}\) from the top of a tower. The ball strikes the ground after 6 s. The height from the ground up to which the ball can rise will be \(\left(\frac{k}{5}\right)\) m. The value of k is ______ (use g = 9.8 m/s<sup>2</sup>)"),
  [], {"value": 392, "tolerance": 0},
  p(r"\(v = 19.6\ \text{m/s}\)",
    r"\(t = 6\text{s}\)",
    r"Time taken in upward motion above tower = 2s",
    r"\(\Rightarrow\) Time taken from top most point to ground = 4s",
    r"\(\Rightarrow \sqrt{\frac{2h}{g}} = 4\)",
    r"\(h = \frac{16 \times 9.8}{2} = 8 \times 9.8\)",
    r"\(\Rightarrow k = 8 \times 9.8 \times 5 = 392\)"))

q(22, "System of Particles and Rotational Motion",
  p(r"The distance of centre of mass from end A of a one dimensional rod (AB) having mass density \(\rho = \rho_0\left(1 - \frac{x^2}{L^2}\right)\) kg/m and length L (in meter) is \(\frac{3L}{\alpha}\) m. The value of \(\alpha\) is _______. (where x is the distance from end A)"),
  [], {"value": 8, "tolerance": 0},
  p(r"\(\rho = \rho_0\left(1 - \frac{x^2}{L^2}\right)\ \text{kg/m}\)",
    r"\(x_{cm} = \frac{A\int_0^L \rho_0\left(1 - \frac{x^2}{L^2}\right)x\,dx}{A\int_0^L \rho_0\left(1 - \frac{x^2}{L^2}\right)dx}\)",
    r"\(x_{cm} = \frac{\frac{L^2}{2} - \frac{L^2}{4}}{L - \frac{L}{3}} = \frac{\frac{L^2}{4}}{\frac{2L}{3}} = \frac{3L}{8}\)",
    r"\(\Rightarrow \alpha = 8\)"))

q(23, "Mechanical Properties of Solids",
  p(r"A string of area of cross-section \(4\ \text{mm}^2\) and length 0.5 m is connected with a rigid body of mass 2 kg. The body is rotated in a vertical circular path of radius 0.5 m. The body acquires a speed of 5 m/s at the bottom of the circular path. Strain produced in the string when the body is at the bottom of the circle is __________ \(\times\ 10^{-5}\).",
    r"(use young's modulus \(10^{11}\ \text{N/m}^2\) and g = 10 m/s<sup>2</sup>)"),
  [], {"value": 30, "tolerance": 0},
  p(r"\(A = 4 \times 10^{-6}\ \text{m}^2\)",
    r"\(\ell = 0.5\ \text{m}\)",
    r"\(m = 2\ \text{kg}\)",
    r"\(v_b = 5\ \text{m/s}\)",
    r"\(T_b = mg + m\left(\frac{v_b^2}{\ell}\right)\)",
    r"\(= 20 + 2 \times \frac{25}{\frac{1}{2}} = 120\ \text{N}\)",
    r"\(\frac{\Delta\ell}{\ell} = \frac{T_b}{A} \times \frac{1}{Y} = \frac{120}{4 \times 10^{-6}} \times 10^{-11} = 30 \times 10^{-5}\)"))

at(10)

q(24, "Thermodynamics",
  p("At a certain temperature, the degrees of freedom per molecule for gas is 8. The gas performs 150 J of work when it expands under constant pressure. The amount of heat absorbed by the gas will be ________ J."),
  [], {"value": 750, "tolerance": 0},
  p(r"\(f = 8\)",
    r"\(W = P\,dV = 150\)",
    r"\(Q = W + \Delta U\)",
    r"\(= P\,dV + \frac{f}{2}P\,dV\)",
    r"\(Q = 5 \times 150 = 750\ \text{J}\)"))

q(25, "Oscillations",
  p(r"The potential energy of a particle of mass 4 kg in motion along the x-axis is given by U = 4 (1\(-\)cos 4x) J. The time period of the particle for small oscillation (sin \(\theta \simeq \theta\)) is \(\left(\frac{\pi}{K}\right)\) s. The value of K is ________."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(U = 4(1 - \cos 4x)\)",
    r"\(\Rightarrow F = -\frac{dU}{dx} = -(4)(4\sin 4x)\)",
    r"\(= -16\sin 4x\)",
    r"as small x",
    r"\(F = -16(4x) = -64x \equiv -kx\)",
    r"\(T = 2\pi\sqrt{\frac{m}{k}} = 2\pi\sqrt{\frac{4}{64}} = \frac{\pi}{2}\)",
    r"\(\Rightarrow K = 2\)"))

at(11)

q(26, "Current Electricity",
  p(r"An electrical bulb rated 220 V, 100 W, is connected in series with another bulb rated 220 V, 60 W. If the voltage across combination is 220 V, the power consumed by the 100 W bulb will be about ____ W."),
  [], {"value": 14, "tolerance": 0},
  p(r"\(P_{100} = \frac{V^2}{R_{100}} \Rightarrow R_{100} = \frac{V^2}{P_{100}}\)",
    r"\(P_{60} = \frac{V^2}{R_{60}} \Rightarrow R_{60} = \frac{V^2}{P_{60}}\)",
    r"\(P_{net} = \frac{V^2}{R_{60} + R_{100}} = \frac{P_{60}P_{100}}{P_{60} + P_{100}} = \frac{60 \times 100}{160} = 37.5\)",
    "This power developed is proportional to resistance.",
    r"So, \(P'_{100} = P_{net} \times \frac{60}{160} = 37.5 \times \frac{60}{160} \simeq 14\ \text{W}\)"))

q(27, "Electromagnetic Induction",
  p(r"For the given circuit the current through battery of 6 V just after closing the switch S will be _____ A.",
    img(27, 11, (470, 525, 770, 705), "circuit with a 6 V battery at the bottom left, a 2 Ω resistor on the left arm, a switch S at the top, a 4 Ω resistor in the middle branch, and on the right an inductor of 2 H at the top, a 2 Ω resistor on the right arm and a 2 Ω resistor at the bottom")),
  [], {"value": 1, "tolerance": 0},
  p(r"Just after closing the switch, \(i = \frac{6}{4+2} = 1\text{A}\)"))

q(28, "Ray Optics and Optical Instruments",
  p(r"An object O is placed at a distance of 100 cm In front of a concave mirror of radius of curvature 200 cm as shown in the figure. The object starts moving towards the mirror at a speed 2 cm/s. The position of the image from the mirror after 10 s will be at ______cm.",
    img(28, 11, (530, 895, 720, 1060), "a concave mirror on the right with the principal axis drawn to the left and an object O marked on the axis in front of the mirror")),
  [], {"value": 400, "tolerance": 0},
  p(r"The object after 10 second will be at u = \(-\) 80 cm.",
    r"So \(\frac{1}{v} - \frac{1}{80} = -\frac{1}{100} \Rightarrow v = \frac{8000}{+20} = 400\ \text{cm}.\)"))

q(29, "Ray Optics and Optical Instruments",
  p(r"In an experiment with a convex lens, the plot of the image distance (v') against the object distance (u') measured from the focus gives a curve v'u' = 225. if all the distance are measured in cm. The magnitude of the focal length of the lens is _______ cm."),
  [], {"value": 15, "tolerance": 0},
  p("Using Newton's formula for lenses,",
    r"\(v'u' = f^2 = 225 \Rightarrow f = 15\)"))

at(12)

q(30, "Experimental Skills",
  p(r"In an experiment to find acceleration due to gravity (g) using simple pendulum, time period of 0.5 s is measured from time of 100 oscillations with a watch of 1 s resolution. If measured value of length is 10 cm known to 1 mm accuracy, the accuracy in the determination of g is found to be x %. The value of x is ________."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\)",
    r"\(\frac{dg}{g} \times 100 = \frac{2dT}{T} \times 100 + \frac{d\ell}{\ell} \times 100\)",
    r"\(= 2 \times \frac{1}{50} \times 100 + \frac{1}{100} \times 100 = 5\ \%\)"))

paper.save()
