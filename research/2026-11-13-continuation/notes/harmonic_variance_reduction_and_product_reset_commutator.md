# Harmonic conditional variance retains a full square; the product-reset commutator remains

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **HVR**, version 1.
Status: new exact ledger and auxiliary current estimate; independent audit
requested. The same-law harmonic-adjoint realization and its native
counted-reward input must be checked at their stated use point. The
source-minus-square bound in Section 8 is OPEN.

This note uses TRUE conditional variance of a bounded harmonic reward
adjoint. It retains the full physical square, rather than estimating
the live-field cross separately. A product-reference refit then pays
the remaining physical terms without any derivative of the row. The
literal source is still present and has an exact commutator form.

## 1. Actual law, harmonic field, and explicit interfaces

Use the BSC natural Markov law on a fixed pre-reward strip, with
immutable bit I, original observed birth coordinate s, ordinary phase
law mu_c, and ordinary spatial marginal m_c. Suppress s in formulas;
all conditional expectations and integrals retain that coordinate.
Physical age is c, the focal horizon is L, and tau=L-c.

The actual velocity row is
\[
 Q(c,z,w)=q(c,z,w){g(v+w)\over g(v)},\qquad
 \nu(dw)=|w|^{-d-\sigma}dw.
\]
It has the GSR/BSC properties: bounded small even part, small odd
part O(|w|), uniformly bounded complete large-mark rate, and the
structural lower tempered row. No claim says Q is even.

Let Pi replace velocity by the actual constant-rate receiver
\(\eta(v)=c\langle v\rangle^{-2(d+\sigma)}\), leaving x and the
immutable record unchanged. Thus
\[
 {\cal B}_c=\Pi\mu_c=m_c\otimes\eta,\qquad
 \mu_0={\cal B}_0.
\]
For one constant h>0 use the SEEDED pure recent population
\[
 \nu_h(c)=e^{-c/h}\mu_c+
 \int_0^c h^{-1}e^{-u/h}{\cal B}_{c-u}Q^g_{c-u,c}\,du.
 \tag{HVR1}
\]
Every postarrival mark remains. Its exact source is
\(({\cal B}_c-\nu_h)/h\). The later reset timestamp is latent.

Let \(Y\in[0,1]\) be one deterministic spatial reward functional
supported strictly after this strip, on the SAME actual continuation.
Assume its bounded classical Markov adjoint U is available at the
fixed classical stage:
\[
 U(c,z)=E_{c,z}Y,\qquad 0\le U\le1,\qquad
 {\cal G}U:=(\partial_c+v\cdot\nabla_x+{\cal L}_Q)U=0
 \tag{HVR2}
\]
before the reward. U is common to the tags. Its global fixed-stage
classical construction for the natural row is a separate interface;
it is not obtained by silently transferring a Bellman solution from
another generator. The exact formulas below may first be localized
at this classical stage.

The quantitative native input, when invoked, is
\[
 E[(1+N_H/a)|Y-I|]\le D_\alpha,
 \tag{HVR3}
\]
where N is the genuine rate-a reset count and H includes the reward.
For the standard logarithmic conclusion below one needs
\(D_\alpha\le C\alpha\), together with the SAME ordinary spatial
decoder's original linear fidelity and normalized alpha modulus.
A different error exponent or a different law is not silently
inserted.

## 2. Harmonic calibration gives uniform-age fidelity directly

Since I is measurable in the past and binary,
\[
 |U(c,Z_c)-I|=E[|Y-I|\mid{\cal F}_c].
 \tag{HVR4}
\]
This is exact, not an application of a maximal inequality.

The actual adapted weight of HVR1 is
\[
 L_h(c)=e^{-c/h}+(ah)^{-1}\sum_{S\le c}e^{-(c-S)/h}.
\]
For h<=1, on a fixed strip [0,A],
\[
 \int_0^A L_h(c)\,dc\le h+N_A/a\le1+N_H/a.
\]
Consequently
\[
 \int_0^A E_{\nu_h(c)}|U(c,Z)-I|\,dc
 =E\!\left[|Y-I|\int_0^A L_h(c)\,dc\right]
 \le D_\alpha ,
 \tag{HVR5}
\]
uniformly in h. The seed is included. No reset time is revealed
to the observation.

There is also literal product-receiver fidelity. Campbell's formula
and the strong Markov identity at the actual reset receiver give
\[
 \int_0^A E_{{\cal B}_c}|U(c,Z)-I|\,dc
 ={1\over a}E\sum_{S\le A}|U(S,Z_S)-I|
 ={1\over a}E[N_A|Y-I|]\le D_\alpha .
 \tag{HVR6}
\]
All full receivers, including an exit-causing receiver when the
original continuation includes it, remain in this formula.

HVR3 itself can be derived from a valid count-weighted spatial
reward estimate on this SAME law: for a deterministic reward
\(Y=\int a_{\rm r}(t)\theta(t,X_t)dt\), binary affinity gives
\(|Y-I|=\int a_{\rm r}|\theta-I|\). The future count beyond t has
conditional mean \(a(H-t)\). Hence count-weighted fidelity with
N_t, plus ordinary fidelity, supplies the final-count version.
The actual native construction must supply those inputs; this
paragraph is not a claim that smoothing preserves them automatically.

## 3. True variance and its exact full physical ledger

Keep the original TBC observation
\[
 O=X+\tau V+W_\tau^{\rm copy},
\]
whose copy row is \(A_0\ell(w)\), \(\ell(w)=\langle w\rangle^{-d-\sigma}\).
Let P be its uncolored output density under \(\nu_h(c)\), and put
\[
 u(y)={E_{\nu_h}[U(c,Z)k_\tau(y-X-\tau V)]\over P(y)},\qquad
 {\cal V}_h=E_{\nu_h,{\rm copy}}|U-u(O)|^2.
 \tag{HVR7}
\]
This is actual conditional variance. It is not the homogeneous
functional \(B^U=\int P u(1-u)\). Their difference is
\[
 B^U-{\cal V}_h=E_{\nu_h}U(1-U)\ge0.
 \tag{HVR8}
\]
Write \(\varepsilon_h(c)=E_{\nu_h(c)}|U-I|\).
If \(B^I_h\) is the binary Brier risk of I on this same observation,
then
\[
 |{\cal V}_h-B^I_h|\le2\varepsilon_h(c).
 \tag{HVR9}
\]

For an actual mark w at sender z and copied output y, set
\[
 \Delta U=U(c,x,v+w)-U(c,x,v),\qquad
 \Delta u=u(y+\tau w)-u(y).
\]
The full square and copy square are
\[
 {\cal D}_h=E_{\nu_h,{\rm copy}}\int Q(z,w)|\Delta U-\Delta u|^2\nu(dw),
 \quad
 {\cal C}_h=E_{\nu_h,{\rm copy}}\int A_0\ell(w)|\Delta u|^2\nu(dw).
 \tag{HVR10}
\]
The true source term is
\[
 {\cal S}_h^U={ {\cal V}_h-
 E_{{\cal B}_c,{\rm copy}}|U(c,Z)-u(O)|^2\over h}.
 \tag{HVR11}
\]

The exact reverse-age identity is
\[
 \boxed{\quad
 {d{\cal V}_h\over d\tau}
 =2E_{\nu_h,{\rm copy}}[(U-u){\cal L}_Q^z u]
       -{\cal D}_h+{\cal C}_h+{\cal S}_h^U .
 \quad}
 \tag{HVR12}
\]
Here \({\cal L}_Q^z\) shifts y by tau w, with the original symmetric-PV
convention and the natural odd action retained.

To verify the identity, differentiate
\(E_{\nu_h}U^2-\int P u^2\). Reverse physical evolution contributes
\(-E_{\nu_h}\Gamma_QU\) to the first term, since GU=0.
The posterior-information derivative contributes the passive
current plus \(2E Q\Delta U\Delta u\). The physical squares combine
exactly as
\[
 -\Gamma_Q u-\Gamma_Q U+2Q\Delta U\Delta u
       =-\Gamma_Q(U-u\hbox{ along the paired mark}).
\]
The copy square is positive in reverse age. The copy's mean term
vanishes because its row is independent of the latent sender and
\(E[U-u\mid O]=0\). The physical mean term in HVR12 does NOT vanish:
Q depends on the latent state. This is the covariance that must
be retained.

For a general classical live F, HVR12 has the additional term
\(-2E[(F-u_F){\cal G}F]\). In particular a pre-reward Bellman V
with \({\cal G}V=-J\) contributes \(+2E[(V-u_V)J]\), with no
automatic favorable sign. HVR2 is used precisely here.

## 4. Two elementary energy-refit bounds

Let \(R_i={\cal B}_{c,i}H_\tau\) be the TRUE product output with
the IMMUTABLE color I, and let \(v=R_1/(R_0+R_1)\). This reference
posterior is different from the source's posterior of U.

BSC/RPI give
\[
 \delta:=\|P^I-R\|_{\rm col,1}\le Ch/\tau,\qquad h\le\tau.
\]
The product scores are
\[
 |Dv|\le C\tau^{-1}v(1-v),\quad
 |D^2v|\le C\tau^{-2}v(1-v).
 \tag{HVR13}
\]
The TBC relative scores give
\(|Du|\le C/a_\tau\), \(|D^2u|\le C/a_\tau^2\),
\(a_\tau=\tau^{1+1/\sigma}\). These bounds use \(0\le U\le1\),
not derivatives of U.

Put d=u-v and \(e=\int P|d|\). Posterior refitting gives
\[
 e\le\varepsilon_h+2\delta.
 \tag{HVR14}
\]
For the actual SMALL physical row, TGL gives the signed density
\(A_1^{\rm sm}\) the absolute bound
\(|A_1^{\rm sm}|\le CP/\tau\). The posterior derivative bounds,
the bounded small even row, and its O(|w|) odd part give
\[
 |{\cal L}_{Q,{\rm sm}}^z d(y)|\le C/\tau.
\]
For example split the even integral at
\(|w|=\tau^{1/\sigma}\); the two parts are
\(C(\tau/a_\tau)^2\tau^{(2-\sigma)/\sigma}\) and \(C/\tau\).
The odd integral, including the logarithmic case sigma=1, is also
at most \(C/\tau\).

The exact square identity now gives
\[
 \begin{split}
 E_{\nu_h,{\rm copy}}\Gamma_{Q,{\rm sm}}d
 &=\int d^2 A_1^{\rm sm}-2E[d{\cal L}_{Q,{\rm sm}}^z d]\\
 &\le {C\over\tau}\int P|d|={Ce\over\tau}.
 \end{split}
 \tag{HVR15}
\]
No derivative of Q is taken. The same proof for the FULL constant
copy row uses TGL's full paired-generator bound and yields
\[
 E_{\nu_h,{\rm copy}}\Gamma_{\rm copy}d\le Ce/\tau .
 \tag{HVR16}
\]

One additional product-kernel estimate is useful. With
\(\eta(z)=c\langle z\rangle^{-2(d+\sigma)}\),
\[
 \int\ell(w)|\delta_w^2\eta(z)|\,\nu(dw)\le C\eta(z).
 \tag{HVR17}
\]
For |w|<=1 use relative second derivatives and bounded-shift
comparison. For |w|>1 the measure density is bounded by a constant
times eta(w), and eta*eta<=C eta: split the convolution into
\(|y|\ge|z|/2\) and \(|z-y|\ge|z|/2\).
Rescaling eta_tau and convolving with the positive k_tau preserves
HVR17, as does convolution with each m_{c,i}. Hence
\(|{\cal L}_{\rm copy}R_i|\le C R_i\).

For the product posterior's OWN output law, its copy energy equals
\[
 E_R\Gamma_{\rm copy}v
 =\sum_{i=0}^1\int(i-v)^2{\cal L}_{\rm copy}R_i
 \le C B(R).
\]
The equality follows from the constant-row information identity;
it keeps both colors. Also \(\Gamma_{\rm copy}v(y)\le C\)
pointwise, from HVR13 for small marks and the finite copy tail.
Thus, on the recent output,
\[
 E_P\Gamma_{\rm copy}v\le C[B^I_h+\delta].
 \tag{HVR18}
\]
This is not a false pointwise tail bound by \(v(1-v)\).

## 5. All other physical terms are paid while the full square remains

For a test predictor g, let
\[
 T_{\rm sm}(g)=\int[2gA_U^{\rm sm}-g^2A_1^{\rm sm}].
\]
TGL gives \(|A_U^{\rm sm}|\le CP_U/\tau\), so, holding the actual
recent senders fixed,
\[
 |T_{\rm sm}(u)-T_{\rm sm}(v)|\le Ce/\tau.
 \tag{HVR19}
\]
Since \(T_{\rm sm}(g)=2E(U-g)L_{Q,\rm sm}g-E\Gamma_{Q,\rm sm}g\),
HVR15 and \(\Gamma u\le2\Gamma v+2\Gamma d\) imply
\[
 2E(U-u)L_{Q,\rm sm}u
 \le2E(U-v)L_{Q,\rm sm}v+E\Gamma_{Q,\rm sm}v+Ce/\tau.
\]
The product scores show
\(|L_{Q,\rm sm}v|\le Cv(1-v)\) and
\(\Gamma_{Q,\rm sm}v\le Cv^2(1-v)^2\).
For binary I,
\[
 |U-v|v(1-v)\le |I-v|^2+|U-I|.
\]
The source-refit identities bound the first term's expectation by
\(B_h^I+C\delta\). They similarly bound \(E_Pv(1-v)\).
Therefore the entire small mean term is at most
\(CB_h^I+C(\varepsilon_h+\delta)/\tau\).

For the COMPLETE large physical tail,
\(|L_{Q,\rm tail}u|\le C\). Conditional on O,
\(E|U-u|\le2u(1-u)\), because U belongs to [0,1].
Thus its mean term is at most \(CB^U\le C(B_h^I+\varepsilon_h)\).
No receiving density is substituted for an ordinary occupation.

Finally HVR16 and HVR18 give
\({\cal C}_h\le CB_h^I+C(\varepsilon_h+\delta)/\tau\).
Substitute these bounds into HVR12 and use HVR9:
\[
 \boxed{\quad
 {d{\cal V}_h\over d\tau}
 \le C{\cal V}_h+{Ch\over\tau^2}
       +{C\varepsilon_h(L-\tau)\over\tau}
       +{\cal S}_h^U-{\cal D}_h .
 \quad}
 \tag{HVR20}
\]
The ENTIRE nonnegative \({\cal D}_h\) in HVR10 remains. It was not
spent in any Young inequality. This is a stronger retained ledger
than estimating the live cross and the U jump energy separately.

## 6. Fine face, coarse face, and the paid errors

Assume now that the exact native interfaces in Section 1 give
\(D_\alpha\le C\alpha\), on the same law as the original
theta_alpha product classifier. RPI supplies its product fine
budget and, for
\[
 Z_\alpha\le\min(c_*/\alpha,\alpha^{-1/2}),\quad
 \tau_{\min}=e^{-Z_\alpha},\quad
 h_\alpha=\sqrt\alpha\,\tau_{\min}^2,
\]
its pure-recent immutable fine budget on [z0,Z_alpha].

HVR5 and c=L-tau imply, uniformly at each deterministic tau in the
fine strip,
\(\int_{L_0}^{2L_0}\varepsilon_{h_\alpha}(L-\tau)dL\le C\alpha\).
HVR9 therefore adds at most \(C\alpha Z_\alpha\) to the fine
integral. At c=0 it changes the positive coarse face by at most
\(2E|Y-I|\le C\alpha\). Both faces remain available for
\({\cal V}_{h_\alpha}\).

For GAC's cap \(G(Z_\alpha)\le\alpha^{-1/4}\), the two positive
error terms in HVR20 have full location-weighted costs
\[
 \int_L\int_{\tau_{\min}}^L{\cal G}(\tau){Ch_\alpha\over\tau^2}
       d\tau\,dL\le C\alpha^{1/4}\tau_{\min},
\]
\[
 \int_L\int_{\tau_{\min}}^L{\cal G}(\tau)
       {C\varepsilon_{h_\alpha}(L-\tau)\over\tau}d\tau\,dL
 \le C\alpha[1+Z_\alpha G(Z_\alpha)]\le C\alpha^{1/4}.
 \tag{HVR21}
\]
The second inequality is Tonelli on the common physical strip;
it does not require a pointwise-in-time near-bit estimate.

All source ages, floors, and observation parameters are fixed
before any original classical/exit passage. The fixed-stage U
construction and HVR3 must be justified in that order. If their
error is only \(D_\alpha\to0\), the variance-replacement terms
instead have their explicit \(D_\alpha Z_\alpha G(Z_\alpha)\)
cost. No linear-alpha premise is manufactured from that weaker fact.

## 7. An exact product-reset commutator represents the source

Let \(D_h(c)=\nu_h(c)-{\cal B}_c\) as uncolored phase measures.
Since \(\partial_c\mu_c={\cal A}_c^*\mu_c\),
\[
 (\partial_c-{\cal A}_c^*+1/h)D_h
       ={\cal C}_c,\qquad D_h(0)=0,\qquad
 {\cal C}_c=({\cal A}_c^*\Pi-\Pi{\cal A}_c^*)\mu_c.
 \tag{HVR22}
\]
This identity is distributional; Pi does not commute with kinetic
transport.

At a fixed smooth classical stage, dual Duhamel gives, for an
admissible bounded test phi,
\[
 {1\over h}\langle D_h(c),\phi\rangle
 =\int_0^c h^{-1}e^{-(c-r)/h}
       \langle{\cal C}_r,Q^g_{r,c}\phi\rangle\,dr.
 \tag{HVR23}
\]
For a rough limiting row this formula is only invoked through a
justified prelimit/weak duality passage; it does not assert that an
arbitrary distribution can be fed into an unconstructed semigroup.

Use in HVR23 the CURRENT deterministic loss test
\[
 \phi(z)=\int k_\tau(y-x-\tau v)
                     |U(c,z)-u(y)|^2dy .
\]
The result is exactly \({\cal S}_h^U\). The test posterior is held
fixed inside this backward leg. No future random quantity is
inserted into an incoming compensator.

For a smooth compact test phi, write
\(\bar\phi(x)=\int\eta(v)\phi(x,v)dv\) and
\(j_c(dx)=\int v\,\mu_c(dx,dv)\). The actual natural first moment
makes j meaningful. Directly,
\[
 \begin{split}
 \langle{\cal C}_c,\phi\rangle
 ={}&\int m_c(dx)\int\eta(v)
        [v\cdot\nabla_x\phi+L_Q\phi](x,v)\,dv\\
    &-\int j_c(dx)\cdot\nabla_x\bar\phi(x).
 \end{split}
 \tag{HVR24}
\]
Equivalently its transport part is
\(\eta\,\operatorname{div}_x j_c-v\eta\cdot\nabla_xm_c\),
and its collision part is \(L_Q^*(m_c\eta)\).

Thus averaging short age does not turn the source into a small
field-work term. The exponential average in HVR23 has order-one
mass. It contains ordinary spatial flux and the product receiver's
transport/dilation, together with the actual collision commutator.

The unseeded PRS population would have \(D_h(0)=-{\cal B}_0\)
and an additional decaying seed term. HVR uses the seed needed for
the original positive coarse face.

## 8. Exact open obligation and scope

Let \(v_U\) be the posterior of U under the TRUE product source,
and let \({\cal V}_{\cal B}^U\) be its true conditional variance.
Conditional least squares gives the exact source decomposition
\[
 {\cal S}_h^U
 ={ {\cal V}_h-{\cal V}_{\cal B}^U
        -\int R(y)|u(y)-v_U(y)|^2dy\over h}.
 \tag{HVR25}
\]
Unlike the immutable reference v in Section 4, \(v_U\) need not
have product posterior scores: U is a function of the receiving
velocity. No independent-color receiver is asserted for it.

The new remaining signed expression is
\[
 {\cal S}_{h_\alpha}^U-{\cal D}_{h_\alpha}.
 \tag{HVR26}
\]
A bound for HVR26 by
\([A_{\alpha,L}+\Gamma(\tau)]{\cal V}_{h_\alpha}d\tau+de\),
with GAC's tight horizon clocks, reciprocal-divergent amplification,
and vanishing weighted error, would close the same contradiction
using Section 6. Such a bound is NOT established here.

The harmonic property cancels the separate live drift in the
physical variance ledger. The exact square absorbs the cross
algebraically. Neither statement removes the source commutator
or makes its covariance vanish. Short-leg harmonic innovations
can themselves contribute to the source at order one after its
division by h. Their relation to HVR26 must be proved with the
full source chronology.

Sources used at their precise scopes:
BSC v2 88882729ae4723847f06e644d59d3a4c33dbae9e;
TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc;
TGL e667ac43b34b61b50d2e313fbb5fff8040d355d8
(root audit 723968ea603e80ce7c9e381fa7f827ec5cfe0ae8);
RPI c97e547dc218923932421673fae4909986dfd7c8
(independent audit 5b190c0400a56147da09be595944cd38c9cefc77);
CWF 41e902b8db9f8a77f6255e2abbb16c97e4156c9e;
GAC 369338011ea2f0a62edd4920776cbb9245f73264.
PRS a4c9988beb299fcb0e447214e0084da541f98a5b motivates keeping
recent fidelity separate from instantaneous work, but HVR4--6
give their own exact harmonic calibration and do not import a
different law's Bellman field.
