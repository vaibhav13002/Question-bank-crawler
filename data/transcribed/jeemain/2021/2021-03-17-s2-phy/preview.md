# 17 Mar 2021 Shift 2 · Physics

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-03-17-s2/resonance_Physics-v1.pdf`


---

## Q1 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 2

Which one of the following will be the output of the given circuit?

<img src="images/jeemain-2021-03-17-s2-phy-q1/1.png" alt="a logic circuit with inputs A and B: A and B feed an AND gate whose output goes through a NOT gate, A and B also feed an OR gate, and the NOT output and the OR output feed a final AND gate with output Y">

- **(A)** NAND Gate
- **(B)** XOR Gate ✅
- **(C)** NOR Gate
- **(D)** AND Gate

**Answer:** B

**Solution:**

<img src="images/jeemain-2021-03-17-s2-phy-q1/2.png" alt="the same circuit with the outputs labelled: the AND gate gives A.B, the NOT gate gives the complement of A.B, the OR gate gives A+B, and the last AND gate gives (A+B).(complement of A.B)">

$(A+B)\cdot\overline{(A\cdot B)} = (A+B)\cdot(\overline{A}+\overline{B})$

$= A\cdot\overline{A} + B\cdot\overline{A} + A\cdot\overline{B} + B\cdot\overline{B}$

$= \overline{A}\cdot B + A\cdot\overline{B} =$ XOR


---

## Q2 · Electromagnetic Waves · OK · PDF page 2

A carrier signal $C(t) = 25\sin(2.512\times10^{10}t)$ is amplitude modulated by a message signal $m(t) = 5\sin(1.57\times10^{8}t)$ and transmitted through an antenna. What will be bandwidth of the modulated signal ?

- **(A)** 01 GHz
- **(B)** 8 GHz
- **(C)** 1987.5 MHz
- **(D)** 50 MHz ✅

**Answer:** D

**Solution:**

$C = 25\sin(2.5\times10^{10}\,t)$

$m = 5\sin(1.56\times10^{8}\,t)$

$= 2f_m$

$= \frac{2\times1.56\times100}{2\pi}$ MHz $\approx 50$ MHz


---

## Q3 · Motion in a Straight Line · OK · PDF page 3

The velocity of a particle is $v = v_0 + gt + Ft^2$. Its position is $x = 0$ ; then its displacement after time $(t = t)$ is :

- **(A)** $v_0 + \frac{g}{2} + F$
- **(B)** $v_0 + 2g + 3F$
- **(C)** $v_0 + g + F$
- **(D)** $v_0 + \frac{g}{2} + \frac{F}{3}$ ✅

**Answer:** D

**Solution:**

$v = v_0 + gt + Ft^2$

$\frac{ds}{dt} = v_0 + gt + Ft^2$

$\int_0^s ds = \int_0^t (v_0 + gt + Ft^2)\,dt$

$S = v_0 + \frac{g}{2} + \frac{F}{3}$


---

## Q4 · Thermodynamics · OK · PDF page 3

Which one is the correct option for the two different thermodynamics processes ?

<img src="images/jeemain-2021-03-17-s2-phy-q4/1.png" alt="four graphs (a) to (d) of an adiabatic and an isothermal process: (a) P against V, a falling curve labelled isothermal and a vertical line labelled adiabatic; (b) P against T, a rising curve labelled adiabatic crossing a horizontal line labelled isothermal; (c) V against T, a falling curve labelled adiabatic and a vertical line labelled isothermal; (d) P against T, a rising curve labelled adiabatic and a vertical line labelled isothermal">

- **(A)** (c) and (d) ✅
- **(B)** (b) and (c)
- **(C)** (c) and (a)
- **(D)** (a) only

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q5 · Kinetic Theory · OK · PDF page 3

If one mole of the polyatomic gas is having two vibrational mode and $\beta$ is the ratio of molar specific heats for polyatomic gas $\left(\beta = \frac{C_p}{C_v}\right)$ then the value of $\beta$ is :

- **(A)** 1.35
- **(B)** 1.25
- **(C)** 1.2 ✅
- **(D)** 1.02

**Answer:** C

**Solution:**

$f = 3$(translational) $+ 3$(rotational) $+ 2\times2$(vibrational)

$f = 10$

$\beta = 1 + \frac{2}{f} = 1 + \frac{2}{10}$

$\beta = \frac{12}{10} = 1.20$


---

## Q6 · Current Electricity · OK · PDF page 4

Two cells of emf $2E$ and $E$ with internal resistance $r_1$ and $r_2$ respectively are connected in series to an external resistor $R$ (see figure). The value of $R$, at which the potential difference across the terminals of the first cell becomes zero is

<img src="images/jeemain-2021-03-17-s2-phy-q6/1.png" alt="a series loop containing a cell of emf 2E, a cell of emf E and a resistor R">

- **(A)** $\frac{r_1}{2} - r_2$ ✅
- **(B)** $\frac{r_1}{2} + r_2$
- **(C)** $r_1 + r_2$
- **(D)** $r_1 - r_2$

**Answer:** A

**Solution:**

$\frac{2\varepsilon}{r_1} = \frac{\varepsilon}{R + r_2}$

$2R + 2r_2 = r_1$

$R = \frac{r_1 - 2r_2}{2} = \frac{r_1}{2} - r_2$


---

## Q7 · Waves · OK · PDF page 4

A sound wave of frequency 245 Hz travels with the speed of 300 ms<sup>&minus;1</sup> along the positive x axis. Each point of the wave moves to and fro through a total distance of 6 cm. What will be the mathematical expression of this travelling wave?

- **(A)** $Y(x,t) = 0.06\,[\sin 0.8x - (0.5\times10^3)t]$
- **(B)** $Y(x,t) = 0.06\,[\sin 5.1x - (0.5\times10^3)t]$
- **(C)** $Y(x,t) = 0.03\,[\sin 5.1x - (0.2\times10^3)t]$
- **(D)** $Y(x,t) = 0.03\,[\sin 5.1x - (1.5\times10^3)t]$ ✅

**Answer:** D

**Solution:**

$2A = 6$ cm

$A = 3$ cm

$\omega = 2\pi f = 2\pi\times245$ rad/s $= 490\pi = 1.53\times10^3$

$K = \frac{\omega}{V} = \frac{1.53\times10^3}{300} \Rightarrow 5.1$


---

## Q8 · Atoms · OK · PDF page 4

The atomic hydrogen emits a line spectrum consisting of various series. Which series of hydrogen atomic spectra is lying in the visible region ?

- **(A)** Lyman series
- **(B)** Brackett series
- **(C)** Paschen series
- **(D)** Balmer series ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q9 · Moving Charges and Magnetism · OK · PDF page 5

A hairpin like shapes as shown in figure is made by bending a long current carrying wire. What is the magnitude of a magnetic field at point P which lies on the centre of the semicircle ?

<img src="images/jeemain-2021-03-17-s2-phy-q9/1.png" alt="a hairpin: two parallel horizontal straight wires carrying current I in opposite directions, joined at the right by a semicircle of radius r whose centre is the point P">

- **(A)** $\frac{\mu_0 I}{4\pi r}(2+\pi)$ ✅
- **(B)** $\frac{\mu_0 I}{4\pi r}(2-\pi)$
- **(C)** $\frac{\mu_0 I}{2\pi r}(2+\pi)$
- **(D)** $\frac{\mu_0 I}{2\pi r}(2-\pi)$

**Answer:** A

**Solution:**

$B = B_{wire} + B_{half\ ring} = \frac{\mu_0 I}{2\pi r} + \frac{\mu_0 I}{4r}$


---

## Q10 · Work, Energy and Power · OK · PDF page 5

Two identical blocks A and B each of mass $m$ resting on the smooth horizontal floor are connected by a light spring of natural length $L$ and spring constant $K$. A third block C of mass $m$ moving with a speed $v$ along the line joining A and B collides with A. The maximum compression in the spring is

<img src="images/jeemain-2021-03-17-s2-phy-q10/1.png" alt="three blocks of mass m on a floor: C moving right toward A, and A joined to B by a spring">

- **(A)** $v\sqrt{\frac{m}{2K}}$ ✅
- **(B)** $\sqrt{\frac{mv}{K}}$
- **(C)** $\sqrt{\frac{mv}{2K}}$
- **(D)** $\sqrt{\frac{m}{2K}}$

**Answer:** A

**Solution:**

In elastic collision of same mass particles interchange their velocity. So block 1 will come in rest and block 2 move with same velocity v, just after the collision. At maximum compression block 2 and 3 will have common velocity $\frac{v}{2}$ (from linear momentum conservation)

From energy conservation

$\frac{1}{2}mv^2 = \frac{1}{2}(2m)\left(\frac{v}{2}\right)^2 + \frac{1}{2}kx^2$

$\frac{1}{2}mv^2 = kx^2$

$x = \sqrt{\frac{mv^2}{2k}}$


---

## Q11 · System of Particles and Rotational Motion · OK · PDF page 6

A sphere of mass 2 kg and radius 0.5 m is rolling with an initial speed of 1 ms<sup>&minus;1</sup> goes up an inclined plane which makes an angle of 30&deg; with the horizontal plane, without slipping. How long will the sphere take to return to the starting point A?

<img src="images/jeemain-2021-03-17-s2-phy-q11/1.png" alt="an inclined plane rising to the right at 30 degrees to the horizontal, with the starting point A at its foot">

- **(A)** 0.60 s
- **(B)** 0.57 s ✅
- **(C)** 0.52 s
- **(D)** 0.80 s

**Answer:** B

> ⚠️ The working uses g = 10 m/s² and gives 0.56 s; with g = 9.8 m/s² the time is 0.57 s, the option marked.

**Solution:**

For solid sphere $k = \sqrt{\frac{2}{5}}\,r$

$a = \frac{g\sin\theta}{1 + \frac{k^2}{r^2}} = \frac{g\times\frac{1}{2}}{1 + \frac{2}{5}} = \frac{25}{7}$

$S = ut + \frac{1}{2}at^2$

$0 = 1t - \frac{1}{2}\left(\frac{25}{7}\right)t^2$

$t = \frac{14}{25}$


---

## Q12 · Alternating Current · OK · PDF page 6

Match List &ndash; I with List &ndash; II

<b>List &ndash; I</b>

(a) Phase difference between current and voltage in a purely resistive AC circuit

(b) Phase difference between current and voltage in a purely inductive AC circuit

(c) Phase difference between current and voltage in a pure capacitive AC circuit

(d) Phase difference between current and voltage in an LCR series circuit

<b>List &ndash; II</b>

(i) $\frac{\pi}{2}$; current leads voltage

(ii) zero

(iii) $\pi/2$; current lags voltage

(iv) $\tan^{-1}\left(\frac{X_C - X_L}{R}\right)$

Choose the most appropriate answer from the options given below:

- **(A)** (a) &ndash; (ii), (b) &ndash; (iv), (c) &ndash; (iii), (d) &ndash; (i)
- **(B)** (a) &ndash; (ii), (b) &ndash; (iii), (c) &ndash; (i), (d) &ndash; (iv) ✅
- **(C)** (a) &ndash; (i), (b) &ndash; (iii), (c) &ndash; (iv), (d) &ndash; (ii)
- **(D)** (a) &ndash; (ii), (b) &ndash; (iii), (c) &ndash; (iv), (d) &ndash; (i)

**Answer:** B

> ⚠️ The lists are jumbled in the PDF (circuit names run into List II, (b)'s circuit is missing and (c)'s entry is labelled (i) again with "legs"); they were reconstructed in the standard form. Resistive: zero, inductive: current lags by pi/2, capacitive: current leads by pi/2, LCR: tan^-1((XC - XL)/R), which is option 2, the printed key. A short solution was added.

**Solution:**

Purely resistive: current and voltage in phase, phase difference zero. Purely inductive: current lags voltage by $\pi/2$. Purely capacitive: current leads voltage by $\pi/2$. Series LCR: phase difference $\tan^{-1}\left(\frac{X_C - X_L}{R}\right)$.

So (a) &ndash; (ii), (b) &ndash; (iii), (c) &ndash; (i), (d) &ndash; (iv).


---

## Q13 · Current Electricity · OK · PDF page 7

The four arms of a Wheatstone bridge have resistances as shown in the figure. A galvanometer of 15 $\Omega$ resistance is connected across BD. Calculate the current through the galvanometer when a potential differences of 10 V is maintained across AC.

<img src="images/jeemain-2021-03-17-s2-phy-q13/1.png" alt="a Wheatstone bridge ABCD with 100 ohm in arm AB, 10 ohm in arm BC, 60 ohm in arm AD, 5 ohm in arm DC, a galvanometer G between B and D, and a 10 V battery across A and C">

- **(A)** 2.44 $\mu$A
- **(B)** 4.87 $\mu$A
- **(C)** 4.87 mA ✅
- **(D)** 2.44 mA

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-03-17-s2-phy-q13/2.png" alt="the same bridge with node potentials: the top node B at V1, the bottom node D at V2, the 15 ohm galvanometer between them, the left node A at 10 V and the right node C at 0 V">

From KCL

$\frac{10 - V_1}{100} = \frac{V_1 - 0}{10} + \frac{V_1 - V_2}{15}$

$4V_1 - 15 = V_2$ &hellip;(1)

$\frac{10 - V_2}{60} + \frac{V_1 - V_2}{15} = \frac{V_2 - 0}{5}$

$1020\,V_2 - 10 = 4V_1$ &hellip;(2)

From (1) and (2)

$V_2 = 0.865$ V

$V_1 = 0.792$ V

Current $= \frac{V_2 - V_1}{15} = 4.87$ mA


---

## Q14 · Alternating Current · OK · PDF page 8

What happens to the inductive reactance and the current in a purely inductive circuit if the frequency is halved ?

- **(A)** Both inductive reactance and current will be doubled
- **(B)** Both, inductive reactance and current will be halved
- **(C)** inductive reactance will be doubled and current will be halved
- **(D)** inductive reactance will be halved and current will be doubled. ✅

**Answer:** D

**Solution:**

$X_L = \omega L$

as $\omega$ is made half

$X_L$ becomes half

$i = \frac{V}{X_L}$

$i$ becomes double


---

## Q15 · Dual Nature of Radiation and Matter · OK · PDF page 8

Two identical photocathodes receive the light of frequencies $f_1$ and $f_2$ respectively. If the velocities of the photo &ndash; electrons coming out are $v_1$ and $v_2$ respectively then

- **(A)** $v_1^2 + v_2^2 = \frac{2h}{m}[f_1 + f_2]$
- **(B)** $v_1 + v_2 = \left[\frac{2h}{m}(f_1 + f_2)\right]^{\frac{1}{2}}$
- **(C)** $v_1^2 - v_2^2 = \frac{2h}{m}[f_1 - f_2]$ ✅
- **(D)** $v_1 - v_2 = \left[\frac{2h}{m}(f_1 - f_2)\right]^{\frac{1}{2}}$

**Answer:** C

> ⚠️ Option 3 is printed as v1^2 + v2^2 = (2h/m)[f1 - f2], which is impossible; it was restored to v1^2 - v2^2 = (2h/m)[f1 - f2], the relation the working derives (subtracting the two photoelectric equations), and is the printed key.

**Solution:**

$\frac{1}{2}mV_2^2 = hf_2 - \phi$

$\frac{1}{2}m\left(V_2^2 - V_1^2\right) = h(f_2 - f_1)$

$V_2^2 - V_1^2 = \frac{2h(f_2 - f_1)}{m}$


---

## Q16 · Gravitation · OK · PDF page 9

A geostationary satellite is orbiting around an arbitrary planet 'P' at a height of 11R above the surface of 'P', R being the radius of 'P'. The time period of another satellite in hours at a height of 2R from the surface of 'P' is ................... 'P' has the time period of 24 hours.

- **(A)** 3 ✅
- **(B)** 5
- **(C)** $\frac{6}{\sqrt{2}}$
- **(D)** $6\sqrt{2}$

**Answer:** A

**Solution:**

We know

$T^2 \propto r^3$

$\left(\frac{T_{S_1}}{T_{S_2}}\right)^2 = \left(\frac{r_{S_1}}{r_{S_2}}\right)^3$

$\left(\frac{T_{S_1}}{24}\right)^2 = \left(\frac{3R}{12R}\right)^3$

$T_{S_1}^2 = \frac{1}{4^3}\times(24)^2$

$= \frac{24\times24}{4\times4\times4}$

$T_{S_1}^2 = 9$

$T_{S_1} = 3$ hrs


---

## Q17 · Oscillations · BONUS · PDF page 9

A block of mass 1 kg attached to a spring, is made to oscillate with an initial amplitude of 12 cm. After 2 minutes the amplitude decreases to 6 cm. Determine the value of the damping constant for this motion. (take $\ln 2 = 0.693$)

- **(A)** $3.3\times10^2$ kg s<sup>&minus;1</sup> ✅
- **(B)** $0.69\times10^2$ kg s<sup>&minus;1</sup> ✅
- **(C)** $1.16\times10^2$ kg s<sup>&minus;1</sup> ✅
- **(D)** $5.7\times10^{-3}$ kg s<sup>&minus;1</sup> ✅

**Answer:** A, B, C, D

> ⚠️ The PDF gives the answer as "Bonus": the working gives b = 1.16 × 10⁻² kg s⁻¹, which is not among the options.

**Solution:**

$A = A_0 e^{-\frac{bt}{2m}}$

$6 = 12e^{-\frac{b\times120}{2\times1}}$

$\frac{1}{2} = e^{-60b}$

$\ln 2 = 60b$

$b = \frac{\ln 2}{60} = 1.16\times10^{-2}$ kg s<sup>&minus;1</sup>


---

## Q18 · Mechanical Properties of Solids · OK · PDF page 10

An object is located at 2 km beneath the surface of the water. If the fractional compression $\frac{\Delta V}{V}$ is 1.36% the ratio of hydraulic stress to the corresponding hydraulic strain will be.......... [Given : density of water is 1000 kgm<sup>&minus;3</sup> and g = 9.8 ms<sup>&minus;2</sup> ]

- **(A)** $2.26\times10^9$ Nm<sup>&minus;2</sup>
- **(B)** $1.44\times10^7$ Nm<sup>&minus;2</sup>
- **(C)** $1.96\times10^7$ Nm<sup>&minus;2</sup>
- **(D)** $1.44\times10^9$ Nm<sup>&minus;2</sup> ✅

**Answer:** D

> ⚠️ The working is sloppy: it takes the strain as 1.36 (not 0.0136) and the stress as 19.6×10⁶ then 19.6×10⁸; the printed answer 1.44×10⁹ N/m² is correct.

**Solution:**

Hy. Stress = pressure $= \rho gh$

$= 10^3\times9.8\times2\times10^3$

$= 19.6\times10^6$ N/m<sup>2</sup>

Hy. strain $= \Delta V/V = 1.36$

So the ratio $\frac{\text{hydraulic stress}}{\text{hydraulic strain}} = \frac{19.6\times10^8}{1.36}$

$= 1.44\times10^9$ N/m<sup>2</sup>


---

## Q19 · Motion in a Straight Line · OK · PDF page 10

A rubber ball is released from a height of 5 m above the floor. It bounces back repeatedly, always rising to $\frac{81}{100}$ of the height through which it falls. Find the average speed of the ball. (take g = 10 ms<sup>&minus;2</sup>)

- **(A)** 3.50 ms<sup>&minus;1</sup>
- **(B)** 2.0 ms<sup>&minus;1</sup>
- **(C)** 2.50 ms<sup>&minus;1</sup> ✅
- **(D)** 3.0 ms<sup>&minus;1</sup>

**Answer:** C

**Solution:**

$S = h + (e^2h + e^4h + \ldots)\times2$

$= h + 2e^2h\,\frac{1}{1 - e^2} = h\left[1 + \frac{2e^2}{1 - e^2}\right] = h\left(\frac{1 + e^2}{1 - e^2}\right)$

$t = \sqrt{\frac{2h}{g}} + 2\times\sqrt{\frac{2h}{g}}\,[1 + e + \ldots]$

$= \sqrt{\frac{2h}{g}}\left[1 + 2\times\frac{1}{1 - e}\right]$

$= \sqrt{\frac{2h}{g}}\left(\frac{1 + e}{1 - e}\right)$

$\langle V\rangle = \frac{h}{\sqrt{\frac{2h}{g}}}\left(\frac{1 + e^2}{1 - e^2}\right)\times\left(\frac{1 - e}{1 + e}\right)$

$= \sqrt{\frac{gh}{2}}\,\frac{1 + e^2}{(1 + e)^2} = \sqrt{\frac{10\times5}{2}}\;\frac{1 + \frac{81}{100}}{\left(1 + \sqrt{\frac{81}{100}}\right)^2} \approx 2.5$


---

## Q20 · Oscillations · OK · PDF page 11

Two particles A and B of equal masses are suspended from two massless springs of spring constants $K_1$ and $K_2$ respectively. If the maximum velocities during oscillations are equal, the ratio of the amplitude of A and B is

- **(A)** $\frac{K_2}{K_1}$
- **(B)** $\sqrt{\frac{K_1}{K_2}}$
- **(C)** $\frac{K_1}{K_2}$
- **(D)** $\sqrt{\frac{K_2}{K_1}}$ ✅

**Answer:** D

**Solution:**

$A_1\omega_1 = A_2\omega_2$

$A_1/A_2 = \omega_2/\omega_1 = \sqrt{\frac{K_2}{K_1}}$


---

## Q21 · Electrostatic Potential and Capacitance · OK · PDF page 11

A 2$\mu$F capacitor $C_1$ is first charged to a potential difference of 10 V using a battery. Then the battery is removed and the capacitor is connected to an uncharged capacitor $C_2$ of 8 $\mu$F. The charge in $C_2$ on equilibrium condition is .......$\mu$C. (Round off to the Nearest Integer)

<img src="images/jeemain-2021-03-17-s2-phy-q21/1.png" alt="a 10 V battery with switch S1 connected across a 2 microfarad capacitor C1, and a second switch S2 connecting C1 to an 8 microfarad capacitor C2">


**Answer:** 16 (± 0)

> ⚠️ The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number 1).

**Solution:**

Common potential

$V = \frac{2\times10}{2 + 8} = 2$ Volt

Final charge

$q_{2\mu F} = CV = 2\times2 = 4\,\mu$C

$q_{8\mu F} = CV = 8\times2 = 16\,\mu$C

Ans. $= 16\,\mu$C


---

## Q22 · Laws of Motion · OK · PDF page 12

A body mass of 1 kg rests on a horizontal floor with which it has a coefficient of static friction $\frac{1}{\sqrt{3}}$. It is desired to make the body move by applying the minimum possible force F N. The value of F will be ..........(Round off the Nearest Integer) [Take g = 10 ms<sup>&minus;2</sup>]


**Answer:** 5 (± 0)

> ⚠️ The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number 2).

**Solution:**

$\tan\phi = \frac{\mu_s N}{N} = \mu_s$

$\sin\phi = \frac{\mu_s}{\sqrt{\mu_s^2 + 1}}$

Block is in limiting equilibrium

<img src="images/jeemain-2021-03-17-s2-phy-q22/1.png" alt="free-body diagram of a block on a horizontal floor: weight mg downward, normal reaction N upward, friction muN to the left, the applied force F at angle theta above the horizontal to the right, and the resultant of N and muN making angle phi with N">

Lami's theorem

$\frac{F}{\sin(\pi - \phi)} = \frac{mg}{\sin(90 - \theta + \phi)}$

$F = \frac{mg\sin\phi}{\cos(\phi - \theta)}$

when $\theta = \phi$, $F$ is minimum

$F_{min} = mg\sin\phi = \frac{mg\mu_s}{\sqrt{\mu_s^2 + 1}} = \frac{mg\frac{1}{\sqrt{3}}}{\sqrt{\frac{1}{3} + 1}} = 5$ N


---

## Q23 · Ray Optics and Optical Instruments · OK · PDF page 12

The image of an object placed in air formed by a convex refracting surface is at a distance of 10 m behind the surface. The image is real and is at $\frac{2^{rd}}{3}$ of the distance of the object from the surface. The wavelength of light inside the surface is $\frac{2}{3}$ times the wavelength in air. The radius of the curved surface is $\frac{x}{13}$ m. The value of 'x' is.....


**Answer:** 30 (± 0)

> ⚠️ The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number 3).

**Solution:**

$\lambda_\ell = \lambda_v\times\frac{2}{3}$

$\frac{\lambda_v}{\mu} = \lambda_v\times\frac{2}{3}$

$\therefore\ \mu = \frac{3}{2}$

$u = -10\times\frac{3}{2} = -15$ cm

$v = +10$ cm

$\frac{\mu}{v} - \frac{1}{u} = \frac{\mu - 1}{R}$

$\frac{3}{2\times10} + \frac{1}{15} = \frac{\frac{3}{2} - 1}{R}$

$R = \frac{30}{13} = \frac{x}{13}$ m

$x = 30$


---

## Q24 · Laws of Motion · OK · PDF page 13

A boy of mass 4 kg is standing on a piece of wood having mass 5 kg. If the coefficient of friction between the wood and the floor is 0.5, the maximum force that the boy can exert on the rope so that the piece of wood does not move from its place is ........N. (Round off to the Nearest Integer)

<img src="images/jeemain-2021-03-17-s2-phy-q24/1.png" alt="a boy standing on a block of wood on the floor, pulling a rope that runs over a fixed pulley at the top left, across to a second fixed pulley at the top right, down round a movable pulley and back to the block; the tension T is marked on each rope segment, with F the boy's pull and R the normal reaction">


**Answer:** 30 (± 0)

> ⚠️ The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number 4).

**Solution:**

<img src="images/jeemain-2021-03-17-s2-phy-q24/2.png" alt="two free-body diagrams: the man, with weight mg = 40 N down, normal reaction N and rope tension T up; and the 5 kg wood, with N pressing down, weight mg = 50 N, rope tension T to the right and friction f to the left">

$N + T = 40$

$T = f$

$T = \mu(N + mg)$

$T = 0.5\,(N + 50)$

$N = 2T - 50$

$2T - 50 + T = 40$

$T = 30$


---

## Q25 · Atoms · OK · PDF page 14

A particle of mass $m$ moves in a circular orbit in a potential field $U(r) = U_0 r^4$. If Bohr's quantization conditions are applied, radii of possible orbitals $r_n$ vary with $n^{\frac{1}{\alpha}}$, where $\alpha$ is.....


**Answer:** 3 (± 0)

> ⚠️ The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number 5).

**Solution:**

Centripetal force is given by

$F = -\frac{dU}{dr} = U_0(4r^3)$

$\frac{mV^2}{r} = 4U_0r^3$

$V^2 \propto r^4$

$V \propto r^2$ &hellip;(1)

$mvr = \frac{nh}{2\pi}$

$r \propto n^{1/3}$ &hellip;(2)

$\alpha = 3$


---

## Q26 · Electromagnetic Waves · OK · PDF page 14

Seawater at a frequency $f = 9\times10^2$ Hz, has permittivity $\varepsilon = 80\,\varepsilon_0$ and resistivity $\rho = 0.25\ \Omega$ m. Imagine a parallel plate capacitor is immersed in seawater and is driven by an alternating voltage source $V(t) = V_0\sin(2\pi ft)$. Then the conduction current density becomes $10^x$ times the displacement current density after time $t = \frac{1}{800}$ s. The value of x is (Given : $\frac{1}{4\pi\varepsilon_0} = 9\times10^9$ Nm<sup>2</sup>C<sup>&minus;2</sup>)


**Answer:** 6 (± 0)

> ⚠️ The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number 6).

**Solution:**

$J_c = \frac{E}{\rho} = \frac{V}{\rho d}$

$J_d = \frac{1}{A}\frac{dq}{dt} = \frac{C}{A}\frac{dV_c}{dt} = \frac{\epsilon}{d}\frac{dV_c}{dt}$

$\Rightarrow \frac{V_0\sin 2\pi ft}{\rho d} = 10^x\times\frac{80\varepsilon_0}{d}V_0(2\pi f)\cos 2\pi ft$

$\tan\left(2\pi\times\frac{900}{800}\right) = 10^x\times\frac{40}{9\times10^9}\times900 = 6$


---

## Q27 · Electromagnetic Waves · OK · PDF page 15

The electric field intensity produced by the radiation coming from a 100 W bulb at a distance of 3 m is $E$. The electric field intensity produced by the radiation from 60 W at the same distance is $\sqrt{\frac{x}{5}}\,E$. Where the value of $x =$ ......


**Answer:** 3 (± 0)

> ⚠️ The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number 7).

**Solution:**

$I = \frac{P}{4\pi r^2}$

I case $I_0 = \frac{100}{4\pi r^2}$ &hellip;(1)

II case $\sqrt{\frac{3x}{5}}\,I_0 = \frac{60}{4\pi r^2}$ &hellip;(2)

$c\varepsilon_0E^2 = \frac{P}{A}$

I case $c\varepsilon_0E^2 = \frac{100}{4\pi r^2}$

II case $c\varepsilon_0\,\frac{x}{5}\,\varepsilon^2 = \frac{60}{4\pi r^2}$

By solving

$x = 3$


---

## Q28 · Experimental Skills · OK · PDF page 15

Suppose you have taken a dilute solution of oleic acid in such a way that its concentration becomes 0.01 cm<sup>3</sup> of oleic per cm<sup>3</sup> of the solution. Then you make a thin film of this solution (monomolecular thickness) of area 4 cm<sup>2</sup> by considering 100 spherical drops of radius $\left(\frac{3}{40\pi}\right)^{\frac{1}{3}}\times10^{-3}$ cm. Then the thickness of oleic acid layer will be $x\times10^{-14}$ m. Where x is.......


**Answer:** 25 (± 0)

> ⚠️ The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number 8).

**Solution:**

$4t_T = 100\times\frac{4}{3}\pi r^3$

$= 100\times\frac{4\pi}{3}\times\frac{3}{40\pi}\times10^{-9} = 10^{-8}$ cm<sup>3</sup>

$t_T = 25\times10^{-10}$ cm

$= 25\times10^{-12}$ m

$t_0 = 0.01\,t_T = 25\times10^{-14}$ m

$x = 25$


---

## Q29 · System of Particles and Rotational Motion · OK · PDF page 16

The disc of mass M with uniform surface mass density $\sigma$ is shown in the figure. The centre of mass of the quarter disc (the shaded area) is at the position $\frac{x}{3}\frac{a}{\pi}, \frac{x}{3}\frac{a}{\pi}$ where x is .........(Round off to the Nearest Integer) [a is an area as shown in the figure]

<img src="images/jeemain-2021-03-17-s2-phy-q29/1.png" alt="a circle with centre at the origin and axes X and Y; the quarter of the disc in the first quadrant is shaded, and the shaded region is labelled a, with the angle theta marked at the centre">


**Answer:** 4 (± 0)

> ⚠️ The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number 9).

**Solution:**

<img src="images/jeemain-2021-03-17-s2-phy-q29/2.png" alt="a quarter disc of radius R with its centre of mass marked, at a distance 4R/(3 pi) from each straight edge">

So value of x is 4


---

## Q30 · Electric Charges and Fields · OK · PDF page 16

The electric field in a region by $\vec{E} = \frac{2}{5}E_0\,\hat{i} + \frac{3}{5}E_0\,\hat{j}$ with $E_0 = 4.0\times10^3\ \frac{\mathrm{N}}{\mathrm{C}}$. The flux of this field through a rectangular surface area 0.4 m<sup>2</sup> parallel to the Y&ndash;Z plane is .........Nm<sup>2</sup> C<sup>&minus;1</sup>.


**Answer:** 640 (± 0)

> ⚠️ The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number 10).

**Solution:**

$\phi = \vec{E}\cdot\vec{S}$

$\vec{S} = 0.4\,\hat{i}$

$\phi = \left(\frac{2}{5}E_0\,\hat{i} + \frac{3}{5}E_0\,\hat{j}\right)\cdot0.4\,\hat{i}$

$\Rightarrow \frac{0.8}{5}E_0 = \frac{0.8}{5}\times4\times10^3 = 640\ \frac{\mathrm{Nm^2}}{\mathrm{C}}$
