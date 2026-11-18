# Terminal conditioning debit and the sharp prior heat scale

18 November 2026. ECD29 v1. A consequence of the unconditioned prior comparison and a statistical obstruction to a relative transfer using only trajectory entropy. The application to the original kinetic families requires their own coarse-to-fine comparison. This note does not establish a multi-horizon kinetic comparison or settle the target.

## A terminal comparison for the actual discarded populations

Let \(P_i\) be the original color laws, \(C_i\) terminal path events, \(s_i=P_i(C_i)>0\), and \(Q_i=P_i(\,\cdot\,|C_i)\). At each of two observations \(m=0,1\) use exactly the same observation on the retained and original paths, including any independent observation kernel. Their unnormalized retained observations are \(\eta_i^m=s_iQ_i^m\); discarded observations are \(f_i^m=P_i^m-\eta_i^m\). Use the Brier functional
\[
 B^m_P(a)=\int T(dP_0^m,e^a dP_1^m),\qquad T(x,b)=\frac{xb}{x+b};
\]
all densities can be taken relative to any common dominating measure. Define \(B^m_\eta\) in the same way, and \(\Delta_m=B^m_P-B^m_\eta\ge0\).

Assume the original experiment has the prior heat comparison \(B_P^1\ge S_V B_P^0\), with \(S_V g(a)=E[g(a-V+\sqrt{2V}G)]\), \(G\) standard normal. Then
\[
 B_\eta^1(a)\ge S_V B_\eta^0(a)+S_V\Delta_0(a)-\Delta_1(a).        \tag{1}
\]
This follows by substitution and linearity. Every probability in the difference comes from the original experiment and its own event. The formula applies at deterministic asynchronous clocks whenever the unconditioned comparison is established there. If independent increments of the prior heat comparison have clocks \(V_j\), the resulting clock is \(V=\sum_j V_j\). For random clocks, (1) can be used conditionally on a clock realization when its hypotheses hold there; passing to an unobserved mixture requires its own comparison.

For each output location at a fixed prior and observation let \(R=d\eta_0+e^a d\eta_1\) and \(S=df_0+e^a df_1\) be the retained and discarded mixture densities. Write \(u_R=e^a d\eta_1/R\) and \(u_S=e^a df_1/S\) for their respective posteriors, with arbitrary values for a zero denominator. The exact integrand of the deletion debit is
\[
 S u_S(1-u_S)+\frac{RS}{R+S}(u_R-u_S)^2 .                          \tag{2}
\]
The cross term is set to zero at \(R+S=0\). Indeed \(T= P u(1-u)\) and the total posterior is the mixture of \(u_R,u_S\) with weights \(R,S\). The variance identity gives (2). In particular the debit is bounded above by
\[
 \int [u_R^2\,df_0+e^a(1-u_R)^2\,df_1].                            \tag{3}
\]
The difference between this integrand and (2) is \(S^2(u_R-u_S)^2/(R+S)\). The terminal charge therefore can exploit where discarded paths are observed, whether the discarded subpopulations overlap, and whether their posterior agrees with the retained posterior.

Since the slopes in (3) are bounded by one, \(\Delta_1(a)\le(1-s_0)+e^a(1-s_1)\). Moreover \(B_\eta^m(a)=s_0 B_Q^m(a+\log(s_1/s_0))\). The heat commutes with prior translation, so (1) gives the simpler normalized bound
\[
 B_Q^1(a)\ge S_V B_Q^0(a)-\frac{1-s_0}{s_0}
                     -e^a\frac{1-s_1}{s_1}.                         \tag{4}
\]
The coefficient is one and both charges use only the actual endpoint. For rare discarded events their odds equal the conditioning entropy \(-\log s_i\) to first order. CHB29 also gives a local physical evolution with the actual non-even correction and the global entropy debit. Formula (1) is a separate endpoint consequence and retains the signed coarse deletion gain.

## The maximum over every fixed prior and positive prior mixtures

For probability colors, joint concavity and homogeneity of \(T\) give
\(0\le B_P^0(a)\le F(a)=e^a/(1+e^a)\). Equality is attained by identical coarse observations. Let \(G_V\) be the centered Gaussian convolution of variance \(2V\). Direct completion of the square gives
\[
 S_V B_P^0(a)=e^{a/2-V/4}
       \big(G_V*(e^{-\,\cdot/2}B_P^0)\big)(a).                      \tag{5}
\]
Here \(e^{-b/2}F(b)=[2\cosh(b/2)]^{-1}\) is integrable and symmetric decreasing about zero. Its convolution against \(G_V\) is also symmetric decreasing, by representing each factor by its nested interval level sets. Dividing (5) by \(1+e^a=2e^{a/2}\cosh(a/2)\) thus shows
\[
 \sup_a\frac{S_V B_P^0(a)}{1+e^a}
 \ \le\ \frac{S_V F(0)}2
 \ \asymp\ (1+V)^{-1/2} e^{-V/4}.                                  \tag{6}
\]
For \(V\ge1\) the upper bound follows from the Gaussian density supremum and integrability, and the lower bound for \(F\) by integrating on \([-1,1]\). Continuity and positivity cover \(0\le V\le1\). Identical coarse observations attain the upper bound in the middle at \(a=0\). No positive mixture of priors improves the maximum in (6) relative to an equal debit at both colors. For unequal positive debit bounds \(d_0,d_1\) the same completion, using \(d_0+e^a d_1\ge2e^{a/2}\sqrt{d_0d_1}\), gives the upper bound \(C(1+V)^{-1/2} e^{-V/4}/\sqrt{d_0d_1}\) for the corresponding ratio. This allows genuinely one-sided debit information to enter separately.

## A sharp abstract experiment with independent coordinate clocks

Take identical trivial coarse observations. Conditional on the bit, reveal independent Gaussian coordinates in any order or at any separately fixed times. Coordinate \(j\) has law \(N(0,1)\) under color zero and \(N(\sqrt{2V_j},1)\) under color one. For \(V=\sum_j V_j>0\), the full terminal log likelihood \(Z=\sum_j(\sqrt{2V_j}Y_j-V_j)\) is \(N(-V,2V)\) under color zero and \(N(V,2V)\) under color one. Thus before conditioning its terminal Brier is exactly \(E_0 F(a+Z)=S_V F(a)\).

Take \(C_0=\{Z<0\}\), \(C_1=\{Z>0\}\) on the actual full terminal record. Both retained probabilities are \(1-q_V\), where \(q_V=\Phi_{\mathrm N}(-\sqrt{V/2})\) and \(\Phi_{\mathrm N}\) denotes the standard normal distribution function. The conditioned terminal observations are disjoint and both trajectory entropies are \(-\log(1-q_V)\asymp V^{-1/2}e^{-V/4}\) as \(V\to\infty\). The coarse observation remains identical after conditioning. For every prior, its original terminal Brier is bounded by the error \(q_V(1+e^a)\) of the single fixed sign rule. At zero prior this is of exactly the order in (6). If a strictly positive fine-observation kernel is required, add independent normal noise of scale \(\epsilon\) to the terminal score after conditioning. The sign error on the retained records tends to zero as \(\epsilon\downarrow0\) for every fixed clock, by the absence of a score atom at zero.

This statistical example makes no claim about the kinetic compensator or the native support features. It shows that prior choice, tensor clocks and a scalar conditioning entropy alone cannot force a positive fine overlap above their absolute heat scale, even from maximal coarse overlap. A stronger native conclusion from (1) requires a property of the actual posterior-weighted discarded populations, a gain in the original comparison, or another same-experiment input.

Inputs: CHB29 v1 9b98e47240abd426029b7097b24ac028823cd1d3, PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c, TKH29 v1 de834fc8372a05a0fb96099c6ce5b2cd486bbc49. Independent review requested for ECD29.
