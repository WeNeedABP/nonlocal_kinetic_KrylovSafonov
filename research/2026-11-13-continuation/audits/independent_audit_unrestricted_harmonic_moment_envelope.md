# Independent audit of the unrestricted harmonic moment envelope

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Verdict: **NO_GAP_FOUND**, within the Section 6 extension audited here.

Exact source:
research/2026-11-13-continuation/notes/fixed_floor_posterior_legality_for_complete_ballistic_current.md,
PRC-L v2, blob 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049.

I fetched and read the complete v2 source. This audit focuses on the NEW
Section 6, at /root's request, and reconstructs the needed moment-envelope
algebra and its compatibility with the earlier fixed-floor estimates.
It does not replace the separate full audit of v1's binary legality proof.
The source's stated dependencies NLA, BTR-H, HRP and HRP-N were read in
their exact versions during the present investigation.

## 1. Bounded targets preserve the uniform OUTPUT estimates

At a fixed physical time U(t,x,v) is a bounded variable of the physical
parent, independent of the auxiliary noises before conditioning.
Differentiating an output moment with respect to F or D acts only on
the Gaussian/rho observation kernel, not on U.

In the quotient for u_U=m_1/m_0, the numerator relative derivatives
therefore have the same conditional Hermite/bounded-rho-score bounds
as the indicator numerator, because 0<=U<=1. The denominator is
unchanged. Conditional Holder/Jensen and the same noise-shift
likelihood consequently give the stated fixed-epsilon output Lp,
small-translation, strong-PV and residual L2 estimates for u_U.
No classical derivative of U is used in that uniform assertion.

The h(F) factor still cancels from the quotient. Positive parent mass
gives positive m_0 at every output, since the two noise densities and
the fixed weights are positive.

## 2. Time L1 absolute continuity is a separate fixed-stage claim

For k=0,1,2 the actual moment density is the original-law expectation
of U^k times the same observation kernel, with h outside.
The explicit kernel time derivative cancels its kinetic transport.
Thus its weak forward derivative is precisely PCL18:
\[
 h\int[K_t T(U^k)+L_q(U^kK_t)]\,dM_t
     +h\int U^kK_t\,dB_t.
\]
The original population evolves under q; it is not evolved under Q_S.

At one classical NLA stage, the bounded velocity derivatives of U,
bounded small canonical drift and bounded complete large Q_S rate
make L_QS U bounded. The harmonic equation then makes T U bounded,
even though the separate v dot grad_x term need not have a uniform
global bound on its own. T(U^2)=2U T U is bounded as well.

For the paired small original marks, the output-L1 norm of the
second velocity derivative of U^k K_t is finite with a fixed-stage
constant: U and its first two velocity derivatives are bounded, the
g derivatives are relatively bounded, and the Gaussian/rho derivative
L1 norms are finite. The small mark integral is paid by
int_(|w|<=1)|w|^2 nu<infinity.

For large marks, 0<=U^k<=1 gives an output-L1 difference bound
g(v+w)+g(v)<=2. The complete original large Levy mass is finite.
The source mass is finite. Thus the weak identity has an integrable
L1 right side and provides the claimed absolutely continuous L1
moment curves. These time-legality constants may depend on the
classical stage; Section 6 correctly does not use them as uniform
native error constants.

## 3. Gradient and chain rule on the moment cone

For each output,
\[
 0\le m_2\le m_1\le m_0,\qquad m_1^2\le m_0m_2.
\]
This is the convex cone of the first three moments of a finite
measure supported in [0,1]. The perspective m_1^2/m_0 is convex,
so m_2-m_1^2/m_0 is concave and homogeneous of degree one.

On m_0>0 its gradient is exactly
(u_U^2,-2u_U,1), bounded by structural constants on the cone.
The integrand extends continuously by zero at the origin and is
Lipschitz on the cone, for example by integrating this bounded
gradient along cone segments.

At an L1 differentiability time the concavity supporting-plane
inequalities sandwich the difference quotients. On positive-density
outputs, convergence of the moment vector gives convergence of
the bounded gradient; pairing with the fixed L1 derivative passes
by uniform integrability, with tails treated in that same finite
L1 measure. The derivative remainder is o(1). This is the stated
L1-curve chain rule and requires no global Frechet differentiability
at the cone boundary.

The zero-population boundary has zero continuous risk. It does not
require a derivative of an undefined posterior there. One-color or
zero-variance moment fibers at positive m_0 still have the displayed
bounded gradient.

## 4. Exact original-versus-natural action and the source sign

Insert PCL18 into the gradient pairing. The explicit field terms are
\[
 K_t[T(U^2)-2u_U T U]=2K_t(U-u_U)T U.
\]
Linearity combines the original collision terms into
L_q[(U-u_U(O))^2 K_t], with u_U(O) frozen at the output during
that parent-generator action. The source combines into the literal
squared loss of the SAME unrestricted predictor.

After integrating output and changing only the auxiliary observation
variables, the receiving test is exactly
U(t,x,v+w)-u_U(F+tau w,D+w), with the full receiving factor G(v+w).
Reversing t=T-tau and using T U=-L_QS U gives PCL19:
\[
 B_U'=E_N[2(U-u_U)L_{Q_S}U
             -G^{-1}L_q\{G(U-\widehat u_U)^2\}]-S_U.
\]
This keeps the original q action, the distinct Student-natural
harmonic generator Q_S, the reaction through the complete original
product, and every large receiver. No generator is silently identified
with the other.

No derivative of u_U in time appears: its elimination is the exact
moment-envelope chain rule. This does not justify inserting that
posterior into a separate weak formula requiring such derivatives.

## 5. Native replacement and inherited forms

The uniform fixed-epsilon residual L2 estimate, paired with the
ordinary HRP value/square projection, gives PCL20 by Cauchy--Schwarz
on the actual observation/time/horizon measure. Its cost
C_epsilon sqrt(d_j) is independent of fixed-stage U derivatives.

HRP-N's small and full large receiving transfers use the parent's
Gamma_QS U and the endpoint identity G Q_G=q G_+, so they apply to
this bounded unrestricted predictor as stated. The needed posterior
small-square/PV integrability is supplied by the fixed-floor estimates.
The differentiated target remains U throughout.

Finally, comparing each of the two bounded Bayes minimizers in the
other risk proves |B_U-B_I|<=2 E_N|U-I|. The literal product-source
comparison is valid for any predictor, so its positive binary floor
survives the existing initial U error. This introduces no sharp
spatial modulus for U and no new source law.

## 6. Scope

Section 6 rigorously removes the finite-dictionary envelope requirement
at each fixed positive Gaussian width. Its time legality is proved at
each classical stage, while its output-score and native replacement
bounds are uniform at that fixed width. This separation of constants
is essential and is explicitly maintained.

The covariance/spatial-residual sign and any shrinking-floor control
remain open. No Lp time derivative of the unrestricted posterior is
claimed. No material gap was found in the audited extension.
