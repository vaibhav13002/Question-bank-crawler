"""7 Jan 2020 Shift 1, Chemistry (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-07-s1-che")
q, img, at = paper.q, paper.img, paper.at

GOC = "Organic Chemistry: Some Basic Principles and Techniques"

at(15)

q(1, "Amines",
  p(r"The increasing order of \(\mathrm{pK_b}\) for the following compounds will be",
    img(1, 15, (180, 435, 780, 555),
        "Three compounds: (A) NH2-CH=NH; (B) a bicyclic compound of two fused six-membered rings sharing a central carbon, with ring nitrogens N and N and a double bond C=N, and an NH on the right; (C) CH3NHCH3")),
  opts(r"(B) \(\lt\) (C) \(\lt\) (A)", r"(C) \(\lt\) (A) \(\lt\) (B)", r"(B) \(\lt\) (A) \(\lt\) (C)", r"(A) \(\lt\) (B) \(\lt\) (C)"),
  ["C"],
  p(r"\(\mathrm{pK_b \propto \dfrac{1}{K_b} \propto \dfrac{1}{\text{Basic strength}}}\)", r"Basic strength: (B) &gt; (A) &gt; (C) (cyclic amidine &gt; amidine &gt; secondary amine), so increasing \(\mathrm{pK_b}\): (B) \(\lt\) (A) \(\lt\) (C)"),
  key="Verified on review (printed key: option 2)",
  note="The printed key is option 2, but its own working gives basic strength (B) > (A) > (C): amidines are stronger bases than amines because the protonated form is resonance-stabilised, and the alkylated cyclic amidine (B) is strongest. Increasing pKb is then (B) < (A) < (C), option 3.")

q(2, "Coordination Compounds",
  p(r"The IUPAC name of the complex \(\mathrm{[Pt(NH_3)_2Cl(NH_2CH_3)]Cl}\) is :"),
  opts("Bisammine(methanamine)chloridoplatinum(II)chloride", "Diammine(methanamine)chloridoplatinum(II)chloride",
       "Diamminechlorido(methanamine)platinum(II)chloride", "Diamminechlorido(aminomethane)platinum(II)chloride"),
  ["C"],
  p(r"\(\mathrm{[Pt(NH_3)_2Cl(NH_2CH_3)]Cl}\)", r"\(x + 0 - 1 + 0 = +1\)", r"\(x = +2 \rightarrow \mathrm{Pt^{+2}}\)",
    "Diamminechlorido(methanamine)platinum(II)chloride"))

q(3, "Electrochemistry",
  p(r"Given that the standard potentials (\(\mathrm{E^o}\)) of \(\mathrm{Cu^{2+}/Cu}\) and \(\mathrm{Cu^+/Cu}\) are 0.34 V and 0.522 V respectively, the \(\mathrm{E^o}\) of \(\mathrm{Cu^{2+}/Cu^+}\) is -"),
  opts("+ 0.158 V", "0.182 V", r"\(-\) 0.158 V", r"\(-\) 0.182 V"),
  ["A"],
  p(r"\(\mathrm{Cu^{+2}} \xrightarrow{E_1^0} \mathrm{Cu^{\oplus}} \xrightarrow{0.522\,V} \mathrm{Cu}\), and \(\mathrm{Cu^{+2}} \rightarrow \mathrm{Cu}\) directly is 0.34 V (with 2 e\(^-\))",
    r"\(2 \times 0.34 = E_1^0 + 1 \times 0.522\)", r"\(E_1^0 = 0.68 - 0.522\)", r"\(E_1^0 = 0.158\)"))

at(16)

q(4, "Haloalkanes and Haloarenes",
  p("Consider the following reactions :",
    r"(a) \(\mathrm{(CH_3)_3CCH(OH)CH_3} \xrightarrow{\text{cons. } H_2SO_4}\)",
    r"(b) \(\mathrm{(CH_3)_2CHCH(Br)CH_3} \xrightarrow{\text{cons. } KOH}\)",
    r"(c) \(\mathrm{(CH_3)_2CHCH(Br)CH_3} \xrightarrow{(CH_3)_3O^{\ominus}K^{\oplus}}\)",
    r"(d) \(\mathrm{(CH_3)_2C(OH)-CH_2-CHO} \xrightarrow{\Delta}\)",
    "Which of these reactions(s) will not produce Saytzeff product ?"),
  opts("(d) only", "(c) only", "(b) and (d)", "(a), (c) and (d)"),
  ["B"],
  p("Bulky base always prefer Hoffmann product"))

q(5, "Amines",
  p("Consider the following reaction :",
    img(5, 16, (185, 515, 740, 585),
        "N,N-dimethylaniline plus the sodium salt of benzenediazonium sulfonate (sodium sulfonate on a benzene ring, with N2+ Cl-) reacting with OH- to give product X"),
    "The product 'X' is used"),
  opts("as food grade colourant", "in laboratory test for phenols", "in protein estimation as an alternative to ninhydrin",
       "in acid base titration as an indicator"),
  ["D"],
  p(img(5, 16, (185, 775, 900, 1105),
        "N,N-dimethylaniline couples with 4-sulfobenzenediazonium to give the azo dye methyl orange: a dimethylaminophenyl ring joined through N=N to a benzene ring bearing SO3- Na+. Caption: Methyl orange is used as an indicator")))

q(6, "Some Basic Concepts of Chemistry",
  p("Amongst the following statements, that which was not proposed by Dalton was -"),
  opts("All the atoms of a given element have identical properties including identical mass. Atoms of different elements differ in mass",
       "When gases combine or reproduced in a chemical reaction they do so in a simple ratio by volume provided all gases are at the same T &amp; P",
       "Matter consists of indivisible atoms",
       "Chemical reactions involve reorganization of atoms. These are neither created nor destroyed in a chemical reaction."),
  ["B"],
  p("Theory based"))

at(17)

q(7, "Solutions",
  p(r"At 35\(^\circ\)C, the vapour pressure of \(\mathrm{CS_2}\) is 512 mm Hg and that of acetone is 344 mm Hg. A solution of \(\mathrm{CS_2}\) in acetone has a total vapour pressure of 600 mm Hg. The false statement amongst the following is :"),
  opts(r"A mixture of 100 mL \(\mathrm{CS_2}\) and 100 mL acetone has a volume \(\lt\) 200 mL",
       "Raoult's law is not obeyed by this system",
       r"\(\mathrm{CS_2}\) and acetone are less attracted to each other than to themselves",
       r"Heat must be absorbed in order to produce the solution at 35\(^\circ\)C"),
  ["A"],
  p("The above mixture will show positive deviation from Raoult's law"))

q(8, "General Principles and Processes of Isolation of Elements",
  p("The purest form of commercial iron is :"),
  opts("Cast iron", "Scrap iron and pig iron", "Pig iron", "Wrought iron"),
  ["D"],
  p("Theory based"))

q(9, "Classification of Elements and Periodicity in Properties",
  p("The electron gain enthalpy (in kJ/mol) of fluorine, chlorine, bromine and iodine, respectively, are :"),
  opts(r"\(-\) 333, \(-\) 349, \(-\) 325 and \(-\) 296", r"\(-\) 296, \(-\) 325, \(-\) 333 and \(-\) 349",
       r"\(-\) 333, \(-\) 325, \(-\) 349 and \(-\) 296", r"\(-\) 349, \(-\) 333, \(-\) 325 and \(-\) 296"),
  ["A"],
  p("Electron gain enthalpy increases with electro negativity chlorine has higher electron gain enthalpy than fluorine (exception)"))

q(10, "Hydrogen",
  p("In comparison to the zeolite process for the removal of permanent hardness, the synthetic resins method is :"),
  opts("More efficient as it can exchange only cations", "Less efficient as the resins cannot be regenerated",
       "More efficient as it can exchange both cations as well as anions", "Less efficient as it exchanges only anions."),
  ["C"],
  p("Synthetic ion exchange resins (cation exchange and anion exchange resins) remove both cations and anions, giving deionised water, whereas zeolite exchanges only cations; so the resin method is more efficient."),
  key="Verified on review (printed key: option 1)",
  note="The printed key is option 1, but synthetic resins exchange both cations (Ca2+, Mg2+) and anions (Cl-, SO4^2-), which makes the method more efficient than zeolite (cations only), option 3.")

q(11, "Alcohols, Phenols and Ethers",
  p("1-Methyl ethylene oxide when treated with an excess of HBr produces :"),
  opts(img(11, 17, (185, 970, 345, 1048), "Skeleton of a three-carbon chain with Br on the first carbon and, on the middle carbon, Br and a CH3 group"),
       img(11, 17, (400, 970, 580, 1030), "Skeleton of an alkene with Br on one carbon and a CH3 group at the other end, a double bond between the two middle carbons"),
       img(11, 17, (615, 970, 765, 1035), "Skeleton of a propane-like chain with a carbon carrying two Br atoms (gem-dibromide) at the end of a line"),
       img(11, 17, (830, 970, 965, 1035), "Skeleton with a double bond, one carbon carrying Br and the next carrying CH3 and Br")),
  ["A"],
  p(r"\(\mathrm{CH_3-CH-CH_2}\) (epoxide) \(\xrightarrow[\text{Excess}]{HBr}\) \(\mathrm{CH_3-CH-CH_2}\) with \(\mathrm{OH^+}\) on the oxygen (acidic medium)",
    r"\(\xrightarrow{Br^{\ominus}}\) \(\mathrm{CH_3-CH(Br)-CH_2OH}\) (Br adds at the more substituted carbon)",
    r"\(\xrightarrow{HBr}\) \(\mathrm{CH_3-CH(Br)-CH_2Br}\)"),
  )

at(18)

q(12, "Hydrocarbons",
  p("What is the product of following reactions ?",
    r"Hex-3-ynal \(\xrightarrow[\text{(iii) Mg/ether (iv) } CO_2/H_3O^+]{\text{(i) } NaBH_4 \text{ (ii) } PBr_3}\)"),
  opts(img(12, 18, (185, 248, 430, 286), "option 1: CH3CH2CH=CHCH2COOH, hex-3-enoic acid, drawn as a zigzag chain with a C=C double bond"),
       img(12, 18, (185, 290, 430, 330), "option 2: CH3CH2C≡CCH2CH2COOH, hept-4-ynoic acid, drawn as a chain with a linear C≡C triple bond"),
       img(12, 18, (185, 335, 450, 372), "option 3: CH3CH2CH=CHCH2CH2COOH, hept-4-enoic acid, drawn as a zigzag chain with a C=C double bond"),
       img(12, 18, (185, 373, 430, 410), "option 4: CH3(CH2)4COOH, hexanoic acid, a saturated zigzag chain")),
  ["B"],
  p(r"\(\mathrm{CH_3-CH_2-C\equiv C-CH_2-CH_2-OH}\) (from \(\mathrm{CH_3CH_2C\equiv C-CH_2-CHO}\) with \(\mathrm{NaBH_4}\))",
    r"\(\xrightarrow{PBr_3}\) \(\mathrm{CH_3-CH_2-C\equiv C-CH_2-CH_2-Br}\)",
    r"\(\xrightarrow[\text{Ether}]{Mg}\) \(\mathrm{CH_3-CH_2-C\equiv C-CH_2-CH_2-MgBr}\)",
    r"\(\xrightarrow{CO_2/H_3O^{\oplus}}\) \(\mathrm{CH_3-CH_2-C\equiv C-CH_2-CH_2-COOH}\)"),
  key="Verified on review (printed key: option 3)",
  note="The printed key is option 3 (hept-4-enoic acid), but none of the reagents reduces the C≡C bond: NaBH4 gives hex-3-yn-1-ol, PBr3 the bromide, Mg the Grignard and CO2/H3O+ hept-4-ynoic acid, CH3CH2C≡CCH2CH2COOH, which is option 2 and where the printed working ends.")

q(13, "States of Matter",
  p("The relative strength of interionic / intermolecular forces in decreasing order is"),
  opts("ion-dipole &gt; ion-ion &gt; dipole-dipole", "dipole-dipole &gt; ion-dipole &gt; ion-ion",
       "ion-ion &gt; ion-dipole &gt; dipole-dipole", "ion-dipole &gt; dipole-dipole &gt; ion-ion"),
  ["C"],
  p("Theory based"))

q(14, "Coordination Compounds",
  p(r"The theory that can completely/properly explain the nature of bonding in \(\mathrm{[Ni(CO)_4]}\) is"),
  opts("Molecular orbital theory", "Valence bond theory", "Werner's theory", "Crystal field theory"),
  ["A"],
  p(r"\(\mathrm{Ni(CO)_4}\) bonding diagram and energy can be explained by MOT clearly"))

at(19)

q(15, "Redox Reactions",
  p(r"Oxidation number of potassium in \(\mathrm{K_2O}\), \(\mathrm{K_2O_2}\) and \(\mathrm{KO_2}\), respectively, is :"),
  opts(r"+1, +2 and +4", r"+2, +1 and \(+\dfrac{1}{2}\)", "+1, +1 and +1", "+1, +4 and +2"),
  ["C"],
  p(r"\(\mathrm{K_2O}\): \(2x - 2 = 0 \rightarrow x = +1\)", r"\(\mathrm{K_2O_2}\): \(2x - 2 = 0 \rightarrow x = +1\)",
    r"\(\mathrm{KO_2}\): \(x - 1 = 0 \rightarrow x = +1\)"))

q(16, "The d- and f-Block Elements",
  p("The atomic radius of Ag is closest to :"),
  opts("Ni", "Hg", "Au", "Cu"),
  ["C"],
  p("Theory based"))

q(17, "Biomolecules",
  p("Match the following :",
    "(i) Riboflavin &nbsp;&nbsp; (a) Beriberi", "(ii) Thiamine &nbsp;&nbsp; (b) Scurvy",
    "(iii) Pyridoxine &nbsp;&nbsp; (c) Calosis", "(iv) Ascorbic acid &nbsp;&nbsp; (d) Spasm"),
  opts("(i) - (d), (ii) - (b), (iii) - (a), (iv) - (c)", "(i) - (a), (ii) - (d), (iii) - (c), (iv) - (b)",
       "(i) - (c), (ii) - (a), (iii) - (d), (iv) - (b)", "(i) - (c), (ii) - (d), (iii) - (a), (iv) - (b)"),
  ["C"],
  p("Theory based"))

q(18, "Chemical Bonding and Molecular Structure",
  p(r"The dipole moments of \(\mathrm{CCl_4}\), \(\mathrm{CHCl_3}\) and \(\mathrm{CH_4}\) are in the order :"),
  opts(r"\(\mathrm{CCl_4 \lt CH_4 \lt CHCl_3}\)", r"\(\mathrm{CHCl_3 \lt CH_4 = CCl_4}\)",
       r"\(\mathrm{CH_4 = CCl_4 \lt CHCl_3}\)", r"\(\mathrm{CH_4 \lt CCl_4 \lt CHCl_3}\)"),
  ["C"],
  p(r"\(\mathrm{CCl_4}\): \(\mu = 0\) (symmetrical tetrahedral)", r"\(\mathrm{CH_4}\): \(\mu = 0\) (symmetrical tetrahedral)",
    r"\(\mathrm{CHCl_3}\): \(\mu \neq 0\) (bond dipoles do not cancel)"))

at(20)

q(19, GOC,
  p("A solution of m-chloroaniline, m-chlorophenol and m-chlorobenzoic acid in ethyl acetate was extracted initially with a saturated solution of "
    r"\(\mathrm{NaHCO_3}\) to give fraction A. The left over organic phase was extracted with dilute NaOH solution to give fraction B. "
    "The final organic layer was labelled as fraction C. Fraction A, B and C, contain respectively :"),
  opts("m-chlorobenzoic acid, m-chloroaniline and m-chlorophenol", "m-chlorophenol, m-chlorobenzoic acid and m-chloroaniline",
       "m-chloroaniline, m-chlorobenzoic acid and m-chlorophenol", "m-chlorobenzoic acid, m-chlorophenol and m-chloroaniline"),
  ["D"],
  p(img(19, 20, (190, 425, 880, 1230),
        "Flow diagram: m-chloroaniline, m-chlorobenzoic acid and m-chlorophenol are treated with NaHCO3, which reacts with the benzoic acid (positive test) to give the dissolved sodium m-chlorobenzoate, Fraction A; the insoluble m-chloroaniline and m-chlorophenol are then treated with NaOH, which converts the phenol to sodium m-chlorophenoxide (positive test), Fraction B; the m-chloroaniline (negative test) remains as Fraction C")))

q(20, "Structure of Atom",
  p(r"The number of orbitals associated with quantum numbers \(n = 5\), \(m_s = +\dfrac{1}{2}\) is :"),
  opts("15", "50", "11", "25"),
  ["D"],
  p(r"\(n = 5\), \(\ell = n - 1 = 4\), so \(\ell = 0, 1, 2, 3, 4\)",
    r"\(m = -\ell\) to \(+\ell\): \(\ell=0 \rightarrow 0\); \(\ell=1 \rightarrow -1, 0, 1\); \(\ell=2 \rightarrow -2, -1, 0, 1, 2\); "
    r"\(\ell=3 \rightarrow -3, -2, -1, 0, 1, 2, 3\); \(\ell=4 \rightarrow -4, -3, -2, -1, 0, 1, 2, 3, 4\)",
    "Total 25 orbitals are possible"))

at(21)

q(21, "Thermodynamics",
  p(r"For the reaction;", r"\(\mathrm{A(l) \longrightarrow 2B(g)}\)",
    r"\(\Delta U = 2.1\) kcal, \(\Delta S = 20\) cal \(\mathrm{K^{-1}}\) at 300 K",
    r"Hence \(\Delta G\) in kcal is ______."),
  [],
  {"value": -2.7, "tolerance": 0},
  p(r"\(\Delta H = \Delta U + \Delta n_g RT\)", r"\(= 2.1 \times 10^3 + 2(2)(300) = 3300\) calories",
    r"\(\Delta G = \Delta H - T\Delta S\)", r"\(= 3300 - 300(20) = -2700\) calories", r"\(= -2.7\) Kcal"))

q(22, "Equilibrium",
  p(r"Two solutions, A and B, each of 100 L was made by dissolving 4 g of NaOH and 9.8 g of \(\mathrm{H_2SO_4}\) in water, respectively. "
    "The pH of the resultant solution obtained from mixing 40 L of solution A and 10 L of solution B is ______."),
  [],
  {"value": 10.6, "tolerance": 0},
  p(r"\(M_{(H_2SO_4)} = \dfrac{9.8}{98 \times 100} = 10^{-3}\) m", r"\(M_{NaOH} = \dfrac{4}{40 \times 100} = 10^{-3}\) m",
    r"Equivalents of resulting solution \(\mathrm{[OH^-]} = \dfrac{40 \times 10^{-3} - 10 \times 10^{-3} \times 2}{50} = \dfrac{2}{5} \times 10^{-3}\)",
    r"pOH = 3.39 | pH = 10.6"))

q(23, "Chemical Kinetics",
  p(r"During the nuclear explosion, one of the products is \(^{90}\mathrm{Sr}\) with half life of 6.93 years. If 1 \(\mu\)g of \(^{90}\mathrm{Sr}\) was absorbed in the bones of a newly born baby in place of Ca, "
    "how much time, in years, is required to reduce it by 90% if it is not lost metabolically ______."),
  [],
  {"value": 23.03, "tolerance": 0},
  p(r"\(\dfrac{t_{90\%}}{t_{50\%}} = \dfrac{\ln\frac{100}{10}}{\ln 2}\)",
    r"\(t_{90\%} = \dfrac{\ln 10}{\ln 2} \times t_{50\%} = \dfrac{6.93 \times \ln 10}{0.693} = 23.03\) years"))

at(22)

q(24, GOC,
  p("The number of chiral carbons in chloramphenicol is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(24, 22, (180, 195, 430, 425),
        "Structure of chloramphenicol: a benzene ring with NO2 at the para position, attached to CH(OH) (marked with a star as a chiral carbon) joined to CH(CH2OH)-NH-C(=O)-CHCl2; the second chiral carbon is the CH bearing CH2OH and NH")))

q(25, "The p-Block Elements",
  p("Chlorine reacts with hot and concentrated NaOH and produces compounds (X) and (Y). Compound (X) gives white precipitate with silver nitrate solution. "
    "The average bond order between Cl and O atoms in (Y) is ______."),
  [],
  {"value": 1.67, "tolerance": 0},
  p(r"\(\mathrm{3Cl_2 + 6NaOH \longrightarrow 5NaCl + NaClO_3 + 3H_2O}\)",
    r"\(\mathrm{NaCl + AgNO_3 \longrightarrow AgCl\downarrow (\text{white ppt}) + NaNO_3}\)",
    r"Y is \(\mathrm{NaClO_3 \longrightarrow ClO_3^-}\)", r"Bond order \(= \dfrac{5}{3} = 1.67\)"))

paper.save()
