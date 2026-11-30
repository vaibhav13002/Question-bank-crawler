"""JEE Advanced 2020 Paper 2, Chemistry (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Classification of Elements and Periodicity in Properties",
  p(r"The 1<sup>st</sup>, 2<sup>nd</sup>, and the 3<sup>rd</sup> ionization enthalpies, \(I_1\), \(I_2\), and \(I_3\), of four atoms with atomic numbers \(n\), \(n+1\), \(n+2\), and \(n+3\), where \(n \lt 10\), are tabulated below. What is the value of n ?"),
  [],
  {"value": 9, "tolerance": 0},
  p(r"From given data \((n+2)\) atom is alkali metal which is sodium.",
    r"As \(n + 2 = 11\) so \(n = 9\)"),
  )

q(2, "Chemical Bonding and Molecular Structure",
  p(r"Consider the following compounds in the liquid form:",
    r"\(\mathrm{O_2}\), HF, \(\mathrm{H_2O}\), \(\mathrm{NH_3}\), \(\mathrm{H_2O_2}\), \(\mathrm{CCl_4}\), \(\mathrm{CHCl_3}\), \(\mathrm{C_6H_6}\), \(\mathrm{C_6H_5Cl}\).",
    "When a charged comb is brought near their flowing stream, how many of them show deflection as per the following figure?",
    img(2, 3, (225, 1050, 480, 1310), "a thin stream of liquid falling from a burette towards a charged comb, the stream bending towards the comb")),
  [],
  {"value": 6, "tolerance": 0},
  p(r"Polar compound show deflection by charged comb.",
    r"So HF, \(\mathrm{H_2O}\), \(\mathrm{NH_3}\), \(\mathrm{H_2O_2}\), \(\mathrm{CHCl_3}\), \(\mathrm{C_6H_5Cl}\) shows deflection by charged comb."))

q(3, "Redox Reactions",
  p(r"In the chemical reaction between stoichiometric quantities of \(\mathrm{KMnO_4}\) and KI in weakly basic solution, what is the number of moles of \(\mathrm{I_2}\) released for 4 moles of \(\mathrm{KMnO_4}\) consumed?"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(2\mathrm{MnO_4^-} + 6\mathrm{I^-} \longrightarrow 3\mathrm{I_2} + 2\mathrm{MnO_2}\)",
    r"(4 mole of \(\mathrm{MnO_4^-}\) gives 6 mole of \(\mathrm{I_2}\))"))

at(4)

q(4, "The d- and f-Block Elements",
  p(r"An acidified solution of potassium chromate was layered with an equal volume of amyl alcohol. When it was shaken after the addition of 1 mL of 3% \(\mathrm{H_2O_2}\), a blue alcohol layer was obtained. The blue color is due to the formation of a chromium (VI) compound '<b>X</b>'. What is the number of oxygen atoms bonded to chromium through only single bonds in a molecule of <b>X</b>?"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\mathrm{K_2CrO_4} \xrightarrow{\mathrm{H^+/H_2O_2}} \mathrm{CrO_5}\) (Deep Blue solution)",
    img(4, 4, (170, 425, 370, 520), "structure of CrO5: chromium double bonded to one oxygen and bonded to two peroxide O-O groups"),
    "No. of oxygen atom bonded with chromium with single bond is (4)"))

q(5, "Biomolecules",
  p("The structure of a peptide is given below.",
    img(5, 4, (170, 600, 580, 840), "a tripeptide: tyrosine (4-hydroxyphenyl side chain, free amino end), then a residue with a CH2CO2H side chain, then a residue with a (CH2)4NH2 side chain and a free carboxylic acid end"),
    r"If the absolute values of the net charge of the peptide at pH = 2, pH = 6, and pH = 11 are \(|z_1|\), \(|z_2|\), and \(|z_3|\), respectively, then what is \(|z_1| + |z_2| + |z_3|\)?"),
  [],
  {"value": 5, "tolerance": 0},
  p("The structure of tripeptide will be as followed at pH = 2 (in highly acidic medium)",
    img(5, 4, (170, 950, 580, 1190), "the tripeptide at pH 2: both amino groups protonated (NH3+), carboxylic acids undissociated"),
    r"hence \(|z_1| = 2\)",
    "at pH = 6 (in approximately neutral solution) it will be",
    img(5, 4, (170, 1230, 580, 1455), "the tripeptide at pH 6: both amino groups as NH3+, both carboxyl groups as carboxylate"),
    r"Hence \(|z_2| = 0\)",
    "at pH = 11 (in highly basic medium) the structure will be",
    img(5, 5, (170, 125, 580, 370), "the tripeptide at pH 11: phenoxide, free NH2 groups, both carboxyl groups as carboxylate"),
    r"Hence \(|z_3|\) will be 3.",
    r"Therefore \(|z_1| + |z_2| + |z_3| = 2 + 0 + 3 = 5\)"))

at(5)

q(6, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"An organic compound (\(\mathrm{C_8H_{10}O_2}\)) rotates plane-polarized light. It produces pink color with neutral \(\mathrm{FeCl_3}\) solution. What is the total number of all the possible isomers for this compound?"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"Since compound \(\mathrm{C_8H_{10}O_2}\) corresponds positively to neutral \(\mathrm{FeCl_3}\) hence it will be a phenolic compound; the possible structures which are optically active are as followed",
    img(6, 5, (165, 595, 730, 815), "the ortho, meta and para isomers of hydroxyphenyl-CH(OH)-CH3, each with its chiral carbon starred and marked (d+l) = 2"),
    "hence total optically active isomers will be 6."))

q(7, "Chemical Bonding and Molecular Structure",
  p(r"In an experiment, \(m\) grams of a compound <b>X</b> (gas/liquid/solid) taken in a container is loaded in a balance as shown in figure <b>I</b> below. In the presence of a magnetic field, the pan with <b>X</b> is either deflected upwards (figure <b>II</b>), or deflected downwards (figure <b>III</b>), depending on the compound <b>X</b>. Identify the correct statement(s).",
    img(7, 6, (110, 130, 960, 560), "three balance arms: (I) balanced with mass m on one pan and X on the other, magnetic field absent; (II) upward deflection of the pan with X between the N and S poles of a magnet; (III) downward deflection of the pan with X between the poles")),
  opts(r"If <b>X</b> is \(\mathrm{H_2O}(l)\), deflection of the pan is upwards.",
       r"If <b>X</b> is \(\mathrm{K_4[Fe(CN)_6]}(s)\), deflection of the pan is upwards.",
       r"If <b>X</b> is \(\mathrm{O_2}(g)\), deflection of the pan is downwards.",
       r"If <b>X</b> is \(\mathrm{C_6H_6}(l)\), deflection of the pan is downwards"),
  ["A", "B", "C"],
  p("Paramagnetic substance attracted by magnetic field so magnetic balance show downward deflection. While diamagnetic substance show repulsion in magnetic field show magnetic balance show upward deflection",
    r"<table><tr><th></th><th>Compound</th><th>Magnetic Nature</th><th>Deflection</th></tr>"
    r"<tr><td>(a)</td><td>\(\mathrm{H_2O}\)</td><td>Diamagnetic</td><td>Upward</td></tr>"
    r"<tr><td>(b)</td><td>\(\mathrm{K_4[Fe(CN)_6]}\)</td><td>Diamagnetic</td><td>Upward</td></tr>"
    r"<tr><td>(c)</td><td>\(\mathrm{O_2}(g)\)</td><td>Paramagnetic</td><td>Downward</td></tr>"
    r"<tr><td>(d)</td><td>\(\mathrm{C_6H_6}\)</td><td>Diamagnetic</td><td>Upward</td></tr></table>"),
  multi=True)

at(6)

q(8, "Chemical Kinetics",
  p(r"Which of the following plots is(are) correct for the given reaction? (\([\mathrm{P}]_0\) is the initial concentration of <b>P</b>)",
    img(8, 6, (170, 1040, 850, 1200), "reaction: tert-butyl bromide P plus NaOH gives tert-butyl alcohol Q plus NaBr")),
  opts(img(8, 6, (170, 1225, 430, 1405), "t half on the y axis against [P]0 on the x axis: a horizontal line"),
       img(8, 6, (600, 1225, 850, 1405), "initial rate on the y axis against [P]0 on the x axis: a horizontal line"),
       img(8, 7, (170, 135, 430, 320), "[Q]/[P]0 against time: a curve starting at the origin that rises slowly and then ever more steeply"),
       img(8, 7, (600, 135, 880, 320), "ln([P]/[P]0) against time: a straight line with positive slope from the origin")),
  ["A"],
  p(r"\(\mathrm{CH_3{-}C(CH_3)_2{-}Br + NaOH \longrightarrow CH_3{-}C(CH_3)_2{-}OH + NaBr}\)",
    r"this is 1<sup>st</sup> order reaction",
    r"For 1<sup>st</sup> order \(t_{1/2} = \dfrac{0.693}{k}\)",
    "So independent of initial concentration",
    r"\(C = C_0 e^{-kt} \Rightarrow \ln\left[\dfrac{C}{C_0}\right] = -kt\)",
    r"\(\Rightarrow \ln\left[\dfrac{[\mathrm{P}]}{[\mathrm{P}]_0}\right] = -kt\)",
    "So graph D is incorrect."),
  multi=True)

at(7)

q(9, "General Principles and Processes of Isolation of Elements",
  p("Which among the following statement(s) is(are) true for the extraction of aluminium from bauxite?"),
  opts(r"Hydrated \(\mathrm{Al_2O_3}\) precipitates, when \(\mathrm{CO_2}\) is bubbled through a solution of sodium aluminate.",
       r"Addition of \(\mathrm{Na_3AlF_6}\) lowers the melting point of alumina.",
       r"\(\mathrm{CO_2}\) is evolved at the anode during electrolysis.",
       "The cathode is a steel vessel with a lining of carbon."),
  ["A", "B", "C", "D"],
  p(r"(A) \(2\mathrm{NaAlO_2} + 3\mathrm{H_2O} + \mathrm{CO_2} \longrightarrow 2\mathrm{Al(OH)_3} + \mathrm{Na_2CO_3}\)",
    r"(B) In Hall-Heroult process \(\mathrm{Na_3AlF_6}\) and \(\mathrm{CaF_2}\) is mixed with \(\mathrm{Al_2O_3}\) to lower melting point &amp; increase conductivity.",
    r"(C) Anode \(\mathrm{C}(s) + 2\mathrm{O^{2-}}(\text{melt}) \longrightarrow \mathrm{CO_2}(g) + 4e^-\)",
    "(D) Steel cathode with carbon lining &amp; graphite anode are used."),
  multi=True)

q(10, "The p-Block Elements",
  p("Choose the correct statement(s) among the following."),
  opts(r"\(\mathrm{SnCl_2{\cdot}2H_2O}\) is a reducing agent.",
       r"\(\mathrm{SnO_2}\) reacts with KOH to form \(\mathrm{K_2[Sn(OH)_6]}\).",
       r"A solution of \(\mathrm{PbCl_2}\) in HCl contains \(\mathrm{Pb^{2+}}\) and \(\mathrm{Cl^-}\) ions.",
       r"The reaction of \(\mathrm{Pb_3O_4}\) with hot dilute nitric acid to give \(\mathrm{PbO_2}\) is a redox reaction."),
  ["A", "B"],
  p(r"(A) \(\mathrm{Sn^{2+}}\) is a good reducing agent which gets oxidise into \(\mathrm{Sn^{4+}}\)",
    "(B) Amphoteric nature.",
    r"(C) \(\mathrm{PbCl_2} + 2\mathrm{Cl^-} \longrightarrow [\mathrm{PbCl_4}]^{2-}\)",
    r"(D) \(\underset{(2\mathrm{PbO} + \mathrm{PbO_2})}{\mathrm{Pb_3O_4}} + 4\mathrm{HNO_3}\ (\text{Conc.}) \longrightarrow \mathrm{PbO_2}\downarrow + 2\mathrm{Pb(NO_3)_2} + 6\mathrm{H_2O}\)"),
  multi=True)

at(8)

q(11, "Amines",
  p(r"Consider the following four compounds <b>I</b>, <b>II</b>, <b>III</b>, and <b>IV</b>.",
    img(11, 8, (170, 350, 920, 540), "I: aniline; II: N,N-dimethylaniline; III: 2,4,6-trinitroaniline; IV: N,N-dimethyl-2,4,6-trinitroaniline"),
    "Choose the correct statement(s)."),
  opts(r"The order of basicity is II &gt; I &gt; III &gt; IV.",
       r"The magnitude of \(\mathrm{p}K_b\) difference between I and II is more than that between III and IV.",
       "Resonance effect is more in III than in IV.",
       "Steric effect makes compound IV more basic than III"),
  ["C", "D"],
  p("The correct basic strength order is",
    r"(A) \(K_b\): IV &gt; II &gt; I &gt; III ;",
    "IV is strongest base due to SIR effect.",
    r"III is weakest base due to \(-M\) group of three nitro groups present at Ortho and Para positions.",
    "II is stronger than I since III is tertiary and I primary aromatic amine.",
    "(B) IV is found to be 40,000 times more basic than III. While I &amp; II differ very little in basic strength.",
    r"(C,D) Due to SIR effect in IV both \(-\mathrm{NO_2}\) and \(-\mathrm{N(CH_3)_2}\) will be out of plane hence resonance effect is more in III than in IV."),
  multi=True)

q(12, "Hydrocarbons",
  p(r"Consider the following transformations of a compound <b>P</b>.",
    img(12, 8, (170, 1040, 1000, 1270), "P (C9H12) with (i) NaNH2, (ii) C6H5COCH3, (iii) H3O+/heat gives R (optically active); P with (i) X reagent, (ii) KMnO4/H2SO4/heat gives Q (C8H12O6, optically active acid); P with Pt/H2 gives propylcyclohexane"),
    "Choose the correct option(s)"),
  opts(img(12, 8, (170, 1300, 330, 1420), "P is cyclohex-3-enyl-CH2-C triple bond CH"),
       "X is Pd-C/quinoline/\\(\\mathrm{H_2}\\)",
       img(12, 9, (170, 160, 400, 240), "P is cyclohex-3-enyl-CH2-C triple bond CH, drawn in the other orientation"),
       img(12, 9, (600, 125, 870, 270), "R is a cyclohexenyl-CH2-C triple bond C-C(=CH2)-phenyl")),
  ["B", "C"],
  p(img(12, 9, (165, 300, 1060, 545), "P (cyclohexenyl-CH2-C triple bond CH): with H2/Pd-C and quinoline (X) gives the alkene, which with KMnO4/H+ and heat gives a tricarboxylic acid HOOC-(CH2)3-CH(COOH)-CH2-COOH; with Na/liq. NH3 and acetophenone gives the tertiary propargylic alcohol, which with H+ and heat gives the enyne")),
  multi=True)

at(9)

q(13, "Equilibrium",
  p(r"A solution of 0.1 M weak base (B) is titrated with 0.1 M of a strong acid (HA). The variation of pH of the solution with the volume of HA added is shown in the figure below. What is the \(\mathrm{p}K_b\) of the base? The neutralization reaction is given by \(\mathrm{B} + \mathrm{HA} \rightarrow \mathrm{BH^+} + \mathrm{A^-}\).",
    img(13, 9, (170, 890, 500, 1180), "titration curve: pH against volume of HA in mL; pH starts near 12, falls to a buffer plateau near 11 around 3 mL, then drops steeply near 5-6 mL to about 2")),
  [],
  {"value": 3, "tolerance": 0},
  p(r"At 3 ml pH of solution is 11",
    r"\(\mathrm{B} + \mathrm{HA} \longrightarrow \mathrm{BH^+} + \mathrm{A^-}\)",
    "at 3 ml best buffer action is shown",
    r"So \(\mathrm{pOH} = \mathrm{p}K_b = 3\) (As basic buffer is formed)",
    r"So \(\mathrm{p}K_b = 3\)"))

q(14, "Solutions",
  p(r"Liquids <b>A</b> and <b>B</b> form ideal solution for all compositions of <b>A</b> and <b>B</b> at 25 &deg;C. Two such solutions with 0.25 and 0.50 mole fractions of <b>A</b> have the total vapor pressures of 0.3 and 0.4 bar, respectively. What is the vapor pressure of pure liquid <b>B</b> in bar?"),
  [],
  {"value": 0.2, "tolerance": 0.01},
  p(r"\(P_{\text{Total}} = P_A^o X_A + P_B^o X_B\)",
    r"(i) \(0.3 = (P_A^o)\dfrac{1}{4} + (P_B^o)\dfrac{3}{4}\)",
    r"\(P_A^o + 3P_B^o = 1.2\)",
    r"(ii) \(0.4 = (P_A^o)\dfrac{1}{2} + (P_B^o)\dfrac{1}{2}\)",
    r"\(P_A^o + P_B^o = 0.8\)",
    "From equation (1) and equation (2)",
    r"\(P_B^o = 0.2\) bar and \(P_A^o = 0.6\) bar"))

at(10)

q(15, "Structure of Atom",
  p(r"The figure below is the plot of potential energy versus internuclear distance (\(d\)) of \(\mathrm{H_2}\) molecule in the electronic ground state. What is the value of the net potential energy \(E_0\) (as indicated in the figure) in kJ mol<sup>&minus;1</sup>, for \(d = d_0\) at which the electron-electron repulsion and the nucleus-nucleus repulsion energies are absent? As reference, the potential energy of H atom is taken as zero when its electron and the nucleus are infinitely far apart.",
    r"Use Avogadro constant as \(6.023 \times 10^{23}\) mol<sup>&minus;1</sup>.",
    img(15, 10, (170, 680, 580, 965), "potential energy (kJ/mol) against internuclear distance d for H2: a dashed curve with a minimum, and a dotted horizontal line from the point at d0 marking the value E0")),
  [],
  {"value": -5246.5, "tolerance": 0.01},
  p("For one H atom",
    r"\(\text{P.E.} = \dfrac{kq_1q_2}{r} = -\dfrac{9 \times 10^9 \times [1.6 \times 10^{-19}]^2}{0.529 \times 10^{-10}}\)",
    r"\(= -\dfrac{9 \times 1.6 \times 1.6}{0.529} \times 10^{-19}\)",
    "Total potential energy for 2 H-atom (per mole)",
    r"\(= -\dfrac{2 \times 9 \times 1.6 \times 1.6}{0.529} \times 10^{-19} \times 6 \times 10^{23} = -5246.5\) kJ/mole",
    "Ans. &minus;5246.5"))

q(16, "Amines",
  p(r"Consider the reaction sequence from <b>P</b> to <b>Q</b> shown below. The overall yield of the major product <b>Q</b> from <b>P</b> is 75%. What is the amount in grams of <b>Q</b> obtained from 9.3 mL of <b>P</b>? (Use density of <b>P</b> = 1.00 g mL<sup>&minus;1</sup>; Molar mass of C = 12.0, H = 1.0, O = 16.0 and N = 14.0 g mol<sup>&minus;1</sup>)",
    img(16, 10, (170, 1400, 650, 1545), "aniline P treated with (i) NaNO2 + HCl at 0-5 C, (ii) 2-naphthol + NaOH, (iii) CH3CO2H/H2O to give Q")),
  [],
  {"value": 18.6, "tolerance": 0.01},
  p(img(16, 11, (170, 150, 1100, 410), "aniline with NaNO2/HCl gives the benzenediazonium chloride, which couples with 2-naphthol in base at C-1 to give the azo naphtholate, and acetic acid/H+ gives 1-(phenylazo)-2-naphthol"),
    r"\(\Rightarrow\) Molar mass of 'P' (\(\mathrm{C_6H_7N}\)) = 93 g",
    r"\(\Rightarrow\) Mole of 'P' \(= \left(\dfrac{9.3\ \mathrm{g}}{\mathrm{ml}} \times 1\ \mathrm{ml}\right) \times \dfrac{1}{93\ \mathrm{g}} = 0.1\) mole",
    r"\(\Rightarrow\) Molar mass of 'Q' = 248 g",
    r"\(\Rightarrow\) Mole of 'Q' produced = 0.1 mole",
    r"Mass of 'Q' produced = \((0.1 \times 248 \times 0.75)\) g = 18.60 g"))

at(11)

q(17, "Thermodynamics",
  p(r"Tin is obtained from cassiterite by reduction with coke. Use the data given below to determine the minimum temperature (in K) at which the reduction of cassiterite by coke would take place.",
    r"At 298 K: \(\Delta_f H^0(\mathrm{SnO_2}(s)) = -581.0\) kJ mol<sup>&minus;1</sup>, \(\Delta_f H^0(\mathrm{CO_2}(g)) = -394.0\) kJ mol<sup>&minus;1</sup>,",
    r"\(S^0(\mathrm{SnO_2}(s)) = 56.0\) J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>, \(S^0(\mathrm{Sn}(s)) = 52.0\) J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>,",
    r"\(S^0(\mathrm{C}(s)) = 6.0\) J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>, \(S^0(\mathrm{CO_2}(g)) = 210.0\) J K<sup>&minus;1</sup> mol<sup>&minus;1</sup>.",
    "Assume that the enthalpies and the entropies are temperature independent."),
  [],
  {"value": 935, "tolerance": 0},
  p(r"\(\mathrm{SnO_2}(s) + \mathrm{C}(s) \longrightarrow \mathrm{Sn}(s) + \mathrm{CO_2}(g)\)",
    r"\(\Delta H^0_{rxn} = \Delta_f H^0(\mathrm{CO_2}(g)) - \Delta_f H^0(\mathrm{SnO_2}, s) = -394.0 - [-581.0] = 187\) kJ",
    r"\(\Delta S^0_{rxn} = S^0(\mathrm{Sn}(s)) + S^0(\mathrm{CO_2}(g)) - S^0(\mathrm{SnO_2}, s) - S^0(\mathrm{C}(s)) = 52 + 210 - 56 - 6 = 200\) J",
    r"\(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ\)",
    "For reaction to be spontaneous",
    r"\(\Delta G^\circ \lt 0\)",
    r"\(\Delta H^\circ - T\Delta S^\circ \lt 0\)",
    r"\(187 \times 1000 - T \times 200 \lt 0\)",
    r"\(T \gt 935\) K"))

q(18, "Equilibrium",
  p(r"An acidified solution of 0.05 M \(\mathrm{Zn^{2+}}\) is saturated with 0.1 M \(\mathrm{H_2S}\). What is the minimum molar concentration (M) of \(\mathrm{H^+}\) required to prevent the precipitation of ZnS? Use \(K_{sp}\) (ZnS) = \(1.25 \times 10^{-22}\) and overall dissociation constant of \(\mathrm{H_2S}\), \(K_{NET} = K_1K_2 = 1 \times 10^{-21}\)."),
  [],
  {"value": 0.2, "tolerance": 0.01},
  p(r"For ZnS: \(K_{sp}(\mathrm{ZnS}) = [\mathrm{Zn^{2+}}] \times [\mathrm{S^{2-}}] = 1.25 \times 10^{-22}\)",
    r"\(= 0.05 \times [\mathrm{S^{2-}}] = 1.25 \times 10^{-22}\)",
    r"\([\mathrm{S^{2-}}] = 25 \times 10^{-22}\)",
    r"For \(\mathrm{H_2S}\): \(\mathrm{H_2S} \rightleftharpoons 2\mathrm{H^+} + \mathrm{S^{2-}}\), with \([\mathrm{H_2S}] = 0.1\) M and \([\mathrm{S^{2-}}] = 25 \times 10^{-22}\)",
    r"\(K_a = \dfrac{[\mathrm{H^+}]^2[\mathrm{S^{2-}}]}{[\mathrm{H_2S}]} = 1 \times 10^{-21}\)",
    r"\(= \dfrac{[\mathrm{H^+}]^2 \times 25 \times 10^{-22}}{0.1} = 1 \times 10^{-21}\)",
    r"\([\mathrm{H^+}]^2 = \dfrac{1}{25}\)",
    r"\([\mathrm{H^+}] = \dfrac{1}{5}\)",
    r"\([\mathrm{H^+}] = 0.2\) M"))

paper.save()
