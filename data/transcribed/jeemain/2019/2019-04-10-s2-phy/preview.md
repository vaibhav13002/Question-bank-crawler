# 10 Apr 2019 Shift 2 · Physics

30 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-04-10-s2/careerpoint_que_1733380860.pdf`


---

## Q1 · Units and Measurement · OK · PDF page 1

In the formula $X = 5YZ^2$, X and Z have dimensions of capacitance and magnetic field, respectively. What are the dimensions of Y in SI units?

- **(A)** $[M^{-3}L^{-2}T^{8}A^{4}]$ ✅
- **(B)** $[M^{-2}L^{-2}T^{6}A^{3}]$
- **(C)** $[M^{-1}L^{-2}T^{4}A^{2}]$
- **(D)** $[M^{-2}L^{0}T^{-4}A^{-2}]$

**Answer:** A

**Solution:**

$X = 5YZ^2$

$X = \text{capacitance} = \frac{Q}{V}$

$= \frac{Q^2}{\omega} = \frac{Q^2}{F.L}$

$= \frac{A^2T^2}{M^1L^1T^{-2} \times L}$

$= A^2M^{-1}L^{-2}T^4$

$= M^{-1}L^{-2}T^4A^2$

$Z = B = \frac{F}{i\ell} = \frac{M^1L^1T^{-2}}{A^1L^1} = M^1L^0T^{-2}A^{-1}$

$Z^2 = M^2T^{-4}A^{-2}$

$Y = \frac{X}{Z^2} = \frac{M^{-1}L^{-2}T^4A^2}{M^2T^{-4}A^{-2}}$

$= M^{-3}L^{-2}T^8A^4$


---

## Q2 · Electrostatic Potential and Capacitance · NEEDS_REVIEW · PDF page 1

In free space, a particle A of charge $1\ \mu\text{C}$ is held fixed at a point P. Another particle B of the same charge and mass $4\ \mu\text{g}$ is kept at a distance of 1 mm from P. If B is released, then its velocity at a distance of 9 mm from P is :

[Take $\frac{1}{4\pi\epsilon_0} = 9 \times 10^9\ \text{Nm}^2\text{C}^{-2}$]

- **(A)** 1.0 m/s
- **(B)** $3.0 \times 10^4$ m/s
- **(C)** $2.0 \times 10^3$ m/s ✅
- **(D)** $1.5 \times 10^2$ m/s

**Answer:** C

> ⚠️ The question gives the mass as 4 micro-gram (4e-9 kg), for which the source's own working gives about 6e4 m/s (not an option). The source's answer, option 3 (2.0e3 m/s), holds only if the mass is 4e-6 kg, as its last line says. Answer kept as printed.

**Solution:**

By conservation of energy

$\frac{1}{2}mv^2 = kq_1q_2\left[\frac{1}{d_1} - \frac{1}{d_2}\right]$

$= k \times 10^{-12}\left[1 - \frac{1}{9}\right] \times 10^3$

$= 9 \times 10^9 \times 10^{-9}\left[\frac{8}{9}\right] = 8$

$\frac{1}{2}mv^2 = 8$

$v = \sqrt{\frac{16}{m}} = \sqrt{\frac{16}{4 \times 10^{-9}}}$

$= 2 \times 10^4 \times \sqrt{10}$

$\simeq 6 \times 10^4$ m/s

If mass is considered as $m = 4 \times 10^{-6}$ kg then $v = 2 \times 10^3$ m/s


---

## Q3 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 1

The figure represents a voltage regulator circuit using a Zener diode. The breakdown voltage of the Zener diode is 6 V and the load resistance is, $R_L = 4\,\text{k}\Omega$. The series resistance of the circuit is $R_i = 1\,\text{k}\Omega$. If the battery voltage $V_B$ varies from 8 V to 16 V, what are the minimum and maximum values of the current through Zener diode?

<img src="images/jeemain-2019-04-10-s2-phy-q3/1.png" alt="circuit: battery V\_B in series with resistor R\_i, then a Zener diode and the load resistor R\_L connected in parallel across the battery">

- **(A)** 0.5 mA; 8.5 mA ✅
- **(B)** 1.5 mA; 8.5 mA
- **(C)** 1 mA; 8.5 mA
- **(D)** 0.5 mA; 6 mA

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-04-10-s2-phy-q3/2.png" alt="the same circuit with values: battery 8 V to 16 V, series resistor 1000 ohm, Zener diode 6 V, load 4000 ohm">

When Battery = 8 V

total current = 2 mA

$I_z = 2 - 1.5 = 0.5$ mA

Battery = 16 V

total current = 10 mA

$I_z = 10 - 1.5 = 8.5$ mA

$\therefore$ 0.5 mA, 8.5 mA


---

## Q4 · Work, Energy and Power · OK · PDF page 1

A bullet of mass 20 g has an initial speed of $1\ \text{ms}^{-1}$, just before it starts penetrating a mud wall of thickness 20 cm. If the wall offers a mean resistance of $2.5 \times 10^{-2}$ N, the speed of the bullet after emerging from the other side of the wall is close to :

- **(A)** $0.3\ \text{ms}^{-1}$
- **(B)** $0.1\ \text{ms}^{-1}$
- **(C)** $0.7\ \text{ms}^{-1}$ ✅
- **(D)** $0.4\ \text{ms}^{-1}$

**Answer:** C

**Solution:**

$M = 20$ g &emsp; $u = 1$ m/s &emsp; $v = ?$

$v^2 = u^2 + 2as$

$s = 20 \times 10^{-2}$ m

$a = -\frac{2.5 \times 10^{-2}}{2 \times 10^{-2}} = -1.25\ \text{m/s}^2$

$v^2 = 1 - 2 \times 1.25 \times 0.2$

$v^2 = 0.5 = \frac{1}{2}$

$v = \frac{1}{\sqrt{2}} = 0.7$ m/s


---

## Q5 · Electromagnetic Induction · OK · PDF page 3

A coil of self inductance 10 mH and resistance $0.1\ \Omega$ is connected through a switch to a battery of internal resistance $0.9\ \Omega$. After the switch is closed, the time taken for the current to attain 80% of the saturation value is: [take $\ln 5 = 1.6$]

- **(A)** 0.324 s
- **(B)** 0.002 s
- **(C)** 0.103 s
- **(D)** 0.016 s ✅

**Answer:** D

> ⚠️ The source's working prints '-Rt/L - ln(5)' where it means '-Rt/L = -ln(5)'; typed as the intended equation.

**Solution:**

<img src="images/jeemain-2019-04-10-s2-phy-q5/1.png" alt="circuit: a coil with R = 0.1 ohm and L = 10 mH in series with a battery of internal resistance r = 0.9 ohm and a switch">

$i = i_0\left[1 - e^{-\frac{Rt}{L}}\right]$

$0.8i_0 = i_0\left[1 - e^{-\frac{Rt}{L}}\right]$

$e^{-\frac{Rt}{L}} = 0.2 = \frac{1}{5}$

$-\frac{Rt}{L} = -\ln(5)$

$t = \frac{L}{R}\ln(5)$

$= 0.016$ sec


---

## Q6 · System of Particles and Rotational Motion · OK · PDF page 3

A metal coin of mass 5 g and radius 1 cm is fixed to a thin stick AB of negligible mass as shown in the figure. The system is initially at rest. The constant torque, that will make the system rotate about AB at 25 rotations per second in 5s, is close to :

<img src="images/jeemain-2019-04-10-s2-phy-q6/1.png" alt="a circular coin of radius 1 cm touching a vertical stick AB (A at the top, B at the bottom) at its left edge; a curved arrow at B shows rotation about AB">

- **(A)** $7.9 \times 10^{-6}$ Nm
- **(B)** $4.0 \times 10^{-6}$ Nm
- **(C)** $2.0 \times 10^{-5}$ Nm ✅
- **(D)** $1.6 \times 10^{-5}$ Nm

**Answer:** C

**Solution:**

$\alpha = \frac{d\omega}{dt} = 10\pi$

$\tau = I\alpha$

$= \frac{5}{4}(MR^2)\alpha$

$= 2 \times 10^{-5}$ N-m


---

## Q7 · Current Electricity · OK · PDF page 4

Space between two concentric conducting spheres of radii a and b ($b \gt a$) is filled with a medium of resistivity $\rho$. The resistance between the two spheres will be :

- **(A)** $\frac{\rho}{2\pi}\left(\frac{1}{a} + \frac{1}{b}\right)$
- **(B)** $\frac{\rho}{4\pi}\left(\frac{1}{a} + \frac{1}{b}\right)$
- **(C)** $\frac{\rho}{2\pi}\left(\frac{1}{a} - \frac{1}{b}\right)$
- **(D)** $\frac{\rho}{4\pi}\left(\frac{1}{a} - \frac{1}{b}\right)$ ✅

**Answer:** D

**Solution:**

Resistance of spherical shell is $R = \frac{\rho}{4\pi}\left[\frac{b - a}{ab}\right]$


---

## Q8 · Thermodynamics · OK · PDF page 4

One mole of ideal gas passes through a process where pressure and volume obey the relation $P = P_0\left[1 - \frac{1}{2}\left(\frac{V_0}{V}\right)^2\right]$. Here $P_0$ and $V_0$ are constants. Calculate the change in the temperature of the gas if its volume changes form $V_0$ to $2V_0$

- **(A)** $\frac{3}{4}\frac{P_0V_0}{R}$
- **(B)** $\frac{1}{2}\frac{P_0V_0}{R}$
- **(C)** $\frac{5}{4}\frac{P_0V_0}{R}$ ✅
- **(D)** $\frac{1}{4}\frac{P_0V_0}{R}$

**Answer:** C

> ⚠️ The first line of the source's working prints the relation with a factor 2 instead of 1/2; its values P1 = P0/2 and P2 = 7P0/8 follow the question's 1/2, and the answer is unaffected.

**Solution:**

$P = P_0\left[1 - 2\left(\frac{V_0}{V}\right)^2\right]$

When $V_1 = V_0$ &emsp; $P_1 = \frac{P_0}{2}$

$V_2 = 2V_0$ &emsp; $P_2 = \frac{7}{8}P_0$

$\Delta T = T_2 - T_1 = (P_2V_2 - V_1P_1)\frac{1}{nR}$

$= \left(\frac{7}{4} - \frac{1}{2}\right)\frac{P_0V_0}{R}$

$= \frac{5}{4}\frac{P_0V_0}{R}$


---

## Q9 · Mechanical Properties of Fluids · OK · PDF page 4

Water from a tap emerges vertically downwards with an initial speed of $1.0\ \text{ms}^{-1}$. The cross-sectional area of the tap is $10^{-4}\ \text{m}^2$. Assume that the pressure is constant throughout the stream of water and that the flow is streamlined. The cross-sectional area of the stream, 0.15 m below the tap would be : (Take $g = 10\ \text{ms}^{-2}$)

- **(A)** $5 \times 10^{-4}\ \text{m}^2$
- **(B)** $2 \times 10^{-5}\ \text{m}^2$
- **(C)** $5 \times 10^{-5}\ \text{m}^2$ ✅
- **(D)** $1 \times 10^{-5}\ \text{m}^2$

**Answer:** C

> ⚠️ The source's working prints 'A1V2 = A2V2' and 'rho(V1^2 - V2^2)/2 = rho g h'; typed with the evident intended subscripts and sign order (the answer is unaffected).

**Solution:**

<img src="images/jeemain-2019-04-10-s2-phy-q9/1.png" alt="water stream leaving a tap and narrowing as it falls; the height 0.15 m below the tap is marked">

$A_1V_1 = A_2V_2$

$10^{-4} \times 1 = A_2V_2$

$A_2V_2 = 10^{-4}$

Bernoulli's theorem

$\frac{1}{2}\rho\left(V_2^2 - V_1^2\right) = \rho gh$

$V_2^2 = V_1^2 + 2gh$

$V_2 = 2$

$\therefore A_2 = \frac{10^{-4}}{2} = 5 \times 10^{-5}\ \text{m}^2$


---

## Q10 · Moving Charges and Magnetism · OK · PDF page 5

A square loop is carrying a steady current I and the magnitude of its magnetic dipole moment is m. if this square loop is changed to a circular loop and it carries the same current, the magnitude of the magnetic dipole moment of circular loop will be:

- **(A)** $\frac{4m}{\pi}$ ✅
- **(B)** $\frac{3m}{\pi}$
- **(C)** $\frac{2m}{\pi}$
- **(D)** $\frac{m}{\pi}$

**Answer:** A

> ⚠️ The source's working writes the square loop's moment as I x pi a^2 (the area of a circle) where it means I a^2; the final answer 4m/pi is correct.

**Solution:**

$m = nIA = 1 \times I \times \pi a^2$

a = side of square

$\because 4a = 2\pi r$

$r = \frac{4a}{2\pi} = \frac{2a}{\pi}$

$\therefore m' = I\,\pi\left[\frac{2a}{\pi}\right]^2$. For circular loop

$m' = \frac{4m}{\pi}$


---

## Q11 · Mechanical Properties of Fluids · OK · PDF page 5

A submarine experiences a pressure of $5.05 \times 10^6$ Pa at a depth of $d_1$ in a sea. When it goes further to a depth of $d_2$, it experiences a pressure of $8.08 \times 10^6$ Pa. Then $d_2 - d_1$ is approximately (density of water = $10^3\ \text{kg/m}^3$ and acceleration due to gravity = $10\ \text{ms}^{-2}$) :

- **(A)** 600 m
- **(B)** 400 m
- **(C)** 300 m ✅
- **(D)** 500 m

**Answer:** C

**Solution:**

$P_1 = P_0 + \rho g d_1$

$P_2 = P_0 + \rho g d_2$

$\therefore \Delta P = \rho g[d_2 - d_1] = 3.03 \times 10^6$

$d_2 - d_1 = 303$ m

$= 300$ m


---

## Q12 · Nuclei · OK · PDF page 6

Two radioactive substances A and B have decay constants $5\lambda$ and $\lambda$ respectively. At $t = 0$, a sample has the same number of the two nuclei. The time taken for the ratio of the number of nuclei to become $\left(\frac{1}{e}\right)^2$ will be :

- **(A)** $\frac{2}{\lambda}$
- **(B)** $\frac{1}{4\lambda}$
- **(C)** $\frac{1}{2\lambda}$ ✅
- **(D)** $\frac{1}{\lambda}$

**Answer:** C

**Solution:**

$\frac{N_1}{N_2} = \frac{e^{-5\lambda t}}{e^{-\lambda t}} = e^{-4\lambda t} = e^{-2}$

$\therefore t = \frac{1}{2\lambda}$


---

## Q13 · Waves · OK · PDF page 6

The correct figure that shows, schematically, the wave pattern produced by superposition of two waves of frequencies 9 Hz and 11 Hz, is :

- **(A)** <img src="images/jeemain-2019-04-10-s2-phy-q13/1.png" alt="y against t graph with axes marked at t = 1 s and 2 s; the beat envelope (dotted) has five nodes, about 4 beat loops across the 2 s shown, with the wave inside"> ✅
- **(B)** <img src="images/jeemain-2019-04-10-s2-phy-q13/2.png" alt="y against t graph with axes marked at t = 1 s and 2 s; the beat envelope has two nodes, so about 2 beat loops across the time shown">
- **(C)** <img src="images/jeemain-2019-04-10-s2-phy-q13/3.png" alt="y against t graph with axes marked at t = 1 s and 2 s; the beat envelope has a single node near t = 1 s and ends before 2 s">
- **(D)** <img src="images/jeemain-2019-04-10-s2-phy-q13/4.png" alt="y against t graph with axes marked at t = 1 s and 2 s; the beat envelope has three nodes, so about 2 beat loops across the time shown">

**Answer:** A

**Solution:**

Beat frequency = 2 Beats/sec


---

## Q14 · Wave Optics · OK · PDF page 6

In a Young's double slit experiment, the ratio of the slit's width is 4 : 1. The ratio of the intensity of maxima to minima, close to the central fringe on the screen, will be :

- **(A)** 25 : 9
- **(B)** 4 : 1
- **(C)** $(\sqrt{3} + 1)^4 : 16$
- **(D)** 9 : 1 ✅

**Answer:** D

**Solution:**

$I_1 = 4I_0$ &emsp; $I_2 = I_0$

$I_{max} = \left(\sqrt{I_1} + \sqrt{I_2}\right)^2 = 9I_0$

$I_{min} = \left(\sqrt{I_1} - \sqrt{I_2}\right)^2 = I_0$

$\therefore \frac{I_{max}}{I_{min}} = \frac{9}{1}$


---

## Q15 · Gravitation · OK · PDF page 7

A spaceship orbits around a planet at a height of 20 km from its surface. Assuming that only gravitational field of the planet acts on the spaceship, what will be the number of complete revolutions made by the spaceship in 24 hours around the planet?

[Given ; Mass of planet = $8 \times 10^{22}$ kg, Radius of planet = $2 \times 10^6$ m, Gravitational constant $G = 6.67 \times 10^{-11}\ \text{Nm}^2/\text{kg}^2$]

- **(A)** 13
- **(B)** 9
- **(C)** 17
- **(D)** 11 ✅

**Answer:** D

> ⚠️ The source's working prints the centripetal force as mv^2/2; it means mv^2/r. The answer is unaffected.

**Solution:**

$F_g = \frac{mv^2}{r} = \frac{GMm}{r^2}$

$v = \sqrt{\frac{GM}{r}} = \sqrt{\frac{6.67 \times 10^{-11} \times 8 \times 10^{22}}{2.02 \times 10^6}}$

$v = 1.62 \times 10^3$

$T = \frac{2\pi r}{v}$

$n(T) = 24 \times 60 \times 60$

$n = \frac{24 \times 60 \times 60}{T}$

Put the value of T

$n = 11$


---

## Q16 · Waves · OK · PDF page 7

A source of sound S is moving with a velocity of 50 m/s towards a stationary observer. The observer measures the frequency of the source as 1000 Hz. What will be the apparent frequency of the source when it is moving away from the observer after crossing him? (Take velocity of sound in air is 350 m/s)

- **(A)** 750 Hz ✅
- **(B)** 857 Hz
- **(C)** 807 Hz
- **(D)** 1143 Hz

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-04-10-s2-phy-q16/1.png" alt="a stationary observer (dot) on the left and the source S moving towards the observer at 50 m/s, shown by an arrow pointing left">

$F' = \left(\frac{V - 0}{V - 50}\right)F_{source}$

$\therefore F_{source} = \frac{1000 \times 300}{350}$

Now if source moves away from observer $f'' = \left(\frac{V}{V + 50}\right) \cdot F_{source}$

$= \frac{300}{350} \times \frac{350}{400} \times 1000$

$= 750$ Hz


---

## Q17 · Atoms · OK · PDF page 7

In $\text{Li}^{++}$, electron in first Bohr orbit is excited to a level by a radiation of wavelength $\lambda$. When the ion gets deexcited to the ground state in all possible ways (including intermediate emissions), a total of six spectral lines are observed. What is the value of $\lambda$ ?

(Given : $H = 6.63 \times 10^{-34}$ Js; $c = 3 \times 10^8\ \text{ms}^{-1}$)

- **(A)** 12.3 nm
- **(B)** 10.8 nm ✅
- **(C)** 9.4 nm
- **(D)** 11.4 nm

**Answer:** B

**Solution:**

$\Delta E = \frac{hc}{\lambda} = 13.6 \times 9 - 0.85 \times 9$

$\lambda = \frac{1237}{9 \times 12.75}$ nm

$\simeq 10.8$ nm


---

## Q18 · System of Particles and Rotational Motion · OK · PDF page 8

A solid sphere of mass M and radius R is divided into two unequal parts. The first part has a mass of $\frac{7M}{8}$ and is converted into a uniform disc of radius 2R. The second part is converted into a uniform solid sphere. Let $I_1$ be the moment of inertia of the disc about its axis and $I_2$ be the moment of inertia of the new sphere about its axis. The ratio $I_1/I_2$ is given by:

- **(A)** 65
- **(B)** 140 ✅
- **(C)** 185
- **(D)** 285

**Answer:** B

> ⚠️ The source's working prints I2 = (2/5)(M/8)R\_1^2 = MR\_1^2/80; the constant is really 1/20, and the 80 only comes out if R\_1 is the radius of the new sphere in terms of R (R\_1 = R/2, so I2 = MR^2/80). The final ratio 140 is correct.

**Solution:**

$I_1 = \frac{\left(\frac{7M}{8}\right)(2R)^2}{2} = \frac{7}{4}MR^2$

$I_2 = \frac{2}{5}\left(\frac{M}{8}\right)R_1^2 = \frac{MR_1^2}{80}$

$R = 2R_1$

$\frac{I_1}{I_2} = \frac{7}{4} \times 80 = 140$


---

## Q19 · Laws of Motion · OK · PDF page 8

Two blocks A and B of masses $m_A = 1$ kg and $m_B = 3$ kg are kept on the table as shown in figure. the coefficient of friction between A and B is 0.2 and between B and the surface of the table is also 0.2. The maximum force F that can be applied on B horizontally, so that the block A does not slide over the block B is : [Take $g = 10\ \text{m/s}^2$]

<img src="images/jeemain-2019-04-10-s2-phy-q19/1.png" alt="block A resting on block B on a table; a horizontal force F acts on B towards the right">

- **(A)** 8 N
- **(B)** 40 N
- **(C)** 16 N ✅
- **(D)** 12 N

**Answer:** C

**Solution:**

<img src="images/jeemain-2019-04-10-s2-phy-q19/2.png" alt="free-body sketch: block 1 kg on block 3 kg, both friction coefficients 0.2, force F on the 3 kg block towards the right">

$a_{max} = \mu g = 2$

$F - 8 = 4 \times 2$

$F = 16$ N


---

## Q20 · Electromagnetic Waves · OK · PDF page 8

Light is incident normally on a completely absorbing surface with an energy flux of $25\ \text{W cm}^{-2}$. If the surface has an area of $25\ \text{cm}^2$, the momentum transferred to the surface in 40 min time duration will be :

- **(A)** $6.3 \times 10^{-4}$ Ns
- **(B)** $5.0 \times 10^{-3}$ Ns ✅
- **(C)** $1.4 \times 10^{-6}$ Ns
- **(D)** $3.5 \times 10^{-6}$ Ns

**Answer:** B

**Solution:**

Pressure = $\frac{I}{C}$ where I = Intensity

$\therefore \frac{F}{A} = \frac{I}{C}$

$F = \frac{IA}{C} = \frac{\Delta P}{\Delta t}$

$\Delta P = \frac{I}{C}A\,\Delta t$

$= \frac{25 \times 10^4}{3 \times 10^8} \times 25 \times 10^{-4} \times 40 \times 60$

$= 5 \times 10^{-3}$ Ns


---

## Q21 · Moving Charges and Magnetism · OK · PDF page 9

The magnitude of the magnetic field at the centre of an equilateral triangular loop of side 1 m which is carrying a current of 10 A is : [Take $\mu_0 = 4\pi \times 10^{-7}\ \text{NA}^{-2}$]

- **(A)** $3\ \mu\text{T}$
- **(B)** $18\ \mu\text{T}$ ✅
- **(C)** $9\ \mu\text{T}$
- **(D)** $1\ \mu\text{T}$

**Answer:** B

**Solution:**

$B = \frac{3\mu_0 i}{\pi a}\sin\frac{\pi}{3}\tan\frac{\pi}{3}$

$= \frac{9\mu_0 i}{2\pi a}$

$= \frac{9 \times 4\pi \times 10^{-7} \times 10}{2\pi \times 1}$

$= 18 \times 10^{-6}$ T


---

## Q22 · System of Particles and Rotational Motion · OK · PDF page 9

The time dependence of the position of a particle of mass $m = 2$ is given by $\vec{r}(t) = 2t\hat{i} - 3t^2\hat{j}$. Its angular momentum, with respect to the origin, at time $t = 2$ is

- **(A)** $36\ \hat{k}$
- **(B)** $-48\ \hat{k}$ ✅
- **(C)** $-34(\hat{k} - \hat{i})$
- **(D)** $48(\hat{i} + \hat{j})$

**Answer:** B

**Solution:**

$\vec{L} = mvr\sin\theta\ \hat{n} = m(\vec{r} \times \vec{v})$

$\vec{v} = \frac{d\vec{r}}{dt} = 2\hat{i} - 12\hat{j}$

$\vec{r} \times \vec{v} = -24\ \hat{k}$

$\therefore \vec{L} = -48\,\hat{k}$


---

## Q23 · Motion in a Plane · OK · PDF page 9

A plane is inclined at an angle $\alpha = 30°$ with respect to the horizontal. A particle is projected with a speed $u = 2\ \text{ms}^{-1}$, from the base of the plane, making an angle $\theta = 15°$ with respect to the plane as shown in the figure. the distance from the base, at which the particle hits the plane is close to : (Take $g = 10\ \text{ms}^{-2}$)

<img src="images/jeemain-2019-04-10-s2-phy-q23/1.png" alt="a plane inclined at alpha = 30 degrees to the horizontal; a particle is projected from its base with speed u along a dashed line at theta = 15 degrees above the plane">

- **(A)** 14 cm
- **(B)** 18 cm
- **(C)** 20 cm ✅
- **(D)** 26 cm

**Answer:** C

> ⚠️ The source's time of flight omits the factor 2 (it is 2u sin15 / (g cos30)); its final answer of 20 cm is right.

**Solution:**

$T = \frac{u\sin 15°}{g\cos 30°}$

$S = t(2\cos 15°) - \frac{g\sin 30°\,t^2}{2}$

$S = 20$ cm


---

## Q24 · Mechanical Properties of Solids · BONUS · PDF page 10

In an experiment, brass and steel wires of length 1 m each with areas of cross section $1\ \text{mm}^2$ are used. The wires are connected in series and one end of the combined wire is connected to a rigid support and other end is subjected to elongation. The stress required to produce a net elongation of 0.2 mm is,

[Given, the Young's Modulus for steel and brass are, respectively, $120 \times 10^9\ \text{N/m}^2$ and $60 \times 10^9\ \text{N/m}^2$]

- **(A)** $4.0 \times 10^6\ \text{N/m}^2$ ✅
- **(B)** $1.2 \times 10^6\ \text{N/m}^2$ ✅
- **(C)** $1.8 \times 10^6\ \text{N/m}^2$ ✅
- **(D)** $0.2 \times 10^6\ \text{N/m}^2$ ✅

**Answer:** A, B, C, D

> ⚠️ The source marks the answer as Bonus; its solution gets 8e6 N/m^2, which matches none of the options. Recorded as BONUS with all four options accepted.

**Solution:**

<img src="images/jeemain-2019-04-10-s2-phy-q24/1.png" alt="a brass wire and a steel wire joined end to end, the steel end fixed to a rigid wall on the right">

$k_1 = \frac{Y_1A_1}{\ell_1} = \frac{120 \times 10^9 A}{\ell}$

$k_2 = 60 \times 10^9\,\frac{A}{\ell}$

$k_{eq} = \frac{k_1k_2}{k_1 + k_2}$

$F = k_{eq}(x)$

$\frac{F}{A} = \frac{k_{eq}}{A}(x) = 8 \times 10^6$

Solution gives this answer which is not matching with any option


---

## Q25 · Oscillations · OK · PDF page 10

A simple pendulum of length L is placed between the plates of a parallel plate capacitor having electric field E, as shown in figure. Its bob has mass m and charge q. The time period of the pendulum is given by :

<img src="images/jeemain-2019-04-10-s2-phy-q25/1.png" alt="a pendulum of length L with bob of mass m and charge q hanging between the plates of a parallel plate capacitor: positive plate on the left, negative plate on the right, which is earthed; the electric field E points from left to right">

- **(A)** $2\pi\sqrt{\frac{L}{\sqrt{g^2 - \frac{q^2E^2}{m^2}}}}$
- **(B)** $2\pi\sqrt{\frac{L}{\left(g + \frac{qE}{m}\right)}}$
- **(C)** $2\pi\sqrt{\frac{L}{\left(g - \frac{qE}{m}\right)}}$
- **(D)** $2\pi\sqrt{\frac{L}{\sqrt{g^2 + \left(\frac{qE}{m}\right)^2}}}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-04-10-s2-phy-q25/2.png" alt="pendulum bob with the weight mg acting downwards and the electric force qE acting horizontally along the field E">

$T = 2\pi\sqrt{\frac{L}{a_{eff}}}$

$a_{eff} = \frac{\sqrt{(mg)^2 + (qE)^2}}{m}$

$\therefore T = 2\pi\sqrt{\frac{L}{\sqrt{g^2 + \left(\frac{qE}{m}\right)^2}}}$


---

## Q26 · Ray Optics and Optical Instruments · OK · PDF page 11

The graph shows how the magnification m produced by a thin lens varies with image distance v. What is the focal length of the lens used?

<img src="images/jeemain-2019-04-10-s2-phy-q26/1.png" alt="graph of magnification m against image distance v: a straight line rising from a point at v = a to a point at v = a + b, the rise in m being c">

- **(A)** $\frac{b^2c}{a}$
- **(B)** $\frac{b}{c}$ ✅
- **(C)** $\frac{b^2}{ac}$
- **(D)** $\frac{a}{c}$

**Answer:** B

**Solution:**

$\frac{1}{v} - \frac{1}{u} = \frac{1}{f}$

$1 - m = \frac{v}{f}$

$m = 1 - \frac{v}{f}$

$v = a,\ m = 1 - \frac{a}{f}$

at $v = a + b,\ m = 1 - \frac{a + b}{f}$

$m_2 - m_1 = c = \frac{b}{f}$

$\therefore f = \frac{b}{c}$


---

## Q27 · Mechanical Properties of Fluids · OK · PDF page 12

A cubical block of side 0.5 m floats on water with 30% of its volume under water. What is the maximum weight that can be put on the block without fully submerging it under water? [Take, density of water = $10^3\ \text{kg/m}^3$]

- **(A)** 30.1 kg
- **(B)** 87.5 kg ✅
- **(C)** 65.4 kg
- **(D)** 46.3 kg

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-10-s2-phy-q27/1.png" alt="a cubical block of side 0.5 m floating in water with a mass M placed on top of it">

$M = \rho_w[0.5 \times 0.5 \times 0.35]$

$M = 87.5$ kg


---

## Q28 · Dual Nature of Radiation and Matter · OK · PDF page 12

A 2 mW laser operates at wavelength of 500 nm. The number of photons that will be emitted per second is : [Given Planck's constant $h = 6.6 \times 10^{-34}$ Js, speed of light $c = 3.0 \times 10^8$ m/s]

- **(A)** $5 \times 10^{15}$ ✅
- **(B)** $1.5 \times 10^{16}$
- **(C)** $1 \times 10^{16}$
- **(D)** $2 \times 10^{16}$

**Answer:** A

**Solution:**

$p = \frac{nhc}{\lambda}$

$n = \frac{p\lambda}{hc} = \frac{2 \times 10^{-3} \times 5 \times 10^{-7}}{2 \times 10^{-25}}$

$\approx 5 \times 10^{15}$


---

## Q29 · Thermodynamics · OK · PDF page 12

When heat Q is supplied to a diatomic gas of rigid molecules, at constant volume its temperature increases by $\Delta T$. the heat required to produce the same change in temperature, at a constant pressure is :

- **(A)** $\frac{7}{5}Q$ ✅
- **(B)** $\frac{3}{2}Q$
- **(C)** $\frac{2}{3}Q$
- **(D)** $\frac{5}{3}Q$

**Answer:** A

**Solution:**

$Q = mC_v\,dT$

$Q^1 = nC_p\,dT$

$\frac{Q^1}{Q} = \frac{C_p}{C_v} = \gamma = \frac{7}{5}$


---

## Q30 · Mechanical Properties of Solids · OK · PDF page 12

The elastic limit of brass is 379 MPa. What should be the minimum diameter of a brass rod if it is to support a 400 N load without exceeding its elastic limit?

- **(A)** 1.16 mm ✅
- **(B)** 1.36 mm
- **(C)** 1.00 mm
- **(D)** 0.90 mm

**Answer:** A

**Solution:**

Stress = $\frac{F}{A} = \frac{400 \times 4}{\pi d^2} = 379 \times 10^6$

$d = \sqrt{1.34} \times 10^{-3}$

$\approx 1.1 \times 10^{-3}$
