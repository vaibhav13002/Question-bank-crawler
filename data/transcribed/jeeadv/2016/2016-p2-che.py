"""JEE Advanced 2016 Paper 2, Chemistry (Q.19 - Q.36 as printed), from the official paper (answers printed under each question)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-p2-che")
q, img, at = paper.q, paper.img, paper.at

at(14)

q(19, "Electrochemistry",
  p(r"For the following electrochemical cell at 298 K,",
    r"\(\mathrm{Pt(s)\,|\,H_2(g,\,1\ bar)\,|\,H^+(aq,\,1\ M)\,\|\,M^{4+}(aq),\,M^{2+}(aq)\,|\,Pt(s)}\)",
    r"\(E_{cell} = 0.092\) V when \(\dfrac{[\mathrm{M^{2+}(aq)}]}{[\mathrm{M^{4+}(aq)}]} = 10^x\).",
    r"Given: \(E^0_{\mathrm{M^{4+}/M^{2+}}} = 0.151\) V; \(2.303\,\dfrac{RT}{F} = 0.059\) V",
    "The value of x is"),
  opts("&minus;2", "&minus;1", "1", "2"),
  ["D"],
  None)

at(15)

q(20, "Surface Chemistry",
  p(r"The qualitative sketches I, II and III given below show the variation of surface tension with molar concentration of three different aqueous solutions of KCl, \(\mathrm{CH_3OH}\) and \(\mathrm{CH_3(CH_2)_{11}OSO_3^-Na^+}\) at room temperature. The correct assignment of the sketches is",
    img(20, 15, (185, 195, 1030, 465), "three sketches of surface tension against concentration: I falls slightly and levels off, II rises slightly, III falls steeply and then stays constant")),
  opts(r"I: KCl; II: \(\mathrm{CH_3OH}\); III: \(\mathrm{CH_3(CH_2)_{11}OSO_3^-Na^+}\)",
       r"I: \(\mathrm{CH_3(CH_2)_{11}OSO_3^-Na^+}\); II: \(\mathrm{CH_3OH}\); III: KCl",
       r"I: KCl; II: \(\mathrm{CH_3(CH_2)_{11}OSO_3^-Na^+}\); III: \(\mathrm{CH_3OH}\)",
       r"I: \(\mathrm{CH_3OH}\); II: KCl; III: \(\mathrm{CH_3(CH_2)_{11}OSO_3^-Na^+}\)"),
  ["D"],
  None)

q(21, "The p-Block Elements",
  p(r"In the following reaction sequence in aqueous solution, the species X, Y and Z, respectively, are",
    r"\(\mathrm{S_2O_3^{2-}} \xrightarrow{\mathrm{Ag^+}} \mathbf{X}\) (clear solution) \(\xrightarrow{\mathrm{Ag^+}} \mathbf{Y}\) (white precipitate) \(\xrightarrow{\text{with time}} \mathbf{Z}\) (black precipitate)"),
  opts(r"\(\mathrm{[Ag(S_2O_3)_2]^{3-},\ Ag_2S_2O_3,\ Ag_2S}\)",
       r"\(\mathrm{[Ag(S_2O_3)_3]^{5-},\ Ag_2SO_3,\ Ag_2S}\)",
       r"\(\mathrm{[Ag(SO_3)_2]^{3-},\ Ag_2S_2O_3,\ Ag}\)",
       r"\(\mathrm{[Ag(SO_3)_3]^{3-},\ Ag_2SO_4,\ Ag}\)"),
  ["A"],
  None)

at(16)

q(22, "Coordination Compounds",
  p(r"The geometries of the ammonia complexes of \(\mathrm{Ni^{2+}}\), \(\mathrm{Pt^{2+}}\) and \(\mathrm{Zn^{2+}}\), respectively, are"),
  opts("octahedral, square planar and tetrahedral", "square planar, octahedral and tetrahedral",
       "tetrahedral, square planar and octahedral", "octahedral, tetrahedral and square planar"),
  ["A"],
  None)

q(23, "Alcohols, Phenols and Ethers",
  p("The correct order of acidity for the following compounds is",
    img(23, 16, (250, 335, 870, 515), "four hydroxybenzoic acids: I is 2,6-dihydroxybenzoic acid, II is 2-hydroxybenzoic acid, III is 3-hydroxybenzoic acid, IV is 4-hydroxybenzoic acid")),
  opts("I > II > III > IV", "III > I > II > IV", "III > IV > II > I", "I > III > IV > II"),
  ["A"],
  None)

q(24, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product of the following reaction sequence is",
    img(24, 16, (370, 655, 870, 790), "isobutyrophenone treated with (i) HCHO (excess)/NaOH, heat and (ii) HCHO/H+ (catalytic amount)")),
  opts(img(24, 16, (235, 790, 400, 895), "option A: 1,3-dioxane ring bearing a phenyl group and gem-dimethyl groups"),
       img(24, 16, (665, 800, 885, 915), "option B: ketone with a CH2-O-CH2-OH side chain and gem-dimethyl carbon"),
       img(24, 16, (235, 945, 400, 1060), "option C: 1,3-dioxane ring bearing a phenyl group, a hydroxy group and gem-dimethyl groups"),
       img(24, 16, (665, 905, 850, 1075), "option D: ketone with a CH2OH group on the benzene ring and a gem-dimethyl CH2OH side chain")),
  ["A"],
  None)

at(17)

q(25, "Chemical Bonding and Molecular Structure",
  p("According to Molecular Orbital Theory,"),
  opts(r"\(\mathrm{C_2^{2-}}\) is expected to be diamagnetic",
       r"\(\mathrm{O_2^{2+}}\) is expected to have a longer bond length than \(\mathrm{O_2}\)",
       r"\(\mathrm{N_2^{+}}\) and \(\mathrm{N_2^{-}}\) have the same bond order",
       r"\(\mathrm{He_2^{+}}\) has the same energy as two isolated He atoms"),
  ["A", "C"],
  None, multi=True)

q(26, "Solutions",
  p(r"Mixture(s) showing positive deviation from Raoult's law at 35 &deg;C is(are)"),
  opts("carbon tetrachloride + methanol", "carbon disulphide + acetone", "benzene + toluene", "phenol + aniline"),
  ["A", "B"],
  None, multi=True)

q(27, "The Solid State",
  p(r"The CORRECT statement(s) for cubic close packed (ccp) three dimensional structure is(are)"),
  opts("The number of the nearest neighbours of an atom present in the topmost layer is 12",
       "The efficiency of atom packing is 74%",
       "The number of octahedral and tetrahedral voids per atom are 1 and 2, respectively",
       r"The unit cell edge length is \(2\sqrt{2}\) times the radius of the atom"),
  ["B", "C", "D"],
  None, multi=True)

at(18)

q(28, "General Principles and Processes of Isolation of Elements",
  p(r"Extraction of copper from copper pyrite \(\mathrm{(CuFeS_2)}\) involves"),
  opts("crushing followed by concentration of the ore by froth-flotation",
       "removal of iron as slag",
       r"self-reduction step to produce 'blister copper' following evolution of \(\mathrm{SO_2}\)",
       "refining of 'blister copper' by carbon reduction"),
  ["A", "B", "C"],
  None, multi=True)

q(29, "The p-Block Elements",
  p(r"The nitrogen containing compound produced in the reaction of \(\mathrm{HNO_3}\) with \(\mathrm{P_4O_{10}}\)"),
  opts(r"can also be prepared by reaction of \(\mathrm{P_4}\) and \(\mathrm{HNO_3}\)",
       "is diamagnetic", "contains one N-N bond", "reacts with Na metal producing a brown gas"),
  ["B", "D"],
  None, multi=True)

q(30, "Biomolecules",
  p(r"For 'invert sugar', the correct statement(s) is(are)",
    r"(Given: specific rotations of (+)-sucrose, (+)-maltose, L-(&minus;)-glucose and L-(+)-fructose in aqueous solution are +66&deg;, +140&deg;, &minus;52&deg; and +92&deg;, respectively)"),
  opts("'invert sugar' is prepared by acid catalyzed hydrolysis of maltose",
       "'invert sugar' is an equimolar mixture of D-(+)-glucose and D-(&minus;)-fructose",
       r"specific rotation of 'invert sugar' is &minus;20&deg;",
       r"on reaction with \(\mathrm{Br_2}\) water, 'invert sugar' forms saccharic acid as one of the products"),
  ["B", "C"],
  None, multi=True)

at(19)

q(31, "Aldehydes, Ketones and Carboxylic Acids",
  p("Reagent(s) which can be used to bring about the following transformation is(are)",
    img(31, 19, (360, 115, 880, 310), "a tert-butyl ester with a COOH group and an epoxide bearing a CHO group is converted to the same compound with the CHO group changed to CH2OH")),
  opts(r"\(\mathrm{LiAlH_4}\) in \(\mathrm{(C_2H_5)_2O}\)", r"\(\mathrm{BH_3}\) in THF",
       r"\(\mathrm{NaBH_4}\) in \(\mathrm{C_2H_5OH}\)", "Raney Ni/H<sub>2</sub> in THF"),
  ["C", "D"],
  None, multi=True)

q(32, "Hydrocarbons",
  p("Among the following, reaction(s) which gives(give) tert-butyl benzene as the major product is(are)"),
  opts(img(32, 19, (160, 505, 445, 630), "benzene with tert-butyl bromide and NaOC2H5"),
       img(32, 19, (595, 505, 880, 630), "benzene with isobutyl chloride and AlCl3"),
       img(32, 19, (160, 665, 445, 780), "benzene with isobutene and H2SO4"),
       img(32, 19, (595, 665, 880, 780), "benzene with isobutyl alcohol and BF3.OEt2")),
  ["B", "C", "D"],
  None, multi=True)

at(20)

_para1 = (r"Thermal decomposition of gaseous \(\mathrm{X_2}\) to gaseous X at 298 K takes place according to the following equation:",
           r"\(\mathrm{X_2(g)} \rightleftharpoons 2\mathrm{X(g)}\)",
           r"The standard reaction Gibbs energy, \(\Delta_rG^\circ\), of this reaction is positive. At the start of the reaction, there is one mole of \(\mathrm{X_2}\) and no X. As the reaction proceeds, the number of moles of X formed is given by \(\beta\). Thus, \(\beta_{equilibrium}\) is the number of moles of X formed at equilibrium. The reaction is carried out at a constant total pressure of 2 bar. Consider the gases to behave ideally. (Given: \(R = 0.083\) L bar K<sup>&minus;1</sup> mol<sup>&minus;1</sup>)")

q(33, "Equilibrium",
  p(*_para1,
    r"The equilibrium constant \(K_p\) for this reaction at 298 K, in terms of \(\beta_{equilibrium}\), is"),
  opts(r"\(\dfrac{8\beta_{equilibrium}^2}{2 - \beta_{equilibrium}}\)",
       r"\(\dfrac{8\beta_{equilibrium}^2}{4 - \beta_{equilibrium}^2}\)",
       r"\(\dfrac{4\beta_{equilibrium}^2}{2 - \beta_{equilibrium}}\)",
       r"\(\dfrac{4\beta_{equilibrium}^2}{4 - \beta_{equilibrium}^2}\)"),
  ["B"],
  None)

q(34, "Equilibrium",
  p(*_para1,
    r"The INCORRECT statement among the following, for this reaction, is"),
  opts(r"Decrease in the total pressure will result in formation of more moles of gaseous X",
       r"At the start of the reaction, dissociation of gaseous \(\mathrm{X_2}\) takes place spontaneously",
       r"\(\beta_{equilibrium} = 0.7\)",
       r"\(K_C \lt 1\)"),
  ["C"],
  None)

at(21)

def _para2(no):
    return (r"Treatment of compound <b>O</b> with \(\mathrm{KMnO_4/H^+}\) gave <b>P</b>, which on heating with ammonia gave <b>Q</b>. The compound <b>Q</b> on treatment with \(\mathrm{Br_2/NaOH}\) produced <b>R</b>. On strong heating, <b>Q</b> gave <b>S</b>, which on further treatment with ethyl 2-bromopropanoate in the presence of KOH followed by acidification, gave a compound <b>T</b>.",
            img(no, 21, (540, 290, 670, 470), "compound O: benzene ring with two n-propyl chains on adjacent carbons"))

q(35, "Amines",
  p(*_para2(35), "The compound <b>R</b> is"),
  opts(img(35, 21, (215, 595, 360, 700), "option A: benzene-1,2-diamine"),
       img(35, 21, (645, 545, 790, 695), "option B: phthaloyl dibromide, benzene with two adjacent COBr groups"),
       img(35, 21, (215, 700, 390, 845), "option C: benzene with two adjacent CONHBr groups"),
       img(35, 21, (645, 695, 800, 840), "option D: N-bromophthalimide")),
  ["A"],
  None)

q(36, "Biomolecules",
  p(*_para2(36), "The compound <b>T</b> is"),
  opts("glycine", "alanine", "valine", "serine"),
  ["B"],
  None)

paper.save()
