# 26 Aug 2021 Shift 2 · Physics

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-08-26-s2/resonance_Physics.pdf`


---

## Q1 · Motion in a Plane · OK · PDF page 2

The angle between vector $\vec{A}$ and $(\vec{A} - \vec{B})$ is :

<img src="images/jeemain-2021-08-26-s2-phy-q1/1.png" alt="vectors A and B drawn from a common point with 120 degrees between them, the vector minus B drawn from the tip of A, and the angle beta between A and A minus B marked at the start of A">

- **(A)** $\tan^{-1}\left(\frac{A}{0.7B}\right)$
- **(B)** $\tan^{-1}\left(\frac{-\frac{B}{2}}{A - B\frac{\sqrt{3}}{2}}\right)$
- **(C)** $\tan^{-1}\left(\frac{\sqrt{3}B}{2A - B}\right)$ ✅
- **(D)** $\tan^{-1}\left(\frac{B\cos\theta}{A - B\sin\theta}\right)$

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-08-26-s2-phy-q1/2.png" alt="vector A drawn horizontally, vector B at 60 degrees above the horizontal from its tip, minus B at 60 degrees below the horizontal, and A minus B joining the tail of A to the tip of minus B, making the angle phi with A">

$\tan\phi = \frac{B\sin 60^\circ}{A - B\cos 60^\circ}$

$\phi = \tan^{-1}\left(\frac{B\sin 60^\circ}{A - B\cos 60^\circ}\right) = \tan^{-1}\left(\frac{\sqrt{3}B}{2A - B}\right)$


---

## Q2 · Thermal Properties of Matter · OK · PDF page 3

The temperature of equal masses of three different liquids x, y and z are 10&deg;C, 20&deg;C and 30&deg;C respectively. The temperature of mixture when x is mixed with y is 16&deg;C and that when y is mixed with z is 26&deg;C. The temperature of mixture when x and z are mixed will be :

- **(A)** 20.28&deg;C
- **(B)** 25.62&deg;C
- **(C)** 23.84&deg;C ✅
- **(D)** 28.32&deg;C

**Answer:** C

**Solution:**

When A &amp; B are mixed

$m_1S_1(16 - 10) = m_2S_2(20 - 16)$

$6m_1S_1 = 4m_2S_2$ &hellip;(1)

When B &amp; C are mixed

$m_2S_2(26 - 20) = m_3S_3(30 - 26)$

$6m_2S_2 = 4m_3S_3$ &hellip;(2)

From equation (1) and (2)

$9m_1S_1 = 4m_3S_3$

When A &amp; C are mixed

$m_1S_1(T - 10) = m_3S_3(30 - T)$

$T = \frac{30m_3S_3 + 10m_1S_1}{m_1S_1 + m_3S_3}$

$T = \frac{10(3m_3S_3 + m_1S_1)}{m_3S_3 + m_1S_1}$

$T = \frac{10\left(3m_3S_3 + \frac{4}{9}m_3S_3\right)}{m_3S_3 + \frac{4}{9}m_3S_3}$

$T = \frac{10 \times 31}{13}$

$= 23.84^\circ\mathrm{C}$


---

## Q3 · Mechanical Properties of Solids · OK · PDF page 4

Two blocks of masses 3 kg are connected by a metal wire going over a smooth pulley. The breaking stress of the metal is $\frac{24}{\pi} \times 10^2\ \mathrm{Nm^{-2}}$. What is the minimum radius of the wire ? (take g = 10 ms<sup>&minus;2</sup>)

<img src="images/jeemain-2021-08-26-s2-phy-q3/1.png" alt="a smooth pulley hung from the ceiling with a string over it carrying a 3 kg block on the left and a 5 kg block on the right">

- **(A)** 1250 cm
- **(B)** 1.25 cm
- **(C)** 125 cm
- **(D)** 12.5 cm ✅

**Answer:** D

> ⚠️ The question says 'masses 3 kg' but the figure (and the working) have a 3 kg and a 5 kg block. The working is typed as printed (it writes the stress as 10^-2 where the question has 10^2, with the radius taken in cm).

**Solution:**

Tension in the string $= \frac{2m_1m_2}{(m_1 + m_2)}g$

$= \frac{2 \times 3 \times 5 \times 10}{8} = \frac{75}{2}$

Stress $= \frac{T}{A}$

$\frac{24}{\pi} \times 10^{-2} = \frac{75}{2(\pi r^2)}$

$r^2 = \frac{75}{48} \times 100$

$r^2 = \left(\frac{25}{2}\right)^2$

$R = 12.5$


---

## Q4 · Alternating Current · BONUS · PDF page 5

In the given circuit the AC source has $\omega = 100\ \mathrm{rad\ s^{-1}}$. Considering the inductor and capacitor to be ideal, what will be the current I flowing through the circuit ?

<img src="images/jeemain-2021-08-26-s2-phy-q4/1.png" alt="an AC source of 200 V driving two parallel branches: a 100 microfarad capacitor in series with a 100 ohm resistor, and a 0.50 henry inductor in series with a 50 ohm resistor; the total current I leaves the source">

- **(A)** 0.94 A ✅
- **(B)** 5.9 A ✅
- **(C)** 4.24 A ✅
- **(D)** 6 A ✅

**Answer:** A, B, C, D

> ⚠️ The two branch currents are sqrt(2) A (leading by 45 degrees) and 2 sqrt(2) A (lagging by 45 degrees), 90 degrees apart, so I = sqrt(2 + 8) = sqrt(10) = 3.16 A, which is none of the options. NTA's 4.24 A (3 sqrt(2)) adds the branch currents as if in phase, so the question is a bonus.

**Solution:**

$Z_C = \sqrt{\left(\frac{1}{\omega C}\right)^2 + R^2}$

$= \sqrt{\left(\frac{1}{100 \times 100 \times 10^{-6}}\right)^2 + 100^2}$

$= \sqrt{100^2 + 100^2} = 100\sqrt{2}$

$Z_L = \sqrt{(\omega L)^2 + R^2} = \sqrt{(100 \times 0.5)^2 + 50^2} = 50\sqrt{2}$

$i_L = \frac{200}{Z_L} = \frac{200}{50\sqrt{2}} = \frac{4}{\sqrt{2}} = 2\sqrt{2}$

$i_C = \frac{200}{Z_C} = \frac{200}{100\sqrt{2}} = \sqrt{2}$

$\cos\phi_1 = \frac{100}{100\sqrt{2}} = \frac{1}{\sqrt{2}},\ \phi_1 = 45^\circ$

$\cos\phi_2 = \frac{50}{50\sqrt{2}} = \frac{1}{\sqrt{2}},\ \phi_2 = 45^\circ$

<img src="images/jeemain-2021-08-26-s2-phy-q4/2.png" alt="a phasor diagram: the source voltage drawn horizontally, the capacitor branch current I\_C at 45 degrees above it and the inductor branch current I\_L at 45 degrees below it">

$I = \sqrt{I_C^2 + I_L^2};\quad I = \sqrt{8 + 2};\quad I = \sqrt{10}\ \mathrm{A}$


---

## Q5 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 6

Four NOR gates are connected as shown in figure. The truth table for the given figure is :

<img src="images/jeemain-2021-08-26-s2-phy-q5/1.png" alt="four NOR gates: inputs A and B feed one NOR gate directly, whose output goes to two further NOR gates (one also fed by A, the other by B), and the outputs of those two feed the final NOR gate giving Y">

- **(A)** (A, B, Y): (0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1) ✅
- **(B)** (A, B, Y): (0, 0, 1), (0, 1, 0), (1, 0, 1), (1, 1, 0)
- **(C)** (A, B, Y): (0, 0, 0), (0, 1, 1), (1, 0, 0), (1, 1, 1)
- **(D)** (A, B, Y): (0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)

**Answer:** A

**Solution:**

<img src="images/jeemain-2021-08-26-s2-phy-q5/2.png" alt="the same circuit with the outputs labelled: the first NOR gate gives the complement of (A + B), the two middle gates give the complement of (A + complement of (A + B)) and of (B + complement of (A + B)), and the last gate gives Y">

$y = \overline{\left(A + \overline{A + B}\right) + \left(B + \overline{A + B}\right)}$

$y = \overline{\left(A + \overline{A + B}\right)} \cdot \overline{\left(B + \overline{A + B}\right)}$

Truth table (A, B, Y): (0, 0, 1), (1, 1, 1), (0, 1, 0), (1, 0, 0)


---

## Q6 · System of Particles and Rotational Motion · OK · PDF page 7

The solid cylinder of length 80 cm and mass M has a radius of 20 cm. Calculate the density of the material used if the moment of inertia of the cylinder about an axis CD parallel of AB as shown in figure is 2.7 kg m<sup>2</sup>.

<img src="images/jeemain-2021-08-26-s2-phy-q6/1.png" alt="a solid vertical cylinder of mass M and length L with its axis AB through the centres of the end faces and radius r marked, and a parallel axis CD to its right at a distance L/2 from AB">

- **(A)** $7.5 \times 10^2\ \mathrm{kg/m^3}$
- **(B)** $7.5 \times 10^1\ \mathrm{kg/m^3}$
- **(C)** 14.9 kg/m<sup>3</sup>
- **(D)** $1.49 \times 10^2\ \mathrm{kg/m^3}$ ✅

**Answer:** D

> ⚠️ The first line of the working prints M l^2 for the parallel-axis term; it should be M (l/2)^2, as the next expression (l^2/4) shows. The answer is not affected.

**Solution:**

$I = \frac{Mr^2}{2} + M\ell^2 = \frac{\rho(\pi r^2)\ell r^2}{2} + (\rho\pi r^2\ell)\frac{\ell^2}{4}$

$= \rho\pi r^2\ell\left(\frac{r^2}{2} + \frac{\ell^2}{4}\right)$

$\Rightarrow \rho = \frac{I}{\pi r^2\ell\left(\frac{r^2}{2} + \frac{\ell^2}{4}\right)}$

On putting the values $\rho = 1.49 \times 10^2\ \mathrm{kg/m^3}$.


---

## Q7 · Electromagnetic Waves · OK · PDF page 7

A light beam is described by $E = 800\sin\omega\left(t - \frac{x}{c}\right)$. An electron is allowed to move normal to the propagation of light beam with a speed of $3 \times 10^7$. What is the maximum magnetic force exerted on the electron ?

- **(A)** $1.28 \times 10^{-21}\ \mathrm{N}$
- **(B)** $1.28 \times 10^{-18}\ \mathrm{N}$
- **(C)** $12.8 \times 10^{-18}\ \mathrm{N}$ ✅
- **(D)** $12.8 \times 10^{-17}\ \mathrm{N}$

**Answer:** C

**Solution:**

$E_0 = 800$

$B_0 = \frac{E_0}{C} = \frac{800\ \mathrm{V/m}}{3 \times 10^8}$

$F_m = qvB_0 = \frac{1.6 \times 10^{-19} \times 3 \times 10^7 \times 800}{3 \times 10^8}$

$= 12.8 \times 10^{-18}$ Newton


---

## Q8 · Units and Measurement · OK · PDF page 8

Match List &ndash; I with List &ndash; II :

List &ndash; I: (a) Magnetic Induction, (b) Magnetic Flux, (c) Magnetic Permeability, (d) Magnetization

List &ndash; II: (i) $ML^2T^{-2}A^{-1}$, (ii) $M^0L^{-1}A$, (iii) $MT^{-2}A^{-1}$, (iv) $MLT^{-2}A^{-2}$

Choose the most appropriate answer form the options given below :

- **(A)** (a) &ndash; (iii), (b) &ndash; (ii), (c) &ndash; (iv), (d) &ndash; (i)
- **(B)** (a) &ndash; (iii), (b) &ndash; (i), (c) &ndash; (iv), (d) &ndash; (ii) ✅
- **(C)** (a) &ndash; (ii), (b) &ndash; (iv), (c) &ndash; (i), (d) &ndash; (iii)
- **(D)** (a) &ndash; (ii), (b) &ndash; (i), (c) &ndash; (iv), (d) &ndash; (iii)

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q9 · Kinetic Theory · OK · PDF page 8

A cylindrical container of volume $4.0 \times 10^{-3}\ \mathrm{m^3}$ contains one mole of hydrogen and two moles of carbon dioxide. Assume the temperature of the mixture is 400 K. The pressure of the mixture of gases is :

[Take gas constant as $8.3\ \mathrm{J\ mol^{-1}\ K^{-1}}$]

- **(A)** $249 \times 10^1$ Pa
- **(B)** 24.9 Pa
- **(C)** $24.9 \times 10^5$ Pa ✅
- **(D)** $24.9 \times 10^3$ Pa

**Answer:** C

**Solution:**

For gas A

$P_AV = n_ART$

$P_A = \frac{(1)RT}{V}$

for gas B

$P_BV = n_BRT$

$P_B = \frac{(2)RT}{V}$

$P = P_A + P_B$

$= \frac{3RT}{V} = \frac{3 \times 8.314(400)}{4 \times 10^{-3}} = 24.9 \times 10^5$ Pa


---

## Q10 · Nuclei · OK · PDF page 9

At time t = 0, material is composed of two radioactive atoms A and B, where $N_A(0) = 2N_B(0)$. The decay constant of both kind of radioactive atoms is $\lambda$. However, A disintegrates to B and B disintegrates to C. Which of the following figures represents the evolution of $N_B(t)/N_B(0)$ with respect to time t ?

$\left[\begin{matrix} N_A(0) = \text{No. of A atoms at t = 0} \\ N_B(0) = \text{No. of B atoms at t = 0} \end{matrix}\right]$

- **(A)** <img src="images/jeemain-2021-08-26-s2-phy-q10/1.png" alt="graph of N\_B(t)/N\_B(0) against t: starts at a value below 1 (the dashed level), rises to a peak at t = 1/lambda, then falls steeply to zero">
- **(B)** <img src="images/jeemain-2021-08-26-s2-phy-q10/2.png" alt="graph of N\_B(t)/N\_B(0) against t: starts at 1 and decays smoothly, still positive at t = 1/(2 lambda)">
- **(C)** <img src="images/jeemain-2021-08-26-s2-phy-q10/3.png" alt="graph of N\_B(t)/N\_B(0) against t: starts at a value slightly above 1, rises to a peak at t = 1/(2 lambda), then falls to zero"> ✅
- **(D)** <img src="images/jeemain-2021-08-26-s2-phy-q10/4.png" alt="graph of N\_B(t)/N\_B(0) against t: starts at 1 and falls in a curve to zero exactly at t = 1/(2 lambda)">

**Answer:** C

> ⚠️ The working stops after setting up the rate equation and does not reach the graph; it is typed as printed.

**Solution:**

Rate at which nuclei of B is forming

$\frac{dN_B}{dt} = \lambda N_A - \lambda N_B$ &nbsp;&nbsp; | &nbsp;&nbsp; $N_A = N_A^0 e^{-\lambda t}$

$\frac{dN_B}{dt} = \lambda N_A^0 e^{-\lambda t} - \lambda N_B$

$\frac{dN_B}{dt} + \lambda N_B = \lambda N_A^0 e^{-\lambda t}$

$\frac{dN_B}{dt} = \lambda N_A^0 e^{-\lambda t} = -\lambda N_B$


---

## Q11 · Motion in a Plane · OK · PDF page 10

A bomb is dropped by a fighter plane flying horizontally. To an observer sitting in the plane, the trajectory of the bomb is a :

- **(A)** hyperbola
- **(B)** straight line vertically down the plane ✅
- **(C)** parabola in a direction opposite to the motion of plane
- **(D)** parabola in the direction of motion of plane

**Answer:** B

**Solution:**

Horizontal component of velocity of bomb &amp; fighter jet are same

So, bomb will remains just below the jet, path is straight line w.r.t. pilot.


---

## Q12 · Dual Nature of Radiation and Matter · OK · PDF page 10

The de-Broglie wavelength of a particle having kinetic energy E is $\lambda$. How much extra energy must be given to this particle so that the de-Broglie wavelength reduces to 75% of the initial value ?

- **(A)** E
- **(B)** $\frac{7}{9}E$ ✅
- **(C)** $\frac{16}{9}E$
- **(D)** $\frac{1}{9}E$

**Answer:** B

**Solution:**

$E \propto \frac{1}{\lambda^2}$

$E_0 = \frac{k}{\lambda^2}$

$E_1 = \frac{16k}{9\lambda^2},\ \Delta E = \frac{7}{9}E$


---

## Q13 · Electrostatic Potential and Capacitance · OK · PDF page 11

The two thin coaxial rings, each of radius 'a' and having charges +Q and &minus;Q respectively are separated by a distance of 's'. The potential difference between the centres of the two ring is :

- **(A)** $\frac{Q}{4\pi\varepsilon_0}\left[\frac{1}{a} - \frac{1}{\sqrt{s^2 + a^2}}\right]$
- **(B)** $\frac{Q}{2\pi\varepsilon_0}\left[\frac{1}{a} - \frac{1}{\sqrt{s^2 + a^2}}\right]$ ✅
- **(C)** $\frac{Q}{4\pi\varepsilon_0}\left[\frac{1}{a} + \frac{1}{\sqrt{s^2 + a^2}}\right]$
- **(D)** $\frac{Q}{2\pi\varepsilon_0}\left[\frac{1}{a} + \frac{1}{\sqrt{s^2 + a^2}}\right]$

**Answer:** B

**Solution:**

$V_1 = \frac{KQ}{a} + \frac{-KQ}{\sqrt{s^2 + a^2}}$

$V_2 = \frac{KQ}{\sqrt{s^2 + a^2}} + \frac{-KQ}{a}$

$V_1 - V_2 = \frac{Q}{2\pi\varepsilon_0}\left[\frac{1}{a} - \frac{1}{\sqrt{s^2 + a^2}}\right]$


---

## Q14 · Electromagnetic Waves · OK · PDF page 11

A transmitting antenna at top of a tower has a height of 50 m and the height of receiving antenna is 80 m. What is the range of communication for Line of Sight (LoS) mode ?

[use radius of earth = 6400 km]

- **(A)** 80.2 km
- **(B)** 57.28 km ✅
- **(C)** 144.1 km
- **(D)** 45.5 km

**Answer:** B

**Solution:**

Range $= \sqrt{2Rh_1} + \sqrt{2Rh_2}$

Putting values range = 57.28 km


---

## Q15 · Laws of Motion · OK · PDF page 11

A particle of mass m is suspended from a ceiling through a string of length L. The particle moves in a horizontal circle of radius r such that $r = \frac{L}{\sqrt{2}}$. The speed of particle will be :

- **(A)** $\sqrt{\frac{rg}{2}}$
- **(B)** $2\sqrt{rg}$
- **(C)** $\sqrt{2rg}$
- **(D)** $\sqrt{rg}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2021-08-26-s2-phy-q15/1.png" alt="a conical pendulum: a string of length l at angle theta to the vertical, the particle on a horizontal circle of radius r, with mg acting downwards and m v squared over r acting towards the centre">

$\sin\theta = \frac{1}{\sqrt{2}}$

$\theta = 45^\circ$

$\tan\theta = \frac{mv^2/r}{mg} = \frac{v^2}{rg} = 1$

$v^2 = rg$

$v = \sqrt{rg}$


---

## Q16 · Current Electricity · OK · PDF page 12

If you are provided a set of resistances 2$\Omega$, 4$\Omega$, and 8$\Omega$. Connect these resistances so as to obtain an equivalent resistance of $\frac{46}{3}\Omega$.

- **(A)** 2$\Omega$ and 4$\Omega$ are in parallel with 6$\Omega$ and 8$\Omega$ in series ✅
- **(B)** 6$\Omega$ and 8$\Omega$ are in parallel with 2$\Omega$ and 4$\Omega$ in series
- **(C)** 2$\Omega$ and 6$\Omega$ are in parallel with 4$\Omega$ and 8$\Omega$ in series
- **(D)** 4$\Omega$ and 6$\Omega$ are in parallel with 2$\Omega$ and 8$\Omega$ in series

**Answer:** A

> ⚠️ The question lists the set as 2, 4 and 8 ohm, but the options (and the working) also use a 6 ohm resistor; typed as printed.

**Solution:**

<img src="images/jeemain-2021-08-26-s2-phy-q16/1.png" alt="the 2 ohm and 4 ohm resistors in parallel, in series with 8 ohm and 6 ohm, reduced to 4/3 ohm in series with 14 ohm">

$R_{eq} = \frac{4}{3}\Omega + 14\Omega = \frac{46}{3}\Omega$


---

## Q17 · Thermodynamics · OK · PDF page 13

A refrigerator consumes an average 35 W power to operate between temperatures &minus; 10&deg;C to 25&deg;C. If there is no loss of energy then how much average heat per second does it transfer?

- **(A)** 263 J/s ✅
- **(B)** 298 J/s
- **(C)** 350 J/s
- **(D)** 35 J/s

**Answer:** A

**Solution:**

<img src="images/jeemain-2021-08-26-s2-phy-q17/1.png" alt="a refrigerator as a circle: work W goes in, heat Q2 is taken in from the cold reservoir below and heat Q1 is given out to the hot reservoir above">

$W + Q_2 = Q_1$

$W = Q_1 - Q_2$

$\frac{Q_2}{W} = \frac{Q_2}{Q_1 - Q_2}$

$\frac{Q_2}{W} = \frac{T_2}{T_1 - T_2}$

$\frac{Q_2}{35} = \frac{263}{298 - 263}$

$Q_2 = 263$ J/s


---

## Q18 · Oscillations · OK · PDF page 13

If the length of the pendulum in pendulum clock increases by 0.1%, then the error in time per day is :

- **(A)** 43.2 s ✅
- **(B)** 8.64 s
- **(C)** 4.32 s
- **(D)** 86.4 s

**Answer:** A

**Solution:**

$T = 2\pi\sqrt{\frac{\ell}{g}}$

$T \propto \ell^{1/2}$

$\frac{\Delta t}{t} = \frac{1}{2}\frac{\Delta\ell}{\ell}$

$\frac{\Delta t}{24 \times 3600} = \frac{1}{2} \times \frac{0.1}{100}$

$\Delta t = \frac{1}{2} \times \frac{0.1}{100} \times 24 \times 3600$

$\Delta t = 43.2$ sec


---

## Q19 · Current Electricity · OK · PDF page 14

An electric bulb of 500 watt at 100 volt is used in a circuit having a 200 V supply. Calculate the resistance R to be connected in series with the bulb so that the power delivered by the bulb is 500 W.

- **(A)** 10 $\Omega$
- **(B)** 5 $\Omega$
- **(C)** 30 $\Omega$
- **(D)** 20 $\Omega$ ✅

**Answer:** D

**Solution:**

Resistance of bulb

$P = \frac{v^2}{r}$

$r = \frac{(100)^2}{500} = \frac{100 \times 100}{500} = 20$

$i = \frac{P}{v} = \frac{500}{100} = 5$ A

$\Delta V$ in resistance R = 100 V

$R = \frac{100}{5} = 20\Omega$


---

## Q20 · Electrostatic Potential and Capacitance · OK · PDF page 14

A parallel-plate capacitor with plate area A has separation d between the plates. Two dielectric slabs of dielectric constant $K_1$ and $K_2$ of same area A/2 and thickness d/2 are inserted in the space between the plates. The capacitance of the capacitor will be given by :

<img src="images/jeemain-2021-08-26-s2-phy-q20/1.png" alt="a parallel-plate capacitor with +Q on the top plate and -Q on the bottom plate, separation d; the right half of the gap holds slab K1 above slab K2, each of thickness d/2, and the left half is empty">

- **(A)** $\frac{\varepsilon_0 A}{d}\left(\frac{1}{2} + \frac{2(K_1 + K_2)}{K_1K_2}\right)$
- **(B)** $\frac{\varepsilon_0 A}{d}\left(\frac{1}{2} + \frac{K_1 + K_2}{K_1K_2}\right)$
- **(C)** $\frac{\varepsilon_0 A}{d}\left(\frac{1}{2} + \frac{K_1K_2}{K_1 + K_2}\right)$ ✅
- **(D)** $\frac{\varepsilon_0 A}{d}\left(\frac{1}{2} + \frac{K_1K_2}{2(K_1 + K_2)}\right)$

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-08-26-s2-phy-q20/2.png" alt="the equivalent circuit: capacitor C1 = (A/2) epsilon\_0 / d in parallel with the series pair C2 = K1 (A/2) epsilon\_0 / (d/2) and C3 = K2 (A/2) epsilon\_0 / (d/2)">

$C_{eq} = C_1 + \frac{C_2C_3}{C_2 + C_3}$

$C_{eq} = \frac{A\varepsilon_0}{2d} + \frac{\frac{K_1A\varepsilon_0}{d} \times \frac{K_2A\varepsilon_0}{d}}{\frac{K_1A\varepsilon_0}{d} + \frac{K_2A\varepsilon_0}{d}}$

$C_{eq} = \frac{A\varepsilon_0}{2d} + \frac{A\varepsilon_0}{d}\left(\frac{K_1K_2}{K_1 + K_2}\right) = \frac{A\varepsilon_0}{d}\left(\frac{1}{2} + \frac{K_1K_2}{K_1 + K_2}\right)$


---

## Q21 · Wave Optics · OK · PDF page 15

A source of light is placed in front of a screen. Intensity of light on the screen is I. Two Polaroids $P_1$ and $P_2$ are so placed in between the source of light and screen that the intensity of light on screen is I/2. $P_2$ should be rotated by an angle of \_\_\_\_\_\_\_\_ (degrees) so that the intensity of light on the screen becomes 3I/8.


**Answer:** 30 (± 0)

> ⚠️ The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here.

**Solution:**

<img src="images/jeemain-2021-08-26-s2-phy-q21/1.png" alt="a source of intensity I on the axis, then polaroid A giving I/2, then polaroid B turned by angle theta from A giving I/2 cos squared theta">

$I' = \frac{I}{2}\cos^2\theta$

$\frac{3I}{8} = \frac{I}{2}\cos^2\theta$

$\theta = 30^\circ$


---

## Q22 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 16

For the given circuit, the power across zener diode is \_\_\_\_\_\_\_\_\_\_\_\_ mW.

<img src="images/jeemain-2021-08-26-s2-phy-q22/1.png" alt="a 24 V battery in series with a 1 kilohm resistor, then a zener diode (V\_z = 10 V, current I\_z) in parallel with a load resistor R\_L = 5 kilohm">


**Answer:** 120 (± 0)

> ⚠️ The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here.

**Solution:**

<img src="images/jeemain-2021-08-26-s2-phy-q22/2.png" alt="the same circuit with currents labelled: i1 through the 1 kilohm resistor, i2 through the 10 V zener diode and i3 through the 5 kilohm resistor">

$i_1 = \frac{14}{1} = 14$ mA

$i_3 = \frac{10}{5} = 2$ mA

$i_2 = i_1 - i_3 = 12$ mA

Power consumed in zener diode

$= V \times i = 0.12$ W


---

## Q23 · Ray Optics and Optical Instruments · OK · PDF page 16

An object is placed at a distance of 12 cm from a convex lens. A convex mirror of focal length 15 cm is placed on other side of lens at 8 cm as shown in the figure. Image of object coincides with the object.

<img src="images/jeemain-2021-08-26-s2-phy-q23/1.png" alt="an object on the axis 12 cm to the left of a convex lens, with a convex mirror 8 cm to the right of the lens; the image formed in the absence of the mirror lies further right on the axis">

When the convex mirror is removed, a real and inverted image is formed at a position. The distance of the image from the object will be \_\_\_\_\_\_\_\_\_\_\_ (cm).


**Answer:** 50 (± 0)

> ⚠️ The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here.

**Solution:**

Image object coincide

Image by lens must be on centre of curvature of mirror. Hence, distance between object and image after removing mirror = 12 + 8 + 30 = 50


---

## Q24 · Moving Charges and Magnetism · OK · PDF page 17

A coil in the shape of an equilateral triangle of side 10 cm lies in a vertical plane between the pole pieces of permanent magnet producing a horizontal magnetic field 20 mT. The torque acting on the coil when a current of 0.2 A is passed through it and its plane becomes parallel to the magnetic field will be $\sqrt{x} \times 10^5$ Nm. The value of x is \_\_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

> ⚠️ The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here. The question prints the torque as sqrt(x) x 10^5 Nm, but the working gives sqrt(3) x 10^-5; typed as printed.

**Solution:**

$\tau = \vec{M} \times \vec{B}$

$= IAB$

$= 0.2 \times \left(\frac{\sqrt{3}a^2}{4}\right) \times 2 \times 10^{-2} = \frac{0.2 \times \sqrt{3} \times 10^{-2} \times 2 \times 10^{-2}}{4}$

$= \sqrt{3} \times 10^{-5}$


---

## Q25 · Oscillations · OK · PDF page 17

Two simple harmonic motions are represented by the equations $x_1 = 5\sin\left(2\pi t + \frac{\pi}{4}\right)$ and $x_2 = 5\sqrt{2}(\sin 2\pi t + \cos 2\pi t)$. The amplitude of second motion is \_\_\_\_\_\_\_\_\_\_ times the amplitude in first motion.


**Answer:** 2 (± 0)

> ⚠️ The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here.

**Solution:**

$A_1 = 5$

$x_2 = 5\sqrt{2}\,[\sin 2\pi t + \cos 2\pi t]$

$x_2 = 10\left[\sin\left(2\pi t + \frac{\pi}{4}\right)\right]$

$A_2 = 10$

$A_2 = 2A_1$


---

## Q26 · Units and Measurement · OK · PDF page 18

The acceleration due to gravity is found upto an accuracy of 4% on a planet. The energy supplied to a simple pendulum of known mass 'm' to undertake oscillations of time period T is being estimated. If time period is measured to an accuracy of 3%, the accuracy to which E is known as \_\_\_\_\_\_\_\_\_ %.


**Answer:** 14 (± 0)

> ⚠️ The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here.

**Solution:**

$T = 2\pi\sqrt{\frac{\ell}{g}}$

$\frac{\Delta g}{g} + \frac{2\Delta T}{T} = \frac{\Delta L}{L}$

$4 + 2 \times 3 = 10\%$

$E = \frac{1}{2}m\omega^2A^2 = \frac{1}{2}m\frac{g}{\ell}A^2 = \frac{\Delta g}{g} + \frac{\Delta L}{L} = 4 + 10 = 14\%$


---

## Q27 · Moving Charges and Magnetism · OK · PDF page 18

If the maximum value of acceleration potential provided by a radio frequency oscillator is 12 kV. The number of revolution made by a proton in cyclotron to achieve one sixth of the speed of light is \_\_\_\_\_\_\_\_\_\_\_ .

[$m_p = 1.67 \times 10^{-27}$ kg, $e = 1.6 \times 10^{-19}$ C, Speed of light = $3 \times 10^8$ m/s]


**Answer:** 543 (± 0)

> ⚠️ The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here.

**Solution:**

$2nev = \frac{1}{2}m \times v^2$

$2n \times 12 \times 10^3 \times 1.6 \times 10^{-19} = \frac{1}{2} \times 1.67 \times 10^{-27} \times (5 \times 10^7)^2$

$N = 543$


---

## Q28 · Laws of Motion · OK · PDF page 18

The coefficient of static friction between two blocks is 0.5 and the table is smooth. The maximum horizontal force that can be applied to move the blocks together is \_\_\_\_\_\_\_\_\_\_ N.

(take g = 10 ms<sup>&minus;2</sup>)

<img src="images/jeemain-2021-08-26-s2-phy-q28/1.png" alt="a 1 kg block (friction coefficient 0.5 with the block below) resting on a 2 kg block on a smooth table, with the horizontal force F pulling the 2 kg block to the right">


**Answer:** 15 (± 0)

> ⚠️ The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here. The working takes the maximum friction as 0.5 x 20 = 10 N and divides by 2 kg; the usual reading (0.5 x 1 x 10 = 5 N on the 1 kg block) gives the same limit F = 15 N, which is the printed answer.

**Solution:**

For $F_{max}$ with relative rest, $f_s$ between 2 kg &amp; 1 kg must be maximum.

<img src="images/jeemain-2021-08-26-s2-phy-q28/2.png" alt="the 2 kg block with the maximum static friction force (f\_s)max = 0.5 x 20 = 10 N shown acting to the right">

$a_{common} \le a_{max}$

$\frac{F}{3} \le \frac{10}{2}$

$F \le 15$


---

## Q29 · Electromagnetic Induction · OK · PDF page 19

A circular coil of radius 8.0 cm and 20 turns is rotated about its vertical diameter with an angular speed of 50 rad s<sup>&minus;1</sup> in a uniform horizontal field of $3.0 \times 10^{-2}$ T. The maximum emf induced the coil will be \_\_\_\_\_\_\_\_\_\_\_ $\times 10^{-2}$ volt (rounded off to the nearest integer).


**Answer:** 60 (± 0)

> ⚠️ The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here. The working prints the angular speed as 5 where the question gives 50 rad/s (50 gives the printed answer 60 x 10^-2 V); typed as printed.

**Solution:**

$\mathrm{Emf} = B\omega NA\sin\omega t$

$\mathrm{Emf}_{max} = B\omega NA = B\omega N(\pi R^2)$

$= 3 \times 10^{-2} \times 5 \times 20 \times \pi \times \frac{64}{10^4} = 60 \times 10^{-2}$ Volt


---

## Q30 · Waves · OK · PDF page 19

Two waves are simultaneously passing through a string and their equations are : $y_1 = A_1\sin k(x - vt)$, $y_2 = A_2\sin(x - vt + x_0)$. Given amplitudes $A_1 = 12$ mm and $A_2 = 5$ mm, $x_0 = 3.5$ cm and wave number $k = 6.28\ \mathrm{cm^{-1}}$. The amplitude of resulting wave will be \_\_\_\_\_\_\_\_\_\_\_\_ mm.


**Answer:** 7 (± 0)

> ⚠️ The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here. The second wave is printed as sin(x - vt + x0) without the wave number k; typed as printed.

**Solution:**

$\Delta\phi = kx_0 = \frac{2\pi}{\lambda}x_0 = 2\pi \times 3.5$ &nbsp;&nbsp; $\left(\lambda = \frac{2\pi}{k} = 1\right)$

$= 2\pi \times \frac{35}{10} = 7\pi$

$A_R = \sqrt{12^2 + 5^2 + 2 \times 12 \times 5 \times \cos(7\pi)} = \sqrt{(12 - 5)^2} = 7$
