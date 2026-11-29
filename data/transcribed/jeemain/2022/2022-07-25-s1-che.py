"""25 Jul 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-25-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Some Basic Concepts of Chemistry",
  p(r"\(\mathrm{SO_2Cl_2}\) on reaction with excess of water results into acidic mixture",
    r"\(\mathrm{SO_2Cl_2 + 2H_2O \rightarrow H_2SO_4 + 2HCl}\)",
    r"16 moles of NaOH is required for the complete neutralisation of the resultant acidic mixture. The number of moles of \(\mathrm{SO_2Cl_2}\) used is :"),
  opts("16", "8", "4", "2"),
  ["C"],
  p(r"\(\mathrm{SO_2Cl_2 + 2H_2O \rightarrow H_2SO_4 + 2HCl}\)",
    r"a mole \(\;\;\) a mole \(\;\;\) 2a mole",
    r"(i) \(\mathrm{H_2SO_4 + 2NaOH \rightarrow Na_2SO_4 + 2H_2O}\): a mole of \(\mathrm{H_2SO_4}\) needs 2a mole of NaOH",
    r"(ii) \(\mathrm{HCl + NaOH \rightarrow NaCl + H_2O}\): 2a mole of HCl needs 2a mole of NaOH",
    r"Total mole of NaOH required = 4a = 16, so a = 4"))

q(2, "Structure of Atom",
  p(r"Which of the following sets of quantum numbers is not allowed ?"),
  opts(r"\(n=3,\ l=2,\ m_l=0,\ s=+\dfrac{1}{2}\)",
       r"\(n=3,\ l=2,\ m_l=-2,\ s=+\dfrac{1}{2}\)",
       r"\(n=3,\ l=3,\ m_l=-3,\ s=-\dfrac{1}{2}\)",
       r"\(n=3,\ l=0,\ m_l=0,\ s=-\dfrac{1}{2}\)"),
  ["C"],
  p(r"The value of \(n\) and \(\ell\) cannot be equal.",
    r"For any value of \(n\), possible values of \(\ell\) are 0 to \(n-1\)."))

at(3)

q(3, "Solutions",
  p(r"The depression in freezing point observed for a formic acid solution of concentration 0.5 mL \(\mathrm{L^{-1}}\) is 0.0405\(^\circ\)C. Density of formic acid is 1.05 g \(\mathrm{mL^{-1}}\). The Van't Hoff factor of the formic acid solution is nearly : (Given for water \(k_f = 1.86\ \mathrm{K\ kg\ mol^{-1}}\))"),
  opts("0.8", "1.1", "1.9", "2.4"),
  ["C"],
  p(r"Let us take 1 litre of solution, so it contains 0.5 mL HCOOH.",
    r"Density = \(\dfrac{\text{Mass}}{\text{Volume}}\)",
    r"Mass of solute = \(d \times V = 1.05 \times 0.5 = 0.525\) gram",
    r"Mass of solution = 1 kg",
    r"Mass of solvent = \(1000 - 0.525 = 999.475\) gram",
    r"\(\Delta T_f = i\,k_f\, m\)",
    r"\(0.0405 = i \times 1.86 \left[\dfrac{0.525 \times 1000}{46 \times 999.475}\right]\)",
    r"\(0.0405 = i \times 0.02124\)",
    r"\(i = 1.9\)"))

q(4, "Equilibrium",
  p(r"20 mL of 0.1 M \(\mathrm{NH_4OH}\) is mixed with 40 mL of 0.05 M HCl. The pH of the mixture is nearest to :",
    r"(Given : \(K_b(\mathrm{NH_4OH}) = 1 \times 10^{-5}\), \(\log 2 = 0.30\), \(\log 3 = 0.48\), \(\log 5 = 0.69\), \(\log 7 = 0.84\), \(\log 11 = 1.04\))"),
  opts("3.2", "4.2", "5.2", "6.2"),
  ["C"],
  p(r"\(\mathrm{HCl + NH_4OH \rightarrow NH_4Cl + H_2O}\)",
    r"Millimoles: HCl 2, \(\mathrm{NH_4OH}\) 2; after reaction both 0, and \(\mathrm{NH_4Cl}\) 2 millimoles.",
    r"\([\mathrm{NH_4Cl}] = \dfrac{2}{60} = \dfrac{1}{30}\) M",
    r"\(\mathrm{pH} = 7 - \dfrac{1}{2}\mathrm{p}K_b - \dfrac{1}{2}\log C\)",
    r"\(= 7 - \dfrac{5}{2} - \dfrac{1}{2}\log\left(\dfrac{1}{30}\right)\)",
    r"\(= 7 - 2.5 + \dfrac{1}{2}\log 30\)",
    r"\(= 7 - 2.5 + \dfrac{1}{2}[1 + 0.48]\)",
    r"\(= 7 - 2.5 + 0.74 = 5.24\)"))

at(4)

q(5, "Surface Chemistry",
  p(r"Match List - I with List - II",
    r"<strong>List - I</strong>",
    r"(A) \(\mathrm{N_2(g) + 3H_2(g) \rightarrow 2NH_3(g)}\)",
    r"(B) \(\mathrm{CO(g) + 3H_2(g) \rightarrow CH_4(g) + H_2O(g)}\)",
    r"(C) \(\mathrm{CO(g) + H_2(g) \rightarrow HCHO(g)}\)",
    r"(D) \(\mathrm{CO(g) + 2H_2(g) \rightarrow CH_3OH(g)}\)",
    r"<strong>List - II</strong>",
    r"(I) Cu",
    r"(II) \(\mathrm{Cu/ZnO{-}Cr_2O_3}\)",
    r"(III) \(\mathrm{Fe_xO_y + K_2O + Al_2O_3}\)",
    r"(IV) Ni",
    r"Choose the correct answer from the options given below :"),
  opts("(A) - (II), (B) - (IV), (C) - (I), (D) - (III)",
       "(A) - (II), (B) - (I), (C) - (IV), (D) - (III)",
       "(A) - (III), (B) - (IV), (C) - (I), (D) - (II)",
       "(A) - (III), (B) - (I), (C) - (IV), (D) - (II)"),
  ["C"],
  p(r"(A) Combination between dinitrogen and dihydrogen to form ammonia in the presence of finely divided iron in Haber's process. \(\mathrm{N_2(g) + 3H_2(g) \xrightarrow{Fe(s)} 2NH_3(g)}\)",
    r"(B) The selectivity of a catalyst is its ability to direct a reaction to yield a particular product. For example, starting with \(\mathrm{H_2}\) and CO, and using different catalysts, we get different products:",
    r"\(\mathrm{CO(g) + 3H_2(g) \xrightarrow{Ni} CH_4(g) + H_2O(g)}\)",
    r"(C) \(\mathrm{CO(g) + H_2(g) \xrightarrow{Cu} HCHO(g)}\)",
    r"(D) \(\mathrm{CO(g) + 2H_2(g) \xrightarrow{Cu/ZnO{-}Cr_2O_3} CH_3OH(g)}\)"))

at(5)

q(6, "Classification of Elements and Periodicity in Properties",
  p(r"The IUPAC nomenclature of an element with electronic configuration \(\mathrm{[Rn]\,5f^{14}6d^{1}7s^{2}}\) is :"),
  opts("Unnilbium", "Unnilunium", "Unnilquadium", "Unniltrium"),
  ["D"],
  p("IUPAC nomenclature of the element with atomic number 103.", "Unniltrium"))

q(7, "General Principles and Processes of Isolation of Elements",
  p(r"The compound(s) that is(are) removed as slag during the extraction of copper is :",
    r"(A) CaO", r"(B) FeO", r"(C) \(\mathrm{Al_2O_3}\)", r"(D) ZnO", r"(E) NiO",
    r"Choose the correct answer from the options given below :"),
  opts("(C), (D) only", "(A), (B), (E) only", "(A), (B) only", "(B) only"),
  ["D"],
  p(r"During extraction of Cu the following slag formation reaction takes place.",
    r"\(\mathrm{FeO + SiO_2 \rightarrow FeSiO_3}\) (\(\mathrm{SiO_2}\) is the flux and \(\mathrm{FeSiO_3}\) is the slag)"))

q(8, "Hydrogen",
  p(r"The reaction of \(\mathrm{H_2O_2}\) with potassium permanganate in acidic medium leads to the formation of mainly :"),
  opts(r"\(\mathrm{Mn^{2+}}\)", r"\(\mathrm{Mn^{4+}}\)", r"\(\mathrm{Mn^{3+}}\)", r"\(\mathrm{Mn^{6+}}\)"),
  ["A"],
  p(r"\(\mathrm{2MnO_4^- + 6H^+ + 5H_2O_2 \rightarrow 2Mn^{2+} + 8H_2O + 5O_2}\)"))

at(6)

q(9, "The s-Block Elements",
  p(r"Choose the correct order of density of the alkali metals :"),
  opts(r"Li \(\lt\) K \(\lt\) Na \(\lt\) Rb \(\lt\) Cs", r"Li \(\lt\) Na \(\lt\) K \(\lt\) Rb \(\lt\) Cs", r"Cs \(\lt\) Rb \(\lt\) K \(\lt\) Na \(\lt\) Li", r"Li \(\lt\) Na \(\lt\) K \(\lt\) Cs \(\lt\) Rb"),
  ["A"],
  p(r"Density / \(\mathrm{g\ cm^{-3}}\): Li 0.53, Na 0.97, K 0.86, Rb 1.53, Cs 1.90",
    r"Correct density order is : Li \(\lt\) K \(\lt\) Na \(\lt\) Rb \(\lt\) Cs"))

q(10, "The p-Block Elements",
  p(r"The geometry around boron in the product 'B' formed from the following reaction is",
    r"\(\mathrm{BF_3 + NaH \xrightarrow{450\ K} A + NaF}\)",
    r"\(\mathrm{A + NMe_3 \rightarrow B}\)"),
  opts("trigonal planar", "tetrahedral", "pyramidal", "square planar"),
  ["B"],
  p(r"\(\mathrm{2BF_3 + 6NaH \xrightarrow{450\ K} B_2H_6 + 6NaF}\)",
    r"\(\mathrm{B_2H_6 + 2\,NMe_3 \rightarrow 2BH_3{\cdot}NMe_3}\)"))

q(11, "The p-Block Elements",
  p(r"The interhalogen compound formed from the reaction of bromine with excess of fluorine is a :"),
  opts("hypohalite", "halate", "perhalate", "halite"),
  ["B"],
  p(r"\(\mathrm{Br_2 + 5F_2\ (excess) \rightarrow 2BrF_5}\)",
    r"\(\mathrm{\overset{+5}{Br}F_5 + 3H_2O \rightarrow HBrO_3 + 5HF}\)",
    "Bromic acid"))

at(7)

q(12, "Environmental Chemistry",
  p(r"The photochemical smog does not generally contain :"),
  opts("NO", r"\(\mathrm{NO_2}\)", r"\(\mathrm{SO_2}\)", "HCHO"),
  ["C"],
  p(r"Like \(\mathrm{NO_2}\), \(\mathrm{O_3}\) is a toxic gas and both \(\mathrm{NO_2}\) and \(\mathrm{O_3}\) are strong oxidising agents: they can react with the unburnt hydrocarbons in the polluted air to produce compounds like formaldehyde, acrolein and peroxyacetyl nitrate (PAN).",
    r"\(\mathrm{3CH_4 + 2O_3 \longrightarrow 3CH_2{=}O + 3H_2O}\)",
    r"\(\mathrm{CH_2{=}CHCH{=}O}\) (acrolein)",
    r"\(\mathrm{CH_3COONO_2}\) (peroxyacetyl nitrate, PAN)",
    r"<strong>Classical Smog :</strong> It is also known as <strong>sulphurous smog</strong> or <strong>London smog</strong> (as first occurred in London). It occurs in cool and humid climate. It is a mixture of smoke, fog and sulphur dioxide. Chemically because of the presence of \(\mathrm{SO_2}\) and carbon (soot) particles it is a reducing mixture and so it is also called as reducing smog."))

q(13, "Hydrocarbons",
  p(r"A compound 'A' on reaction with 'X' and 'Y' produces the same major product but different by product 'a' and 'b'. Oxidation of 'a' gives a substance produced by ants.",
    img(13, 7, (195, 835, 840, 1050), "compound A, 2,4,4-trimethylpent-1-ene, drawn as H2C=C(CH3)-CH2-C(CH3)2-CH3, reacts with X to give a plus the ketone O=C(CH3)-CH2-C(CH3)3, and with Y to give b plus the same ketone", level=215),
    r"'X' and 'Y' respectively are"),
  opts(r"\(\mathrm{KMnO_4/H^+}\) and dil. \(\mathrm{KMnO_4}\), 273 K",
       r"\(\mathrm{KMnO_4}\)(dilute), 273 K and \(\mathrm{KMnO_4/H^+}\)",
       r"\(\mathrm{KMnO_4/H^+}\) and \(\mathrm{O_3}\), \(\mathrm{H_2O/Zn}\)",
       r"\(\mathrm{O_3}\), \(\mathrm{H_2O/Zn}\) and \(\mathrm{KMnO_4/H^+}\)"),
  ["D"],
  None)

at(8)

q(14, "Haloalkanes and Haloarenes",
  p("Most stable product of the following reaction is :",
    img(14, 8, (180, 160, 800, 350), "a skeletal secondary alcohol with OH on a wedge bond at the top, treated with (i) p-toluenesulfonyl chloride (H3C-C6H4-SO2Cl), pyridine and (ii) NaCN, DMF", level=215)),
  opts(img(14, 8, (195, 360, 340, 540), "option A: the same skeleton with CN on a wedge bond", level=215),
       img(14, 8, (410, 360, 560, 540), "option B: the skeleton with CN on a wedge bond and the ethyl group on a hashed bond", level=215),
       img(14, 8, (620, 375, 760, 540), "option C: the skeleton with CN on a wedge bond and the ethyl group on a wedge bond", level=215),
       img(14, 8, (840, 365, 975, 540), "option D: the skeleton with CN on a hashed bond and the ethyl group on a hashed bond", level=215)),
  ["B"],
  None)

q(15, "Aldehydes, Ketones and Carboxylic Acids",
  p("Which one of the following reactions does <strong>not</strong> represent correct combination of substrate and product under the given conditions ?"),
  opts(img(15, 8, (200, 648, 790, 792), "p-methylbenzoyl chloride with H2/Pd-BaSO4 gives p-methylbenzaldehyde", level=215),
       img(15, 8, (200, 795, 790, 935), "p-methylbenzonitrile with (i) DIBAL-H, (ii) H2O gives p-methylbenzaldehyde", level=215),
       img(15, 8, (200, 935, 800, 1078), "ethyl p-methylbenzoate with (i) AlH(iso-Bu)2, (ii) H2O gives p-methylbenzaldehyde", level=215),
       img(15, 8, (200, 1080, 790, 1218), "p-methylbenzyl alcohol with (i) Na2Cr2O7, (ii) H2SO4, H2O gives p-methylbenzaldehyde", level=215)),
  ["D"],
  None)

at(9)

q(16, "Amines",
  p(r"An organic compound 'A' on reaction with \(\mathrm{NH_3}\) followed by heating gives compound B. Which on further strong heating gives compound C (\(\mathrm{C_8H_5NO_2}\)). Compound C on sequential reaction with ethanolic KOH, alkyl chloride and hydrolysis with alkali gives a primary amine. The compound A is :"),
  opts(img(16, 9, (200, 250, 400, 375), "option A: benzene-1,2-dicarbaldehyde, a benzene ring with two adjacent CHO groups", level=215),
       img(16, 9, (630, 250, 830, 375), "option B: 2-formylbenzoic acid, a benzene ring with adjacent CHO and COOH groups", level=215),
       img(16, 9, (200, 400, 410, 525), "option C: phthalic acid, a benzene ring with two adjacent COOH groups", level=215),
       img(16, 9, (630, 395, 830, 525), "option D: salicylaldehyde, a benzene ring with adjacent CHO and OH groups", level=215)),
  ["C"],
  p(img(16, 9, (170, 565, 930, 670), "Gabriel phthalimide synthesis: phthalimide with KOH gives potassium phthalimide, which with R-X gives N-alkylphthalimide; NaOH(aq) hydrolysis then gives disodium phthalate (benzene with two COONa groups)", level=215),
    img(16, 9, (930, 565, 1060, 690), "the other product of the hydrolysis, R-NH2, labelled aliphatic primary amine", level=215)))

q(17, "Polymers",
  p("Melamine polymer is formed by the condensation of :"),
  opts(img(17, 9, (200, 750, 600, 945), "option A: melamine (2,4,6-triamino-1,3,5-triazine, a six-membered ring of alternating C and N with three NH2 groups) plus HCHO", level=215),
       img(17, 9, (630, 750, 1010, 935), "option B: 2,4,6-triaminopyrimidine (a ring with two N atoms and three NH2 groups) plus HCHO", level=215),
       img(17, 9, (200, 950, 600, 1142), "option C: 1,3,5-triaminobenzene plus HCHO", level=215),
       img(17, 9, (630, 950, 1010, 1130), "option D: 2,4-diaminopyridine plus HCHO", level=215)),
  ["A"],
  p("Melamine formaldehyde resin :",
    img(17, 10, (170, 160, 1070, 320), "melamine reacts with formaldehyde (H-CHO) to give N-hydroxymethylmelamine (NH-CH2-OH on the triazine ring); polymerisation on heating gives the melamine formaldehyde polymer (Melmac), triazine rings linked through NH-CH2 units", level=215),
    "Melamine formaldehyde resin is used in the manufacture of unbreakable crockery."))

at(10)

q(18, "Biomolecules",
  p("During the denaturation of proteins, which of these structures will remain intact ?"),
  opts("Primary", "Secondary", "Tertiary", "Quaternary"),
  ["A"],
  p("<strong>Denaturation of proteins :</strong>",
    "When protein in native form is subjected to a physical change like temperature or pH, the H-bonds are disturbed. As a result globules get unfold and helices get uncoiled therefore proteins loses its activity. During denaturation 2° and 3° structures get destroyed but 1° structure remain the same.",
    "Ex: Coagulation of egg while on boiling and curdling of milk caused by bacteria present in milk.",
    img(18, 10, (175, 775, 830, 1070), "diagrammatic representation of four levels of protein structure: primary (a straight chain), secondary (a coiled helix), tertiary (a folded helix) and quaternary (two subunits of two types in quaternary structure)", level=215)))

q(19, "Chemistry in Everyday Life",
  p("Drugs used to bind to receptors, inhibiting its natural function and blocking a message are called :"),
  opts("Agonists", "Antagonists", "Allosterists", "Anti histaminists"),
  ["B"],
  None)

at(11)

q(20, "Alcohols, Phenols and Ethers",
  p("Given below are two statements :",
    r"<strong>Statement I :</strong> On heating with \(\mathrm{KHSO_4}\), glycerol is dehydrated and acrolein is formed.",
    r"<strong>Statement II :</strong> Acrolein has fruity odour and can be used to test glycerol's presence.",
    "Choose the <strong>correct</strong> option."),
  opts(r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct.",
       r"Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect.",
       r"<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect.",
       r"<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct."),
  ["B"],
  None)

q(21, "Chemical Bonding and Molecular Structure",
  p(r"Among the following species",
    r"\(\mathrm{N_2,\ N_2^+,\ N_2^-,\ N_2^{2-},\ O_2,\ O_2^+,\ O_2^-,\ O_2^{2-}}\)",
    r"the number of species showing diamagnesim is ____________."),
  [], {"value": 2, "tolerance": 0},
  p(img(21, 11, (170, 660, 870, 1062), "table of species N2, N2-, N2+, N2 2-, O2, O2+, O2-, O2 2- with bond orders 3, 2.5, 2.5, 2, 2, 2.5, 1.5, 1 and numbers of unpaired electrons 0, 1, 1, 2, 2, 1, 1, 0, followed by the molecular orbital configuration of each species", level=215),
    r"Only \(\mathrm{N_2}\) and \(\mathrm{O_2^{2-}}\) have no unpaired electrons, so 2 species are diamagnetic."))

q(22, "Thermodynamics",
  p(r"The enthalpy of combustion of propane, graphite and dihydrogen at 298 K are \(-2220.0\ \mathrm{kJ\ mol^{-1}}\), \(-393.5\ \mathrm{kJ\ mol^{-1}}\) and \(-285.8\ \mathrm{kJ\ mol^{-1}}\) respectively. The magnitude of enthalpy of formation of propane (\(\mathrm{C_3H_8}\)) is ____________ \(\mathrm{kJ\ mol^{-1}}\). (Nearest integer)"),
  [], {"value": 104, "tolerance": 0},
  p(r"\(\mathrm{3C\,(graphite) + 4H_2(g) \rightarrow C_3H_8(g)}\)",
    r"\(\Delta H_r^0 = 3\Delta H_c^0(\mathrm{C,\ graphite}) + 4\Delta H_c^0(\mathrm{H_2,g}) - \Delta H_c^0(\mathrm{C_3H_8,g})\)",
    r"\(= 3(-393.5) + 4(-285.8) - (-2220)\)",
    r"\(= -1180.5 - 1143.2 + 2220\)",
    r"\(= -2323.7 + 2220\)",
    r"\(= -103.7\ \mathrm{kJ/mol} \approx 104\ \mathrm{kJ/mol}\)"))

at(12)

q(23, "States of Matter",
  p(r"The pressure of a moist gas at 27\(^\circ\)C is 4 atm. The volume of the container is doubled at the same temperature. The new pressure of the moist gas is ____________ \(\times 10^{-1}\) atm. (Nearest integer)",
    r"(Given : The vapour pressure of water at 27\(^\circ\)C is 0.4 atm.)"),
  [], {"value": 22, "tolerance": 0},
  p(r"Pressure of moist gas = 4 atm",
    r"Vapour pressure of \(\mathrm{H_2O}\) = 0.4 atm",
    r"Pressure of gas = 3.6 atm",
    r"On doubling volume only the pressure of the gas will change, so \(P_1V_1 = P_2V_2\)",
    r"\((3.6)V = (P_2)(2V)\), so \(P_2 = 1.8\) atm",
    r"But the vapour pressure remains the same, so \(P_{Total} = P_{gas} + (VP)_{\mathrm{H_2O}} = 1.8 + 0.4 = 2.2\) atm \(= 22 \times 10^{-1}\) atm"),
  note="The solution prints \"= 22 atm\" before \"= 22 × 10⁻¹\"; the total pressure is 2.2 atm, so that is a typo and the answer 22 is correct.")

q(24, "Electrochemistry",
  p(r"The cell potential for \(\mathrm{Zn|Zn^{2+}(aq)||Sn^{x+}|Sn}\) is 0.801 V at 298 K. The reaction quotient for the above reaction is \(10^{-2}\). The number of electrons involved in the given electrochemical cell reaction is ____________.",
    r"(Given : \(E^o_{\mathrm{Zn^{2+}|Zn}} = -0.763\) V, \(E^o_{\mathrm{Sn^{x+}|Sn}} = +0.008\) V and \(\dfrac{2.303RT}{F} = 0.06\) V)"),
  [], {"value": 4, "tolerance": 0},
  p(r"Anode : \(\mathrm{[Zn(s) \rightarrow Zn^{2+}(aq) + 2e^-]} \times x\)",
    r"Cathode : \(\mathrm{[Sn^{x+} + xe^- \rightarrow Sn(s)]} \times 2\)",
    r"\(\mathrm{x\,Zn(s) + 2Sn^{x+} \xrightarrow{2x} x\,Zn^{2+}(aq) + Sn(s)}\)",
    r"\(E^o_{cell} = 0.008 - (-0.763) = 0.771\) V",
    r"\(E_{cell} = E^o_{cell} - \dfrac{0.06}{2x}\log\dfrac{[\mathrm{Zn^{2+}}]^x}{[\mathrm{Sn^{x+}}]^2}\)",
    r"\(0.801 = 0.771 - \dfrac{0.06}{2x}\log 10^{-2}\)",
    r"\(0.03 = +\dfrac{0.06}{x}\)",
    r"\(x = 2\)",
    r"Total number of electrons involved = \(2x = 4\)"))

at(13)

q(25, "Chemical Kinetics",
  p(r"The half life for the decomposition of gaseous compound A is 240 s when the gaseous pressure was 500 Torr initially. When the pressure was 250 Torr, the half life was found to be 4.0 min. The order of the reaction is ____________. (Nearest integer)"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\dfrac{(T_{1/2})_I}{(T_{1/2})_{II}} = \left(\dfrac{P_1}{P_2}\right)^{1-n}\)",
    r"\(\Rightarrow \left(\dfrac{240}{4 \times 60}\right) = \left(\dfrac{500}{250}\right)^{1-n}\)",
    r"\(\Rightarrow 1 = (2)^{1-n}\)",
    r"\(\Rightarrow (2)^0 = (2)^{1-n}\)",
    r"\(n = 1\)"))

q(26, "Coordination Compounds",
  p(r"Consider the following metal complexes :",
    r"\(\mathrm{[Co(NH_3)_6]^{3+}}\)",
    r"\(\mathrm{[CoCl(NH_3)_5]^{2+}}\)",
    r"\(\mathrm{[Co(CN)_6]^{3-}}\)",
    r"\(\mathrm{[Co(NH_3)_5(H_2O)]^{3+}}\)",
    r"The spin-only magnetic moment value of the complex that absorbs light with shortest wavelength is ____________ B.M. (Nearest integer)"),
  [], {"value": 0, "tolerance": 0},
  p(r"As the complex absorbs light of minimum wavelength, it has maximum splitting.",
    r"Order of splitting of complex : \(\mathrm{[CoCl(NH_3)_5]^{2+} \lt [Co(NH_3)_5(H_2O)]^{3+} \lt [Co(NH_3)_6]^{3+} \lt [Co(CN)_6]^{3-}}\)",
    r"So the complex is \(\mathrm{[Co(CN)_6]^{3-}}\).",
    r"\(\mathrm{{}_{27}Co^{3+} = 3d^6 4s^0 \Rightarrow t_{2g}^{2,2,2},\ e_g^{0,0}}\)",
    r"Number of unpaired electrons = 0, so \(\mu = 0\)"))

q(27, "The d- and f-Block Elements",
  p(r"Among \(\mathrm{Co^{3+}}\), \(\mathrm{Ti^{2+}}\), \(\mathrm{V^{2+}}\) and \(\mathrm{Cr^{2+}}\) ions, one if used as a reagent cannot liberate \(\mathrm{H_2}\) from dilute mineral acid solution, its spin-only magnetic moment in gaseous state is ____________ B.M. (Nearest integer)"),
  [], {"value": 5, "tolerance": 0},
  None)

q(28, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"While estimating the nitrogen present in an organic compound by Kjeldahl's method, the ammonia evolved from 0.25 g of the compound neutralized 2.5 mL of 2 M \(\mathrm{H_2SO_4}\). The percentage of nitrogen present in organic compound is ____________."),
  [], {"value": 56, "tolerance": 0},
  p(r"Organic compound \(\rightarrow \mathrm{NH_3}\) (0.25 gram)",
    r"\(\mathrm{2NH_3 + H_2SO_4 \rightarrow (NH_4)_2SO_4}\)",
    r"Milli eq. of \(\mathrm{NH_3}\) = Milli eq. of \(\mathrm{H_2SO_4}\)",
    r"\(1 \times n_{\mathrm{NH_3}} = 2 \times 2 \times 2.5\)",
    r"\(n_{\mathrm{NH_3}} = n_N = 10\) millimole",
    r"\(W_N = 10 \times 14 \times 10^{-3} = 0.14\) gram",
    r"% of nitrogen in compound = \(\dfrac{0.14}{0.25} \times 100 = 56\)"))

at(14)

q(29, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The number of \(\mathrm{sp^3}\) hybridised carbons in an acyclic neutral compound with molecular formula \(\mathrm{C_4H_5N}\) is ____________."),
  [], {"value": 1, "tolerance": 0},
  None)

q(30, "Aldehydes, Ketones and Carboxylic Acids",
  p("In the given reaction",
    img(30, 14, (195, 715, 700, 925), "a cyclopentane ring whose top carbon carries CH3 and CO-OEt (ethyl ester) and whose neighbouring carbon carries CH2-CO-CH3; treated with ethoxide (EtO-) to give A", level=215),
    r"(Where Et is \(-\mathrm{C_2H_5}\))",
    "The number of chiral carbon/s in product <strong>A</strong> is ____________."),
  [], {"value": 2, "tolerance": 0},
  None)

paper.save()
