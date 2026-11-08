# Native decoder transfer at the finite-proposal clock scale

Date: 2026-11-08. Author: /root/cohort_decoder.
Abbreviation: DCT. Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
The exact target remains unresolved. This is an observable-specific actual-law
comparison, not a comparison for arbitrary tests, a fixed-age core-uniform
estimate, or an unobserved velocity-carrier theorem.

## 1. Exact inputs and what changes

The following sources and their stated audits were read:

| Source | Git blob | Scope used |
|---|---|---|
| ../../2026-11-04-window/regularization_upper_core_ordered_envelopes.md (OEG) | 071c35ad2341df54ff0f8a12f5eabbf892149953 | Ordered Galilean envelopes, literal constant-core laws, global range correction, full receiving curvature, sharp gap and true exits. |
| ../../2026-11-04-window/core_audit_upper_core_ordered_envelopes.md | 773db4293cc75a30f91356ff98d740dc1dbdb43f | Matching independent review of OEG. |
| ../../2026-11-05-native-overlap/notes/krylov_actual_core_palm_final_block_comparison.md (QPS) | cce1a32869d96a2932e4f4aefadfd079130d4699 | Actual source split and Palm insertion; exact translation only when the background finite clock is empty after insertion. |
| ../../2026-11-05-native-overlap/audits/root_audit_constant_core_palm_comparison_and_power.md | fea3063017039fb2f0b650303f4706560264723c | Matching QPS/QPE review. |
| ../../2026-11-05-native-overlap/notes/krylov_actual_own_field_source_cohort_budget.md (QOC) | 617affca3c5a2a761eb3aa143c6b5f3201bb4f9b | Nonnegative corrected deficits and their actual-law receiving budget. |
| ../../2026-11-05-native-overlap/audits/root_audit_own_field_source_cohort_budget.md | 4951a4c7e9423cbf60f0be7e0b95c03b3af72a57 | Matching QOC review. |
| ../../2026-11-05-native-overlap/notes/krylov_actual_core_palm_native_decoder_gate.md (QPD) | 4a6b337eb1df522ac9150b041a67d0f05e910099 | Exact distinction between a spatial decoder and an affine velocity carrier. |

QPS pays a spatial total-variation translation by a longer additive-core
smoothing block. DCT instead uses a deterministic stability property of a
particular native decoder. No spatial density or velocity observation is
needed. The clock interval is just the source age, not a longer block.

Fix the original OEG parameters: horizon T, b>=1, core radius 0<r<=1,
native exponent alpha and then sufficiently large classical index n.
Write kappa_0=2-sigma. Each tag i has its OWN literal conservative law
P_i, its true validity exit zeta_n, and the original OEG envelope

    F_0=H_n,    F_1=G_n,    Y_i=(1-2i)F_i+i.

Let q(x,v)=(1+|x|^2+|v|^2)^(beta/4), with the fixed
0<beta<min(1,sigma) of QOC. Its correction gives

    U_i=Y_i+K_T alpha q+epsilon_n >=0.                   (DCT1)

All full receiving values and the OEG cutoff remain unchanged. The actual
rows may differ between the tags. QOC11 and its Lyapunov bound give

    int_0^T E_i[1_{t<zeta_n} U_i(t,Z_t)]dt
       + E_i int_0^{T wedge zeta_n} W_i(t,Z_t)dt <= C_T D_n,
    int_0^T E_i q(Z_t)dt <= C_T,                         (DCT2)

where W_i=int |delta_w^2 F_i| nu(dw), and

    D_n=alpha(1+b r^(2-sigma))+epsilon_n+eta_n+o_n(1).

Every allowance is nonnegative and vanishes in the preceding native-index
limit at fixed parameters. Conservative phase moments and the actual exit
probabilities have the same OEG order.

Split the fixed independent actual source channel kappa g(w)dw dt as in
QPS1--2, with g a compactly supported probability density and

    |w|<=B_g on its support,    B_g>=1.

The remaining additive core is translation invariant. All other potential
proposals, including the original source channel, have total rate

    Lambda_r <= C(1+r^(-sigma)).                        (DCT3)

No conditioning on a fully revealed infinite inner path is used. An actual
source event may carry a causal post-mark factor 0<=a_s<=a_*. The cohort
may also retain the genuine birth and terminal stops. These factors only
decrease the positive upper comparison below.

## 2. A semiconcave low set has a deterministic spatial buffer

Here is the elementary estimate needed instead of QPS's spatial TV bound.
Let u>=0 on an open region and be L-semiconcave there, meaning that every
local supergradient p at x obeys

    u(y)<=u(x)+p dot(y-x)+(L/2)|y-x|^2

whenever the joining segment lies in the semiconcavity region. Suppose
B(x,sqrt(2u(x)/L)) is contained in that region, with L>0. Taking

y=x-sqrt(2u(x)/L) p/|p|

and using nonnegativity proves

    |p|<=sqrt(2L u(x)).

For u(x)=0 the same conclusion follows by sending an arbitrary small
radius to zero. Consequently, for an admitted displacement z,

    u(x+z) <= (sqrt(u(x))+sqrt(L/2)|z|)^2.               (DCT4)

This proof uses a semiconcave supergradient, not pointwise C^1 regularity.
The bound is local with a specified buffer; no uniform semiconcavity of
OEG's distant cutoff is asserted.

In particular, fix delta>0 and put

    ell_* = sqrt(delta/(8L)).

If x has enough buffer for B(x,ell_*) and for the segment to x+z, then

    u(x)<=delta/16,    |z|<=ell_*
              ==> u(x+z)<=delta/4.                     (DCT5)

Both the radius needed to bound the supergradient at a low point and the
admissible displacement are no larger than ell_*.

## 3. Corrected receiving averages supply one stable native decoder

Fix R>=1 before the native-index limit. On a spatial box Omega_n where
all velocities c in B_R and the required spatial buffer lie in the
uncut valid envelope region, define

    u_i(t,x)=fint_{B_R} U_i(t,x,c) dc.                   (DCT6)

Use growing boxes with a fixed larger buffer, chosen after all preceding
parameters. Let Omega_n^- be an interior box at distance at least
2ell_*+1 from the boundary. The true validity boxes may be chosen inside
this interior while still exhausting phase space. The relevant exit
probabilities therefore tend to zero in the same native order.

The original inf convolution H_n is 2alpha b-semiconcave in physical x;
1-G_n has the same upper second-difference bound. This follows directly
from the Galilean quadratic penalties, since a pure x increment is a
pure first-coordinate increment in (x-tv,v). The x Hessian of q is
bounded above by a fixed constant, uniformly in x,v. Thus both means
in (DCT6) are nonnegative and L-semiconcave on Omega_n, where

    L=C_T alpha b.                                     (DCT7)

The constant is independent of R,r,n,b>=1. Only the untouched region is
used in (DCT7); multiplying the envelopes by their distant cutoff has
not been claimed to preserve this constant globally.

For definiteness choose

    delta = (1-M_(alpha,b,T))/2 >0,

using OEG16's native-index limiting bound, and then choose n large
enough that G_n-H_n<=1-delta on the required valid receiving region.
The two corrections have the same positive q and epsilon_n, so

    u_0+u_1 = fint_{B_R}[1+H_n-G_n+2K_T alpha q+2epsilon_n]
                    >=delta.                          (DCT8)

The two sets {u_0<=delta/4} and {u_1<=delta/4} are disjoint. Choose one
Borel decoder A_n(t,x) in [0,1] equal to i on the i-th set, and define
it arbitrarily elsewhere, including outside Omega_n. This is a new
threshold choice on the same actual fields; it is not silently
identified with OEG's clipped-mean decoder.

Define the nested old bad set

    B_i(t)={x outside Omega_n^-}
                 union {x in Omega_n^-: u_i(t,x)>delta/16}.       (DCT9)

The same old-law risk as OEG is available for these smaller good sets:

    sum_i int_0^T P_i(X_t in B_i(t))dt
       <= C_T[R^sigma D_n/delta + R^(-sigma)] + e_n,     (DCT10)

where e_n is a nonnegative true-exit/localization allowance tending to
zero at fixed preceding parameters. Any occurrence of e_n/delta may
instead be absorbed into D_n/delta.

To prove (DCT10), take a fixed positive even integrable J with
J(w) comparable to (1+|w|)^(-d-sigma) and J<=C nu. Even pairing gives

    int J(w) U_i(t,x,v+w)dw
        <= C[U_i(t,x,v)+W_i(t,x,v)+alpha q(x,v)].

When |v|<=R, the density of the uniform receiver ball B_R is at most
C R^sigma times J(c-v). Integrate this inequality along the original
pre-exit law and use (DCT2). Markov at delta/16 gives the first term;
the stable upper velocity tail gives R^(-sigma). On the complement of
the true validity event use the probability of exit, not a raw deficit
bound on a changed or stopped denominator. This establishes the stated
conservative old-reference estimate without clipping away semiconcavity.

## 4. Actual Palm transfer over the source's own age

For uniform ages define the actual alive cohort

    nu_(i,h)(t)=E_i sum_{s<t, s source}
      a_s 1_{s<zeta_n,t<zeta_n}
       h^(-1)1_{0<t-s<h} delta_(X_t,V_t).               (DCT11)

Set

    h_* = ell_*/B_g = B_g^(-1)sqrt(delta/(8L)).

For 0<h<=h_*, and with the fixed spatial buffer just specified,

    nu_(i,h)(t)(|A_n(t,x)-i|)
       <= kappa a_*[P_i(X_t in B_i(t))+Lambda_r h/2],
                    0<=t<=T.                          (DCT12)

There is no extra initial physical-time strip. In particular,

    sum_i int_0^T nu_(i,h)(t)(|A_n-i|)dt
      <= C_[T,g,kappa,a_*]
          [R^sigma D_n/delta+R^(-sigma)+h(1+r^(-sigma))]
             + C e_n.                                 (DCT13)

### Exact coupling proof

The independent source Poisson insertion formula rewrites the unweighted
cohort at t as kappa times the age average of the actual law with a forced
source mark w at s=t-u. All later acceptance decisions in that inserted
law are recomputed from its changed history. Bounded causal source and
terminal factors are removed only in this positive upper bound.

Couple that actual inserted law with the original background law, using
the same history before s, the same additive core, and the same independent
background finite proposals after s. On the event that there is NO
background finite proposal in (s,t], the exact endpoints differ by

    (X_t^ins,V_t^ins)=(X_t+u w,V_t+w).                  (DCT14)

This statement is restricted to that event. It uses translation invariance
of the additive core and the absence of any subsequent acceptance decision.
The forced source point is not counted in the background clock.

If the old endpoint lies outside B_i(t), then u_i(t,X_t)<=delta/16. Since
u<=h<=h_* and |w|<=B_g, (DCT5) gives u_i(t,X_t+uw)<=delta/4. Hence the
new decoder is exactly i. This proves that the inserted decoder error is
bounded by the old nested-threshold bad indicator plus the indicator of
at least one background proposal after s. The latter has probability

    1-exp(-Lambda_r u)<=Lambda_r u.

The old indicator is integrated under the actual original conservative
law; intersecting with the no-proposal event only decreases it. Averaging
u over (0,min(h,t)) gives mean contribution at most h/2 and total age mass
at most one. This proves (DCT12) for all t, including t<h.

True exit values and the original future feedback have not been changed.
The alive restrictions merely select a submeasure of the Palm construction.
The old reference remains conservative throughout.

### Exponential and other probability ages

For any probability age density k with mean at most h, the identical proof
on u<=h_* gives

    nu_(i,k)(t)(|A_n-i|)
      <=kappa a_*[P_i(X_t in B_i(t))+Lambda_r h
                                +int_(h_*)^infinity k(u)du].    (DCT15)

For k(u)=h^(-1)exp(-u/h), the last term is exp(-h_*/h). Compactly
supported ages need only their support to lie in [0,h_*]. No curvature
injection estimate is used here, and no damping formula for an arbitrary
age density is asserted.

## 5. Native limits and the improved age regime

The new stability condition is precisely

    L h^2 B_g^2 <= delta/8.

By OEG17 and the definition of delta,

    delta/alpha -> D_(b,T)/2,       D_(b,T) comparable to log b.

Thus h and the other fixed parameters can be chosen BEFORE the native
limits so that, with a strict numerical margin,

    b h^2 B_g^2 <= c_T D_(b,T).                         (DCT16)

For uniform ages, first n goes to infinity at fixed alpha,b,r,h,R, and
then alpha goes to zero. Equations (DCT13) and (DCT16) give

    limsup_alpha limsup_n sum_i int_0^T
                 nu_(i,h)(t)(|A_n-i|)dt
      <= C_T [R^sigma(1+b r^(2-sigma))/D_(b,T)
                       +R^(-sigma)+h(1+r^(-sigma))].   (DCT17)

The two requirements in a simultaneous core limit are

    h r^(-sigma) ->0,       b h^2 / log b ->0,           (DCT18)

or a sufficiently small fixed bound in the second condition. For example
let r=b^(-a), a>1/(2-sigma), and h=r^B with

    B>sigma,       2aB>1.

Then optimize R exactly as in OEG. The resulting decoder error is

    <= C_T[(log b)^(-1/2)+b^(-a(B-sigma))],              (DCT19)

after the stated native limits. This retains the original logarithmic
exponent rather than applying Holder to a relative Lp comparison.
If a>max{1/(2-sigma),1/(2sigma)}, any B>sigma meets both strict conditions.
The additional width condition must not be omitted when sigma is small
and a is chosen near its lower bound.

For exponential ages choose the same strict power conditions; h_*/h then
tends to infinity and the extra tail in (DCT15) tends to zero. The age
restriction is still essential: DCT does not compare a fixed positive-age
cohort uniformly as r tends to zero.

## 6. Optional extension to paid ancestral source histories

This subsection requires, as an explicit additional input, the ESH
weighted own-field estimate at a fixed theta>0:

    E_i int_0^{T wedge zeta_n} exp(theta N_t)(U_i+W_i)dt
                         <= C_theta D_n,               (DCT20)

together with the corresponding fixed-horizon polynomial moments and
true-exit control under that weight. Here N counts the ACTUAL independent
source channel. ESH supplies these estimates when

    (exp(theta)-1) kappa C_g <= c_0,

using the same source-count tilt and original actual law. Its reviewed
mathematical source is cohort_exponential_source_history_ledger.md,
original blob 1900d6fc5a15c311f17a3e63d588c96c8c39c9b5; the subsequent
single-character TeX repair does not change that argument.

Give each birth the weight exp(theta N_(s-))a_s in (DCT11). On the same
no-background-proposal event used above, the incoming ancestral count
is exactly the background terminal count N_t. Therefore the old error
term in (DCT12) becomes

    E_i[exp(theta N_t) 1_{X_t in B_i(t)}].

On the complementary clock event, independence of future proposals from
the past gives an upper bound exp((exp(theta)-1)kappa T)Lambda_r u for
the ancestral-weighted error. Thus (DCT12)--(DCT19) retain their forms
with constants depending also on theta.

For clarity, the weighted receiver and velocity-tail estimates needed
in (DCT10) are legitimate: the exponential source likelihood changes
only this finite channel's rate by exp(theta). The enlarged actual row
still has fixed stable bounds. Its Lyapunov and maximal-tail estimates
therefore have the same R^(-sigma) form; the deterministic compensator
factor is bounded on [0,T]. Equation (DCT20) pays its receiving means.
No future row is tilted inside the actual cohort definition.

## 7. What is still missing

DCT transfers a specific COMMON SPATIAL DECODER to each tag's own recent
source cohorts, with exact physical position and without velocity
observation. It does not identify the source bases for the two different
laws or give a common component between them.

In particular its old post-gap error is still of order (log b)^(-1/2),
whereas h is a negative power of b. Dividing (DCT19) by h is unpaid.
Nor does the decoder identify a velocity-affine carrier: diffuse receiving
velocities can all retain one color. QPD's unobserved error e_r=o(h)
therefore remains a separate obligation. The improvement from a longer
smoothing block to the finite-proposal clock scale does not prove that
obligation.

The next executable action is to use this buffered decoder directly in
an actual source/transport communication identity whose error is not
divided by h, or to obtain an independent quantitative carrier estimate.
Any such identity must retain the original static tag, actual feedback,
full receiving tails and true exit conventions.
