# 30 Jan 2023 Shift 1 · Physics

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-01-30-s1/resonance_Physics.pdf`


---

## Q1 · Atoms · OK · PDF page 2

Speed of an electron Bohr's 7<sup>th</sup> orbit for Hydrogen atom is $3.6 \times 10^6$ m/s. The corresponding speed of the electron in 3<sup>rd</sup> orbit, in m/s is :

- **(A)** $3.6 \times 10^6$
- **(B)** $7.5 \times 10^6$
- **(C)** $1.8 \times 10^6$
- **(D)** $8.4 \times 10^6$ ✅

**Answer:** D

**Solution:**

$V = V_0 \frac{z}{n}$ m/s

$3.6 \times 10^6 = V_0 \frac{1}{7}\ \ \ldots(1)$ [z = 1 for H-atom]

$V_{3rd} = V_0 \frac{1}{3}\ \ \ldots(2)$

(2)/(1)

$V_{3rd} = V_0 \frac{1}{3}$

$3.6 \times 10^6 = \frac{7}{3} \times 3.6 \times 10^6 = 8.4 \times 10^6$ m/s


---

## Q2 · Electromagnetic Waves · OK · PDF page 2

A sinusoidal carrier voltage is amplitude modulated. The resultant amplitude modulated wave has maximum and minimum amplitude of 120 V and 80 V respectively. The amplitude of each sideband is:

- **(A)** 10 V ✅
- **(B)** 5 V
- **(C)** 20 V
- **(D)** 15 V

**Answer:** A

**Solution:**

Given $A_C + A_m = 120\ \ \ldots(1)$

$A_C - A_m = 80\ \ \ldots(2)$

Form equation (1) + (2)

$2A_C = 200 \Rightarrow A_C = 100$ mV

So $A_m = 20$ mV

Side band amplitude = $\frac{\mu A_C}{2} = \frac{\frac{A_m}{A_C} \times A_C}{2} = \frac{20}{2} = 10$ mV


---

## Q3 · Current Electricity · OK · PDF page 2

The charge flowing in a conductor changes with time as $Q(t) = \alpha t - \beta t^2 + \gamma t^3$. Where $\alpha$, $\beta$ and $\gamma$ are constants. Minimum value of current is:

- **(A)** $\alpha - \frac{\gamma^2}{3\beta}$
- **(B)** $\beta - \frac{\alpha^2}{3\gamma}$
- **(C)** $\alpha - \frac{\beta^2}{3\gamma}$ ✅
- **(D)** $\alpha - \frac{3\beta^2}{\gamma}$

**Answer:** C

**Solution:**

$i = \frac{dq}{dt} = \alpha - 2\beta t + 3\gamma t^2$

$di/dt = -2\beta + 6\gamma t$

$di/dt = 0$

$-2\beta + 6\gamma t = 0$

$t = \beta/3\gamma$

$d^2i/dt^2 = 6\gamma$ which is positive (a minimum)

$i_{min} = \alpha - 2\beta\left(\frac{\beta}{3\gamma}\right) + 3\gamma\left(\frac{\beta}{3\gamma}\right)^2 = \alpha - \frac{2\beta^2}{3\gamma} + \frac{\beta^2}{3\gamma} \Rightarrow i_{min} = \alpha - \frac{\beta^2}{3\gamma}$


---

## Q4 · Mechanical Properties of Solids · OK · PDF page 3

Choose the correct relationship between Poisson ratio ($\sigma$), Bulk modulus (K) and modulus of rigidity ($\eta$) of given solid object:

- **(A)** $\sigma = \frac{3K + 2\eta}{6K + 2\eta}$
- **(B)** $\sigma = \frac{6K - 2\eta}{3K - 2\eta}$
- **(C)** $\sigma = \frac{3K - 2\eta}{6K + 2\eta}$ ✅
- **(D)** $\sigma = \frac{6K - 2\eta}{3K - 2\eta}$

**Answer:** C

**Solution:**

As we know

$Y = 2\eta\,(1 + \sigma)\ \ \ldots$(i)

$Y = 3K\,(1 - 2\sigma)\ \ \ldots$(ii)

From equation (i) and (ii)

$2\eta\,(1 + \sigma) = 3K\,(1 - 2\sigma)$; $2\eta + 2\eta\sigma = 3K - 6K\sigma$; $2\eta\sigma + 6K\sigma = 3K - 2\eta$

$\sigma = \frac{3K - 2\eta}{6K + 2\eta}$


---

## Q5 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 3

The output waveform of the given logical circuit for the following inputs A and B as shown below is:

<img src="images/jeemain-2023-01-30-s1-phy-q5/1.png" alt="two-stage logic circuit: A and B each feed both inputs of a NAND gate, and the outputs of these two gates feed a third NAND gate with output Y; below it the input waveforms A and B against times t1 to t6">

- **(A)** <img src="images/jeemain-2023-01-30-s1-phy-q5/2.png" alt="output waveform (1): high until t2, low from t2 to t3, high from t3 onwards">
- **(B)** <img src="images/jeemain-2023-01-30-s1-phy-q5/3.png" alt="output waveform (2): high until t2, then low except for a high pulse between t4 and t5">
- **(C)** <img src="images/jeemain-2023-01-30-s1-phy-q5/4.png" alt="output waveform (3): low until t1, high from t1 to t4, low from t4 to t5, high from t5 onwards"> ✅
- **(D)** <img src="images/jeemain-2023-01-30-s1-phy-q5/5.png" alt="output waveform (4): low until t2, high from t2 to t3, low from t3 onwards">

**Answer:** C

**Solution:**

<img src="images/jeemain-2023-01-30-s1-phy-q5/6.png" alt="A and B each pass through a NAND gate with both inputs joined, giving A-bar and B-bar, which feed the final NAND gate with output y">

$\overline{A \cdot A} = \overline{A}$

$y = \overline{\overline{A} \cdot \overline{B}}$

$y = A + B$

<img src="images/jeemain-2023-01-30-s1-phy-q5/7.png" alt="resulting output waveform: low, high, low, high">


---

## Q6 · Electromagnetic Waves · OK · PDF page 4

A small object at rest, absorbs a light pules of power 20 mW and duration 300 ns. Assuming speed of light is $3 \times 10^8$ m/s, the momentum of the object become equal to:

- **(A)** $2 \times 10^{-17}$ kg m/s ✅
- **(B)** $1 \times 10^{-17}$ kg m/s
- **(C)** $3 \times 10^{-17}$ kg m/s
- **(D)** $0.5 \times 10^{-17}$ kg m/s

**Answer:** A

**Solution:**

We know momentum $p = E/C$

E = Energy

C = speed of light

$p = \frac{P \times t}{C}$

$p = \frac{20 \times 10^{-3} \times 300 \times 10^{-9}}{3 \times 10^8}$

$p = 2 \times 10^{-17}$ N.S


---

## Q7 · Electrostatic Potential and Capacitance · OK · PDF page 4

Two isolated metallic solid spheres of radii R and 2R are charged such that both have same charge density $\sigma$. The spheres are then connected by a thin conducting wire. If the new charge density of the bigger sphere is $\sigma'$. The ratio $\frac{\sigma'}{\sigma}$ is

- **(A)** $5/3$
- **(B)** $9/4$
- **(C)** $5/6$ ✅
- **(D)** $4/3$

**Answer:** C

**Solution:**

$Q_1 = \sigma \times 4\pi R^2 = \sigma A$

$Q_2 = \sigma \times 4\pi(2R)^2 = 4\sigma A$

<img src="images/jeemain-2023-01-30-s1-phy-q7/1.png" alt="sphere of radius R with charge density sigma and area A, sphere of radius 2R with density sigma and area 4A, then the two spheres joined by a metallic wire carrying charges Q1' and Q2'">

$Q_2' = \left(\frac{R_2}{R_1 + R_2}\right)(Q_{total}) = \left(\frac{2R}{R + 2R}\right)(\sigma A + 4\sigma A) = \frac{2}{3} \times 5\sigma A$

$Q_2' = \frac{10}{3}\sigma A$; $\sigma' = \frac{Q_2'}{4A} = \frac{10}{4 \times 3}\sigma = \frac{5}{6}\sigma \Rightarrow \frac{\sigma'}{\sigma} = \frac{5}{6}$


---

## Q8 · Alternating Current · OK · PDF page 4

In a series LR circuit with $X_L = R$, power factor is $P_1$. If a capacitor of capacitance C with $X_C = X_L$ is added to the circuit the power factor becomes $P_2$. The ratio of $P_1$ to $P_2$ will be:

- **(A)** 1 : 2
- **(B)** 1 : 3
- **(C)** 1 : 1
- **(D)** $1 : \sqrt{2}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2023-01-30-s1-phy-q8/1.png" alt="series circuit of inductor L, resistor R and AC source E">

If $X_L = R$ (given)

Then power factor

$P_1 = \cos\theta_1 = \frac{R}{Z}$

$Z = \sqrt{R^2 + (X_L - X_C)^2} \Rightarrow Z = \sqrt{R^2 + R^2} = \sqrt{2}\,R \Rightarrow P_1 = \frac{R}{\sqrt{2}R} = \frac{1}{\sqrt{2}}$

Now a capacitor is added in the same circuit

<img src="images/jeemain-2023-01-30-s1-phy-q8/2.png" alt="series circuit of inductor L, capacitor C, resistor R and AC source E">

$X_L = X_C$ (given)

This the resentence condition $Z = R$

$P_2 = \cos\theta_2 = \frac{R}{R} = 1$, $\frac{P_1}{P_2} = \frac{1}{\sqrt{2}}$


---

## Q9 · Motion in a Straight Line · OK · PDF page 5

Match Column-I with Column-II:

<img src="images/jeemain-2023-01-30-s1-phy-q9/1.png" alt="Column-I x-t graphs: (A) x rising with increasing slope, (B) x falling from x0 with decreasing slope, (C) x rising linearly then falling linearly (triangle), (D) x rising linearly. Column-II v-t graphs: (I) constant positive v, (II) v rising linearly from zero, (III) constant v then a drop to constant -v, (IV) v rising from -v0 towards zero">

Choose the correct answer from the options given below:

- **(A)** A-I, B-III, C-IV, D-II
- **(B)** A-II, B-IV, C-III, D-I ✅
- **(C)** A-II, B-III, C-IV, D-I
- **(D)** A-I, B-II, C-III, D-IV

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q10 · Laws of Motion · NEEDS_REVIEW · PDF page 6

The figure represents the momentum time (p-t) curve for a particle moving along an axis under the influence of the force. Identify the regions on the graph where the magnitude of the force is maximum and minimum respectively? If (t<sub>3</sub> – t<sub>2</sub>)t<sub>1</sub>

- **(A)** c and b ✅
- **(B)** a and b
- **(C)** b and c
- **(D)** c and a

**Answer:** A

> ⚠️ Still open: the p-t graph with regions a, b and c is not printed in the source, and the condition after 'If' is garbled (probably (t3 - t2) < t1). Get the figure from NTA's official paper and check the printed key, option 1 (c and b): force is the slope of the p-t graph, so the maximum is the steepest region and the minimum the flattest.

**Solution:**

From Newton's 2<sup>nd</sup> law

$F = \frac{dP}{dt}$

i.e. slope of P &amp; t graph gives force

for $F_{max}$ = slope is maximum

$F_{min}$ = slop is minimum


---

## Q11 · Ray Optics and Optical Instruments · OK · PDF page 6

A person has been using spectacles of power-1.0 Dioptre for distant vision and a separate reading glass of power 2.0 Dioptres. What is the least distance of distinct vision for this person:

- **(A)** 10 cm
- **(B)** 40 cm
- **(C)** 30 cm
- **(D)** 50 cm ✅

**Answer:** D

**Solution:**

Let x be the near point distance

$\frac{1}{-x} - \frac{1}{-25} = \frac{1}{50}$

$\frac{1}{25} - \frac{1}{50} = \frac{1}{x}$

$x = 50$ cm


---

## Q12 · Mechanical Properties of Fluids · OK · PDF page 6

The height of liquid column raised in a capillary tube of certain radius when dipped in liquid A vertically is 5 cm. If the tube is dipped in a similar manner in another liquid B of surface tension and density double the values of liquid A, the height of liquid column raised in liquid B would be \_\_\_\_\_m.

- **(A)** 0.20
- **(B)** 0.5
- **(C)** 0.10
- **(D)** 0.05 ✅

**Answer:** D

**Solution:**

We know $h = \frac{2T\cos\theta}{\rho g R}$

$h_A = \frac{2T\cos\theta}{\rho g R}\ \ \ldots(1)$

$h_B = \frac{2(2T)\cos\theta}{2\rho g R}\ \ \ldots(2)$

From equation (1) and (2)

$h_B = 5$ cm

$h_B = 0.05$ m


---

## Q13 · Thermodynamics · OK · PDF page 6

Heat is given to an ideal gas in an isothermal process.

A. Internal energy of the gas will decrease.

B. Internal energy of the gas will increase.

C. Internal energy of the gas will not change.

D. The gas will do positive work.

E. The gas will do negative work.

Choose the correct answer from the options given below:

- **(A)** C and D only ✅
- **(B)** B and D only
- **(C)** A and E only
- **(D)** C and E only

**Answer:** A

**Solution:**

In isothermal process

$\Delta T = 0$

$\Delta U = \frac{f}{2} nR\Delta T$

$\Delta U = 0$

$\Delta Q = W$


---

## Q14 · Moving Charges and Magnetism · OK · PDF page 7

The magnetic moments associated with two closely wound circular coils A and B of radius $r_A = 10$ cm and $r_B = 20$ cm respectively are equal if: (Where $N_A, I_A$ and $N_B, I_B$ are number of turn and current of A and B respectively)

- **(A)** $2N_AI_A = N_BI_B$
- **(B)** $N_A = 2N_B$
- **(C)** $N_AI_A = 4N_BI_B$ ✅
- **(D)** $4N_AI_A = N_BI_B$

**Answer:** C

**Solution:**

$\vec{M} = Ni\vec{A}$

$M_A = M_B$

$N_AI_A\pi(1)^2 = N_BI_B\,\pi(2)^2$

$N_AI_A = 4N_BI_B$


---

## Q15 · Moving Charges and Magnetism · OK · PDF page 7

A massless square loop, of wire of resistance $10\,\Omega$, supporting a mass of 1g, hangs vertically with one of its sides in a uniform magnetic field of $10^3$ G, directed outwards in the shaded region. A dc voltage V is applied to the loop. For what value of V, the magnetic force will exactly balance the weight of the supporting mass of 1g? (If sides of the loop = 10 cm, g = 10 ms<sup>–2</sup>)

<img src="images/jeemain-2023-01-30-s1-phy-q15/1.png" alt="square loop with its top side in the shaded magnetic field region, a battery V in its right side and a mass m hanging from its bottom">

- **(A)** $\frac{1}{10}$ V
- **(B)** 1 V
- **(C)** 100 V
- **(D)** 10 V ✅

**Answer:** D

**Solution:**

Given $B = 10^3$ Gauss $= 10^3 \times 10^{-4}$ T

$B = 0.1$ T, $R = 10\,\Omega$, $\ell = 10$ cm, $m = 1$ gm.

$\therefore F = i\ell B$

$mg = i\ell B$

$1 \times 10^{-3} \times 10 = \frac{V}{R} \times 10 \times 10^{-2} \times 10^{-1}$

$V = 10$ Volt


---

## Q16 · System of Particles and Rotational Motion · OK · PDF page 7

A ball of mass 200 g rests on a vertical post of height 20 m. A bullet of mass 10 g, travelling in horizontal direction, hits the centre of the ball. After collision both travels independently. The ball hits the ground at a distance 30 m and the bullet at a distance of 120 m from the foot of the post. The value of initial velocity of the bullet will be (if g = 10 m/s<sup>2</sup>):

- **(A)** 400 m/s
- **(B)** 360 m/s ✅
- **(C)** 60 m/s
- **(D)** 120 m/s

**Answer:** B

**Solution:**

<img src="images/jeemain-2023-01-30-s1-phy-q16/1.png" alt="ball of mass 200 g with the 10 g bullet on top of a 20 m post; the ball lands 30 m and the bullet 120 m from the foot of the post">

Time of Flight: $\frac{1}{2}gT^2 = H$

$20 = \frac{1}{2} \times 10 \times T^2$

$t = 2$ sec.

speed after collision of ball $30 = V \times 2 \Rightarrow V = 15$ m/ sec.

speed after collision of bullet $120 = V' \times 2 \Rightarrow V' = 60$ m/sec.

an It is elastic collision so initial if momentum final momenta

$10 \times 10^{-3} \times u = 10 \times 10^{-3} \times 60 + 200 \times 10^{-3} \times 15$

$10u = 600 + 3000$

$u = \frac{3600}{10} = 360$


---

## Q17 · Thermal Properties of Matter · OK · PDF page 8

The pressure (P) and temperature (T) relationship of an ideal gas obeys the equation $PT^2$ = constant. The volume expansion coefficient of the gas will be:

- **(A)** $3T^2$
- **(B)** $\frac{3}{T^2}$
- **(C)** $\frac{3}{T^3}$
- **(D)** $\frac{3}{T}$ ✅

**Answer:** D

**Solution:**

If $PT^2 = C$  $\ldots(1)$

From ideal gas equation

$PV = nRT$

$P = \frac{nRT}{V}$

Put value of P in equation (1)

$\left(\frac{nRT}{V}\right)T^2 = C$

$\frac{T^3}{V} = C'$  $\ldots(2)$

Differentiating the equation with respect to T

$-\frac{T^3}{V^2}\frac{dV}{dT} + \frac{1}{V}3T^2 = 0$; $\frac{dV}{dT} = \frac{3T^2}{V} \times \frac{V^2}{T^3}$

$dV = \frac{3}{T}V\,dT$; $dV = \gamma V\,dT$

Compare both equation

$\gamma = \frac{3}{T}$


---

## Q18 · Work, Energy and Power · OK · PDF page 8

As per the given figure, a small ball P slides down the quadrant of a circle and hits the other ball Q of equal mass which is initially at rest. Neglecting the effect of friction and assume the collision to be elastic, the velocity of ball Q after collision will be:(g = 10 m/s<sup>2</sup>)

<img src="images/jeemain-2023-01-30-s1-phy-q18/1.png" alt="ball P at the top of a quadrant of radius 20 cm sliding down to ball Q at rest on the horizontal surface at the bottom, Q moving off with velocity v">

- **(A)** 4 m/s
- **(B)** 0
- **(C)** 0.25 m/s
- **(D)** 2 m/s ✅

**Answer:** D

**Solution:**

Energy conservation for object P b/w point 1 and 2,

$mgh = \frac{1}{2}mv_{P_2}^2$

$v_{P_2} = \sqrt{2gh}$

$= \sqrt{2 \times 10 \times 0.2}$

$v_{P_2} = 2$ m/s

momentum conservation of the collision

$m_P v_{P_2} = m_Q v_{Q_2}$

$m \times 2 = m\,v_{Q_2}$

$v_{Q_2} = 2$ m/s


---

## Q19 · Electric Charges and Fields · OK · PDF page 9

Electric field in a certain region is given by $\vec{E} = \left(\frac{A}{x^2}\hat{i} + \frac{B}{y^3}\hat{j}\right)$. The SI unit of A and B are:

- **(A)** $\mathrm{Nm^2C^{-1}};\ \mathrm{Nm^3C^{-1}}$ ✅
- **(B)** $\mathrm{Nm^3C};\ \mathrm{Nm^2C}$
- **(C)** $\mathrm{Nm^2C};\ \mathrm{Nm^3C}$
- **(D)** $\mathrm{Nm^3C^{-1}};\ \mathrm{Nm^2C^{-1}}$

**Answer:** A

**Solution:**

$E = \frac{A}{x^2}$

$\Rightarrow \mathrm{NC^{-1}} = \frac{A}{\mathrm{m^2}}$

$[A] = \mathrm{Nm^2C^{-1}}$

$E = \frac{B}{y^3}$

$\mathrm{NC^{-1}} = \frac{B}{\mathrm{m^3}}$

$[B] = \mathrm{Nm^3C^{-1}}$


---

## Q20 · Gravitation · OK · PDF page 9

If the gravitational field in the space is given as $\left(-\frac{K}{r^2}\right)$ Taking the reference point to be at r = 2 cm with gravitational potential V = 10 J/kg. Find the gravitational potential at r = 3 cm in SI unit (Given, that K = 6 Jcm/kg)

- **(A)** 11 ✅
- **(B)** 10
- **(C)** 12
- **(D)** 9

**Answer:** A

**Solution:**

Given $\rightarrow E = \frac{-K}{r^2}$

$\frac{-dV}{dr} = -\frac{K}{r^2}$

$\Rightarrow \int_{10}^{V} dV = \int_{2}^{3} \frac{K\,dr}{r^2}$

$\Rightarrow V - 10 = K\left[-\frac{1}{r}\right]_2^3$

$V - 10 = K\left(\frac{1}{2} - \frac{1}{3}\right)$

$V - 10 = K\frac{(3 - 2)}{6}$

$V - 10 = K \times \frac{1}{6}$

$V - 10 = 6 \times \frac{1}{6}$

$V = 10 + 1 = 11$


---

## Q21 · Experimental Skills · OK · PDF page 9

In an experiment for estimating the value of focal length of converging mirror, image of an object placed at 40 cm from the pole of the mirror is formed at distance 120 cm from the pole of the mirror. These distances are measured with a modified scale in which there are 20 small divisions in 1 cm. The value of error in measurement of focal length of the mirror is $\frac{1}{K}$ cm. The value of K is


**Answer:** 32 (± 0)

**Solution:**

$\frac{1}{v} + \frac{1}{u} = \frac{1}{f}$

$-\frac{1}{120} + \frac{1}{-40} = \frac{1}{f}$

$f = -\frac{(120 \times 40)}{160} = -30$ cm

$\frac{\Delta f}{f^2} = \frac{\Delta v}{v^2} + \frac{\Delta u}{u^2} \Rightarrow \Delta v = \Delta u = \frac{1}{20}$ cm $\Rightarrow \frac{\Delta f}{30^2} = \Delta u\left(\frac{1}{40^2} + \frac{1}{120^2}\right)$

$\Delta f = 30^2 \times \frac{1}{20}\left(\frac{1}{40^2} + \frac{1}{120^2}\right) \Rightarrow \Delta f = \frac{1}{32}$


---

## Q22 · Experimental Skills · OK · PDF page 9

In a screw gauge, there are 100 divisions on the circular scale and the main scale moves by 0.5 mm on a complete rotation of the circular scale. The zero of circular scale lies 6 divisions below the line of graduation when two studs are brought in contact with each other. When a wire is placed between the studs, 4 linear scale divisions are clearly visible while 46<sup>th</sup> division the circular scale coincide with the reference line. The diameter of the wire is\_\_\_\_\_\_\_$\times 10^{-2}$ mm.


**Answer:** 220 (± 0)

> ⚠️ NTA's 22 cannot come from the data. LC = 0.5/100 = 0.005 mm, zero error +6 x 0.005 = +0.03 mm, reading 4 x 0.5 + 46 x 0.005 = 2.23 mm, diameter 2.20 mm = 220 x 10^-2 mm, as Resonance's working shows.

**Solution:**

L.C = $\frac{\text{Pitch}}{\text{Number of divsion on circular scale}} = \frac{0.5\ \mathrm{mm}}{100} = 0.005$ mm

Since pitch is 0.5 mm, so there must be 0.5 mm mark on the main scale

The zero of circular scale lies 6 divisions below the line of graduation

So, Zero error is positive then

Zero error = 6 CSD = $6 \times 0.005$ mm = 0.03 mm

Measured thickness = MSR + (CSR) (L.C)

$= (4 \times 0.5\ \mathrm{mm}) + (46)(0.005\ \mathrm{mm}) = 2.23$ mm

Actual thickness = Measured thickness – zero error = 2.23 mm – (0.03 mm) = 2.20 mm

$= 220 \times 10^{-2}$ mm


---

## Q23 · System of Particles and Rotational Motion · OK · PDF page 10

A thin uniform rod of length 2m, cross sectional area 'A' and density 'd' is rotated about an axis passing through the centre and perpendicular to its length with angular velocity $\omega$. If value of $\omega$ in terms of its rotational kinetic energy E is $\sqrt{\frac{\alpha E}{Ad}}$ then value of $\alpha$ is\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$I = \frac{ML^2}{12} = \frac{(d \times A \times 2) \times (2 \times 2)}{12} = \frac{2Ad}{3}$

$K.E = \frac{1}{2}I\omega^2 = \frac{1}{2} \times \frac{2Ad}{3} \times \omega^2 = E$

$\omega = \sqrt{\frac{3E}{Ad}}$

So $\alpha = 3$


---

## Q24 · Motion in a Straight Line · OK · PDF page 10

A horse rider covers half the distance with 5 m/s speed. The remaining part of the distance was travelled with speed 10 m/s for half the time and with speed 15 m/s for other half of the time. The mean speed of the rider averaged over the whole time of motion is $\frac{x}{7}$ m/s. The value of x is\_\_\_\_\_\_.


**Answer:** 50 (± 0)

**Solution:**

<img src="images/jeemain-2023-01-30-s1-phy-q24/1.png" alt="total distance d: first half d/2 at 5 m/s, then time t at 10 m/s and time t at 15 m/s">

avg. velocity = $\frac{d}{\frac{d/2}{5} + 2t}$

$\Rightarrow \frac{d}{2} = 10t + 15t$

$d = 50t$

$\therefore 2t = \frac{d}{25}$

avg velocity = $\frac{d}{\frac{d/2}{5} + \frac{d}{25}} = \frac{d}{d\left[\frac{1}{10} + \frac{1}{25}\right]}$

$= \frac{250}{35} = \frac{50}{7}$

$\Rightarrow \frac{x}{7} = \frac{50}{7}$

$x = 50$


---

## Q25 · Electromagnetic Induction · OK · PDF page 12

<img src="images/jeemain-2023-01-30-s1-phy-q25/1.png" alt="inductor L = 6 H and resistor R = 12 ohm in series carrying I = 2 A towards the inductor, connected between terminal A and, through a cell E = 12 V, terminal B">

As per the given figure, if $\frac{dI}{dt} = -1$ A/s then the value of $V_{AB}$ at this instant will be\_\_\_\_\_\_\_V.


**Answer:** 30 (± 0)

**Solution:**

According to Kirchhoff's voltage law

$V_B + 12 + L\frac{dI}{dt} + iR = V_A$

$V_A - V_B = 12 - 6 \times 1 + 2 \times 12 = 30$ V


---

## Q26 · Wave Optics · OK · PDF page 12

In Young's double slit experiment, two slits $S_1$ and $S_2$ are 'd' distance apart and the separation from slits to screen is D (as shown in figure). Now if two transparent slabs of equal thickness 0.1 mm but refractive index 1.51 and 1.55 are introduced in the path of beam ($\lambda = 4000\,\mathrm{\AA}$) from $S_1$ and $S_2$ respectively. The central bright fringe spot will shift by\_\_\_\_\_\_\_ number of fringes.

<img src="images/jeemain-2023-01-30-s1-phy-q26/1.png" alt="slits S1 and S2 a distance d apart, screen at distance D, a 0.1 mm slab of index 1.51 in front of S1 and a slab of index 1.55 in front of S2">


**Answer:** 10 (± 0)

**Solution:**

$(1.55 - 1.51)10^{-4} = \frac{dy}{D}$

$y = \frac{D}{d}(0.04 \times 10^{-4})$

$n\beta = \frac{D}{d} \times 0.04 \times 10^{-4}$

$\frac{n\lambda D}{d} = \frac{D}{d} \times 0.04 \times 10^{-4}$

$n = \frac{0.04 \times 10^{-4}}{\lambda} = \frac{0.04 \times 10^{-4}}{4 \times 10^{-7}} = 10$

$n = 10$


---

## Q27 · Oscillations · OK · PDF page 13

The general displacement of a simple harmonic oscillator is $x = A\sin\omega t$. Let T be its time period. The slope of its potential energy (U) - time (t) curve will be maximum when $t = T/\beta$. The value of $\beta$ is\_\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

$x = A\sin\omega t$

So Here we can see particle is at mean position and going towards right

So the potential Energy will be maximum at $x = A$ (Extreme position)

So time taken by particle to travel $x = 0$ to $x = A$ in $\frac{T}{8}$, T = Time period.

$\frac{T}{\beta} = \frac{T}{8}$

Hence $\beta = 8$


---

## Q28 · Electrostatic Potential and Capacitance · OK · PDF page 13

A capacitor of capacitance 900 uF is charged by a 100 V battery. The capacitor is disconnected from the battery and connected to another uncharged identical capacitor such that one plate of uncharged capacitor connected to positive plate and another plate of uncharged capacitor connected to negative plate of the charged capacitor. The loss of energy in this process is measured as $x \times 10^{-2}$ J. The value of x is\_\_\_\_\_\_\_.


**Answer:** 225 (± 0)

**Solution:**

As we know

capacitors of 900 $\mu$F at 0 V and 900 $\mu$F at 100 V joined together

$\Delta H = \frac{1}{2}\frac{C_1C_2}{C_1 + C_2}(V_1 - V_2)^2$

$\Delta H = \frac{1}{2} \times \frac{900 \times 900 \times 10^{-6} \times 10^{-6}}{(900 + 900) \times 10^{-6}}(100 - 0)^2$

$\Delta H = \frac{1}{2} \times \frac{900 \times 10^{-6}}{2}(100 - 0)^2$

$\Delta H = 225 \times 10^{-2}$ J


---

## Q29 · Electromagnetic Waves · OK · PDF page 13

A point source of light is placed at the centre of curvature of a hemispherical surface. The source emits a power of 24 W. The radius of curvature of hemisphere is 10 cm and the inner surface is completely reflecting. The force on the hemisphere due to the light falling on it is \_\_\_\_\_\_\_\_\_\_$\times 10^{-8}$ N.


**Answer:** 4 (± 0)

**Solution:**

For perfectly reflecting surface

$F = \frac{2P'}{C}$

P' = Power received by surface

$P' = \frac{P}{4\pi R^2} \times \pi R^2 = \frac{24}{4} = 6$ W, $F = \frac{2 \times 6}{3 \times 10^8} = 4 \times 10^{-8}$ N


---

## Q30 · Current Electricity · OK · PDF page 14

In the following circuit, the magnitude of current $I_1$, is\_\_\_\_\_\_\_A.

<img src="images/jeemain-2023-01-30-s1-phy-q30/1.png" alt="circuit with 2 ohm, 1 ohm, 1 ohm and 2 ohm resistors, a 5 V cell with a 1 ohm resistor (current I2) and a 2 V cell carrying current I1, with I3 in the top 2 ohm resistor">


**Answer:** 1.5 (± 0)

> ⚠️ NTA's 1 does not fit the circuit. Node analysis (bottom at 0 V) gives x = 0, y = 3 V and I1 = 2 - 0.5 = 1.5 A, and the magnitude stays 1.5 A whichever way the two cells are taken to point.

**Solution:**

<img src="images/jeemain-2023-01-30-s1-phy-q30/2.png" alt="the same circuit with node potentials: y volts on the left side, x volts at the junction B, 2 V at the top right and 0 V at the bottom">

Junction law at A

$\frac{y}{2} + \frac{y - 2}{2} + \frac{y - x - 5}{1} = 0$

$2y - x = 6$  $\ldots(1)$

Junction law at B

$\frac{x + 5 - y}{1} + \frac{x}{1} + \frac{x - 2}{1} = 0$

$3x - y = -3$  $\ldots(2)$

From (1) &amp; (2)

$x = 0,\ y = 3$

Now $I_1 = -\frac{1}{2} + 2 = 1.5$ A
