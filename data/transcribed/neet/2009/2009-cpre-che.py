"""AIPMT 2009 (Preliminary), Chemistry (Q151 - Q200 as printed), from the easybiologyclass paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2009-cpre-che")
q, img, at = paper.q, paper.img, paper.at

SOLID = "Syllabus: Solid State (not in the NEET 2026 syllabus)"
POLY = "Syllabus: Polymers (not in the NEET 2026 syllabus)"
EVERY = "Syllabus: Chemistry in Everyday Life (not in the NEET 2026 syllabus)"

at(39)

q(151, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The state of hybridization of C<sub>2</sub>, C<sub>3</sub>, C<sub>5</sub> and C<sub>6</sub> of the hydrocarbon,",
    img(151, 39, (260, 265, 620, 395), "structure CH3-C(CH3)(CH3)-CH=CH-CH(CH3)-C triple bond CH with carbons numbered 7 to 1 from the tert-butyl end"),
    "is in the following sequence:"),
  opts(r"sp<sup>3</sup>, sp<sup>2</sup>, sp<sup>2</sup> and sp", r"sp, sp<sup>2</sup>, sp<sup>2</sup> and sp<sup>3</sup>",
       r"sp, sp<sup>2</sup>, sp<sup>3</sup> and sp<sup>2</sup>", r"sp, sp<sup>3</sup>, sp<sup>2</sup> and sp<sup>3</sup>"),
  ["D"], p("sp, sp<sup>3</sup>, sp<sup>2</sup>, sp<sup>3</sup>"))

q(152, "Redox Reactions",
  p(r"Oxidation numbers of P in \(\mathrm{PO_4^{3-}}\), of S in \(\mathrm{SO_4^{2-}}\) and that of Cr in \(\mathrm{Cr_2O_7^{2-}}\) are respectively:"),
  opts("+ 3, + 6 and + 5", "+ 5, + 3 and + 6", "- 3, + 6 and + 6", "+ 5, + 6 and + 6"),
  ["D"], p(r"\(\mathrm{PO_4^{3-}}\) (P = + 5)", r"\(\mathrm{SO_4^{2-}}\) (S = + 6)", r"\(\mathrm{Cr_2O_7^{2-}}\) (Cr = + 6)"))

q(153, "Solutions",
  p("Lithium metal crystallises in a body centred cubic crystal. If the length of the side of the unit cell of lithium is 351 pm, the atomic radius of the lithium will be:"),
  opts("151.8 pm", "75.5 pm", "300.5 pm", "240.8 pm"),
  ["A"], p(r"\(a\sqrt{3} = 4r\)", r"\(r = \frac{a\sqrt{3}}{4} = \frac{351 \times 1.732}{4} = 151.98\) pm"), note=SOLID)

at(40)

q(154, "Haloalkanes and Haloarenes",
  p("Which of the following reactions is an example of nucleophilic substitution reaction?"),
  opts(r"\(\mathrm{2\,RX + 2\,Na \longrightarrow R-R + 2\,NaX}\)", r"\(\mathrm{RX + H_2 \longrightarrow RH + HX}\)",
       r"\(\mathrm{RX + Mg \longrightarrow RMgX}\)", r"\(\mathrm{RX + KOH \longrightarrow ROH + KX}\)"),
  ["D"], p(r"\(\mathrm{X^-}\) is replaced by \(\mathrm{OH^-}\)"))

q(155, "Chemical Bonding and Molecular Structure",
  p("In the case of alkali metals, the covalent character decreases in the order:"),
  opts("MF &gt; MCl &gt; MBr &gt; MI", "MF &gt; MCl &gt; MI &gt; MBr", "MI &gt; MBr &gt; MCl &gt; MF", "MCl &gt; MI &gt; MBr &gt; MF"),
  ["C"], p("MI &gt; MBr &gt; MCl &gt; MF. As the size of the anion decreases covalency decreases"))

q(156, "The d- and f-Block Elements",
  p("Which one of the elements with the following outer orbital configurations may exhibit the largest number of oxidation states?"),
  opts(r"3d<sup>5</sup>4s<sup>1</sup>", r"3d<sup>5</sup>4s<sup>2</sup>", r"3d<sup>2</sup>4s<sup>2</sup>", r"3d<sup>3</sup>4s<sup>2</sup>"),
  ["B"], p(r"The configuration 3d<sup>5</sup> 4s<sup>2</sup> can have various oxidation states upto + 7."))

q(157, "The p-Block Elements",
  p("The stability of + 1 oxidation state increases in the sequence:"),
  opts("Tl &lt; In &lt; Ga &lt; Al", "In &lt; Tl &lt; Ga &lt; Al", "Ga &lt; In &lt; Al &lt; Tl", "Al &lt; Ga &lt; In &lt; Tl"),
  ["D"], p("The order is due to ‘inert pair effect’"))

q(158, "Electrochemistry",
  p("Given:", r"(i) \(\mathrm{Cu^{2+} + 2e^- \longrightarrow Cu}\), \(E^\circ = 0.337\) V",
    r"(ii) \(\mathrm{Cu^{2+} + e^- \longrightarrow Cu^+}\), \(E^\circ = 0.153\) V",
    r"Electrode potential, \(E^\circ\) for the reaction, \(\mathrm{Cu^+ + e^- \longrightarrow Cu}\), will be:"),
  opts("0.90 V", "0.30 V", "0.38 V", "0.52 V"),
  ["D"], p(r"\(\mathrm{Cu^{2+} + 2e^- \longrightarrow Cu}\); \(\Delta G^\circ = -nE^\circ F = -2 \times F \times 0.337 = -0.674\) F",
           r"\(\mathrm{Cu^+ \longrightarrow Cu^{2+} + e^-}\); \(\Delta G^\circ = -nE^\circ F = -1 \times F \times -0.153 = 0.153\) F",
           r"\(\mathrm{Cu^+ + e^- \longrightarrow Cu}\); \(\Delta G^\circ = -0.521\) F \(= -nE^\circ F\); n = 1, \(E^\circ = +0.52\) V"))

at(41)

q(159, "Chemical Kinetics",
  p(r"For the reaction, \(\mathrm{N_2 + 3H_2 \longrightarrow 2NH_3}\), if \(\frac{d[\mathrm{NH_3}]}{dt} = 2 \times 10^{-4}\) mol L<sup>-1</sup> s<sup>-1</sup>, the value of \(\frac{-d[\mathrm{H_2}]}{dt}\) would be:"),
  opts(r"\(4 \times 10^{-4}\) mol L<sup>-1</sup> s<sup>-1</sup>", r"\(6 \times 10^{-4}\) mol L<sup>-1</sup> s<sup>-1</sup>",
       r"\(1 \times 10^{-4}\) mol L<sup>-1</sup> s<sup>-1</sup>", r"\(3 \times 10^{-4}\) mol L<sup>-1</sup> s<sup>-1</sup>"),
  ["D"], p(r"\(-\frac{1}{3}\frac{d[\mathrm{H_2}]}{dt} = \frac{1}{2}\frac{d[\mathrm{NH_3}]}{dt}\)",
           r"\(\frac{-d[\mathrm{H_2}]}{dt} = \frac{3}{2}\frac{d[\mathrm{NH_3}]}{dt} = \frac{3}{2} \times 2 \times 10^{-4} = 3 \times 10^{-4}\) mol L<sup>-1</sup> s<sup>-1</sup>"))

q(160, "Alcohols, Phenols and Ethers",
  p("Consider the following reaction,",
    r"ethanol \(\xrightarrow{\mathrm{PBr_3}}\) X \(\xrightarrow{\text{alc. KOH}}\) Y \(\xrightarrow[\text{(ii) } \mathrm{H_2O},\ \text{heat}]{\text{(i) } \mathrm{H_2SO_4}\ \text{room temperature}}\) Z;",
    "the product Z is:"),
  opts(r"\(\mathrm{CH_3CH_2-O-CH_2-CH_3}\)", r"\(\mathrm{CH_3-CH_2-O-SO_3H}\)", r"\(\mathrm{CH_3CH_2OH}\)", r"\(\mathrm{CH_2=CH_2}\)"),
  ["C"], p(r"\(\mathrm{CH_3CH_2OH \xrightarrow{PBr_3} CH_3CH_2Br \xrightarrow{alc.\,KOH} CH_2=CH_2}\)",
           r"\(\mathrm{CH_2=CH_2 \xrightarrow{(i)\,H_2SO_4} CH_3-CH_2-HSO_4 \xrightarrow[heat]{H_2O} CH_3CH_2OH}\)"))

at(42)

q(161, "Chemical Bonding and Molecular Structure",
  p(r"The energy absorbed by each molecule (\(\mathrm{A_2}\)) of a substance is \(4.4 \times 10^{-19}\) J and bond energy per molecule is \(4.0 \times 10^{-19}\) J. The kinetic energy of the molecule per atom will be:"),
  opts(r"\(2.2 \times 10^{-19}\) J", r"\(2.0 \times 10^{-19}\) J", r"\(4.0 \times 10^{-20}\) J", r"\(2.0 \times 10^{-20}\) J"),
  ["D"], p(r"K.E per atom \(= \frac{(4.4 \times 10^{-19}) - (4.0 \times 10^{-19})}{2} = \frac{0.4 \times 10^{-19}}{2} = 2.0 \times 10^{-20}\) J"))

q(162, "Classification of Elements and Periodicity in Properties",
  p("Amongst the elements with following electronic configurations, which one of them may have the highest ionization energy?"),
  opts(r"Ne [3s<sup>2</sup>3p<sup>2</sup>]", r"Ar [3d<sup>10</sup>4s<sup>2</sup>4p<sup>3</sup>]", r"Ne [3s<sup>2</sup>3p<sup>1</sup>]", r"Ne [3s<sup>2</sup>3p<sup>3</sup>]"),
  ["D"], p(r"Smallest atom having half filled p-sub shell has highest I<sub>0</sub> value"))

q(163, "Chemical Kinetics",
  p(r"In the reaction", r"\(\mathrm{BrO_3^-(aq) + 5\,Br^-(aq) + 6H^+ \rightarrow 3\,Br_2(l) + 3\,H_2O(l)}\). The rate of appearance of bromine (\(\mathrm{Br_2}\)) is related to rate of disappearance of bromide ions as following:"),
  opts(r"\(\frac{d[\mathrm{Br_2}]}{dt} = -\frac{5}{3}\frac{d[\mathrm{Br^-}]}{dt}\)", r"\(\frac{d[\mathrm{Br_2}]}{dt} = \frac{5}{3}\frac{d[\mathrm{Br^-}]}{dt}\)",
       r"\(\frac{d[\mathrm{Br_2}]}{dt} = \frac{3}{5}\frac{d[\mathrm{Br^-}]}{dt}\)", r"\(\frac{d[\mathrm{Br_2}]}{dt} = -\frac{3}{5}\frac{d[\mathrm{Br^-}]}{dt}\)"),
  ["D"], p(r"\(\frac{1}{3}\frac{d[\mathrm{Br_2}]}{dt} = -\frac{1}{5}\frac{d[\mathrm{Br^-}]}{dt}\)", r"\(\frac{d[\mathrm{Br_2}]}{dt} = -\frac{3}{5}\frac{d[\mathrm{Br^-}]}{dt}\)"))

at(43)

q(164, "Solutions",
  p(r"A 0.0020 m aqueous solution of an ionic compound \(\mathrm{Co(NH_3)_5(NO_2)Cl}\) freezes at \(-0.00732\) °C. Number of moles of ions which 1 mol of ionic compound produces on being dissolved in water will be (\(k_f = -1.86\) °C/m)"),
  opts("3", "4", "1", "2"),
  ["D"], p(r"\(\Delta T_f = i \times k_f \times m\)", r"\(i = \frac{\Delta T_f}{k_f \times m} = \frac{0.00732}{1.86 \times 0.002} = 2\)"))

q(165, "Chemical Bonding and Molecular Structure",
  p(r"What is the dominant intermolecular force or bond that must be overcome in converting liquid \(\mathrm{CH_3OH}\) to a gas?"),
  opts("Dipole-dipole interaction", "Covalent bonds", "London dispersion force", "Hydrogen bonding"),
  ["D"], None)

q(166, "The p-Block Elements",
  p("Which of the following oxides is <b>not</b> expected to react with sodium hydroxide?"),
  opts(r"CaO", r"\(\mathrm{SiO_2}\)", "BeO", r"\(\mathrm{B_2O_3}\)"),
  ["A"], None)

q(167, "Biomolecules",
  p("The segment of DNA which acts as the instrumental manual for the synthesis of the protein is:"),
  opts("ribose", "gene", "nucleoside", "nucleotide"),
  ["B"], None)

q(168, "Structure of Atom",
  p("Maximum number of electrons in a subshell of an atom is determined by the following:"),
  opts(r"\(2\ell + 1\)", r"\(4\ell - 2\)", r"\(2n^2\)", r"\(4\ell + 2\)"),
  ["D"], p(r"The number of sub shell is \((2\ell + 1)\). The maximum number of electrons in the sub shell is \(2(2\ell + 1) = (4\ell + 2)\)"))

at(44)

q(169, "Chemical Kinetics",
  p("Half life period of a first-order reaction is 1386 seconds. The specific rate constant of the reaction is:"),
  opts(r"\(0.5 \times 10^{-2}\) s<sup>-1</sup>", r"\(0.5 \times 10^{-3}\) s<sup>-1</sup>", r"\(5.0 \times 10^{-2}\) s<sup>-1</sup>", r"\(5.0 \times 10^{-3}\) s<sup>-1</sup>"),
  ["B"], p(r"\(t_{1/2} = \frac{0.693}{k}\); \(k = \frac{0.693}{1386} = 0.5 \times 10^{-3}\) s<sup>-1</sup>"))

q(170, "Biomolecules",
  p("Which one of the following is employed as a tranquilizer?"),
  opts("Naproxen", "Tetracycline", "Chlorpheninamine", "Equanil"),
  ["D"], None, note=EVERY)

q(171, "Electrochemistry",
  p(r"\(\mathrm{Al_2O_3}\) is reduced by electrolysis at low potentials and high currents. If \(4.0 \times 10^4\) amperes of current is passed through molten \(\mathrm{Al_2O_3}\) for 6 hours, what mass of aluminium is produced? (Assume 100% current efficiency. At. mass of Al = 27 g mol<sup>-1</sup>)"),
  opts(r"\(8.1 \times 10^4\) g", r"\(2.4 \times 10^5\) g", r"\(1.3 \times 10^4\) g", r"\(9.0 \times 10^3\) g"),
  ["A"], p(r"Total current \(= 4.0 \times 10^4 \times 6 \times 60 \times 60\) C", "96500 C liberates 9 g of Al (1 g. eq)",
           r"\((4 \times 10^4 \times 6 \times 60 \times 60)\) C liberates \(8.1 \times 10^4\) g of Al"))

q(172, "Hydrocarbons",
  p(r"Benzene reacts with \(\mathrm{CH_3Cl}\) in the presence of anhydrous \(\mathrm{AlCl_3}\) to form:"),
  opts("Chlorobenzene", "Benzylchloride", "Xylene", "Toluene"),
  ["D"], p(img(172, 44, (255, 1180, 620, 1315), "benzene reacts with CH3Cl in anhydrous AlCl3 to give toluene and HCl")))

at(45)

q(173, "Structure of Atom",
  p("Which of the following is <b>not</b> permissible arrangement of electrons in an atom?"),
  opts(r"n = 5, \(\ell\) = 3, m = 0, s = + 1/2", r"n = 3, \(\ell\) = 2, m = \(-\)3, s = \(-\) 1/2",
       r"n = 3, \(\ell\) = 2, m = \(-\)2, s = \(-\) 1/2", r"n = 4, \(\ell\) = 0, m = 0, s = \(-\) 1/2"),
  ["B"], p(r"For \(\ell\) = 2, m cannot have \(-\)3 value"))

q(174, "Equilibrium",
  p(r"The dissociation constants for acetic acid and HCN at 25°C are \(1.5 \times 10^{-5}\) and \(4.5 \times 10^{-10}\) respectively. The equilibrium constant for the equilibrium", r"\(\mathrm{CN^- + CH_3COOH \rightleftharpoons HCN + CH_3COO^-}\) would be:"),
  opts(r"\(3.0 \times 10^{-5}\)", r"\(3.0 \times 10^{-4}\)", r"\(3.0 \times 10^{4}\)", r"\(3.0 \times 10^{5}\)"),
  ["C"], p(r"\(\mathrm{CH_3COOH \rightleftharpoons CH_3COO^- + H^+}\); \(K_a = 1.5 \times 10^{-5}\)",
           r"\(\mathrm{H^+ + CN^- \rightleftharpoons HCN}\); \(\frac{1}{K_a} = \frac{1}{4.5 \times 10^{-10}}\)",
           r"\(\therefore K_a\) for \(\mathrm{CN^- + CH_3COOH \rightleftharpoons CH_3COO^- + HCN}\) is",
           r"\(\frac{1.5 \times 10^{-5}}{4.5 \times 10^{-10}} = \frac{1}{3} \times 10^5 = 3.33 \times 10^4\)"))

q(175, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Propionic acid with \(\mathrm{Br_2}\) | P yields a dibromo product. Its structure would be:"),
  opts(img(175, 45, (295, 1040, 490, 1140), "CH2COOH carbon bearing H and two Br atoms: H-CBr2-CH2COOH"),
       r"\(\mathrm{CH_2Br-CH_2-COBr}\)",
       img(175, 45, (295, 1160, 470, 1260), "CH3-CBr2-COOH, the alpha carbon bearing two Br atoms"),
       r"\(\mathrm{CH_2Br-CHBr-COOH}\)"),
  ["C"], p(r"\(\alpha\) hydrogen is substituted by bromine"))

at(46)

q(176, "Thermodynamics",
  p(r"The values of \(\Delta H\) and \(\Delta S\) for the reaction, \(\mathrm{C_{(graphite)} + CO_{2(g)} \longrightarrow 2CO_{(g)}}\) are 170 kJ and 170 JK<sup>-1</sup>, respectively. This reaction will be spontaneous at"),
  opts("910 K", "1110 K", "510 K", "710 K"),
  ["B"], p(r"\(\Delta G = \Delta H - T\Delta S\)", r"\(0 = (170 \times 10^3\ \mathrm{J}) - T(170\ \mathrm{JK^{-1}})\)", "T = 1000 K",
           r"For spontaneity, \(\Delta G\) is \(-\)ve", "Hence T should be &gt; 1000 K"))

q(177, "Solutions",
  p("Copper crystallises in a face-centred cubic lattice with a unit cell length of 361 pm. What is the radius of copper atom in pm?"),
  opts("157", "181", "108", "128"),
  ["D"], p(r"\(a\sqrt{2} = 4r\)", r"\(r = \frac{a \times 1.414}{4} = \frac{361 \times 1.414}{4} = 128\) pm"), note=SOLID)

q(178, "Amines",
  p("Predict the product:",
    img(178, 46, (255, 920, 740, 990), "N-methylaniline, C6H5-NHCH3, plus NaNO2 plus HCl gives product")),
  opts(img(178, 46, (290, 1010, 460, 1120), "N-methyl-N-nitroaniline, benzene ring bearing N(CH3)-NO2"),
       img(178, 46, (665, 1000, 925, 1160), "a mixture of ortho and para nitroso-N-methylaniline, benzene ring bearing NHCH3 and NO"),
       img(178, 46, (290, 1170, 460, 1280), "N-hydroxy-N-methylaniline, benzene ring bearing N(OH)-CH3"),
       img(178, 46, (665, 1170, 860, 1280), "N-nitroso-N-methylaniline, benzene ring bearing N(CH3)-N=O")),
  ["D"], p(r"Secondary amine with (\(\mathrm{NaNO_2}\) + HCl) gives a nitroso product"))

at(47)

q(179, "Alcohols, Phenols and Ethers",
  p(r"\(\mathrm{H_2COH \cdot CH_2OH}\) on heating with periodic acid gives:"),
  opts(r"2 HCOOH", r"\(\mathrm{CHO-CHO}\) (two CHO groups joined to each other)", r"2 \(\mathrm{H_2C=O}\) (formaldehyde)", r"2 \(\mathrm{CO_2}\)"),
  ["C"], p(r"\(\mathrm{CH_2OH{-}CH_2OH \xrightarrow{HIO_4} CH_2O + CH_2O}\)"))

q(180, "Chemical Bonding and Molecular Structure",
  p("According to MO theory which of the following lists ranks the nitrogen species in terms of increasing bond order?"),
  opts(r"\(\mathrm{N_2^{2-} \lt N_2^- \lt N_2}\)", r"\(\mathrm{N_2 \lt N_2^{2-} \lt N_2^-}\)", r"\(\mathrm{N_2^- \lt N_2^{2-} \lt N_2}\)", r"\(\mathrm{N_2^- \lt N_2 \lt N_2^{2-}}\)"),
  ["A"], p(r"Bond order \(\mathrm{N_2}\) = 3", r"\(\mathrm{N_2^-}\) = 2.5", r"\(\mathrm{N_2^{2-}}\) = 2.0"))

q(181, "The d- and f-Block Elements",
  p(r"Out of \(\mathrm{TiF_6^{2-}}\), \(\mathrm{CoF_6^{3-}}\), \(\mathrm{Cu_2Cl_2}\) and \(\mathrm{NiCl_4^{2-}}\) (Z of Ti = 22, Co = 27, Cu = 29, Ni = 28) the colourless species are:"),
  opts(r"\(\mathrm{Cu_2Cl_2}\) and \(\mathrm{NiCl_4^{2-}}\)", r"\(\mathrm{TiF_6^{2-}}\) and \(\mathrm{Cu_2Cl_2}\)", r"\(\mathrm{CoF_6^{3-}}\) and \(\mathrm{NiCl_4^{2-}}\)", r"\(\mathrm{TiF_6^{2-}}\) and \(\mathrm{CoF_6^{3-}}\)"),
  ["B"], p(r"\(\mathrm{Cu_2Cl_2}\) (\(\mathrm{Cu^+}\) = 3d<sup>10</sup>)", r"\(\mathrm{TiF_6^{2-}}\) (\(\mathrm{Ti^{4+}}\) = 3d<sup>0</sup>)"))

at(48)

q(182, "Equilibrium",
  p("Which of the following molecules acts as a Lewis acid?"),
  opts(r"\(\mathrm{(CH_3)_2O}\)", r"\(\mathrm{(CH_3)_3P}\)", r"\(\mathrm{(CH_3)_3N}\)", r"\(\mathrm{(CH_3)_3B}\)"),
  ["D"], p(r"\(\mathrm{(CH_3)_3B}\) is electron deficient"))

q(183, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The IUPAC name of the compound having the formula \(\mathrm{CH \equiv C - CH = CH_2}\) is:"),
  opts("1-butyn-3-ene", "but-1-yne-3-ene", "1-butene-3-yne", "3-butene-1-yne"),
  ["C"], None)

q(184, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following compounds will exhibit cis-trans (geometrical) isomerism?"),
  opts("Butanol", "2-Butyne", "2-Butenol", "2-Butene"),
  ["D"], p(img(184, 48, (255, 540, 640, 690), "cis-2-butene with both CH3 groups on the same side of the double bond and trans-2-butene with the CH3 groups on opposite sides")))

q(185, "Coordination Compounds",
  p("Which of the following does <b>not</b> show optical isomerism?"),
  opts(r"\(\mathrm{[Co(NH_3)_3Cl_3]^0}\)", r"\(\mathrm{[Co(en)Cl_2(NH_3)_2]^+}\)", r"\(\mathrm{[Co(en)_3]^{3+}}\)", r"\(\mathrm{[Co(en)_2Cl_2]^+}\) (en = ethylenediamine)"),
  ["A"], None)

q(186, "Biomolecules",
  p("Structures of some common polymers are given. Which one is <b>not</b> correctly presented?"),
  opts("Neoprene " + img(186, 48, (305, 975, 640, 1095), "polymer repeat unit: -CH2-C(Cl)=CH-CH2-CH2- with the Cl on the second carbon, bracketed with subscript n"),
       "Terylene " + img(186, 48, (300, 1135, 725, 1195), "polymer repeat unit: -OC-C6H4-COOCH2-CH2-O- bracketed with subscript n"),
       r"Nylon 66 \(\mathrm{[NH(CH_2)_6\,NH\,CO\,(CH_2)_4-CO-]_n}\)",
       r"Teflon \(\mathrm{(CF_2-CF_2)_n}\)"),
  ["A"], p("Correct representation is", img(186, 49, (495, 215, 770, 335), "neoprene repeat unit: -CH2-C(Cl)=CH-CH2- bracketed with subscript n")), note=POLY)

at(49)

q(187, "Equilibrium",
  p(r"The ionization constant of ammonium hydroxide is \(1.77 \times 10^{-5}\) at 298 K. Hydrolysis constant of ammonium chloride is:"),
  opts(r"\(6.50 \times 10^{-12}\)", r"\(5.65 \times 10^{-13}\)", r"\(5.65 \times 10^{-12}\)", r"\(5.65 \times 10^{-10}\)"),
  ["D"], p(r"\(K_h = \frac{K_w}{K_b} = \frac{1 \times 10^{-14}}{1.77 \times 10^{-5}} = 5.65 \times 10^{-10}\)"))

q(188, "Alcohols, Phenols and Ethers",
  p("Consider the following reaction:", r"Phenol \(\xrightarrow{\text{Zn dust}}\) X \(\xrightarrow[\text{Anhydrous } \mathrm{AlCl_3}]{\mathrm{CH_3Cl}}\) Y \(\xrightarrow{\text{Alkaline } \mathrm{KMnO_4}}\) Z,", "the product Z is:"),
  opts("Benzaldehyde", "Benzoic acid", "Benzene", "Toluene"),
  ["B"], p(img(188, 49, (255, 830, 840, 965), "phenol with Zn gives benzene, benzene with CH3Cl and anhydrous AlCl3 gives toluene, toluene with alkaline KMnO4 gives benzoic acid")))

q(189, "Electrochemistry",
  p(r"The equivalent conductance of \(\frac{M}{32}\) solution of a weak monobasic acid is 8.0 mhos cm<sup>2</sup> and at infinite dilution is 400 mhos cm<sup>2</sup>. The dissociation constant of this acid is:"),
  opts(r"\(1.25 \times 10^{-6}\)", r"\(6.25 \times 10^{-4}\)", r"\(1.25 \times 10^{-4}\)", r"\(1.25 \times 10^{-5}\)"),
  ["D"], p(r"\(\alpha = \frac{\Lambda}{\Lambda_\infty} = \frac{8.0}{400} = 2 \times 10^{-2}\)",
           r"\(K_a = \frac{C\alpha^2}{(1 - \alpha)} \approx C\alpha^2 = \frac{1}{32} \times (2 \times 10^{-2})^2 = 1.25 \times 10^{-5}\)"))

at(50)

q(190, "The p-Block Elements",
  p("The straight chain polymer is formed by:"),
  opts(r"hydrolysis of \(\mathrm{CH_3SiCl_3}\) followed by condensation polymerisation", r"hydrolysis of \(\mathrm{(CH_3)_4Si}\) by addition polymerisation",
       r"hydrolysis of \(\mathrm{(CH_3)_2SiCl_2}\) followed by condensation polymerisation", r"hydrolysis of \(\mathrm{(CH_3)_3SiCl}\) followed by condensation polymerisation"),
  ["C"], None)

q(191, "Thermodynamics",
  p("From the following bond energies:", r"H – H bond energy: 431.37 kJ mol<sup>-1</sup>", r"C = C bond energy: 606.10 kJ mol<sup>-1</sup>",
    r"C – C bond energy: 336.49 kJ mol<sup>-1</sup>", r"C – H bond energy: 410.50 kJ mol<sup>-1</sup>", "Enthalpy for the reaction,",
    img(191, 50, (255, 645, 620, 775), "ethene plus H-H gives ethane, drawn with all C-H bonds"), "will be:"),
  opts(r"\(-243.6\) kJ mol<sup>-1</sup>", r"\(-120.0\) kJ mol<sup>-1</sup>", r"\(553.0\) kJ mol<sup>-1</sup>", r"\(1523.6\) kJ mol<sup>-1</sup>"),
  ["B"], p(r"\([(4 \times 410.5) + 606.1 + 431.3] - [(6 \times 410.5) + 336.49] = -120.0\) kJ mol<sup>-1</sup>"))

q(192, "Some Basic Concepts of Chemistry",
  p("10 g of hydrogen and 64 g of oxygen were filled in a steel vessel and exploded. Amount of water produced in this reaction will be:"),
  opts("3 mol", "4 mol", "1 mol", "2 mol"),
  ["B"], p(r"\(\mathrm{H_2 + \frac{1}{2}O_2 \longrightarrow H_2O}\)", r"\(\mathrm{H_2}\): \(\frac{10}{2}\) = 5 mol; \(\mathrm{O_2}\): \(\frac{64}{32}\) = 2 mol",
           "Oxygen is the limiting agent. Hence 4 mole of water formed"))

q(193, "The p-Block Elements",
  p("Among the following which is the strongest oxidising agent?"),
  opts(r"\(\mathrm{Br_2}\)", r"\(\mathrm{I_2}\)", r"\(\mathrm{Cl_2}\)", r"\(\mathrm{F_2}\)"),
  ["D"], None)

at(51)

q(194, "Chemical Bonding and Molecular Structure",
  p(r"In which of the following molecules / ions \(\mathrm{BF_3}\), \(\mathrm{NO_2^-}\), \(\mathrm{NH_2^-}\) and \(\mathrm{H_2O}\), the central atom is sp<sup>2</sup> hybridized?"),
  opts(r"\(\mathrm{NH_2^-}\) and \(\mathrm{H_2O}\)", r"\(\mathrm{NO_2^-}\) and \(\mathrm{H_2O}\)", r"\(\mathrm{BF_3}\) and \(\mathrm{NO_2^-}\)", r"\(\mathrm{NO_2^-}\) and \(\mathrm{NH_2^-}\)"),
  ["C"], None)

q(195, "Hydrocarbons",
  p(r"Nitrobenzene can be prepared from benzene by using a mixture of conc. \(\mathrm{HNO_3}\) and conc. \(\mathrm{H_2SO_4}\). In the mixture, nitric acid acts as a/an:"),
  opts("acid", "base", "catalyst", "reducing agent"),
  ["B"], p(r"\(\mathrm{HONO_2 + H_2SO_4 \longrightarrow NO_2^+ + H_2O + HSO_4^-}\)", "Nitric acid acts as a base by accepting a proton."))

q(196, "Coordination Compounds",
  p("Which of the following complex ions is expected to absorb visible light?"),
  opts(r"\(\mathrm{[Ti(en)_2(NH_3)_2]^{4+}}\)", r"\(\mathrm{[Cr(NH_3)_6]^{3+}}\)", r"\(\mathrm{[Zn(NH_3)_6]^{2+}}\)", r"\(\mathrm{[Sc(H_2O)_3(NH_3)_3]^{3+}}\)"),
  ["B"], p(r"\(\mathrm{Cr^{3+}}\) in the complex has unpaired electrons in the d orbital"))

q(197, "Equilibrium",
  p(r"What is the \(\mathrm{[OH^-]}\) in the final solution prepared by mixing 20.0 mL of 0.050 M HCl with 30.0 mL of 0.10 M \(\mathrm{Ba(OH)_2}\)?"),
  opts("0.40 M", "0.0050 M", "0.12 M", "0.10 M"),
  ["D"], p(r"No. of m. equivalent of HCl = \(20 \times 0.05 = 1.0\)", r"No. of m. equivalent of \(\mathrm{Ba(OH)_2}\) = \(30 \times 0.1 \times 2 = 6.0\)",
           "After neutralization, no. of milli equivalents in 50 ml. of solution = (6 – 1) = 5",
           r"No. of m. equivalent of \(\mathrm{OH^-}\) is 5 in 50 ml", r"\(\mathrm{[OH^-]} = \frac{5}{50} = 0.1\) M"))

at(52)

q(198, "Haloalkanes and Haloarenes",
  p(r"Trichloroacetaldehyde, \(\mathrm{CCl_3CHO}\) reacts with chlorobenzene in presence of sulphuric acid and produces:"),
  opts(img(198, 52, (295, 285, 560, 485), "carbon bearing H and three 4-chlorophenyl groups"),
       img(198, 52, (675, 340, 935, 470), "carbon bearing OH, Cl and two 4-chlorophenyl groups"),
       img(198, 52, (295, 505, 575, 605), "two 4-chlorophenyl groups joined to a CH carbon that carries a CCl3 group"),
       img(198, 52, (675, 490, 935, 600), "carbon bearing Cl, CH2Cl and two 4-chlorophenyl groups")),
  ["C"], None)

q(199, "Chemical Kinetics",
  p(r"For the reaction A + B \(\longrightarrow\) products, it is observed that:",
    "(a) on doubling the initial concentration of A only, the rate of reaction is also doubled and",
    "(b) on doubling the initial concentrations of both A and B, there is a change by a factor of 8 in the rate of the reaction.",
    "The rate of this reaction is given by:"),
  opts(r"rate = k [A] [B]<sup>2</sup>", r"rate = k [A]<sup>2</sup> [B]<sup>2</sup>", r"rate = k [A] [B]", r"rate = k [A]<sup>2</sup> [B]"),
  ["A"], p("When concentration A is doubled, rate is doubled. Hence order with respect to A is one.",
           "When concentrations of both A and B are doubled, rate increases by 8 times hence total order is 3",
           r"\(\therefore\) rate = k [A]<sup>1</sup> [B]<sup>2</sup>", "order = 1 + 2 = 3"))

q(200, "Biomolecules",
  p("Which of the following hormones contains iodine?"),
  opts("testosterone", "adrenaline", "thyroxine", "insulin"),
  ["C"], None, note=EVERY)

paper.save()
