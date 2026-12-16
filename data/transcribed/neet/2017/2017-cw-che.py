"""NEET (UG) 2017, code W, Chemistry (Q136 - Q180 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-cw-che")
q, img, at = paper.q, paper.img, paper.at

at(49)

q(136, "The d- and f-Block Elements",
  p("The reason for greater range of oxidation states in actinoids is attributed to :"),
  opts("The radioactive nature of actinoids", "Actinoid contraction",
       r"5f, 6d and 7s levels having comparable energies", r"4f and 5d levels being close in energies"),
  ["C"],
  p("Actinoids show greater number of oxidation sates because 5f, 6d and 7s levels having comparable energies"))

q(137, "Coordination Compounds",
  p("An example of a sigma bonded organometallic compound is"),
  opts("Ruthenocene", "Grignard's reagent", "Ferrocene", "Cobaltocene"),
  ["B"],
  p(r"\(\mathrm{RMgX_2}\) is a organometallic compound and it has only sigma bonds."))

q(138, "Structure of Atom",
  p(r"Which one is the <b>wrong</b> statement?"),
  opts(r"de-Broglie's wavelength is given by \(\lambda = \frac{h}{m\upsilon}\), where m = mass of the particle, \(\upsilon\) = group velocity of the particle.",
       r"The uncertainty principle is \(\Delta E \times \Delta t \geq \frac{h}{4\pi}\)",
       "Half filled and fully filled orbitals have greater stability due to greater exchange energy, greater symmetry and more balanced arrangement.",
       "The energy of 2s orbital is less than the energy of 2p orbital in case of Hydrogen like atoms."),
  ["D"],
  p("For a single electronic species like H, energy depends on value of n and does not depend on value of l."))

at(50)

q(139, "Biomolecules",
  p("Mixture of chloroxylenol and terpineol acts as :"),
  opts("Analgesic", "Antiseptic", "Antipyretic", "Antibiotic"),
  ["B"],
  None,
  note="Syllabus: Chemistry in Everyday Life (not in the NEET 2026 syllabus)")

q(140, "Classification of Elements and Periodicity in Properties",
  p(r"The element Z = 114 has beeen discovered recently. It will belong to which of the following family/ group and electronic configuration ?"),
  opts(r"Halogen family, \(\mathrm{[Rn]\,5f^{14}6d^{10}7s^2 7p^5}\)",
       r"Carbon family, \(\mathrm{[Rn]\,5f^{14}6d^{10}7s^2 7p^2}\)",
       r"Oxygen family, \(\mathrm{[Rn]\,5f^{14}6d^{10}7s^2 7p^4}\)",
       r"Nitrogen family, \(\mathrm{[Rn]\,5f^{14}6d^{10}7s^2 7p^6}\)"),
  ["B"],
  p(r"The element Z = 114 belongs to carbon family and its general electronic configuration is \(\mathrm{[Rn]\,5f^{14}6d^{10}7s^2 7p^2}\)"))

q(141, "Equilibrium",
  p(r"A 20 litre container at 400 K contains \(\mathrm{CO_2(g)}\) at pressure 0.4 atm and an excess of SrO (neglect the volume of solid SrO). The volume of the container is now decreased by moving the movable piston fitted in the container. The maximum volume of the container, when pressure of \(\mathrm{CO_2}\) attains its maximum value, will be :",
    r"(Given that : \(\mathrm{SrCO_3(s) \rightleftharpoons SrO(s) + CO_2(g)}\), \(K_p\) = 1.6 atm)"),
  opts("5 litre", "10 litre", "4 litre", "2 litre"),
  ["A"],
  p(r"\(\mathrm{SrCO_3(s) \rightleftharpoons SrO(s) + CO_2(g)}\), \(K_p\) = 1.6 atm",
    r"Moles of \(\mathrm{CO_2} = \frac{PV}{RT} = \frac{0.4 \times 20}{RT} = \frac{8}{RT}\)",
    r"\(K_p = P_{\mathrm{CO_2}} = 1.6\)",
    r"\(P_{\mathrm{CO_2}} = \frac{nRT}{V}\)",
    r"\(1.6 = \frac{8}{RT} \times \frac{RT}{V}\)",
    r"\(V = \frac{8}{1.6} = 5\) L"))

at(51)

q(142, "Hydrocarbons",
  p("Predict the correct intermediate and product in the following reaction :",
    img(142, 51, (170, 640, 670, 700), "propyne H3C-C triple bond CH treated with H2O, H2SO4 and HgSO4 giving intermediate (A) and then product (B)")),
  opts(img(142, 51, (170, 805, 570, 895), "option 1: A is CH3-C(SO4)=CH2, B is CH3-CO-CH3"),
       img(142, 51, (600, 805, 970, 895), "option 2: A is CH3-C(OH)=CH2, B is CH3-C(SO4)-CH2"),
       img(142, 51, (170, 895, 570, 960), "option 3: A is CH3-CO-CH3, B is H3C-C triple bond CH"),
       img(142, 51, (600, 895, 970, 960), "option 4: A is CH3-C(OH)=CH2 (enol), B is CH3-CO-CH3")),
  ["D"],
  p(img(142, 51, (170, 1018, 900, 1300), "propyne with H2O, H2SO4, HgSO4 gives the enol CH3-C(OH)=CH2 (intermediate A, less stable), which gives the keto form CH3-CO-CH3 (B, more stable)"),
    "So, A is the enol form and B is the keto form."))

at(52)

q(143, "The p-Block Elements",
  p("Which of the following is a sink for CO ?"),
  opts("Haemoglobin", "Micro organisms present in the soil.", "Oceans", "Plants"),
  ["B"],
  p("Micro organisms present in the soil is biggest source and sink."))

q(144, "Amines",
  p("Which of the following reactions is appropriate for converting acetamide to methanamine ?"),
  opts("Carbylamine reaction", "Hoffmann hypobromamide reaction", "Stephens reaction", "Gabriels phthalimide synthesis"),
  ["B"],
  p("Hoffmann hypobromamide reaction.",
    r"\(\mathrm{CH_3CONH_2 + Br_2 + NaOH \rightarrow CH_3NH_2 + NaBr + Na_2CO_3 + H_2O}\)",
    "Acetamide gives methanamine."))

at(53)

q(145, "Chemical Bonding and Molecular Structure",
  p(r"The species, having bond angles of \(120^\circ\) is :"),
  opts(r"\(\mathrm{PH_3}\)", r"\(\mathrm{ClF_3}\)", r"\(\mathrm{NCl_3}\)", r"\(\mathrm{BCl_3}\)"),
  ["D"],
  p(r"\(\mathrm{BCl_3}\) is \(sp^2\) hybridised and central atom does not have any lone pair of electrons, so all bond angles are \(120^\circ\)."))

q(146, "Coordination Compounds",
  p(r"The correct of order the stoichiometries of AgCl formed when \(\mathrm{AgNO_3}\) in excess is treated with the complexes \(\mathrm{CoCl_3\cdot 6NH_3}\), \(\mathrm{CoCl_3\cdot 5NH_3}\), \(\mathrm{CoCl_3\cdot 4NH_3}\) respectively is :"),
  opts("1 AgCl, 3 AgCl, 2 AgCl", "3 AgCl, 1 AgCl, 2 AgCl", "3 AgCl, 2 AgCl, 1 AgCl", "2 AgCl, 3 AgCl, 1 AgCl"),
  ["C"],
  p(r"1 mole of \(\mathrm{[Co(NH_3)_6]Cl_3}\) gives 3 moles of AgCl with excess of \(\mathrm{AgNO_3}\)",
    r"1 mole of \(\mathrm{[Co(NH_3)_5Cl]Cl_2}\) gives 2 moles of AgCl with excess of \(\mathrm{AgNO_3}\)",
    r"1 mole of \(\mathrm{[Co(NH_3)_4Cl_2]Cl}\) gives 1 moles of AgCl with excess of \(\mathrm{AgNO_3}\)"))

q(147, "Thermodynamics",
  p(r"For a given reaction \(\Delta H\) = 35.5 kJ mol<sup>-1</sup> and \(\Delta S\) = 83.6 JK<sup>-1</sup> mol<sup>-1</sup>. The reaction is spontaneous at : (Assume that \(\Delta H\) and \(\Delta S\) do not vary with temperature)"),
  opts("T &lt; 425 K", "T > 425 K", "All temperatures", "T > 298 K"),
  ["B"],
  p(r"\(\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ \lt 0\)",
    r"\(\Delta H^\circ \lt T\Delta S^\circ\)",
    r"\(T > \frac{\Delta H^\circ}{\Delta S^\circ} = \frac{35.5 \times 1000}{83.6} = 425\) K",
    r"since \(\Delta H^\circ\) and \(\Delta S^\circ\) are positive so reaction will be sponteneous at T > 425 K"))

at(54)

q(148, "The p-Block Elements",
  p("Match the interhalogen compounds of Column I with the geometry in column II and Assign the correct code.",
    """<table>
<tr><th>Column I</th><th>Column II</th></tr>
<tr><td>(a) XX'</td><td>(i) T-shape</td></tr>
<tr><td>(b) XX'<sub>3</sub></td><td>(ii) Pentagonal bipyramidal</td></tr>
<tr><td>(c) XX'<sub>5</sub></td><td>(iii) Linear</td></tr>
<tr><td>(d) XX'<sub>7</sub></td><td>(iv) Square-pyramidal</td></tr>
<tr><td></td><td>(v) Tetrahedral</td></tr>
</table>"""),
  opts("(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)",
       "(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)",
       "(a)-(v), (b)-(iv), (c)-(iii), (d)-(ii)",
       "(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)"),
  ["B"],
  p("""<table>
<tr><td>(a) XX' (e.g. ClF)</td><td>(i) Linear</td></tr>
<tr><td>(b) XX'<sub>3</sub> (e.g. ClF<sub>3</sub>)</td><td>(ii) T-shape</td></tr>
<tr><td>(c) XX'<sub>5</sub> (e.g. IF<sub>5</sub>)</td><td>(iii) Square-pyramidal</td></tr>
<tr><td>(d) XX'<sub>7</sub> (e.g. IF<sub>7</sub>)</td><td>(iv) Pentagonal bipyramidal</td></tr>
</table>"""))

at(55)

q(149, "Haloalkanes and Haloarenes",
  p("Identify A and predict the type of reaction :",
    img(149, 55, (170, 135, 360, 255), "3-bromoanisole (methoxy and bromo groups meta on the benzene ring) treated with NaNH2 to give A")),
  opts(img(149, 55, (170, 255, 570, 370), "option 1: 3-methoxyaniline (meta isomer) and substitution reaction"),
       img(149, 55, (170, 370, 620, 465), "option 2: 2-methoxyaniline (ortho isomer) and elimination addition reaction"),
       img(149, 55, (170, 462, 600, 565), "option 3: 2-bromoanisole (ortho isomer) and cine substitution reaction"),
       img(149, 55, (170, 565, 560, 668), "option 4: anisole (methoxybenzene) and cine substitution reaction")),
  ["A", "B"],
  p(img(149, 56, (170, 135, 950, 545), "3-bromoanisole with NaNH2 gives 3-methoxyaniline and 2-methoxyaniline; the mechanism goes through a benzyne intermediate to which NH3 adds by path A or path B"),
    "Product A is the major product of the reaction formed via path A"),
  note="Answer: the official key accepts both (1) and (2).")

at(56)

q(150, "Chemical Kinetics",
  p("Which one of the following statements is not correct?"),
  opts("Catalyst does not initiate any reaction.",
       "The value of equilibrium constant is changed in the presence of a catalyst in the reaction at equilibrium.",
       "Enzymes catalyse mainly bio-chemical reactions",
       "Coenzymes increase the catalytic activity of enzyme."),
  ["B"],
  p("Catalyst does not affect the value of equlibrium constant."))

at(57)

q(151, "The p-Block Elements",
  p(r"Name the gas that can readily decolourise acidified \(\mathrm{KMnO_4}\) solution:"),
  opts(r"\(\mathrm{CO_2}\)", r"\(\mathrm{SO_2}\)", r"\(\mathrm{NO_2}\)", r"\(\mathrm{P_2O_5}\)"),
  ["B"],
  p(r"\(\mathrm{KMnO_4}\) is an oxidising so it can oxidise \(\mathrm{SO_2}\) readily.",
    r"\(\mathrm{KMnO_4 + SO_2 \rightarrow Mn^{2+} + SO_3}\)",
    r"\(\mathrm{NO_2}\) is strong oxidising agent, \(\mathrm{CO_2}\) is neither oxidising agent nor reducing agent,"))

q(152, "Amines",
  p("The correct increasing order of basic strength for the following compounds is :",
    img(152, 57, (170, 615, 450, 810), "three aniline derivatives: (I) aniline, (II) 4-nitroaniline, (III) 4-methylaniline")),
  opts("II &lt; III &lt; I", "III &lt; I &lt; II", "III &lt; II &lt; I", "II &lt; I &lt; III"),
  ["D"],
  p("Electron withdrawing groups (-I & -M effect) decreases basic strength of aniline while electron donating groups (+I and +M effect) increases basic strength of aniline at para positions.",
    img(152, 57, (200, 910, 970, 1132), "aniline (I), 4-nitroaniline (II, -M effect of the NO2 group) and 4-methylaniline (III, hyperconjugation effect of the CH3 group)"),
    "So, the correct order of basic strength of following compounds is - II &lt; I &lt; III."))

at(58)

q(153, "Solutions",
  p(r"If molality of the dilute solution is doubled, the value of molal depression constant (\(K_f\)) will be :"),
  opts("doubled", "halved", "tripled", "unchanged"),
  ["D"],
  p(r"\(K_f\) depends only nature of solvent, it doesnot depend on the concentration of solution."))

q(154, "Aldehydes, Ketones and Carboxylic Acids",
  p("Of the following, which is the product formed when cyclohexanone undergoes aldol condensation followed by heating?"),
  opts(img(154, 58, (170, 790, 380, 940), "option 1: aldol, two cyclohexane rings joined by a single bond, one ring carrying OH at the junction carbon and the other a C=O next to it"),
       img(154, 58, (600, 830, 800, 940), "option 2: two cyclohexane rings joined by a C=C double bond, with a C=O on the carbon next to the double bond"),
       img(154, 58, (170, 935, 380, 1045), "option 3: two cyclohexane rings joined by a single bond, one ring carrying OH at the junction carbon"),
       img(154, 58, (600, 935, 800, 1045), "option 4: two cyclohexane rings joined by a C=C double bond, each ring carrying a C=O")),
  ["B"],
  p("Aldol condensation reaction.",
    img(154, 58, (170, 1095, 980, 1250), "two molecules of cyclohexanone with dilute NaOH give the aldol (beta-hydroxy ketone); heating with OH- gives the aldol condensation product, 2-cyclohexylidenecyclohexanone")))

at(59)

q(155, "Equilibrium",
  p("The equilibrium constants of the following are :",
    r"\(\mathrm{N_2 + 3H_2 \rightleftharpoons 2NH_3}\) \(\quad K_1\)",
    r"\(\mathrm{N_2 + O_2 \rightleftharpoons 2NO}\) \(\quad K_2\)",
    r"\(\mathrm{H_2 + \tfrac{1}{2}O_2 \rightarrow H_2O}\) \(\quad K_3\)",
    r"The equilibrium constant (K) of the reaction : \(\mathrm{2NH_3 + \tfrac{5}{2}O_2 \overset{K}{\rightleftharpoons} 2NO + 3H_2O}\), will be :"),
  opts(r"\(K_1 K_3^3 / K_2\)", r"\(K_2 K_3^3 / K_1\)", r"\(K_2 K_3 / K_1\)", r"\(K_2^3 K_3 / K_1\)"),
  ["B"],
  p(r"\(\mathrm{2NH_3 \rightleftharpoons N_2 + 3H_2}\) \(\quad \frac{1}{K_1}\)",
    r"\(\mathrm{N_2 + O_2 \rightleftharpoons 2NO}\) \(\quad K_2\)",
    r"\(\mathrm{3H_2 + \tfrac{3}{2}O_2 \rightarrow 3H_2O}\) \(\quad K_3^3\)",
    r"Adding : \(\mathrm{2NH_3 + \tfrac{5}{2}O_2 \overset{K}{\rightleftharpoons} 2NO + 3H_2O}\)",
    r"\(K = \frac{K_2 K_3^3}{K_1}\)"),
  note="Answer: the printed solution writes the reversed first reaction as 1/K1^2 and ends with K = K2 K3^3 / K1^2; reversing a reaction gives 1/K1, so K = K2 K3^3 / K1, which is option (2) as the key says. The solution is corrected accordingly.")

at(60)

q(156, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct statement regarding electrohile is :"),
  opts("Electrophile is a negatively charged species and can form a bond by acepting a pair of electrons from a nucleophile",
       "Electrophile is a negatively charged species and can form a bond by acepting a pair of electrons from another electrophile",
       "Electrophiles are generally neutral species and can form a bond by accepting a pair of electrons from a nucleophile",
       "Electrophile can be either neutral or positively charged species and can form a bond by accepting a pair of electrons from a nucleophile"),
  ["D"],
  p("Definition of electrophile",
    r"Example of positively charged electrophile is \(\mathrm{NO_2^+}\) (nitronium ion)",
    r"Example of neutral electrophile is \(\mathrm{SO_3}\)."))

q(157, "Thermodynamics",
  p(r"A gas is allowed to expand in a well insulated container against a constant external pressure of 2.5 atm from an initial volume of 2.50 L to a final volume of 4.50 L. The change in internal energy \(\Delta U\) of the gas in joules will be:"),
  opts("1136.25 J", "-500 J", "-505 J", "+505 J"),
  ["C"],
  p(r"q = 0 (well insulated container)",
    r"\(\Delta E = w = -P_{ext}\Delta V\)",
    r"\(= -2.5\,(4.5 - 2.5)\)",
    r"\(= -5\) L atm",
    r"\(= -5 \times 101 = -505\) J"))

at(61)

q(158, "Chemical Bonding and Molecular Structure",
  p("Which of the following pairs of compounds is isoelectronic and isostructural?"),
  opts(r"\(\mathrm{BeCl_2, XeF_2}\)", r"\(\mathrm{TeI_2, XeF_2}\)", r"\(\mathrm{IBr_2^-, XeF_2}\)", r"\(\mathrm{IF_3, XeF_2}\)"),
  ["C"],
  p(r"Both \(\mathrm{IBr_2^-}\) and \(\mathrm{XeF_2}\) are linear and sum of all the valence electrons in both the species is same so they are iso-electronic also."))

q(159, "Chemical Bonding and Molecular Structure",
  p("Which of the incorrect statement?"),
  opts(r"\(\mathrm{FeO_{0.98}}\) has non stoichiometric metal deficiency defect.",
       "Density decreases in case of crystals with Schottky's defect.",
       "NaCl(s) is insulator, silicon is semiconductor, silver is conductor, quartz is piezo electric crystal.",
       "Frenkel defect is favoured in those ionic compounds in which sizes of cation and anions are almost equal."),
  ["A", "D"],
  p(r"(1) \(\mathrm{FeO_{0.98}}\) has a non-stoichiometric metal excess defect (Compare this molecule with FeO)",
    "(4) Frenkel defect is favoured in those ionic compounds if there is a large diffrence between sizes of cation and anions."),
  note="Answer: the official key accepts both (1) and (4).")

q(160, "Alcohols, Phenols and Ethers",
  p("The heating of phenyl-methyl ethers with HI produces."),
  opts("ethyl chlorides", "iodobenzene", "phenol", "benzene"),
  ["C"],
  p(img(160, 61, (180, 1085, 620, 1260), "anisole (phenyl methyl ether) with HI gives phenol and methyl iodide")))

at(62)

q(161, "Coordination Compounds",
  p(r"Correct increasing order for the wavelength of absorption in the visible region for the complexes of \(\mathrm{Co^{3+}}\) is :"),
  opts(r"\(\mathrm{[Co(en)_3]^{3+}, [Co(NH_3)_6]^{3+}, [Co(H_2O)_6]^{3+}}\)",
       r"\(\mathrm{[Co(H_2O)_6]^{3+}, [Co(en)_3]^{3+}, [Co(NH_3)_6]^{3+}}\)",
       r"\(\mathrm{[Co(H_2O)_6]^{3+}, [Co(NH_3)_6]^{3+}, [Co(en)_3]^{3+}}\)",
       r"\(\mathrm{[Co(NH_3)_6]^{3+}, [Co(en)_3]^{3+}, [Co(H_2O)_6]^{3+}}\)"),
  ["A"],
  p(r"Strength of ligands attached with \(\mathrm{Co^{3+}}\) ion is in the order of en > \(\mathrm{NH_3}\) > \(\mathrm{H_2O}\). So order of spliting (value of \(\Delta_0\)) will be in the same order.",
    r"Wave length absorbing light \(\propto \frac{1}{\Delta_0}\)"))

q(162, "Coordination Compounds",
  p(r"Pick out the correct statement with respect to \(\mathrm{[Mn(CN)_6]^{3-}}\) :"),
  opts(r"It is \(sp^3d^2\) hybridised and octahedral",
       r"It is \(sp^3d^2\) hybridised an tetrahedral",
       r"It is \(d^2sp^3\) hybridised and octahedral",
       r"It is \(dsp^2\) hybridised and square planar."),
  ["C"],
  p(r"Oxidation number of Mn in the complex \(\mathrm{[Mn(CN)_6]^{3-}}\) is +3.",
    r"\(\mathrm{Mn^{3+}} = 3d^4\) (\(t_{2g}^4, e_g^0\)) in presence of strong field lingand so complex is \(d^2sp^3\) hybridised"))

q(163, "Hydrocarbons",
  p("With respect to the conformers of ethane, which of the following statements is true?"),
  opts("Bond angle remains same but bond length changes", "Bond angle changes but bond length remains same",
       "Both bond angle and bond length changes", "Both bond angles and bond length remains same"),
  ["D"],
  p("Among the three conformers of ethane (Eclipsed, staggered, gauche) bond angle and bond length remains the same while their energy, stability and dihedral angle are different."))

at(63)

q(164, "Solutions",
  p("Which of the following is dependent on temperature ?"),
  opts("Molality", "Molarity", "Mole fraction", "Weight percentage"),
  ["B"],
  p("Molarity has volume term in its expression and volume is temperature dependent."))

q(165, "Biomolecules",
  p("Which of the following statement is not correct ?"),
  opts("Insulin maintains sugar level in the blood of a human body.",
       "Ovalbumin is a simple food reserve in egg white",
       "Blood proteins thrombin and fibrinogen are involved in blood clotting.",
       "Denaturation makes the proteins more active."),
  ["D"],
  p("Denaturation of protein makes the protein inactive as all the preparation of protein are lost."))

q(166, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The IUPAC name of the compound is",
    img(166, 63, (170, 1088, 420, 1236), "structure with a CHO group on a carbon bearing a methyl group, attached to a C=O carbon which carries a vinyl group CH=CH-CH3 (3-oxo-2-methylhex-4-enal)")),
  opts("3-keto-2-methylhex-4-enal", "5-formylhex-2-en-3-one", "5-methyl-4-oxohex-2-en-5-al", "3-keto-2-methylhex-5-enal"),
  ["A"],
  p(img(166, 64, (170, 443, 720, 558), "the chain numbered from the CHO carbon (1) to the terminal CH3 (6), with the methyl on C2, the ketone on C3 and the double bond between C4 and C5: 3-keto-2-methylhex-4-enal")))

at(64)

q(167, "The d- and f-Block Elements",
  p(r"\(\mathrm{HgCl_2}\) and \(\mathrm{I_2}\) both when dissolved in water containing \(\mathrm{I^-}\) ions the pair of species formed is :"),
  opts(r"\(\mathrm{HgI_2, I_3^-}\)", r"\(\mathrm{HgI_2, I^-}\)", r"\(\mathrm{HgI_4^{2-}, I_3^-}\)", r"\(\mathrm{Hg_2I_2, I^-}\)"),
  ["C"],
  p(r"\(\mathrm{I_2}\) reacts with \(\mathrm{I^-}\) and maintains the following equilibrium.",
    r"\(\mathrm{I_2 + I^- \rightleftharpoons I_3^-}\)",
    r"\(\mathrm{Hg^{2+}}\) gives ppt of \(\mathrm{HgI_2}\) on reaction with \(\mathrm{I^-}\) but \(\mathrm{HgI_2}\) is soluble in solution of \(\mathrm{I^-}\)",
    r"\(\mathrm{Hg^{2+} + 2I^- \rightarrow HgI_2}\)",
    r"\(\mathrm{HgI_2 + 2I^- \rightleftharpoons [HgI_4]^{2-}}\)"))

at(65)

q(168, "The p-Block Elements",
  p(r"It is because of inability of \(ns^2\) electrons of the valence shell to participate in bonding that :"),
  opts(r"\(\mathrm{Sn^{2+}}\) is reducing while \(\mathrm{Pb^{4+}}\) is oxidising",
       r"\(\mathrm{Sn^{2+}}\) is oxidising while \(\mathrm{Pb^{4+}}\) is reducing",
       r"\(\mathrm{Sn^{2+}}\) and \(\mathrm{Pb^{2+}}\) are both oxidising and reducing",
       r"\(\mathrm{Sn^{4+}}\) is reducing while \(\mathrm{Pb^{4+}}\) is oxidising"),
  ["A"],
  p("Order of stability",
    r"\(\mathrm{Sn^{2+} \lt Sn^{4+}}\)",
    r"\(\mathrm{Pb^{2+} > Pb^{4+}}\)",
    r"So \(\mathrm{Sn^{2+}}\) reacts as a reducing agent and \(\mathrm{Pb^{4+}}\) reacts as an oxidising agent."))

q(169, "Chemical Kinetics",
  p(r"Mechanism of a hypothetical reaction \(\mathrm{X_2 + Y_2 \rightarrow 2XY}\) is given below :",
    r"(i) \(\mathrm{X_2 \rightarrow X + X}\) (fast)",
    r"(ii) \(\mathrm{X + Y_2 \rightleftharpoons XY}\) (Slow)",
    r"(iii) \(\mathrm{X + Y \rightarrow XY}\) (fast)",
    "The overall order of the reaction will be"),
  opts("1", "2", "0", "1.5"),
  ["A", "D"],
  p("According to steady state approximation concentration of intermediate remains constant most of the time so rate of reaction with respect to intermediate is taken to be zero",
    r"\(\mathrm{X_2 \xrightarrow{k_1} 2X}\)",
    r"\(\mathrm{X + Y_2 \xrightarrow{k_2} XY + Y}\)",
    r"\(\mathrm{Y + XY \xrightarrow{k_3} X + Y_2}\)",
    r"\(\mathrm{X + Y \xrightarrow{k_4} XY}\)",
    r"\(r = \frac{d[X]}{dt} = (2k_1[X_2] - K_2[X][Y_2] + K_3[XY][Y] + K_4[X][Y]) = 0\) ..... (1)",
    r"\(r = \frac{d[Y]}{dt} = K_2[X][Y_2] - K_3[Y][XY] - K_4[X][Y] = 0\) ..... (2)",
    r"\(K_2[X][Y_2] = K_3[Y][XY] + K_4[X][Y]\) ..... (3)",
    r"on putting the value of equation 3 into equation 1 : \(r = 2K_1[X_2]^1\)",
    "So order of reaction is 1",
    "Solution 2",
    r"(i) \(\mathrm{X_2 \rightleftharpoons X + X}\) (fast)",
    r"(ii) \(\mathrm{X + Y_2 \rightarrow XY}\) (Slow)",
    r"(iii) \(\mathrm{X + Y \rightarrow XY}\) (fast)",
    "This is fact that X + Y<sub>2</sub> cannot be slow. So step (ii) is rate determining step",
    r"\(r = k[X][Y_2]\) ..... (i)",
    r"X can be replaced by fast equilibrium given in step (i) : \(K = \frac{[X]^2}{[X_2]}\), so \([X]^2 = K[X_2]\) and \([X] = \left(K[X_2]\right)^{1/2}\) ..... (ii)",
    r"if value of equation (ii) is placed in equation (i) then \(r = k[Y_2]\left(K[X_2]\right)^{1/2}\)",
    "so order of reaction is 1.5"),
  note="Answer: the official key accepts both (1) and (4) (\"1 or 4\"), as the printed solution gives both.")

at(67)

q(170, "Equilibrium",
  p(r"Concentration of the \(\mathrm{Ag^+}\) ions in a saturated solution of \(\mathrm{Ag_2C_2O_4}\) is \(2.2\times10^{-4}\) mol L<sup>-1</sup>. Solubility product of \(\mathrm{Ag_2C_2O_4}\) is :"),
  opts(r"\(2.42 \times 10^{-8}\)", r"\(2.66 \times 10^{-12}\)", r"\(4.5 \times 10^{-11}\)", r"\(5.3 \times 10^{-12}\)"),
  ["D"],
  p(r"\(\mathrm{Ag_2C_2O_4(s) \rightleftharpoons 2Ag^+ + C_2O_4^{2-}}\)  (concentrations \(2s\) and \(s\))",
    r"\(2s = 2.2 \times 10^{-4}\)",
    r"\(s = 1.1 \times 10^{-4}\)",
    r"\(K_{sp} = 4s^3 = 4(1.1 \times 10^{-4})^3 = 5.3 \times 10^{-12}\)"))

q(171, "The d- and f-Block Elements",
  p(r"Extraction of gold and silver involves leaching with \(\mathrm{CN^-}\) ion. Silver is later recovered by :"),
  opts("liquation", "distillation", "zone refining", "displacement with Zn"),
  ["D"],
  p(r"Gold and silver forms a complex \(\mathrm{[M(CN)_2]^-}\) with \(\mathrm{CN^-}\) in leaching process.",
    "M(Ag or Au) can be displaced from the complex with a more reactive metal like Zn.",
    r"\(\mathrm{Zn + 2[M(CN)_2]^- \rightarrow [Zn(CN)_4]^{2-} + 2M}\)"))

at(68)

q(172, "Hydrocarbons",
  p("Which one is the correct order of acidity ?"),
  opts(r"\(\mathrm{CH_2{=}CH_2 > CH_3{-}CH{=}CH_2 > CH_3{-}C{\equiv}CH > CH{\equiv}CH}\)",
       r"\(\mathrm{CH{\equiv}CH > CH_3{-}C{\equiv}CH > CH_2{=}CH_2 > CH_3{-}CH_3}\)",
       r"\(\mathrm{CH{\equiv}CH > CH_2{=}CH_2 > CH_3{-}C{\equiv}CH > CH_3{-}CH_3}\)",
       r"\(\mathrm{CH_3{-}CH_3 > CH_2{=}CH_2 > CH_3{-}C{\equiv}CH > CH{\equiv}CH}\)"),
  ["B"],
  p(r"Alkynes more acidic than alkenes which are further more acidic than alkanes due to the different electro negativity of sp, \(sp^2\) and \(sp^3\) hybride carbon (order of electro negativity = \(C_{sp} > C_{sp^2} > C_{sp^3}\)) +I effect decreases the acidic strength of alkynes so the overall order of acidic strength will be",
    r"\(\mathrm{CH{\equiv}CH > CH_3{-}C{\equiv}CH > CH_2{=}CH_2 > CH_3{-}CH_3}\)"))

q(173, "Electrochemistry",
  p("Ionic mobility of which of the following alkali metal ions is lowest when aqueous solution of their salts are put under an electric field ?"),
  opts(r"\(\mathrm{Na^+}\)", r"\(\mathrm{K^+}\)", r"\(\mathrm{Rb^+}\)", r"\(\mathrm{Li^+}\)"),
  ["D"],
  p(r"Enthalpy of hydration of \(\mathrm{Li^+}\) is maximum among given species.",
    r"So after hydration size of \(\mathrm{Li^+}\) (aq.) will be maximum and its ionic mobility will be minimum."))

q(174, "Aldehydes, Ketones and Carboxylic Acids",
  p("Consider the reaction",
    img(174, 68, (170, 984, 720, 1145), "X (C2H6O) with Cu at 573 K gives A; A with [Ag(NH3)2]+ and OH- on heating gives a silver mirror; A with OH- on heating gives Y; A with NH2-NH-CO-NH2 gives Z"),
    "Identify A, X, Y and Z"),
  opts("A-Methoxymethane, X-Ethanoic acid, Y-Acetate ion, Z-hydrazine.",
       "A-Methoxymethane, X-Ethanol, Y-Ethanoic acid, Z-Semicarbazide.",
       "A-Ethanal, X-Acetaldehyde, Y-But-2-enal, Z-Semicarbazone.",
       "A-Ethanol, X-Acetaldehyde, Y-Butanone, Z-Hydrazone."),
  ["C"],
  p(img(174, 69, (170, 500, 1050, 775), "ethanol (X) with Cu at 573 K gives ethanal (A); ethanal gives a silver mirror with Tollens' reagent, gives the semicarbazone (Z) with semicarbazide, and gives but-2-enal (Y) by aldol condensation with OH- on heating")))

at(69)

q(175, "The p-Block Elements",
  p("In which pair of ions both the species contain S-S bond"),
  opts(r"\(\mathrm{S_2O_7^{2-}, S_2O_3^{2-}}\)", r"\(\mathrm{S_4O_6^{2-}, S_2O_3^{2-}}\)",
       r"\(\mathrm{S_2O_7^{2-}, S_2O_8^{2-}}\)", r"\(\mathrm{S_4O_6^{2-}, S_2O_7^{2-}}\)"),
  ["B"],
  p(r"\(\mathrm{S_4O_6^{2-}}\) and \(\mathrm{S_2O_3^{2-}}\) have S-S bond, but \(\mathrm{S_2O_7^{2-}}\) and \(\mathrm{S_2O_8^{2-}}\) do not have S-S bond."))

q(176, "Alcohols, Phenols and Ethers",
  p("Which one is the most acidic compound ?"),
  opts(img(176, 69, (170, 1055, 300, 1170), "option 1: 4-methylphenol (p-cresol)"),
       img(176, 69, (385, 1090, 480, 1170), "option 2: phenol"),
       img(176, 69, (600, 1055, 720, 1170), "option 3: 4-nitrophenol"),
       img(176, 69, (745, 1055, 940, 1170), "option 4: 2,4,6-trinitrophenol (picric acid)")),
  ["D"],
  p("Due to the presence of three strong electron withdrawing groups (-M effect) at ortho and para positions, picric acid (2,4,6-trinitro phenol) is more acidic compound."))

at(70)

q(177, "Electrochemistry",
  p(r"In the electrochemical cell : Zn | \(\mathrm{ZnSO_4}\) (0.01 M) || \(\mathrm{CuSO_4}\) (1.0 M) | Cu, the emf of this Daniel cell is \(E_1\). When the concentration of \(\mathrm{ZnSO_4}\) is changed to 1.0 M and that of \(\mathrm{CuSO_4}\) changed to 0.01 M, the emf changes to \(E_2\). From the followings which one is the relationship between \(E_1\) and \(E_2\) ? (Given, \(\frac{2.303\,RT}{F} = 0.059\))"),
  opts(r"\(E_1 = E_2\)", r"\(E_1 \lt E_2\)", r"\(E_1 > E_2\)", r"\(E_2 = 0 \neq E_1\)"),
  ["C"],
  p("Nernst equation for the given cell representation is given as",
    r"\(E = E^\circ - \frac{0.0591}{2}\log\frac{[\mathrm{Zn^{2+}}]}{[\mathrm{Cu^{2+}}]}\)",
    r"Value of EMF will be greater if \([\mathrm{Cu^{2+}}] > [\mathrm{Zn^{2+}}]\)."))

q(178, "Chemical Kinetics",
  p(r"A first order reaction has a specific reaction rate of \(10^{-2}\) sec<sup>-1</sup>. How much time will it take for 20 g of the reaction to reduce to 5 g ?"),
  opts("238.6 sec", "138.6 sec", "346.5 sec", "693.0 sec"),
  ["B"],
  p(r"\(K = 10^{-2} = \frac{0.693}{t_{1/2}}\)",
    r"So, \(t_{1/2} = \frac{0.693}{10^{-2}} = 69.3\) sec.",
    "Two half lives are required for the reduction of 20g of reactant into 5g.",
    "So, time required = 2 x 69.3 = 138.6 sec"))

at(71)

q(179, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The most suitable method of separation of 1:1 mixture of ortho and para-nitrophenols is :"),
  opts("Sublimation", "Chromatography", "Crystallisation", "Steam distillation"),
  ["D"],
  p("Boiling point of ortho nitrophenol is low due to intramolecular H-bond while that of paranitrophenol is high due to intermolecular H-bond. So the mixture of both can be separated by steam distillation which is the technique to separate the components of a mixture on the basic of boiling point."))

q(180, "Chemical Bonding and Molecular Structure",
  p("Which one of the following pairs of species have the same bond order ?"),
  opts(r"\(\mathrm{CO, NO}\)", r"\(\mathrm{O_2, NO^+}\)", r"\(\mathrm{CN^-, CO}\)", r"\(\mathrm{N_2, O_2^-}\)"),
  ["C"],
  p(r"Both \(\mathrm{CN^-}\) and CO have equal number of electrons, So their bond order will be same."))

paper.save()
