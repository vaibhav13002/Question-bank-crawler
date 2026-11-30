"""JEE Advanced 2013 Paper 1, Chemistry (Q21 - Q40 as printed), from the archived official paper with answers; worked solutions from Resonance's whole-paper solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(15)

q(21, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"The compound that does <b>NOT</b> liberate \(\mathrm{CO_2}\), on treatment with aqueous sodium bicarbonate solution, is"),
  opts("Benzoic acid", "Benzenesulphonic acid", "Salicylic acid", "Carbolic acid (Phenol)"),
  ["D"],
  p(r"Phenol is less acidic than \(\mathrm{H_2CO_3}\) and does not liberate \(\mathrm{CO_2}\)."))

q(22, "The p-Block Elements",
  p("Concentrated nitric acid, upon long standing, turns yellow-brown due to the formation of"),
  opts(r"\(\mathrm{NO}\)", r"\(\mathrm{NO_2}\)", r"\(\mathrm{N_2O}\)", r"\(\mathrm{N_2O_4}\)"),
  ["B"],
  p(r"\(\mathrm{HNO_3}\) decomposes by giving \(\mathrm{NO_2}\), \(\mathrm{O_2}\), \(\mathrm{H_2O}\)",
    r"\(4\mathrm{HNO_3} \longrightarrow 2\mathrm{H_2O} + 2\mathrm{NO_2} + 3\mathrm{O_2}\)"))

at(16)

q(23, "Surface Chemistry",
  p(r"Methylene blue, from its aqueous solution, is adsorbed on activated charcoal at 25 &deg;C. For this process, the correct statement is"),
  opts(r"The adsorption requires activation at 25 &deg;C.", "The adsorption is accompanied by a decrease in enthalpy.",
       "The adsorption increases with increase of temperature.", "The adsorption is irreversible."),
  ["B"],
  p("As the adsorption of methylene blue over activated charcoal is physisorption (Reference: NCERT), it is accompanied by decrease in enthalpy."))

at(17)

q(24, "General Principles and Processes of Isolation of Elements",
  p("Sulfide ores are common for the metals"),
  opts(r"Ag, Cu and Pb", r"Ag, Cu and Sn", r"Ag, Mg and Pb", r"Al, Cu and Pb"),
  ["A"],
  p(r"Common ore of Ag &ndash; \(\mathrm{Ag_2S}\), Cu &ndash; \(\mathrm{CuFeS_2}\),",
    r"Pb &ndash; PbS, Sn &ndash; \(\mathrm{SnO_2}\), Mg &ndash; \(\mathrm{KCl \cdot MgCl_2 \cdot 6H_2O}\), Al &ndash; \(\mathrm{Al_2O_3 \cdot xH_2O}\)",
    "So answer is (A)"))

q(25, "The Solid State",
  p(r"The arrangement of \(\mathrm{X^-}\) ions around \(\mathrm{A^+}\) ion in solid AX is given in the figure (not drawn to scale). If the radius of \(\mathrm{X^-}\) is 250 pm, the radius of \(\mathrm{A^+}\) is",
    img(25, 17, (385, 780, 725, 1025), "six X minus ions arranged around the central A plus ion, with a separate X minus ion (open circle) and A plus ion (filled circle) labelled alongside")),
  opts("104 pm", "125 pm", "183 pm", "57 pm"),
  ["A"],
  p("The given arrangement is octahedral void arrangement.",
    r"\(\dfrac{r_{A^+}}{r_{X^-}} \ge 0.414 \;\Rightarrow\; r_{A^+} \ge 0.414 \times 250 \;\Rightarrow\; r_{A^+} \ge 103.5\) pm",
    r"and \(\dfrac{r_{A^+}}{r_{X^-}} \lt 0.732 \;\Rightarrow\; r_{A^+} \lt 183\) pm",
    "So, we have to choose from 104 pm and 125 pm. As no other information is given, we consider exact fit, and hence 104 pm is considered as answer."))

at(18)

q(26, "General Principles and Processes of Isolation of Elements",
  p(r"Upon treatment with ammoniacal \(\mathrm{H_2S}\), the metal ion that precipitates as a sulfide is"),
  opts("Fe(III)", "Al(III)", "Mg(II)", "Zn(II)"),
  ["D"],
  p(r"Ammoniacal \(\mathrm{H_2S}\) is group reagent of fourth group cationic radicals. \(\mathrm{Fe^{3+}}\) and \(\mathrm{Al^{3+}}\) will precipitate \(\mathrm{Fe(OH)_3}\) and \(\mathrm{Al(OH)_3}\) respectively. Only zinc will form white precipitate of ZnS."))

q(27, "Thermodynamics",
  p(r"The standard enthalpies of formation of \(\mathrm{CO_2}(g)\), \(\mathrm{H_2O}(l)\) and glucose(<i>s</i>) at 25 &deg;C are &minus;400 kJ/mol, &minus;300 kJ/mol and &minus;1300 kJ/mol, respectively. The standard enthalpy of combustion per gram of glucose at 25 &deg;C is"),
  opts(r"+2900 kJ", r"&minus;2900 kJ", r"&minus;16.11 kJ", r"+16.11 kJ"),
  ["C"],
  p(r"\(\mathrm{C_6H_{12}O_6}(s) + 6\mathrm{O_2}(g) \longrightarrow 6\mathrm{CO_2}(g) + 6\mathrm{H_2O}(l)\)",
    r"\(\Delta_cH = 6 \times \Delta_fH(\mathrm{CO_2}) + 6 \times \Delta_fH(\mathrm{H_2O}) - \Delta_fH(\mathrm{C_6H_{12}O_6}) - 6\Delta_f(\mathrm{O_2}, g)\)",
    r"\(= 6 \times (-400 - 300) - (-1300) - 0\)",
    r"\(= -4200 + 1300\)",
    r"\(= -2900\) kJ/mol",
    r"For one gram of glucose, enthalpy of combustion \(= -\dfrac{2900}{180} = -16.11\) kJ/g."))

at(19)

q(28, "Coordination Compounds",
  p(r"Consider the following complex ions, <b><i>P</i></b>, <b><i>Q</i></b> and <b><i>R</i></b>.",
    r"\(P = [\mathrm{FeF_6}]^{3-}\), \(Q = [\mathrm{V(H_2O)_6}]^{2+}\) and \(R = [\mathrm{Fe(H_2O)_6}]^{2+}\).",
    "The correct order of the complex ions, according to their spin-only magnetic moment values (in B.M.) is"),
  opts(r"\(R \lt Q \lt P\)", r"\(Q \lt R \lt P\)", r"\(R \lt P \lt Q\)", r"\(Q \lt P \lt R\)"),
  ["B"],
  p(r"\(P = [\mathrm{FeF_6}]^{3-}\): ox. no. of Fe = +3, configuration: \(3d^5 4s^0\). As \(\mathrm{F^-}\) is weak ligand, pairing does not take place, so it has 5 unpaired electrons.",
    r"\(Q = [\mathrm{V(H_2O)_6}]^{2+}\): ox. no. of V = +2, configuration \(3d^3 4s^0\). It has 3 unpaired electrons.",
    r"\(R = [\mathrm{Fe(H_2O)_6}]^{2+}\): ox. no. of Fe = +2, configuration \(3d^6 4s^0\). As \(\mathrm{H_2O}\) is weak ligand, pairing does not take place, so it has 4 unpaired electrons.",
    r"&rArr; order of spin only magnetic moment: \(Q \lt R \lt P\)",
    "so, answer is (B)."))

at(20)

q(29, "Chemical Kinetics",
  p(r"In the reaction,",
    r"\(P + Q \longrightarrow R + S\)",
    r"the time taken for 75% reaction of <i>P</i> is twice the time taken for 50% reaction of <i>P</i>. The concentration of <i>Q</i> varies with reaction time as shown in the figure. The overall order of the reaction is",
    img(29, 20, (320, 440, 600, 745), "graph of [Q] against time: [Q] falls in a straight line from [Q]0 at time zero down to zero")),
  opts("2", "3", "0", "1"),
  ["D"],
  p(r"For P, if \(t_{50\%} = x\) then \(t_{75\%} = 2x\)",
    "This happens only in first order reaction.",
    "so, order with respect to P is 1.",
    "For Q, the graph shows that concentration of Q decreases linearly with time. So rate, with respect to Q, remains constant. Hence, it is zero order wrt Q.",
    r"So, overall order is \(0 + 1 = 1\) &rarr; Ans. is D"))

at(21)

q(30, "Haloalkanes and Haloarenes",
  p(r"KI in acetone, undergoes \(S_N2\) reaction with each of <b><i>P</i></b>, <b><i>Q</i></b>, <b><i>R</i></b> and <b><i>S</i></b>. The rates of the reaction vary as",
    img(30, 21, (165, 280, 800, 450), "four alkyl chlorides: P is methyl chloride, Q is isopropyl chloride, R is allyl chloride, S is phenacyl chloride (2-chloro-1-phenylethanone)")),
  opts(r"\(P \gt Q \gt R \gt S\)", r"\(S \gt P \gt R \gt Q\)", r"\(P \gt R \gt Q \gt S\)", r"\(R \gt P \gt S \gt Q\)"),
  ["B"],
  p(r"Reaction mechanism (\(S_N2\))",
    r"&minus;I effect at &alpha; carbon (carbon attached to leaving group) will be exerted by the benzoyl group, hence (S) will be most reactive."))

at(22)

q(31, "Coordination Compounds",
  p("The pair(s) of coordination complexes/ions exhibiting the same kind of isomerism is(are)"),
  opts(r"\([\mathrm{Cr(NH_3)_5Cl}]\mathrm{Cl_2}\) and \([\mathrm{Cr(NH_3)_4Cl_2}]\mathrm{Cl}\)",
       r"\([\mathrm{Co(NH_3)_4Cl_2}]^+\) and \([\mathrm{Pt(NH_3)_2(H_2O)Cl}]^+\)",
       r"\([\mathrm{CoBr_2Cl_2}]^{2-}\) and \([\mathrm{PtBr_2Cl_2}]^{2-}\)",
       r"\([\mathrm{Pt(NH_3)_3(NO_3)}]\mathrm{Cl}\) and \([\mathrm{Pt(NH_3)_3Cl}]\mathrm{Br}\)"),
  ["B", "D"],
  p(r"(A) \([\mathrm{Cr(NH_3)_5Cl}]\mathrm{Cl_2}\) and \([\mathrm{Cr(NH_3)_4Cl_2}]\mathrm{Cl}\): both compounds will not show either structural or stereoisomerism.",
    r"(B) \([\mathrm{Co(NH_3)_4Cl_2}]^+\) and \([\mathrm{Pt(NH_3)_2(H_2O)Cl}]^+\): \(Ma_4b_2\) type (octahedral), \(Ma_2bc\) type (square planar) and both will show geometrical isomerism.",
    r"(C) \([\mathrm{CoBr_2Cl_2}]^{2-}\) and \([\mathrm{PtBr_2Cl_2}]^{2-}\): \(Ma_2b_2\) type (tetrahedral), \(Ma_2b_2\) (square planar).",
    r"(D) \([\mathrm{Pt(NH_3)_3(NO_3)}]\mathrm{Cl}\) and \([\mathrm{Pt(NH_3)_3Cl}]\mathrm{Br}\) both will show ionisation isomerism."),
  multi=True)

at(23)

q(32, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Among <b><i>P</i></b>, <b><i>Q</i></b>, <b><i>R</i></b> and <b><i>S</i></b>, the aromatic compound(s) is/are",
    img(32, 23, (410, 310, 850, 810), "four reactions: chlorocyclopropene with AlCl3 gives P; cyclopentadiene with NaH gives Q; hexane-2,5-dione with (NH4)2CO3 at 100-115 C gives R; cycloheptatrienone (tropone) with HCl gives S")),
  opts("P", "Q", "R", "S"),
  ["A", "B", "C", "D"],
  p(img(32, 24, (130, 580, 1075, 1230), "solution scheme: chlorocyclopropene with AlCl3 gives the cyclopropenyl cation (aromatic, P); cyclopentadiene with NaH gives the cyclopentadienyl anion (aromatic, Q); hexane-2,5-dione with (NH4)2CO3 gives 2,5-dimethylpyrrole (aromatic, R); tropone with HCl gives the hydroxytropylium cation (aromatic, S)", src="sol")),
  multi=True)

at(24)

q(33, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The hyperconjugative stabilities of tert-butyl cation and 2-butene, respectively, are due to"),
  opts(r"\(\sigma \to p\) (empty) and \(\sigma \to \pi^*\) electron delocalisations.",
       r"\(\sigma \to \sigma^*\) and \(\sigma \to \pi\) electron delocalisations.",
       r"\(\sigma \to p\) (filled) and \(\sigma \to \pi\) electron delocalisations.",
       r"\(p\) (filled) \(\to \sigma^*\) and \(\sigma \to \pi^*\) electron delocalisations."),
  ["A"],
  p(img(33, 23, (130, 690, 420, 830), "hyperconjugation in the tert-butyl cation: a C-H sigma bond of a methyl group donates into the empty p orbital of the cationic carbon, giving the resonance form with H+ lost and CH2=C", src="sol"),
    "In tert-butyl cation, carbon bearing positive charge has one vacant p orbital hence it is \\(\\sigma - p\\) (empty) conjugation or hyperconjugation.",
    img(33, 23, (200, 895, 700, 985), "hyperconjugation in 2-butene: a C-H sigma bond of the methyl group donates into the pi star orbital, giving CH2=CH-CH(-)-CH3 with H+", src="sol"),
    r"In 2-butene hyperconjugation between \(\sigma\) and \(\pi^*\) bond."))

at(25)

q(34, "Thermodynamics",
  p("Benzene and naphthalene form an ideal solution at room temperature. For this process, the true statement(s) is(are)"),
  opts(r"\(\Delta G\) is positive", r"\(\Delta S_{\text{system}}\) is positive", r"\(\Delta S_{\text{surroundings}} = 0\)", r"\(\Delta H = 0\)"),
  ["B", "C", "D"],
  p(r"\(\Delta G = -\)ve, \(\Delta S_{\text{system}} = +\)ve: always for solution formation.",
    r"\(\Delta S_{\text{surr.}} = 0\): no heat exchange between solution and surrounding.",
    r"\(\Delta H = 0\): for ideal solution."),
  multi=True)

q(35, "Chemical Kinetics",
  p(r"The initial rate of hydrolysis of methyl acetate (1<i>M</i>) by a weak acid (<i>HA</i>, 1<i>M</i>) is 1/100<sup>th</sup> of that of a strong acid (<i>HX</i>, 1<i>M</i>), at 25 &deg;C. The \(K_a\) of <i>HA</i> is"),
  opts(r"\(1 \times 10^{-4}\)", r"\(1 \times 10^{-5}\)", r"\(1 \times 10^{-6}\)", r"\(1 \times 10^{-3}\)"),
  ["A"],
  p(r"As ester hydrolysis is first order with respect to \([\mathrm{H^+}]\).",
    r"\(\dfrac{R_{HA}}{R_{HX}} = \dfrac{[\mathrm{H^+}]_{HA}}{[\mathrm{H^+}]_{HX}}\)",
    r"\(\dfrac{1}{100} = [\mathrm{H^+}]_{HA}\)",
    r"\(\mathrm{HA} \rightleftharpoons \mathrm{H^+} + \mathrm{A^-}\), with concentrations \(1 - 0.01 \approx 1\), \(0.01\), \(0.01\)",
    r"\(K_a = \dfrac{0.01 \times 0.01}{1} = 10^{-4}\)"))

at(26)

q(36, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The total number of carboxylic acid groups in the product <b><i>P</i></b> is",
    img(36, 26, (405, 540, 820, 690), "a fused tricyclic dione with an anhydride ring and a cyclohexene ring, treated with 1. H3O+, heat; 2. O3; 3. H2O2 to give P")),
  [],
  {"value": 2, "tolerance": 0},
  p(img(36, 25, (130, 1075, 1025, 1198), "solution scheme: hydrolysis of the anhydride to the diacid, loss of two CO2 on heating, then ozonolysis with H2O2 of the ring double bond to give a product with two COOH groups", src="sol"),
    r"No. of \(-\mathrm{COOH}\) group is 2."))

q(37, "Biomolecules",
  p(r"A tetrapeptide has \(-\mathrm{COOH}\) group on alanine. This produces glycine (Gly), valine (Val), phenyl alanine (Phe) and alanine (Ala), on complete hydrolysis. For this tetrapeptide, the number of possible sequences (primary structures) with \(-\mathrm{NH_2}\) group attached to a chiral center is"),
  [],
  {"value": 4, "tolerance": 0},
  p("Following combinations are possible for tetrapeptide",
    "Val &mdash; Phe &mdash; Gly &mdash; Ala",
    "Val &mdash; Gly &mdash; Phe &mdash; Ala",
    "Phe &mdash; Gly &mdash; Val &mdash; Ala",
    "Phe &mdash; Val &mdash; Gly &mdash; Ala",
    "1. In all above sequences C-terminal is alanine",
    "2. Glycine is optically inactive amino acid, hence it should not be N-terminal so, only above combination are possible."))

at(27)

q(38, "Coordination Compounds",
  p(r"\(\mathrm{EDTA^{4-}}\) is ethylenediaminetetraacetate ion. The total number of N&ndash;Co&ndash;O bond angles in \([\mathrm{Co(EDTA)}]^{1-}\) complex ion is"),
  [],
  {"value": 8, "tolerance": 0},
  p(img(38, 26, (130, 390, 500, 665), "structure of [Co(EDTA)]-: cobalt octahedrally bound to two nitrogen atoms and four carboxylate oxygen atoms of the EDTA ligand", src="sol")))

q(39, "Chemical Bonding and Molecular Structure",
  p("The total number of lone-pairs of electrons in melamine is"),
  [],
  {"value": 6, "tolerance": 0},
  p("Structure of melamine is as follows",
    img(39, 25, (200, 460, 400, 600), "structure of melamine: a triazine ring with three NH2 groups, lone pairs shown on the three ring nitrogen atoms and the three amino nitrogen atoms", src="sol"),
    "Total no. of lone pairs of electron is '6'."))

q(40, "Structure of Atom",
  p(r"The atomic masses of He and Ne are 4 and 20 a.m.u., respectively. The value of the de Broglie wavelength of He gas at &minus;73 &deg;C is &ldquo;<i>M</i>&rdquo; times that of the de Broglie wavelength of Ne at 727 &deg;C. <i>M</i> is"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\lambda = \dfrac{h}{\sqrt{2m(KE)}}\), \(KE \propto T\)",
    r"\(\dfrac{\lambda_{He}}{\lambda_{Ne}} = \sqrt{\dfrac{m_{Ne} KE_{Ne}}{m_{He} KE_{He}}} = \sqrt{\dfrac{20 \times 1000}{4 \times 200}} = 5\)"))

paper.save()
