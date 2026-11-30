"""JEE Advanced 2013 Paper 2, Chemistry (Q21 - Q40 as printed), from the official archived paper (answers as printed) with Resonance's whole-paper solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(16)

q(21, "The p-Block Elements",
  p(r"The correct statement(s) about \(\mathrm{O_3}\) is(are)"),
  opts(r"\(\mathrm{O\text{-}O}\) bond lengths are equal.",
       r"Thermal decomposition of \(\mathrm{O_3}\) is endothermic.",
       r"\(\mathrm{O_3}\) is diamagnetic in nature.",
       r"\(\mathrm{O_3}\) has a bent structure."),
  ["A", "C", "D"],
  p(img(21, 26, (130, 830, 300, 920), "bent ozone molecule with O-O bond length 1.28 angstrom", src="sol"),
    r"All electrons are paired so it is diamagnetic.",
    r"\(\mathrm{3O_2 \longrightarrow 2O_3}\), \(\Delta H = +142\) kJ/mol"),
  multi=True)

q(22, "Structure of Atom",
  p(r"In the nuclear transmutation",
    r"\(^{9}_{4}\mathrm{Be} + \mathbf{X} \longrightarrow {}^{8}_{4}\mathrm{Be} + \mathbf{Y}\)",
    r"(X, Y) is(are)"),
  opts(r"\((\gamma,\, n)\)", r"\((p,\, D)\)", r"\((n,\, D)\)", r"\((\gamma,\, p)\)"),
  ["A", "B"],
  p(r"\(^{9}_{4}\mathrm{Be} + X \longrightarrow {}^{8}_{4}\mathrm{Be} + Y\)",
    r"If X is \(^{0}_{0}\gamma\) then Y is \(^{1}_{0}n\)",
    r"If X is \(^{1}_{1}p\) then Y is \(^{2}_{1}D\)"),
  multi=True)

at(17)

q(23, "General Principles and Processes of Isolation of Elements",
  p(r"The carbon-based reduction method is <b>NOT</b> used for the extraction of"),
  opts(r"tin from \(\mathrm{SnO_2}\)",
       r"iron from \(\mathrm{Fe_2O_3}\)",
       r"aluminium from \(\mathrm{Al_2O_3}\)",
       r"magnesium from \(\mathrm{MgCO_3 \cdot CaCO_3}\)"),
  ["C", "D"],
  p(r"\(\mathrm{SnO_2}\) and \(\mathrm{Fe_2O_3}\) are reduced by the C reduction method.",
    r"\(\mathrm{Al_2O_3}\) and \(\mathrm{MgCO_3 \cdot CaCO_3}\) are reduced by electrolytic reduction."),
  multi=True)

q(24, "Equilibrium",
  p(r"The thermal dissociation equilibrium of \(\mathrm{CaCO_3(s)}\) is studied under different conditions.",
    r"\(\mathrm{CaCO_3(s) \rightleftharpoons CaO(s) + CO_2(g)}\)",
    r"For this equilibrium, the correct statement(s) is(are)"),
  opts(r"\(\Delta H\) is dependent on \(T\)",
       r"\(K\) is independent of the initial amount of \(\mathrm{CaCO_3}\)",
       r"\(K\) is dependent on the pressure of \(\mathrm{CO_2}\) at a given \(T\)",
       r"\(\Delta H\) is independent of the catalyst, if any"),
  ["A", "B", "D"],
  p(r"(A) \(\Delta H_2 - \Delta H_1 = C_{P(rxn)}(T_2 - T_1)\) and \(C_p\) depends on temperature. Hence enthalpy also depends on temperature.",
    r"(B) \(\mathrm{CaCO_{3(s)} \rightleftharpoons CaO_{(s)} + CO_{2(g)}}\), \(K_p = (P_{\mathrm{CO_2}})_{\text{at equilibrium}}\). For a given reaction, \(K_{eq}\) depends only on temperature.",
    r"(C) \(K_{eq}\) depends only on temperature.",
    r"(D) Enthalpy of reaction is independent of the catalyst. A catalyst generally changes the activation energy."),
  multi=True)

at(18)

q(25, "Equilibrium",
  p(r"The \(K_{sp}\) of \(\mathrm{Ag_2CrO_4}\) is \(1.1 \times 10^{-12}\) at 298 K. The solubility (in mol/L) of \(\mathrm{Ag_2CrO_4}\) in a 0.1 M \(\mathrm{AgNO_3}\) solution is"),
  opts(r"\(1.1 \times 10^{-11}\)", r"\(1.1 \times 10^{-10}\)", r"\(1.1 \times 10^{-12}\)", r"\(1.1 \times 10^{-9}\)"),
  ["B"],
  p(r"\(\mathrm{Ag_2CrO_4 \rightleftharpoons 2Ag^+ + CrO_4^{2-}}\)",
    r"Let the solubility be \(s\): \([\mathrm{Ag^+}] = 0.1 + 2s \approx 0.1\), \([\mathrm{CrO_4^{2-}}] = s\)",
    r"\(1.1 \times 10^{-12} = (0.1)^2 s\)",
    r"\(s = 1.1 \times 10^{-10}\)"),
  multi=True)

q(26, "Alcohols, Phenols and Ethers",
  p(r"In the following reaction, the product(s) formed is(are)",
    img(26, 18, (180, 835, 430, 985), "4-methylphenol treated with CHCl3 and OH-, giving products"),
    img(26, 18, (180, 1000, 900, 1200), "four structures: P, 2,6-diformyl-4-methylphenol; Q, 4-(dichloromethyl)-4-methylcyclohexa-2,5-dienone; R, the corresponding cyclohexadienol; S, 2-hydroxy-5-methylbenzaldehyde")),
  opts(r"\(P\) (major)", r"\(Q\) (minor)", r"\(R\) (minor)", r"\(S\) (major)"),
  ["B", "D"],
  p(img(26, 24, (60, 170, 1000, 530), "Reimer-Tiemann reaction of 4-methylphenol: ring attack gives the ortho and the para (dienone) dichloromethyl products, which hydrolyse to S (major) and Q (minor)", src="sol")),
  multi=True)

at(19)

q(27, "Alcohols, Phenols and Ethers",
  p(r"The major product(s) of the following reaction is(are)",
    img(27, 19, (200, 205, 600, 360), "4-hydroxybenzenesulfonic acid treated with aqueous Br2 (3.0 equivalents)"),
    img(27, 19, (200, 380, 900, 570), "four structures: P, 2,3,6-tribromo-4-sulfophenol type; Q, 2,4,6-tribromophenol; R, 3,4,5-tribromophenol; S, tribromo phenol sulfonic acid")),
  opts(r"\(P\)", r"\(Q\)", r"\(R\)", r"\(S\)"),
  ["B"],
  p(img(27, 25, (60, 110, 780, 310), "bromination of 4-hydroxybenzenesulfonic acid at the ortho positions and at the sulfonic acid carbon, with loss of SO3, giving 2,4,6-tribromophenol", src="sol")),
  multi=True)

at(20)

q(28, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"After completion of the reactions (I and II), the organic compound(s) in the reaction mixtures is(are)",
    img(28, 20, (150, 305, 670, 560), "Reaction I: acetone (1.0 mol) with Br2 (1.0 mol) in aqueous NaOH; Reaction II: acetone (1.0 mol) with Br2 (1.0 mol) in CH3COOH"),
    img(28, 20, (150, 600, 990, 720), "compounds P, CH3COCH2Br; Q, CH3COCBr3; R, Br3CCOCBr3; S, BrH2CCOCH2Br; T, CH3COONa; U, CHBr3")),
  opts(r"Reaction I : \(P\) and Reaction II : \(P\)",
       r"Reaction I : \(U\), acetone and Reaction II : \(Q\), acetone",
       r"Reaction I : \(T\), \(U\), acetone and Reaction II : \(P\)",
       r"Reaction I : \(R\), acetone and Reaction II : \(S\), acetone"),
  ["C"],
  p(img(28, 25, (60, 980, 860, 1120), "Reaction I: acetone with Br2 and NaOH gives CH3COONa, CHBr3 and unreacted acetone", src="sol"),
    r"(In basic medium complete haloform reaction takes place since the rate of reaction increases with each \(\alpha\)-halogenation)",
    img(28, 26, (140, 110, 700, 228), "Reaction II: acetone with Br2 in CH3COOH gives CH3COCH2Br", src="sol"),
    r"(In acidic medium monohalogenation takes place with 1 mol of halogen)"),
  multi=True)

at(21)

q(29, "Thermodynamics",
  p(r"A fixed mass \(m\) of a gas is subjected to transformation of states from K to L to M to N and back to K as shown in the figure",
    img(29, 21, (420, 545, 760, 825), "pressure against volume rectangle with corners K (top left), L (top right), M (bottom right) and N (bottom left)"),
    r"The succeeding operations that enable this transformation of states are"),
  opts("Heating, cooling, heating, cooling", "Cooling, heating, cooling, heating",
       "Heating, cooling, cooling, heating", "Cooling, heating, heating, cooling"),
  ["C"],
  p(r"K \(\to\) L \(\Rightarrow\) V \(\uparrow\) at constant P, hence T \(\uparrow\) (Heating)",
    r"L \(\to\) M \(\Rightarrow\) P \(\downarrow\) at constant V, hence T \(\downarrow\) (Cooling)",
    r"M \(\to\) N \(\Rightarrow\) V \(\downarrow\) at constant P, hence T \(\downarrow\) (Cooling)",
    r"N \(\to\) K \(\Rightarrow\) P \(\uparrow\) at constant V, hence T \(\uparrow\) (Heating)"))

q(30, "Thermodynamics",
  p(r"A fixed mass \(m\) of a gas is subjected to transformation of states from K to L to M to N and back to K as shown in the figure",
    img(30, 21, (420, 545, 760, 825), "pressure against volume rectangle with corners K (top left), L (top right), M (bottom right) and N (bottom left)"),
    r"The pair of isochoric processes among the transformation of states is"),
  opts(r"K to L and L to M", r"L to M and N to K", r"L to M and M to N", r"M to N and N to K"),
  ["B"],
  p(r"L \(\to\) M and N \(\to\) K",
    r"Both are at constant volume, therefore these processes are isochoric."))

at(22)

_para_cl = (r"The reactions of \(\mathrm{Cl_2}\) gas with cold-dilute and hot-concentrated \(\mathrm{NaOH}\) in water give sodium salts of two (different) oxoacids of chlorine, \(P\) and \(Q\), respectively. The \(\mathrm{Cl_2}\) gas reacts with \(\mathrm{SO_2}\) gas, in presence of charcoal, to give a product \(R\). \(R\) reacts with white phosphorus to give a compound \(S\). On hydrolysis, \(S\) gives an oxoacid of phosphorus, \(T\).")

_sol_cl = p(r"\(\mathrm{Cl_2}\) + cold dil. NaOH \(\longrightarrow\) NaOCl + NaCl",
            r"\(\mathrm{Cl_2}\) + hot conc. NaOH \(\longrightarrow\) \(\mathrm{NaClO_3}\) + NaCl",
            r"NaOCl is the salt of hypochlorous acid = \(P\). \(\mathrm{NaClO_3}\) is the salt of chloric acid = \(Q\).",
            r"\(\mathrm{Cl_2 + SO_2 \xrightarrow{\text{Charcoal}} SO_2Cl_2}\) (\(R\))",
            r"\(\mathrm{SO_2Cl_2 + P_4 \longrightarrow PCl_5}\) (\(S\)) \(\mathrm{+ SO_2}\)",
            r"\(\mathrm{PCl_5 + H_2O \longrightarrow H_3PO_4}\) (\(T\)) \(\mathrm{+ HCl}\)")

q(31, "The p-Block Elements",
  p(_para_cl, r"\(P\) and \(Q\), respectively, are the sodium salts of"),
  opts("hypochlorus and chloric acids", "hypochlorus and chlorus acids",
       "chloric and perchloric acids", "chloric and hypochlorus acids"),
  ["A"],
  _sol_cl)

q(32, "The p-Block Elements",
  p(_para_cl, r"\(R\), \(S\) and \(T\), respectively, are"),
  opts(r"\(\mathrm{SO_2Cl_2}\), \(\mathrm{PCl_5}\) and \(\mathrm{H_3PO_4}\)",
       r"\(\mathrm{SO_2Cl_2}\), \(\mathrm{PCl_3}\) and \(\mathrm{H_3PO_3}\)",
       r"\(\mathrm{SOCl_2}\), \(\mathrm{PCl_3}\) and \(\mathrm{H_3PO_2}\)",
       r"\(\mathrm{SOCl_2}\), \(\mathrm{PCl_5}\) and \(\mathrm{H_3PO_4}\)"),
  ["A"],
  _sol_cl)

at(23)

_para_ppt = (r"An aqueous solution of a mixture of two inorganic salts, when treated with dilute \(\mathrm{HCl}\), gave a precipitate (\(P\)) and a filtrate (\(Q\)). The precipitate \(P\) was found to dissolve in hot water. The filtrate (\(Q\)) remained unchanged, when treated with \(\mathrm{H_2S}\) in a dilute mineral acid medium. However, it gave a precipitate (\(R\)) with \(\mathrm{H_2S}\) in an ammoniacal medium. The precipitate \(R\) gave a coloured solution (\(S\)), when treated with \(\mathrm{H_2O_2}\) in an aqueous \(\mathrm{NaOH}\) medium.")

q(33, "Practical Chemistry",
  p(_para_ppt, r"The precipitate \(P\) contains"),
  opts(r"\(\mathrm{Pb^{2+}}\)", r"\(\mathrm{Hg_2^{2+}}\)", r"\(\mathrm{Ag^+}\)", r"\(\mathrm{Hg^{2+}}\)"),
  ["A"],
  p(r"\(\mathrm{Pb^{2+} + 2Cl^- \longrightarrow PbCl_2}\) (white ppt), soluble in hot water"))

q(34, "Practical Chemistry",
  p(_para_ppt, r"The coloured solution \(S\) contains"),
  opts(r"\(\mathrm{Fe_2(SO_4)_3}\)", r"\(\mathrm{CuSO_4}\)", r"\(\mathrm{ZnSO_4}\)", r"\(\mathrm{Na_2CrO_4}\)"),
  ["D"],
  p(img(34, 28, (60, 975, 700, 1345), "scheme: Pb2+ and Cr3+ with HCl give PbCl2 (white ppt, dissolves in hot water) and a CrCl3 filtrate; the filtrate shows no effect with H2S in mineral acid and gives green Cr(OH)3 (R) with H2S in ammoniacal medium, which gives yellow Na2CrO4 solution (S)", src="sol")))

at(24)

def _para_acid(no):
  return [r"\(P\) and \(Q\) are isomers of dicarboxylic acid \(\mathrm{C_4H_4O_4}\). Both decolorize \(\mathrm{Br_2/H_2O}\). On heating, \(P\) forms the cyclic anhydride.",
              r"Upon treatment with dilute alkaline \(\mathrm{KMnO_4}\), \(P\) as well as \(Q\) could produce one or more than one from \(S\), \(T\) and \(U\).",
              img(no, 24, (400, 505, 810, 650), "Fischer projections of tartaric acids S, T and U: S has both OH groups on the right (H-OH, H-OH); T has OH on the right then left (H-OH, HO-H); U has OH on the left then right (HO-H, H-OH); COOH at top and bottom")]
_sol_acid = p(img(35, 30, (130, 800, 870, 1210), "cis-butenedioic acid P with cold alkaline KMnO4 (syn addition) gives meso tartaric acid S; trans acid Q gives the racemic mixture of T and U", src="sol"))

q(35, "Hydrocarbons",
  p(*_para_acid(35), r"Compounds formed from \(P\) and \(Q\) are, respectively"),
  opts(r"Optically active \(S\) and optically active pair (\(T\), \(U\))",
       r"Optically inactive \(S\) and optically inactive pair (\(T\), \(U\))",
       r"Optically active pair (\(T\), \(U\)) and optically active \(S\)",
       r"Optically inactive pair (\(T\), \(U\)) and optically inactive \(S\)"),
  ["B"],
  _sol_acid)

at(25)

q(36, "Hydrocarbons",
  p(*_para_acid(36),
    r"In the following reaction sequences \(V\) and \(W\) are, respectively",
    img(36, 25, (190, 285, 730, 455), "Q with H2/Ni and heat gives V; benzene plus V with anhydrous AlCl3, then 1. Zn-Hg/HCl and 2. H3PO4, gives W")),
  opts(img(36, 25, (190, 480, 540, 615), "V is succinic anhydride and W is 1-tetralone"),
       img(36, 25, (190, 650, 560, 775), "V is but-2-ene-1,4-diol and W is 1,2-dihydronaphthalene"),
       img(36, 25, (190, 800, 540, 930), "V is succinic anhydride and W is tetralin"),
       img(36, 25, (190, 960, 670, 1075), "V is but-2-ene-1,4-diol and W is 4-phenylbut-2-en-1-ol")),
  ["A"],
  p(img(36, 30, (130, 1215, 620, 1370), "hydrogenation of maleic acid Q with H2/Ni on heating gives succinic anhydride V", src="sol"),
    img(36, 31, (90, 100, 1070, 420), "benzene with succinic anhydride V and anhydrous AlCl3 gives 4-oxo-4-phenylbutanoic acid; Zn-Hg/HCl gives 4-phenylbutanoic acid; H3PO4 gives 1-tetralone W", src="sol")))

at(26)

q(37, "Haloalkanes and Haloarenes",
  p(r"Match the chemical conversions in List I with the appropriate reagents in List II and select the correct answer using the code given below the lists :",
    r"List I",
    img(37, 26, (160, 550, 640, 840), "List I: P, tert-butyl chloride converted to isobutene; Q, sodium tert-butoxide converted to tert-butyl ethyl ether; R, 1-methylcyclopentene converted to 1-methylcyclopentanol; S, 1-methylcyclopentene converted to trans-2-methylcyclopentanol"),
    r"List II",
    r"1. (i) \(\mathrm{Hg(OAc)_2}\); (ii) \(\mathrm{NaBH_4}\)",
    r"2. NaOEt",
    r"3. Et-Br",
    r"4. (i) \(\mathrm{BH_3}\); (ii) \(\mathrm{H_2O_2/NaOH}\)"),
  opts("P-2, Q-3, R-1, S-4", "P-3, Q-2, R-1, S-4", "P-2, Q-3, R-4, S-1", "P-3, Q-2, R-4, S-1"),
  ["A"],
  p(img(37, 35, (130, 1090, 1060, 1445), "P: tert-butyl chloride with NaOEt by E2 gives isobutene; Q: sodium tert-butoxide with EtBr by SN2 gives the ethyl ether; R: Hg(OAc)2 then NaBH4 gives the Markovnikov alcohol; S: BH3 then H2O2/NaOH gives the antiMarkovnikov alcohol", src="sol")))

at(27)

q(38, "The p-Block Elements",
  p(r"The unbalanced chemical reactions given in List I show missing reagent or condition (?) which are provided in List II. Match List I with List II and select the correct answer using the code given below the lists :",
    r"List I",
    r"P. \(\mathrm{PbO_2 + H_2SO_4 \xrightarrow{?} PbSO_4 + O_2}\) + other product",
    r"Q. \(\mathrm{Na_2S_2O_3 + H_2O \xrightarrow{?} NaHSO_4}\) + other product",
    r"R. \(\mathrm{N_2H_4 \xrightarrow{?} N_2}\) + other product",
    r"S. \(\mathrm{XeF_2 \xrightarrow{?} Xe}\) + other product",
    r"List II",
    r"1. NO",
    r"2. \(\mathrm{I_2}\)",
    r"3. Warm",
    r"4. \(\mathrm{Cl_2}\)"),
  opts("P-4, Q-2, R-3, S-1", "P-3, Q-2, R-1, S-4", "P-1, Q-4, R-2, S-3", "P-3, Q-4, R-2, S-1"),
  ["D"],
  p(r"(P) \(\mathrm{2PbO_2 + 2H_2SO_4 \xrightarrow{\text{warm}} 2PbSO_4 + O_2 + 2H_2O}\)",
    r"(Q) \(\mathrm{Na_2S_2O_3 + H_2O \xrightarrow{+Cl_2} NaHSO_4 + HCl}\)",
    r"(R) \(\mathrm{N_2H_4 \xrightarrow{+I_2} N_2 + HI}\)",
    r"(S) \(\mathrm{XeF_2 \xrightarrow{+NO} Xe + NOF}\)",
    r"Hence, answer is (D)."))

at(28)

q(39, "Electrochemistry",
  p(r"The standard reduction potential data at 25 &deg;C is given below.",
    r"\(E^\circ(\mathrm{Fe^{3+}, Fe^{2+}}) = +0.77\) V;",
    r"\(E^\circ(\mathrm{Fe^{2+}, Fe}) = -0.44\) V",
    r"\(E^\circ(\mathrm{Cu^{2+}, Cu}) = +0.34\) V;",
    r"\(E^\circ(\mathrm{Cu^{+}, Cu}) = +0.52\) V",
    r"\(E^\circ[\mathrm{O_2(g) + 4H^+ + 4e^- \to 2H_2O}] = +1.23\) V;",
    r"\(E^\circ[\mathrm{O_2(g) + 2H_2O + 4e^- \to 4OH^-}] = +0.40\) V",
    r"\(E^\circ(\mathrm{Cr^{3+}, Cr}) = -0.74\) V;",
    r"\(E^\circ(\mathrm{Cr^{2+}, Cr}) = -0.91\) V",
    r"Match \(E^\circ\) of the redox pair in List I with the values given in List II and select the correct answer using the code given below the lists :",
    r"List I",
    r"P. \(E^\circ(\mathrm{Fe^{3+}, Fe})\)",
    r"Q. \(E^\circ(\mathrm{4H_2O \rightleftharpoons 4H^+ + 4OH^-})\)",
    r"R. \(E^\circ(\mathrm{Cu^{2+} + Cu \to 2Cu^+})\)",
    r"S. \(E^\circ(\mathrm{Cr^{3+}, Cr^{2+}})\)",
    r"List II",
    r"1. \(-0.18\) V",
    r"2. \(-0.4\) V",
    r"3. \(-0.04\) V",
    r"4. \(-0.83\) V"),
  opts("P-4, Q-1, R-2, S-3", "P-2, Q-3, R-4, S-1", "P-1, Q-2, R-3, S-4", "P-3, Q-4, R-1, S-2"),
  ["D"],
  p(r"(P) \(\mathrm{Fe^{3+} \xrightarrow{+0.77\,V,\ n=1} Fe^{2+} \xrightarrow{-0.44\,V,\ n=2} Fe}\), overall \(n = 3\)",
    r"\(1 \times 0.77 + 2 \times (-0.44) = 3 \times x \Rightarrow x = -\dfrac{0.11}{3}\ \mathrm{V} \approx -0.04\) V.",
    r"(Q) \(\mathrm{2H_2O \longrightarrow O_2 + 4H^+ + 4e^-}\), \(-1.23\) V; \(\mathrm{O_2 + 2H_2O + 4e^- \longrightarrow 4OH^-}\), \(+0.4\) V; \(\mathrm{4H_2O \rightleftharpoons 4H^+ + 4OH^-}\), \(-0.83\) V",
    r"(R) \(\mathrm{Cu^{2+} \xrightarrow{x,\ n=1} Cu^+ \xrightarrow{-0.52\,V,\ n=1} Cu}\), overall \(+0.34\) V, \(n = 2\)",
    r"\(x \times 1 + 0.52 \times 1 = 0.34 \times 2 \Rightarrow x = 0.16\) V",
    r"\(\mathrm{Cu^{2+} + e^- \longrightarrow Cu^+}\), \(0.16\) V; \(\mathrm{Cu \longrightarrow Cu^+ + e^-}\), \(-0.52\) V; \(\mathrm{Cu^{2+} + Cu \longrightarrow 2Cu^+}\), \(-0.36\) V",
    r"However, in the given option, \(-0.18\) V is printed.",
    r"(S) \(\mathrm{Cr^{3+} \xrightarrow{x,\ n=1} Cr^{2+} \xrightarrow{-0.91\,V,\ n=2} Cr}\), overall \(-0.74\) V, \(n = 3\)",
    r"\(x \times 1 + 2 \times (-0.91) = 3 \times (-0.74) \Rightarrow x - 1.82 = -2.22 \Rightarrow x = -0.4\) V",
    r"Hence, most appropriate is (D): (P) - (3); (Q) - (4); (R) - (1); (S) - (2)."),
  note="Resonance's own working gives -0.36 V for R, but only -0.18 V is listed; R still matches option 1 (-0.18 V) because it is the nearest value and the official key is D.")

at(29)

q(40, "Electrochemistry",
  p(r"An aqueous solution of \(\mathbf{X}\) is added slowly to an aqueous solution of \(\mathbf{Y}\) as shown in List I. The variation in conductivity of these reactions is given in List II. Match List I with List II and select the correct answer using the code given below the lists :",
    r"List I (X is added to Y)",
    r"P. \(\mathrm{(C_2H_5)_3N}\) (X) + \(\mathrm{CH_3COOH}\) (Y)",
    r"Q. KI (0.1M) (X) + \(\mathrm{AgNO_3}\) (0.01M) (Y)",
    r"R. \(\mathrm{CH_3COOH}\) (X) + KOH (Y)",
    r"S. NaOH (X) + HI (Y)",
    r"List II",
    r"1. Conductivity decreases and then increases",
    r"2. Conductivity decreases and then does not change much",
    r"3. Conductivity increases and then does not change much",
    r"4. Conductivity does not change much and then increases"),
  opts("P-3, Q-4, R-2, S-1", "P-4, Q-3, R-2, S-1", "P-2, Q-3, R-4, S-1", "P-1, Q-4, R-3, S-2"),
  ["A"],
  p(r"(P) \(\mathrm{(C_2H_5)_3N + CH_3COOH \longrightarrow CH_3COO^-(aq) + (C_2H_5)_3NH^+(aq)}\). As \(\mathrm{CH_3COOH}\) is a weak acid, its conductivity is already less. On addition of weak base, acid-base reaction takes place and new ions are created. So conductivity increases.",
    r"(Q) \(\mathrm{KI (0.1\ M) + AgNO_3 (0.01\ M) \longrightarrow AgI\downarrow + KNO_3(aq)}\). As the only reaction taking place is precipitation of AgI and in place of \(\mathrm{Ag^+}\), \(\mathrm{K^+}\) is coming in the solution, conductivity remains nearly constant and then increases.",
    r"(R) \(\mathrm{CH_3COOH + KOH \longrightarrow CH_3COOK(aq) + H_2O}\). \(\mathrm{OH^-}\)(aq) is getting replaced by \(\mathrm{CH_3COO^-}\), which has poorer conductivity. So conductivity decreases and then after the end point, due to common ion effect, no further creation of ions takes place. So conductivity remains nearly same.",
    r"(S) \(\mathrm{NaOH + HI \longrightarrow NaI(aq) + H_2O}\). As \(\mathrm{H^+}\) is getting replaced by \(\mathrm{Na^+}\) conductivity decreases and after end point, due to \(\mathrm{OH^-}\), it increases.",
    r"So the answer is: (P) - (3); (Q) - (4); (R) - (2); (S) - (1). Answer is (A)."))

paper.save()
