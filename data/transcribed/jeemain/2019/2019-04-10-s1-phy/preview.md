# 10 Apr 2019 Shift 1 · Physics

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-04-10-s1/careerpoint_que_1733380852.pdf`


---

## Q1 · Kinetic Theory · OK · PDF page 1

A $25 \times 10^{-3}\ \text{m}^3$ volume cylinder is filled with 1 mol of $\mathrm{O_2}$ gas at room temperature (300 K). The molecular diameter of $\mathrm{O_2}$, and its root mean square speed, are found to be 0.3 nm and 200 m/s, respectively. What is the average collision rate (per second) for an $\mathrm{O_2}$ molecule ?

- **(A)** $\sim 10^{12}$
- **(B)** $\sim 10^{10}$ ✅
- **(C)** $\sim 10^{13}$
- **(D)** $\sim 10^{11}$

**Answer:** B

> ⚠️ n = N\_A/V = 2.4 × 10^25 m^-3, mean free path 1/(√2 π d^2 n) ≈ 1.0 × 10^-7 m and mean speed ≈ 184 m/s, so the collision rate is about 2 × 10^9 per second, nearest option 2 (~10^10); NTA's 10^12 (option 1) is far off. The working's mean-free-path line, which dropped N\_A, is corrected.

**Solution:**

collision frequency $= \frac{v_{av}}{\lambda}$

$v_{av} = \sqrt{\frac{8}{3\pi}}\, v_{rms}$

$v_{av} = \sqrt{\frac{8}{3\pi}} \times 200$

$\lambda = \frac{RT}{\sqrt{2}\pi d^2 NP}$ $\because P = \frac{RT}{V}$

$\lambda = \frac{V}{\sqrt{2}\pi d^2 N_A} = \frac{25 \times 10^{-3}}{1.4 \times \pi \times 9 \times 10^{-20} \times 6 \times 10^{23}} \approx 1 \times 10^{-7}$ m

put values frequency $\simeq 0.2 \times 10^{10}$/sec

Answer by NTA is given as $10^{12}$ per sec.

The rate is about $2 \times 10^{9}$ per second, so of the options it is $\sim 10^{10}$.


---

## Q2 · System of Particles and Rotational Motion · OK · PDF page 1

A thin disc of mass M and radius R has mass per unit area $\sigma(r) = kr^2$ where r is the distance from its centre. Its moment of inertia about an axis going through its centre of mass and perpendicular to its plane is :

- **(A)** $\frac{2MR^2}{3}$ ✅
- **(B)** $\frac{MR^2}{6}$
- **(C)** $\frac{MR^2}{3}$
- **(D)** $\frac{MR^2}{2}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-04-10-s1-phy-q2/1.png" alt="a disc with centre O; a thin ring of radius r and width dr is shaded">

assume a ring of radius r and with dr

$dI = (dm)r^2$

$I = \int_0^R dm\, r^2 = \int_0^R \sigma(2\pi r)dr\, r^2$

$= 2\pi k \int_0^R r^5 dr$

$= 2\pi k \left(\frac{R^6}{6}\right) = \frac{\pi k R^6}{3}$

mass of disc $M = k\int_0^R 2\pi r^3\, dr$

$M = k2\pi\left(\frac{R^4}{4}\right)$

$k = \frac{4M}{2\pi R^4}$ put the value

$I = \frac{\pi}{3}\left(\frac{4M}{2\pi R^4}\right)R^6$

$= \frac{2MR^2}{3}$


---

## Q3 · Moving Charges and Magnetism · DROPPED · PDF page 2

A moving coil galvanometer allows a full scale current of $10^{-4}$ A. A series resistance of 2 M$\Omega$ is required to convert the above galvanometer into a voltmeter of range 0-5 V. Therefore the value of shunt resistance required to convert the above galvanometer into an ammeter of range 0-10 mA is :

- **(A)** $10\ \Omega$ ✅
- **(B)** $500\ \Omega$
- **(C)** $100\ \Omega$
- **(D)** $200\ \Omega$

**Answer:** A

> ⚠️ The source marks this question as dropped by NTA (the data give a negative galvanometer resistance). It has no valid answer; option A is a placeholder.

**Solution:**

$i_g = 0.1$ mA, $V = 5$ V, $R = 2 \times 10^6$

$V = i_g(G + R)$

$5 = 0.1 \times 10^{-3}(G + R)$

$G + R = 5 \times 10^4$

$G = 5 \times 10^4 - 2 \times 10^6$

= Negative

Not possible


---

## Q4 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 2

An npn transistor operates as a common emitter amplifier, with a power gain of 60 dB. The input circuit resistance is $100\ \Omega$ and the output load resistance is $10\ \text{k}\Omega$. The common emitter current gain $\beta$ is .

- **(A)** $10^2$ ✅
- **(B)** $10^4$
- **(C)** 60
- **(D)** $6 \times 10^2$

**Answer:** A

**Solution:**

$R_i = 100,\ R_o = 10^4$

Power gain $\Rightarrow 60 = 10\log\left(\frac{P_o}{P_i}\right)$

$\frac{P_o}{P_i} = 10^6 = \beta^2\frac{R_o}{R_i}$

$\beta^2 = 10^6 \times \frac{R_i}{R_o}$

$= 10^6 \times \frac{100}{10^4}$

$\beta^2 = 10^4$

$\beta = 100$


---

## Q5 · Current Electricity · OK · PDF page 3

A current of 5 A passes through a copper conductor (resistivity = $1.7 \times 10^{-8}\ \Omega\text{m}$) of radius of cross-section 5 mm. Find the mobility of the charges if their drift velocity is $1.1 \times 10^{-3}$ m/s.

- **(A)** $1.0\ \text{m}^2/\text{Vs}$ ✅
- **(B)** $1.8\ \text{m}^2/\text{Vs}$
- **(C)** $1.5\ \text{m}^2/\text{Vs}$
- **(D)** $1.3\ \text{m}^2/\text{Vs}$

**Answer:** A

**Solution:**

$\rho = \frac{m}{ne^2\tau} = \frac{1}{ne\mu}$

$i = neAv_d$

$n = \frac{i}{eAv_d}$

$\mu = \frac{Av_d}{i\rho} = \frac{1.1 \times 10^{-3} \times \pi \times 25 \times 10^{-6}}{5 \times 1.7 \times 10^{-8}}$

$= \frac{17.27 \times 10^{-1}}{1.7} \approx 1.0\ \text{m}^2/\text{Vs}$


---

## Q6 · Current Electricity · OK · PDF page 3

In the given circuit, an ideal voltmeter connected across the $10\ \Omega$ resistance reads 2V. The internal resistance r, of each cell is :

<img src="images/jeemain-2019-04-10-s1-phy-q6/1.png" alt="circuit: a parallel combination of 15 ohm and 10 ohm resistors in series with a 2 ohm resistor and two 1.5 V cells in series, each of internal resistance r ohm">

- **(A)** $1\ \Omega$
- **(B)** $0.5\ \Omega$ ✅
- **(C)** $1.5\ \Omega$
- **(D)** $0\ \Omega$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-10-s1-phy-q6/2.png" alt="equivalent circuit: 6 ohm and 2 ohm resistors in series with a 3 V cell and a 2r resistance, current i">

current $i = \frac{2}{6} = \frac{1}{3}$

$\frac{1}{3}(8 + 2r) = 3$

$2r = 1$

$r = 0.5\ \Omega$


---

## Q7 · Current Electricity · OK · PDF page 4

In a meter bridge experiment, the circuit diagram and the corresponding observation table are shown in figure.

<img src="images/jeemain-2019-04-10-s1-phy-q7/1.png" alt="meter bridge: a resistance box R and an unknown resistance X in the two gaps, a galvanometer G connected to the jockey at length l from the left end of the wire, and a cell E with key K">

<img src="images/jeemain-2019-04-10-s1-phy-q7/2.png" alt="observation table with columns Sl. No., R in ohm, and l in cm: (1) 1000, 60; (2) 100, 13; (3) 10, 1.5; (4) 1, 1.0">

Which of the reading is inconsistent ?

- **(A)** 3
- **(B)** 4 ✅
- **(C)** 2
- **(D)** 1

**Answer:** B

**Solution:**

By using $\frac{X}{R} = \frac{100 - \ell}{\ell}$

$X = R\left(\frac{100 - \ell}{\ell}\right)$

The value of X for reading 4 is totally different


---

## Q8 · Moving Charges and Magnetism · OK · PDF page 4

Two wires A & B are carrying currents $I_1$ & $I_2$ as shown in the figure. The separation between them is d. A third wire C carrying a current I is to be kept parallel to them at a distance x from A such that the net force acting on it is zero. The possible values of x are :

<img src="images/jeemain-2019-04-10-s1-phy-q8/1.png" alt="two parallel wires A and B a distance d apart, A carrying I1 upward and B carrying I2 downward; a dotted wire C between them at distance x from A carrying current upward">

- **(A)** $x = \left(\frac{I_1}{I_1 - I_2}\right)d$ and $x = \frac{I_2}{(I_1 + I_2)}d$
- **(B)** $x = \pm\frac{I_1 d}{(I_1 - I_2)}$ ✅
- **(C)** $x = \left(\frac{I_1}{I_1 + I_2}\right)d$ and $x = \frac{I_2}{(I_1 - I_2)}d$
- **(D)** $x = \left(\frac{I_2}{I_1 + I_2}\right)d$ and $x = \left(\frac{I_2}{(I_1 - I_2)}\right)d$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-10-s1-phy-q8/2.png" alt="wires A and B a distance d apart with C between them at distance x from A and d minus x from B">

$F_{net}$ on C $= 0$

$\frac{\mu_0 I_1 I}{2\pi x} + \frac{\mu_0 I_2 I}{2\pi(d - x)} = 0$

$\frac{I_1}{x} = \frac{I_2}{x - d}$

$x = \frac{I_1 d}{I_1 - I_2}$

Here, $x > d$, hence the wire C should be placed outside of A and B.


---

## Q9 · Ray Optics and Optical Instruments · OK · PDF page 5

One plano-convex and one plano-concave lens of same radius of curvature 'R' but of different materials are joined side by side as shown in the figure. If the refractive index of the material of 1 is $\mu_1$ and that of 2 is $\mu_2$, then the focal length of the combination is :

<img src="images/jeemain-2019-04-10-s1-phy-q9/1.png" alt="a plano-convex lens 1 of refractive index mu1 on the left joined to a plano-concave lens 2 of refractive index mu2 on the right, with a common curved surface">

- **(A)** $\frac{R}{2 - (\mu_1 - \mu_2)}$
- **(B)** $\frac{R}{2(\mu_1 - \mu_2)}$
- **(C)** $\frac{R}{\mu_1 - \mu_2}$ ✅
- **(D)** $\frac{2R}{\mu_1 - \mu_2}$

**Answer:** C

**Solution:**

$\frac{1}{r_1} = (\mu_1 - 1)\left(\frac{1}{\infty} - \frac{1}{-R}\right) = \frac{\mu_1 - 1}{R}$

$\frac{1}{r_2} = \frac{\mu_2 - 1}{-R}$

Therefore $\frac{1}{r_{eq}} = \frac{\mu_1 - \mu_2}{R}$


---

## Q10 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 5

A message signal of frequency 100 MHz and peak voltage 100 V is used to execute amplitude modulation on a carrier wave of frequency 300 GHz and peak voltage 400 V. The modulation index and difference between the two side band frequencies are :

- **(A)** 0.25 ; $2 \times 10^8$ Hz ✅
- **(B)** 4 ; $1 \times 10^8$ Hz
- **(C)** 4 ; $2 \times 10^8$ Hz
- **(D)** 0.25 ; $1 \times 10^8$ Hz

**Answer:** A

**Solution:**

$\omega_s = 2\pi f_s,\quad f_s = 100 \times 10^6,\quad E_s = 100$ V

$\omega_c = 2\pi f_c,\quad f_c = 300 \times 10^9$ Hz, $\quad E_c = 400$ V

modulation index $m = \frac{E_s}{E_c} = \frac{100}{400} = 0.25$

side band $\Delta f = f_{max} - f_{min}$

$= (f_s + f_c) - (f_c - f_s)$

$= 10^8[(3000 + 1) - (3000 - 1)]$

$= 10^8(2) = 2 \times 10^8$


---

## Q11 · Thermodynamics · OK · PDF page 6

A cylinder with fixed capacity of 67.2 lit contains helium gas at STP. The amount of heat needed to raise the temperature of the gas by $20^\circ$C is : [Given that $R = 8.31\ \text{J mol}^{-1}\text{K}^{-1}$]

- **(A)** 748 J ✅
- **(B)** 350 J
- **(C)** 374 J
- **(D)** 700 J

**Answer:** A

**Solution:**

$Q = nC_v dT$

= 748 Joule


---

## Q12 · Waves · OK · PDF page 6

A stationary source emits sound waves of frequency 500 Hz. Two observers moving along a line passing through the source detect sound to be of frequencies 480 Hz and 530 Hz. Their respective speeds are, in $\text{ms}^{-1}$, (Given speed of sound = 300 m/s)

- **(A)** 12, 16
- **(B)** 12, 18 ✅
- **(C)** 16, 14
- **(D)** 8, 18

**Answer:** B

**Solution:**

$n_A = \frac{n}{v}(v - v_A) = \frac{500}{300}[300 - V_A] = 480$

$300 - V_A = \frac{480 \times 3}{5} = 288$

$V_A = 300 - 288 = 12$ m/s

similarly $n_B = \frac{n}{v}(v + v_B)$

$V_B = 18$ m/s


---

## Q13 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 6

Given below in the left column are different modes of communication using the kinds of waves given in the right column.

<img src="images/jeemain-2019-04-10-s1-phy-q13/1.png" alt="two-column table. Left column: A. Optical Fibre communication, B. Radar, C. Sonar, D. Mobile Phones. Right column: P. Ultrasound, Q. Infrared Light, R. Microwaves, S. Radio Waves">

From the options given below, find the most appropriate match between entries in the left and the right column.

- **(A)** A-R, B-P, C-S, D-Q
- **(B)** A-S, B-Q, C-R, D-P
- **(C)** A-Q, B-S, C-R, D-P
- **(D)** A-Q, B-S, C-P, D-R ✅

**Answer:** D

**Solution:**

According to frequency

$A \to Q;\ B \to S;\ C \to P;\ D \to R$


---

## Q14 · Electromagnetic Waves · OK · PDF page 7

The electric field of a plane electromagnetic wave is given by

$\vec{E} = E_0\hat{i}\cos(kz)\cos(\omega t)$

The corresponding magnetic field $\vec{B}$ is then given by :

- **(A)** $\vec{B} = \frac{E_0}{C}\hat{k}\sin(kz)\cos(\omega t)$
- **(B)** $\vec{B} = \frac{E_0}{C}\hat{j}\sin(kz)\sin(\omega t)$ ✅
- **(C)** $\vec{B} = \frac{E_0}{C}\hat{j}\sin(kz)\cos(\omega t)$
- **(D)** $\vec{B} = \frac{E_0}{C}\hat{j}\cos(kz)\sin(\omega t)$

**Answer:** B

**Solution:**

$\vec{E} = E_0\cos kz\cos\omega t\ \hat{i}$

vibration of B = perpendicular to $\vec{E}$ and propagation of electro magnetic wave is in z direction. Hence the direction of vibration of $\vec{B}$ should be along $\hat{j}$.

$\frac{E_0}{B_0} = C$

$\vec{B} = \frac{E_0}{C}\sin\omega t\sin kz\ \hat{j}$


---

## Q15 · Current Electricity · OK · PDF page 7

In an experiment, the resistance of a material is plotted as a function of temperature (in some range). As shown in the figure, it is a straight line.

<img src="images/jeemain-2019-04-10-s1-phy-q15/1.png" alt="graph of ln R(T) on the vertical axis against 1/T squared on the horizontal axis: a straight line with negative slope">

One may conclude that :

- **(A)** $R(T) = R_0 e^{T^2/T_0^2}$
- **(B)** $R(T) = \frac{R_0}{T^2}$
- **(C)** $R(T) = R_0 e^{-T^2/T_0^2}$
- **(D)** $R(T) = R_0 e^{-T_0^2/T^2}$ ✅

**Answer:** D

**Solution:**

$y = -mx + c$

$\ln(R) = -\frac{m}{T^2} + c$

If $R = R_0 e^{\frac{-T_0^2}{T^2}}$

$\ln R = -\frac{T_0^2}{T^2} + \ln(R_0)$

satisfies the equation


---

## Q16 · Alternating Current · OK · PDF page 7

A transformer consisting of 300 turns in the primary and 150 turns in the secondary gives output power of 2.2 kW. If the current in the secondary coil is 10 A, then the input voltage and current in the primary coil are ;

- **(A)** 440 V and 20 A
- **(B)** 440 V and 5 A ✅
- **(C)** 220 V and 20 A
- **(D)** 220 V and 10 A

**Answer:** B

**Solution:**

$n_p = 300,\ n_s = 150$

$\frac{i_s}{i_p} = \frac{n_p}{n_s}$

$\Rightarrow i_p = i_s\frac{n_s}{n_p} = 5$ A

$P_s = V_s i_s \Rightarrow V_s = \frac{2.2 \times 10^3}{10} = 220$

$V_P = V_s\frac{n_P}{n_s} = 220 \times \frac{300}{150}$

= 440 V


---

## Q17 · Dual Nature of Radiation and Matter · OK · PDF page 8

In a photoelectric effect experiment the threshold wavelength of light is 380 nm. If the wavelength of incident light is 260 nm, the maximum kinetic energy of emitted electrons will be :

Given E (in eV) $= \frac{1237}{\lambda\ (\text{in nm})}$

- **(A)** 3.0 eV
- **(B)** 1.5 eV ✅
- **(C)** 4.5 eV
- **(D)** 15.1 eV

**Answer:** B

**Solution:**

$\phi_0 = \frac{1237}{380},\quad E = \frac{1237}{260}$ of photon

K.E of electron $kE = E - \phi_0 = 1.5$ eV


---

## Q18 · Mechanical Properties of Fluids · OK · PDF page 8

The ratio of surface tensions of mercury and water is given to be 7.5 while the ratio of their densities is 13.6. Their contact angles, with glass, are close to $135^\circ$ and $0^\circ$, respectively. It is observed that mercury gets depressed by an amount h in a capillary tube of radius $r_1$, while water rises by the same amount h in a capillary tube of radius $r_2$. The ratio, $(r_1/r_2)$, is then close to :

- **(A)** 2/3
- **(B)** 4/5
- **(C)** 2/5 ✅
- **(D)** 3/5

**Answer:** C

**Solution:**

$h_{Hg} = h_{water}$

$h = \frac{2T\cos\theta}{R\rho g}$

$R \propto \frac{T\cos\theta}{\rho}$

$\frac{R_{Hg}}{R_w} = \frac{2}{5} = 0.4$


---

## Q19 · Moving Charges and Magnetism · OK · PDF page 8

A proton, an electron, and a helium nucleus, have the same energy. They are in circular orbits in a plane due to magnetic field perpendicular to the plane. Let $r_p$, $r_e$ and $r_{He}$ be their respective radii, then,

- **(A)** $r_e \lt r_p \lt r_{He}$
- **(B)** $r_e \gt r_p = r_{He}$
- **(C)** $r_e \lt r_p = r_{He}$ ✅
- **(D)** $r_e \gt r_p \gt r_{He}$

**Answer:** C

**Solution:**

$r = \frac{\sqrt{2mE}}{Bq}$ E = same

$r \propto \frac{\sqrt{m}}{q}$

proton $\frac{\sqrt{m_p}}{q_p} = \frac{\sqrt{m_\alpha}}{q_\alpha}$, $\mathrm{He^{+2}}$

$\therefore r_p = r_{He}$

For electron $\frac{\sqrt{m_e}}{q_e} \lt \frac{\sqrt{m_p}}{q_p}$ proton

$\therefore r_e \lt r_p = r_{He}$


---

## Q20 · System of Particles and Rotational Motion · OK · PDF page 9

A particle of mass m is moving along a trajectory given by

$x = x_0 + a\cos\omega_1 t$

$y = y_0 + b\sin\omega_2 t$

The torque, acting on the particle about the origin , at t = 0 is :

- **(A)** $-m(x_0 b\omega_2^2 - y_0 a\omega_1^2)\hat{k}$
- **(B)** Zero
- **(C)** $+my_0 a\omega_1^2\hat{k}$ ✅
- **(D)** $m(-x_0 b + y_0 a)\omega_1^2\hat{k}$

**Answer:** C

**Solution:**

$x = x_0 + a\cos\omega_1 t$

$y = y_0 + b\sin\omega_2 t$

$\vec{r} = x\hat{i} + y\hat{j}$

acceleration $\vec{a} = \frac{d^2\vec{r}}{dt^2}$

$\vec{\tau} = \vec{r} \times \vec{F} = (\vec{r} \times \vec{a})m = (my_0 a\omega_1^2)\hat{k}$


---

## Q21 · Gravitation · OK · PDF page 9

The value of acceleration due to gravity at Earth's surface is $9.8\ \text{ms}^{-2}$. The altitude above its surface at which the acceleration due to gravity decreases to $4.9\ \text{ms}^{-2}$, is close to : (Radius of earth $= 6.4 \times 10^6$ m)

- **(A)** $6.4 \times 10^6$ m
- **(B)** $2.6 \times 10^6$ m ✅
- **(C)** $1.6 \times 10^6$ m
- **(D)** $9.0 \times 10^6$ m

**Answer:** B

**Solution:**

$g_h = \frac{g}{\left(1 + \frac{h}{R}\right)^2},\quad g_h = \frac{g}{2}$

$\left(1 + \frac{h}{R}\right)^2 = 2$

$1 + \frac{h}{R} = \sqrt{2}$

$h = R(\sqrt{2} - 1)$

$= (1.4 - 1) \times 64 \times 10^5$ m

$= 2.6 \times 10^6$ m


---

## Q22 · Work, Energy and Power · OK · PDF page 10

Two particles, of masses M and 2M, moving, as shown, with speeds of 10 m/s and 5 m/s, collide elastically at the origin. After the collision, they move along the indicated directions with speeds $v_1$ and $v_2$, respectively. The values of $v_1$ and $v_2$ are nearly :

<img src="images/jeemain-2019-04-10-s1-phy-q22/1.png" alt="particle M moving at 10 m/s at 30 degrees below the horizontal toward the origin from the upper left, and particle 2M moving at 5 m/s at 45 degrees above the horizontal toward the origin from the lower left; after collision 2M leaves with speed v1 at 30 degrees above the horizontal to the upper right and M leaves with speed v2 at 45 degrees below the horizontal to the lower right">

- **(A)** 3.2 m/s and 12.6 m/s
- **(B)** 3.2 m/s and 6.3 m/s
- **(C)** 6.5 m/s and 6.3 m/s ✅
- **(D)** 6.5 m/s and 3.2 m/s

**Answer:** C

**Solution:**

using momentum conservation in x direction

$m \times 10\cos 30^\circ + 2m\cos 45^\circ = mv_2\cos 45^\circ + 2mv_1\cos 30^\circ$

in y direction

$2m(5)\sin 45^\circ - m \times 10\sin 30^\circ = 2mv_1\sin 30^\circ - mv_2\sin 45^\circ$

solving equation $v_1 = 6.5$ m/s, $v_2 = 6.3$ m/s


---

## Q23 · Ray Optics and Optical Instruments · OK · PDF page 10

A ray of light AO in vacuum is incident on a glass slab at angle $60^\circ$ and refracted at angle $30^\circ$ along OB as shown in the figure. The optical path length of light ray from A to B is :

<img src="images/jeemain-2019-04-10-s1-phy-q23/1.png" alt="a ray AO from point A, at height a above the surface, meets the vacuum-glass boundary at O at 60 degrees to the normal and is refracted at 30 degrees to the normal along OB to a point B at depth b below the surface">

- **(A)** $2a + 2b$ ✅
- **(B)** $\frac{2\sqrt{3}}{a} + 2b$
- **(C)** $2a + \frac{2b}{3}$
- **(D)** $2a + \frac{2b}{\sqrt{3}}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-04-10-s1-phy-q23/2.png" alt="glass slab drawn as a rectangle; ray from A at height a above the surface meets the surface at C at 60 degrees to the normal and travels to B at depth b inside the glass at 30 degrees to the normal">

$AC = \frac{a}{\cos 60^\circ},\quad BC = \frac{b}{\cos 30^\circ},\quad \mu = \frac{\sin 60^\circ}{\sin 30^\circ}$

path $= AC + \mu BC$

$= 2a + 2b$


---

## Q24 · Electrostatic Potential and Capacitance · OK · PDF page 11

Figure shows charge (q) versus voltage (V) graph for series and parallel combination of two given capacitors. The capacitance are :

<img src="images/jeemain-2019-04-10-s1-phy-q24/1.png" alt="graph of charge q in microcoulombs against voltage V in volts: two dashed straight lines A and B through the origin; at V = 10 V line A reaches q = 500 and line B reaches q = 80">

- **(A)** $50\ \mu\text{F}$ and $30\ \mu\text{F}$
- **(B)** $40\ \mu\text{F}$ and $10\ \mu\text{F}$ ✅
- **(C)** $20\ \mu\text{F}$ and $30\ \mu\text{F}$
- **(D)** $60\ \mu\text{F}$ and $40\ \mu\text{F}$

**Answer:** B

**Solution:**

In series $\frac{C_1 C_2}{C_1 + C_2} = \frac{q}{V} = \frac{80}{10} = 8 \times 10^{-6}$

In parallel $C_1 + C_2 = \frac{q}{V} = \frac{500}{10} = 50 \times 10^{-6}$

$C_1 C_2 = 400 \times 10^{-6}$

$C_1 + C_2 = 50 \times 10^{-6}$

$C_1 = 10\ \mu\text{F},\ C_2 = 40\ \mu\text{F}$


---

## Q25 · Laws of Motion · OK · PDF page 11

A ball is thrown upward with an initial velocity $V_0$ from the surface of the earth. The motion of the ball is affected by a drag force equal to $m\gamma v^2$ (where m is mass of the ball, v is its instantaneous velocity and $\gamma$ is a constant). Time taken by the ball to rise to its zenith is :

- **(A)** $\frac{1}{\sqrt{\gamma g}}\tan^{-1}\left(\sqrt{\frac{\gamma}{g}}V_0\right)$ ✅
- **(B)** $\frac{1}{\sqrt{2\gamma g}}\tan^{-1}\left(\sqrt{\frac{2\gamma}{g}}V_0\right)$
- **(C)** $\frac{1}{\sqrt{\gamma g}}\sin^{-1}\left(\sqrt{\frac{\gamma}{g}}V_0\right)$
- **(D)** $\frac{1}{\sqrt{\gamma g}}\ln\left(1 + \sqrt{\frac{\gamma}{g}}V_0\right)$

**Answer:** A

**Solution:**

$a = -(g + \rho v^2) = \frac{dv}{dt}$

$\int_{V_0}^{V}\frac{dv}{g + \rho v^2} = -\int_0^t dt$

By integrating

$t = \frac{1}{\sqrt{g\gamma}}\tan^{-1}\left[\sqrt{\frac{\gamma}{g}}V_0\right]$


---

## Q26 · Electrostatic Potential and Capacitance · OK · PDF page 12

A uniformly charged ring of radius 3a and total charge q is placed in xy-plane centred at origin. A point charge q is moving towards the ring along the z-axis and has speed v at z = 4a. The minimum value of v such that it crosses the origin is :

- **(A)** $\sqrt{\frac{2}{m}\left(\frac{1}{5}\frac{q^2}{4\pi\varepsilon_0 a}\right)}$
- **(B)** $\sqrt{\frac{2}{m}\left(\frac{2}{15}\frac{q^2}{4\pi\varepsilon_0 a}\right)}$ ✅
- **(C)** $\sqrt{\frac{2}{m}\left(\frac{1}{15}\frac{q^2}{4\pi\varepsilon_0 a}\right)}$
- **(D)** $\sqrt{\frac{2}{m}\left(\frac{4}{15}\frac{q^2}{4\pi\varepsilon_0 a}\right)}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-10-s1-phy-q26/1.png" alt="a ring of radius 3a carrying positive charge q centred at the origin in a plane perpendicular to the axis, and a point charge q at distance 4a from the centre moving towards it with speed v">

$\Delta\frac{1}{2}mv^2 = \Delta PE$

$= \frac{2kq^2}{15a}$

$v = \sqrt{\frac{4}{15m}\frac{kq^2}{a}}$


---

## Q27 · System of Particles and Rotational Motion · OK · PDF page 12

Two coaxial discs, having moments of inertia $I_1$ and $\frac{I_1}{2}$, are rotating with respective angular velocities $\omega_1$ and $\frac{\omega_1}{2}$, about their common axis. They are brought in contact with each other and thereafter they rotate with a common angular velocity. If $E_f$ and $E_i$ are the final and initial total energies, then $(E_f - E_i)$ is :

- **(A)** $\frac{I_1\omega_1^2}{6}$
- **(B)** $\frac{3}{8}I_1\omega_1^2$
- **(C)** $-\frac{I_1\omega_1^2}{12}$
- **(D)** $-\frac{I_1\omega_1^2}{24}$ ✅

**Answer:** D

**Solution:**

conservation of angular momentum

$L_i = L_F$

and kinetic energy $= \frac{1}{2}I\omega^2$

put the value $KE = -\frac{I_1\omega_1^2}{24}$


---

## Q28 · Thermodynamics · OK · PDF page 12

n moles of an ideal gas with constant volume heat capacity $C_V$ undergo an isobaric expansion by certain volume. The ratio of the work done in the process, to the heat supplied is :

- **(A)** $\frac{nR}{C_V + nR}$ ✅
- **(B)** $\frac{nR}{C_V - nR}$
- **(C)** $\frac{4nR}{C_V + nR}$
- **(D)** $\frac{4nR}{C_V - nR}$

**Answer:** A

**Solution:**

In isobaric process $w = nRdT$

$w = Q - \Delta U$

$Q = nC_p dT$

$\frac{w}{Q} = \frac{nRdT}{nC_p dT} = \frac{R}{C_p} = \frac{R}{C_V + R}$

$= \frac{nR}{nC_V + nR}$

$= \frac{nR}{C_V + nR}$


---

## Q29 · Nuclei · OK · PDF page 13

Two radioactive materials A and B have decay constants $10\lambda$ and $\lambda$, respectively. If initially they have the same number of nuclei, then the ratio of the number of nuclei of A to that of B will be 1/e after a time

- **(A)** $\frac{1}{10\lambda}$
- **(B)** $\frac{11}{10\lambda}$
- **(C)** $\frac{1}{9\lambda}$ ✅
- **(D)** $\frac{1}{11\lambda}$

**Answer:** C

**Solution:**

$\lambda_1 = 10\lambda,\quad \lambda_2 = \lambda$

$\frac{N_1}{N_2} = \frac{e^{-10\lambda t}}{e^{-\lambda t}} = e^{-9\lambda t} = e^{-1}$

$t = \frac{1}{9\lambda}$


---

## Q30 · Oscillations · OK · PDF page 13

The displacement of a damped harmonic oscillator is given by

$x(t) = e^{-0.1t}\cos(10\pi t + \varphi)$. Here t is in seconds.

The time taken for its amplitude of vibration to drop to half of its initial value is close to :

- **(A)** 4 s
- **(B)** 13 s
- **(C)** 7 s ✅
- **(D)** 27 s

**Answer:** C

**Solution:**

$\frac{A_0}{2} = A_0 e^{-0.1t}$

$t = 10\ln(2)$

= 7 sec
