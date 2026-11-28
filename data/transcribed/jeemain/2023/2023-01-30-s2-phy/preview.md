# 30 Jan 2023 Shift 2 · Physics

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-01-30-s2/resonance_Physics-v1.pdf`


---

## Q1 · Units and Measurement · OK · PDF page 2

Match list I with List II :

<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr><tr><td>(A)</td><td>Torque</td><td>I</td><td>$\mathrm{kg\,m^{-1}\,s^{-2}}$</td></tr><tr><td>(B)</td><td>Energy density</td><td>II.</td><td>$\mathrm{kg\,m\,s^{-1}}$</td></tr><tr><td>(C)</td><td>Pressure gradient</td><td>III.</td><td>$\mathrm{kg\,m^{-2}\,s^{-2}}$</td></tr><tr><td>(D)</td><td>Impulse</td><td>IV.</td><td>$\mathrm{kg\,m^{2}\,s^{-2}}$</td></tr></table>

Choose the correct answer from the options given below :

- **(A)** A-IV, B-I, C-III, D-II ✅
- **(B)** A-I, B-IV, C-III, D-II
- **(C)** A-IV, B-III, C-I, D-II
- **(D)** A-IV, B-I, C-II, D-III

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q2 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 2

The output Y for the inputs A and B of circuit is given by

<img src="images/jeemain-2023-01-30-s2-phy-q2/1.png" alt="logic circuit with inputs A and B: a NAND gate fed by A and B, whose output goes to two further NAND gates (one with A, one with B), and the outputs of those two feed a final NAND gate giving Y = Output">

Truth table of the shown circuit is

- **(A)** <table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr></table> ✅
- **(B)** <table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr></table>
- **(C)** <table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>
- **(D)** <table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>0</td></tr><tr><td>1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>

**Answer:** A

**Solution:**

We can write this by using demorgn theorem

<img src="images/jeemain-2023-01-30-s2-phy-q2/2.png" alt="the same circuit redrawn with node labels: the first NAND gives the complement of (A.B) and feeds the other two NAND gates, whose outputs are the complement of (A.(complement of A.B)) and the complement of ((complement of A.B).B); these feed the final NAND giving y">

$y = \left(\overline{\overline{A.\overline{AB}}}\right) + \left(\overline{\overline{\overline{AB}.B}}\right)$ as $\overline{\overline{x}} = x$

$y = \left(A.\overline{AB}\right) + \left(\overline{AB}.B\right) = A\left(\overline{A} + \overline{B}\right) + \left(\overline{A} + \overline{B}\right).B = A.\overline{A} + A.\overline{B} + \overline{A}.B + \overline{B}.B$

<table><tr><th>A</th><th>B</th><th>$\overline{AB}$</th><th>$A.\overline{AB}$</th><th>$\overline{AB}.B$</th><th>y</th></tr><tr><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td></tr></table>


---

## Q3 · Nuclei · OK · PDF page 3

Given below are two statements : One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>

<strong>Assertion A :</strong> The nuclear density of nuclides ${}^{10}_{5}\mathrm{B}$, ${}^{6}_{3}\mathrm{Li}$, ${}^{56}_{26}\mathrm{Fe}$, ${}^{20}_{10}\mathrm{Ne}$ and ${}^{200}_{83}\mathrm{Bi}$ can be arranged as $\rho^{N}_{Bi} \gt \rho^{N}_{Fe} \gt \rho^{N}_{Ne} \gt \rho^{N}_{B} \gt \rho^{N}_{Li}$.

<strong>Reason :</strong> The radius R of nucleus is related to its mass number A as $R = R_0A^{1/3}$, where $R_0$ is a constant.

In the light of the above statements, choose the correct answer from the options given below :

- **(A)** Both A and R are true and R is the correct explanation of A
- **(B)** A is false but R is true ✅
- **(C)** Both A and R are true but R is NOT the correct explanation of A
- **(D)** A is true but R is false

**Answer:** B

**Solution:**

Nuclear density is same for all nucleus.


---

## Q4 · Electrostatic Potential and Capacitance · OK · PDF page 3

As shown in the figure, a point charge Q is placed at the centre of conducing spherical shell of inner radius a and outer radius b. The electric field due to charge Q in three different regions I, II and III is given by (I : r &lt; a, II : a &lt; r, b, III : r &gt; b)

<img src="images/jeemain-2023-01-30-s2-phy-q4/1.png" alt="point charge Q at the centre O of a thick conducting spherical shell: region I inside inner radius a, region II within the shell material (hatched) out to outer radius b, region III outside">

- **(A)** $E_I = 0,\ E_{II} = 0,\ E_{III} = 0$
- **(B)** $E_I \neq 0,\ E_{II} = 0,\ E_{III} = 0$
- **(C)** $E_I = 0,\ E_{II} = 0,\ E_{III} \neq 0$
- **(D)** $E_I \neq 0,\ E_{II} = 0,\ E_{III} \neq 0$ ✅

**Answer:** D

**Solution:**

Electric field inside conducing material is zero.


---

## Q5 · Gravitation · OK · PDF page 3

An object is allowed to fall from a height R above the earth, where R is the radius of earth. Its velocity when it strikes the earth's surface, ignoring air resistance, will be

- **(A)** $\sqrt{gR}$ ✅
- **(B)** $2\sqrt{gR}$
- **(C)** $\sqrt{2gR}$
- **(D)** $\sqrt{\frac{gR}{2}}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2023-01-30-s2-phy-q5/1.png" alt="mass m at point A at height Re above the earth's surface; point B on the surface, a further Re from the centre M">

By energy conservation, $PE_A + KE_A = PE_B + KE_B$

$\frac{-GMm}{2R} + 0 = \frac{-GMm}{R} + \frac{1}{2}mV^2 \Rightarrow \frac{GMm}{2R} = \frac{1}{2}mV^2$

$V = \sqrt{\frac{GM}{R}} \Rightarrow$ We know $GM = gR^2 \Rightarrow V = \sqrt{\frac{gR^2}{R}} \Rightarrow V = \sqrt{gR}$


---

## Q6 · Oscillations · OK · PDF page 4

For a simple harmonic motion in a mass spring system shown, the surface is frictionless. When the mass of the block is 1 kg, the angular frequency is $\omega_1$. When the mass block is 2 kg the angular frequency is $\omega_2$. The ratio $\omega_2/\omega_1$ is

<img src="images/jeemain-2023-01-30-s2-phy-q6/1.png" alt="a block attached to a wall by a horizontal spring on a frictionless surface">

- **(A)** $\sqrt{2}$
- **(B)** 1/2
- **(C)** 2
- **(D)** $\frac{1}{\sqrt{2}}$ ✅

**Answer:** D

**Solution:**

For SHM

$\omega^2 = K/m$

$\omega = \sqrt{\frac{K}{m}} \Rightarrow \omega \propto \sqrt{\frac{1}{m}}$

$\frac{\omega_2}{\omega_1} = \sqrt{\frac{m_1}{m_2}} = \frac{1}{\sqrt{2}}$


---

## Q7 · Mechanical Properties of Solids · OK · PDF page 4

A force is applied to a steel wire A, rigidly clamped at one end. As a result elongation in the wire is 0.2 mm. If same force is applied to another steel wire B of double the length and a diameter 2.4 times that of the wire A, the elongation in the wire B will be (wires having uniform circular cross sections)

- **(A)** $2.77 \times 10^{-2}$ mm
- **(B)** $6.9 \times 10^{-2}$ mm ✅
- **(C)** $6.06 \times 10^{-2}$ mm
- **(D)** $3.0 \times 10^{-2}$ mm

**Answer:** B

**Solution:**

We know $\Delta L = \frac{FL}{AY}$

$\Delta L_1 = \frac{FL_1}{A_1Y} = 0.2$ mm $\ \ldots.(1)$

$\Delta L_2 = \frac{FL_2}{A_2Y}\ \ \ldots..(2)$

Equation (2)/(1)

$\frac{\Delta L_2}{\Delta L_1} = \frac{L_2}{A_2} \times \frac{A_1}{L_1}$

$\frac{\Delta L_2}{\Delta L_1} = \frac{2L}{\frac{\pi}{4}(2.4d)^2} \times \frac{\frac{\pi}{4}d^2}{L}$

$\Delta L_2 = 0.06944$ mm $\Rightarrow 6.944 \times 10^{-2}$ mm


---

## Q8 · Laws of Motion · OK · PDF page 5

A machine gun of mass 10 kg fires 20 g bullets at the rate of 180 bullets per minute with a speed of 100 ms<sup>-1</sup> each. The recoil velocity of the gun is :

- **(A)** 0.6 m/s ✅
- **(B)** 2.5 m/s
- **(C)** 1.5 m/s
- **(D)** 0.02 m/s

**Answer:** A

**Solution:**

Number of bullets fired per second = 180/60 = 3

By momentum conservation

$M_GV_G = -M_BV_B$

$M_B = 3 \times 20 = 60$ gm

$10 \times V_G = 60 \times 10^{-3} \times 100$

$V_G = 0.6$ m/s


---

## Q9 · Moving Charges and Magnetism · OK · PDF page 5

A current carrying rectangular loop PQRS is made of uniform wire. The length PR = QS = 5 cm and PQ = RS = 100 cm. if ammeter current reading changes from I to 2I, the ratio of magnetic forces per unit length on the wire PQ due to wire RS in the two cases respectively $\left(f^{I}_{PQ} : f^{2I}_{PQ}\right)$

<img src="images/jeemain-2023-01-30-s2-phy-q9/1.png" alt="rectangular loop with corners P (top left), Q (top right), R (bottom left), S (bottom right); current I enters at P-R side and leaves from Q through an ammeter A">

- **(A)** 1 : 5
- **(B)** 1 : 3
- **(C)** 1 : 2
- **(D)** 1 : 4 ✅

**Answer:** D

**Solution:**

Length of PQ $\gg$ Length of PR

$f^{I}_{PQ} = \frac{\mu_0\left(\frac{I}{2}\right)\left(\frac{I}{2}\right)}{2\pi d}\ \ \ldots.(1)$

$f^{2I}_{PQ} = \frac{\mu_0 I.I}{2\pi d}\ \ \ldots.(2)$

From equation (1) & (2)

$f^{I}_{PQ} : f^{2I}_{PQ} = 1 : 4$


---

## Q10 · Kinetic Theory · OK · PDF page 5

A flask coins hydrogen and oxygen in the ratio of 2 : 1 by mass at temperature 27$^\circ$C. The ratio of average kinetic energy per molecule of hydrogen and oxygen respectively is :

- **(A)** 2 : 1
- **(B)** 1 : 4
- **(C)** 1 : 1 ✅
- **(D)** 4 : 1

**Answer:** C

**Solution:**

Average Kinetic Energy per molecule = $\frac{3}{2}k_BT$

As both gases are at same temperature Average Kinetic Energy per molecule will be same for both.


---

## Q11 · Moving Charges and Magnetism · OK · PDF page 5

A shown in the figure, a current of 2A flowing in an equilateral triangle of side $4\sqrt{3}$ cm. The magnetic field at the centroid O of the triangle is :

<img src="images/jeemain-2023-01-30-s2-phy-q11/1.png" alt="equilateral triangle carrying a current of 2 A, with arrows showing the current going round it, and the centroid O marked inside">

(Neglect the effect of earth's magnetic field)

- **(A)** $4\sqrt{3} \times 10^{-4}$ T
- **(B)** $\sqrt{3} \times 10^{-4}$ T
- **(C)** $4\sqrt{3} \times 10^{-5}$ T
- **(D)** $3\sqrt{3} \times 10^{-5}$ T ✅

**Answer:** D

**Solution:**

$\tan 30^\circ = \frac{d}{2\sqrt{3}}$

$\frac{1}{\sqrt{3}} = \frac{d}{2\sqrt{3}}$, $d = 2$ cm $= 2 \times 10^{-2}$ m

<img src="images/jeemain-2023-01-30-s2-phy-q11/2.png" alt="the triangle with the centroid joined to a vertex and to the foot of the perpendicular on a side: side 2 root 3, perpendicular distance d, angles 30 and 60 degrees marked">

$B_{net} = B_1 + B_2 + B_3\ (\odot)$

But $B_1 = B_2 = B_3 = B$

Between : $B = \frac{3 \times \mu_0 i}{4\pi d}\left[\sin 60^\circ + \sin 60^\circ\right]$

$= \frac{3 \times 10^{-7} \times 2}{2 \times 10^{-2}}\left[\sin 60^\circ + \sin 60^\circ\right] = 3\sqrt{3} \times 10^{-5}$ T


---

## Q12 · Laws of Motion · OK · PDF page 6

A block of $\sqrt{3}$ kg is attached to a string whose other end is attached to the wall. An unknown force F is applied so that the string makes an angle of 30$^\circ$ with the wall. The tension T is :

<img src="images/jeemain-2023-01-30-s2-phy-q12/1.png" alt="a block of root 3 kg hanging from a knot; a string of tension T runs from the knot up to the wall at 30 degrees to the wall, and a horizontal force F acts at the knot">

- **(A)** 25 N
- **(B)** 15 N
- **(C)** 10 N
- **(D)** 20N ✅

**Answer:** D

**Solution:**

$T\cos 30^\circ = \sqrt{3}\,g$

$T \times \frac{\sqrt{3}}{2} = \sqrt{3}\,g$; $T = 20$ N


---

## Q13 · Current Electricity · OK · PDF page 6

The equivalent resistance between A and B is \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<img src="images/jeemain-2023-01-30-s2-phy-q13/1.png" alt="resistor network between A (left) and B (right): top branch 1.5 ohm and 0.5 ohm with 12 ohm below it, 8 ohm and 2 ohm on the left crossing 4 ohm and 6 ohm on the right, a 6 ohm resistor below, and 1 ohm and 1 ohm at the bottom">

- **(A)** $\frac{2}{3}\ \Omega$ ✅
- **(B)** $\frac{3}{2}\ \Omega$
- **(C)** $\frac{1}{3}\ \Omega$
- **(D)** $\frac{1}{2}\ \Omega$

**Answer:** A

**Solution:**

<img src="images/jeemain-2023-01-30-s2-phy-q13/2.png" alt="the network redrawn: the 1.5 and 0.5 ohm resistors in series make 2 ohm, in parallel with 12 ohm, then 8 ohm parallel 2 ohm = 16/10 ohm in series with 4 ohm parallel 6 ohm = 24/10 ohm, then 6 ohm, and 1 and 1 ohm in series make 2 ohm; all these branches between A and B">

<img src="images/jeemain-2023-01-30-s2-phy-q13/3.png" alt="equivalent circuit: resistors of 2, 12, 4, 6 and 2 ohm all in parallel between A and B">

$\frac{1}{R_{eq}} = \frac{1}{2} + \frac{1}{12} + \frac{1}{4} + \frac{1}{6} + \frac{1}{2}$; $R_{eq} = 2/3\ \Omega$


---

## Q14 · Thermodynamics · OK · PDF page 7

Other is labelled as Reason R

<strong>Assertion A :</strong> Efficiency of a reversible heat engine will be highest at $-273^\circ$C temperature of cold reservoir.

<strong>Reason R :</strong> The efficiency of Carnot's engine depends not only on temperature of cold reservoir but it depends on the temperature of hot reservoir too and is given as $\eta = \left(1 - \frac{T_2}{T_1}\right)$

In the light of the above statements, choose the correct answer from the options given below :

- **(A)** A is true but R is false
- **(B)** Both A and R are true and R is the correct explanation ✅
- **(C)** Both A and R are true but R is NOT the correct explanation of A
- **(D)** A is false but R is true

**Answer:** B

> ⚠️ The printed question begins mid-sentence ("Other is labelled as Reason R"); the opening line of the statement is missing in the source. It does not affect the answer.

**Solution:**

$\eta = 1 - \frac{T_{sink}}{T_{source}}$

Given that $T_{sink} = -273^\circ\mathrm{C} = 0$ K

$\eta = 1 - \frac{0}{T}$; $\eta = 1$

So, efficiency is maximum at $T_{sink} = -273^\circ\mathrm{C}$


---

## Q15 · Dual Nature of Radiation and Matter · OK · PDF page 8

An electron accelerated through a potential difference $V_1$ has a de-Broglie wavelength of $\lambda$. When the potential is changed to $V_2$, its de-Broglie wavelength increases by 50%. The value of $(V_1/V_2)$ is equal to

- **(A)** 4
- **(B)** $9/4$ ✅
- **(C)** 3
- **(D)** $3/2$

**Answer:** B

**Solution:**

$\lambda_1 = \lambda,\ \lambda_2 = \lambda + \lambda \times \frac{50}{100} = 1.5\lambda$

$\lambda = \frac{h}{mv} = \frac{h}{\sqrt{2meV}}\ \ \ldots..(1)$

$\lambda \propto \frac{1}{\sqrt{V}} \Rightarrow \frac{\lambda}{1.5\lambda} = \sqrt{\frac{V_2}{V_1}} \Rightarrow \frac{2}{3} = \sqrt{\frac{V_2}{V_1}} \Rightarrow \frac{V_1}{V_2} = \frac{9}{4}$


---

## Q16 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 8

Match List I with List II :

<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr><tr><td>(A)</td><td>Attenuation</td><td>I</td><td>Combination of a receiver and transmitter.</td></tr><tr><td>(B)</td><td>Transducer</td><td>II.</td><td>Process of retrieval of information from the carrier wave at receiver</td></tr><tr><td>(C)</td><td>Demodulation</td><td>III.</td><td>Convert one form of energy into another</td></tr><tr><td>(D)</td><td>Repeater</td><td>IV.</td><td>Loss of strength of a signal while propagating through a medium.</td></tr></table>

- **(A)** A-II, B-III, C-IV, D-I
- **(B)** A-IV, B-III, C-II, D-I ✅
- **(C)** A-I, B-II, C-III, D-IV
- **(D)** A-IV, B-III, C-I, D-II

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q17 · Alternating Current · OK · PDF page 8

In the given circuit, rms value of current ($I_{rms}$) through the resistor R is

<img src="images/jeemain-2023-01-30-s2-phy-q17/1.png" alt="series circuit: inductor with X\_L = 200 ohm, capacitor with X\_C = 100 ohm and resistor R = 100 ohm, connected to an AC source with V\_rms = 200 root 2 volt">

- **(A)** $\frac{1}{2}$ A
- **(B)** 20A
- **(C)** 2A ✅
- **(D)** $2\sqrt{2}$ A

**Answer:** C

**Solution:**

$I_{RMS} = \frac{V_{RMS}}{Z}$

$Z = \sqrt{R^2 + (X_L - X_C)^2} = \sqrt{100^2 + (200 - 100)^2} = 100\sqrt{2}$

$I_{RMS} = \frac{200\sqrt{2}}{100\sqrt{2}} = 2$ A


---

## Q18 · Motion in a Straight Line · OK · PDF page 8

A vehicle travels 4 km with speed of 3 km/h and another 4 km with speed of 5 km/h, then its average speed is

- **(A)** 3.75 km/h ✅
- **(B)** 4.25 km/h
- **(C)** 3.50 km/h
- **(D)** 4.00 km/h

**Answer:** A

**Solution:**

Average speed = $\frac{2V_1V_2}{V_1 + V_2} = \frac{2 \times 3 \times 5}{3 + 5} = \frac{15}{4}$ km/hr = 3.75 km/h


---

## Q19 · Ray Optics and Optical Instruments · OK · PDF page 9

A thin prism $P_1$ with an angle 6$^\circ$ and made of glass of refractive index 1.54 is combined with another prims $P_2$ made from glass of refractive index 1.72 to produce dispersion without average deviation. The angle of prism $P_2$ is

- **(A)** $7.8^\circ$
- **(B)** $4.5^\circ$ ✅
- **(C)** $6^\circ$
- **(D)** $1.3^\circ$

**Answer:** B

**Solution:**

As we know

$S_1 + S_2 = 0$

<img src="images/jeemain-2023-01-30-s2-phy-q19/1.png" alt="two thin prisms placed side by side with opposite orientation: P1 with apex angle 6 degrees and mu\_A = 1.54, P2 with apex angle theta and mu\_B = 1.72; a ray passes through both, with deviations delta\_1 and delta\_2 marked">

$A(\mu_A - 1) - B(\mu_B - 1) = 0$

$6(1.54 - 1) - \theta(1.72 - 1) = 0$

$6 \times 0.54 - \theta \times 0.72 = 0$

$\Rightarrow \theta = \frac{6 \times 3}{4} = 4.5^\circ$


---

## Q20 · Electromagnetic Waves · OK · PDF page 9

A point source of 100W emits light with 5% efficiency. At a distance of 5 m from the source, the intensity produced by the electric field component is :

- **(A)** $\frac{1}{40\pi}\ \frac{W}{m^2}$ ✅
- **(B)** $\frac{1}{10\pi}\ \frac{W}{m^2}$
- **(C)** $\frac{1}{20\pi}\ \frac{W}{m^2}$
- **(D)** $\frac{1}{2\pi}\ \frac{W}{m^2}$

**Answer:** A

**Solution:**

Total power emitted = $100 \times \frac{5}{100} = 5$ W

Intensity = $\frac{\text{Power}}{\text{Area}}$

$\frac{5}{4\pi \times 5^2} = I$; $\frac{1}{20\pi}\ \frac{W}{m^2} = I$

This intensity is due to both electric & magnetic field so, due electric field = $\frac{1}{2} \times \frac{1}{20\pi}\ \frac{W}{m^2} = \frac{1}{40\pi}\ \frac{W}{m^2}$


---

## Q21 · Electric Charges and Fields · OK · PDF page 9

As shown in figure, a cuboid lies in a region with electric field $E = 2x^2\hat{i} - 4y\hat{j} + 6\hat{k}$ N/C. The magnitude of charge within the cuboid is $n\epsilon_0$ C. The value of n is \_\_\_\_\_\_\_\_\_\_ (if dimension of cuboid is $1 \times 2 \times 3\ \mathrm{m^3}$)

<img src="images/jeemain-2023-01-30-s2-phy-q21/1.png" alt="cuboid with one corner at the origin (0,0,0) and the others at (1,0,0) along x, (0,2,0) along y and (0,0,3) along z">


**Answer:** 12 (± 0)

> ⚠️ In the printed working the face at z = 0 is given +12, but its outward area vector points along -z, so that flux is -12 and the net flux comes to -12; the magnitude, and hence the answer 12, is unchanged.

**Solution:**

<img src="images/jeemain-2023-01-30-s2-phy-q21/2.png" alt="the cuboid with the field components marked on its faces: E\_x = 2x^2, E\_y = 4y, E\_z = 6; edge lengths 1 along x, 2 along y and 3 along z">

As $\phi = \vec{E}.\vec{A}$, there are 6 surfaces so we will find it for every surface.

(i) face at $x = 0$: $\phi_{0x} = E_{x=0}.A \Rightarrow \phi_0 = 2(0)^2 \times 2 \times 3 = 0$

(ii) face at $x = 1$: $\phi_{1x} = 2(1)^2 \times (3 \times 2) = 2 \times 6 = 12$

(iii) face at $y = 0$: $\phi_{0y} = 0$ [$\because E_{y=0} = 4 \times 0 = 0$]

(iv) face at $y = 2$: $\phi_{2y} = -4 \times 2 \times 3 \times 1 = -24$ (negative sign: area vector &amp; $\vec{E}$ are opposite)

(v) face at $z = 0$, $\phi = 6 \times 1 \times 2 = 12$

(vi) face at $z = 3$, $\phi_{3z} = (6) \times 1 \times 2 = 12$

$\phi_{net} = \phi_{0x} + \phi_{1x} + \phi_{0y} + \phi_{2y} + \phi_{0z} + \phi_{3z} = 0 + 12 - 24 + 0 + 12 + 12$

$\phi_{net} = 12$

as $\phi_{net} = q/\epsilon_0 \Rightarrow q = 12\epsilon_0$


---

## Q22 · System of Particles and Rotational Motion · OK · PDF page 10

A uniform disc of mass 0.5 kg and radius r is projected with velocity 18 m/s at t = 0s on a rough horizontal surface. It starts off with a purely sliding motion at t = 0s. After 2s it acquires a purely rolling motion (see figure). The total kinetic energy of the disc after 2s will be \_\_\_\_ J (given, coefficient of friction is 0.3 and g = 10 m/s<sup>2</sup>)

<img src="images/jeemain-2023-01-30-s2-phy-q22/1.png" alt="a disc moving at 18 m/s at t = 0 with no rotation, and the same disc at t = 2 s rolling without slipping">


**Answer:** 54 (± 0)

**Solution:**

$-\mu N = ma$

$0.3 \times 0.5 \times 10 = 0.5a$

$a = 3\ \mathrm{m/s^2}$

Velocity after 2 sec $V' = 18 - 3 \times 2 = 12$ m/s

Kinetic energy after 2 sec $K.E. = \frac{1}{2}mV'^2 + \frac{1}{2}I\omega^2$

$K.E. = \frac{1}{2}mV'^2 + \frac{1}{2}\frac{mR^2}{2}\left(\frac{V'}{R}\right)^2$

$K.E. = \frac{1}{2}mV'^2 + \frac{1}{4}mV'^2$

$K.E. = \frac{1}{2} \times 0.5 \times (12)^2 + \frac{1}{4} \times 0.5 \times (12)^2 = 54$ J


---

## Q23 · Thermal Properties of Matter · OK · PDF page 11

A faulty thermometer reads 5$^\circ$C in melting ice and 95$^\circ$C in steam. The correct temperature on absolute scale will be\_\_\_\_\_\_\_\_\_ K when the faulty thermometer reads 41$^\circ$C.


**Answer:** 313 (± 0)

**Solution:**

$\frac{X - LFP}{UFP - LFP} =$ constant

$\frac{41 - 5}{95 - 5} = \frac{t - 0}{100 - 0}$

$\frac{36}{90} = \frac{t}{100}$

$t = 40^\circ$C

in K, $t \rightarrow 40 + 273$

$t = 313$ K


---

## Q24 · Work, Energy and Power · OK · PDF page 11

A body of mass 2 kg is initially at rest. It starts moving unidirectionally under the influence of a source of constant power P. Its displacement in 4s is $\frac{1}{3}\alpha^2\sqrt{P}$ m. The value of $\alpha$ will be\_\_\_\_\_\_\_\_\_


**Answer:** 4 (± 0)

**Solution:**

Relation between displacement & time

$x = \frac{2}{3}\sqrt{\frac{2P}{m}}\,t^{3/2}$

$x = \frac{2}{3}\sqrt{\frac{2P}{2}}\cdot 4^{3/2}$

$x = \frac{1}{3} \times 16\sqrt{P}$

$\alpha^2 = 16 \Rightarrow \alpha = 4$


---

## Q25 · Current Electricity · OK · PDF page 11

If the potential difference between B and D is zero, the value of x is $1/n\ \Omega$. The value of n is \_\_\_\_\_\_\_\_

<img src="images/jeemain-2023-01-30-s2-phy-q25/1.png" alt="bridge circuit with a battery across the left and right corners: upper arms 6 ohm in parallel with 3 ohm (left) and x ohm in parallel with 1 ohm (right) meeting at B at the top; lower arms 1 ohm in series with 2 ohm (left) and x ohm (right) meeting at D at the bottom">


**Answer:** 2 (± 0)

**Solution:**

If potential difference between B &amp; D is zero it will be work as wheat stone bridge

$2 \times x = 3\left(\frac{x \times 1}{x + 1}\right)$

$2x^2 + 2x = 3x$

$2x^2 + 2x - 3x = 0$

$2x^2 - x = 0$; $x(2x - 1) = 0$; $x = 1/2$

$x = \frac{1}{n} = \frac{1}{2}$; $n = 2$


---

## Q26 · Motion in a Plane · OK · PDF page 12

A stone tied to 180 cm long string at its end is making 28 revolutions in horizontal circle in every minute. The magnitude of acceleration of stone is $\frac{1936}{x}\ \mathrm{m\,s^{-2}}$. The value of x \_\_\_\_. (Take $\pi = \frac{22}{7}$)


**Answer:** 125 (± 0)

**Solution:**

$V = R\omega = \frac{180}{100} \times \left(\frac{2\pi \times 28}{60}\right) = \left(\frac{132}{25}\right)$

$a = \frac{V^2}{R} = \left(\frac{132}{25}\right)^2 \times \frac{100}{180} = \frac{1936}{125}\ \mathrm{m/s^2}$

$\therefore\ x = 125$


---

## Q27 · Wave Optics · OK · PDF page 12

In a Young's double slit experiment, the intensities at two points, for the path differences $\lambda/4$ and $\lambda/3$ ($\lambda$ being the wavelength of light used) are $I_1$ and $I_2$ respectively. If $I_0$ denotes the intensity produced by each of the individual slits, then $\frac{I_1 + I_2}{I_0} =$ \_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$I_1 = I_0 + I_0 + 2I_0\cos\left(\frac{2\pi}{\lambda} \times \frac{\lambda}{4}\right) = 2I_0$

$I_2 = I_0 + I_0 + 2I_0\cos\left(\frac{2\pi}{\lambda} \times \frac{\lambda}{3}\right) = I_0$

$\frac{I_1 + I_2}{I_0} = 3$


---

## Q28 · Electromagnetic Induction · OK · PDF page 12

In an ac generator, a rectangular coil of 100 turns each having area $14 \times 10^{-2}\,\mathrm{m^2}$ is rotated at 360 rev./min. about an axis perpendicular to a uniform magnetic field of magnitude 3.0 T. The maximum value of the emf produced will be \_\_\_\_\_V.


**Answer:** 1584 (± 0)

**Solution:**

$\varepsilon = NAB\omega$

$= 100 \times 14 \times 10^{-2} \times 3 \times 2\pi \times 360/60$

= 1584 Volt


---

## Q29 · Oscillations · OK · PDF page 12

The velocity of a particle executing SHM varies with displacement (x) as $4v^2 = 50 - x^2$. The time period of oscillations is $\frac{x}{7}$ s. The value of x is \_\_\_\_\_\_\_\_\_\_\_ (Take $\pi = \frac{22}{7}$)


**Answer:** 88 (± 0)

**Solution:**

$4v^2 = 50 - x^2$

differentiate the equation w.r.t to time

$\Rightarrow 8v\,dv/dt = -2x\,dx/dt$

$8v\,dv/dt = -2x.v$ ($\because dx/dt = v$)

$8\frac{dv}{dt} = -2x$ ($\because dv/dt = d^2x/dt^2$)

$8\frac{d^2x}{dt^2} = -2x$

$\frac{d^2x}{dt^2} + \frac{x}{4} = 0$

Comparing with standard equation $\omega = 1/2$

$\omega = 2\pi/T$

$T = \frac{2\pi}{\omega} = \frac{2\pi}{\frac{1}{2}}$

$T = 4\pi = 4 \times \frac{22}{7}$

$T = 88/7$

$x = 88$


---

## Q30 · Nuclei · OK · PDF page 13

A radioactive nucleus decays by two different process. The half life of the first process is 5 minutes and that of the second process is 30 s. The effective half-life of the nucleus is calculated to be $\frac{\alpha}{11}$ s. The value of $\alpha$ is \_\_\_\_\_.


**Answer:** 300 (± 0)

**Solution:**

$t_1 = 300$ sec &amp; $t_2 = 30$ sec

The effective half life

$t_{1/2} = \frac{t_1 \times t_2}{t_1 + t_2} = \frac{300 \times 30}{330}$

$= \frac{300}{11}$

$\alpha = 300$
