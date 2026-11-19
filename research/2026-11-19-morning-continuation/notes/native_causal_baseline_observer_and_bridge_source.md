# The causal observer on the actual path and its exact bridge-source term

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **CBO32**, version 1.
Status: proved actual-path representation and full source identity;
independent audit requested. No posterior maximal domination or native
source closure is asserted.

## 1. Sources and the precise question

Use the actual ODP32 finite-stage law, source
`alternative_original_drift_preserving_feedback_history.md`, blob
`9edd85a43b8cd33bbb186cfeefc1c6de509875ac`. Its full constant-ell
stable baseline plus finite accepted proposals is retained. Use the
ETO32 observer at `c9866016b67dfda3a48b3d67e39fb32f3cf51401`, with
independent audit `6638bdd6c7b40d26703aa4b88d61ba2a2dcb997c`, and
ERK32 at `223869adf863fdf10c981bca93d44ca80ecd050d`, with audit
`1684747c350aca0a3cad10f436ed17097f2fc237`. These complete sources
were read. The source question is CCP32's final section, source
`75a96ee2c5b4177a8e13d84e6085c67cc70ae114`, independently audited
at `9a4ac9c155c6e0ba6726072a4f17549b50f38b3c`: can the actual
current-state loss be bounded by a conditional predictor of a small
terminal loss on the SAME original source filtration?

The maintained approach/current-state indexes and relevant current
observer notes were searched for the specific future-baseline and
initial-enlargement construction. No exhaustive novelty claim is made.
The product-rule cross term below is already present analytically in
the native live-current ledger; the contribution here is an exact
actual-path and filtration interpretation, not a new sign estimate.

Fix `1<sigma<2`, a horizon T, and the m=0 ETO parameters b,c, with
`0<b<ell`. Work first on `0<=t<=T-h0` for a fixed `h0>0`. All source
stops, receiver values, full physical marks and fixed-stage errors are
those of the original ODP/ZDH law. Its conservative continuation is
kept after exit. Write `Z_t=(X_t,V_t)` and use the convention
`dX_t=V_t dt`. If the particular native research law is written with
`dX_t=-V_t dt`, first set `C_t=-V_t`, transform the coefficient to
`q(t,x,-c,-w)`, and transform every feature by the same velocity
reflection. Then `dX_t=C_t dt`, ellipticity and increment evenness
are unchanged, and the calculations below apply with C renamed V.
Original position, source/exit times, and complete original receiving
fibers are unchanged; the velocity receivers are reflected bijectively.
This convention change does not replace an original law by another
occupation measure on the unreflected profile.

## 2. A deterministic baseline split and one actual observation process

Set `h=T-t` and

    beta_t(w)=b exp[-|w|/(c (T-t)^(1/sigma))].          (CBO1)

The full additive constant-ell stable noise can be split into two
independent symmetric additive noises with time-dependent rows beta_t
and ell-beta_t. This is an ordinary deterministic Poisson thinning;
both rows are nonnegative and even. Retain the same finite accepted
proposals above this split. The resulting physical process has exactly
the previously constructed row q and law, not a newly substituted law.
Denote the beta-noise velocity process by L^beta and put

    C_t=int_0^t ((T-r)dL^beta_r,dL^beta_r),
    N_t=C_T-C_t.

The full small-mark integrals are compensated symmetrically. They exist
in L2 locally; the exponentially tempered outer marks have finite
moments. Define the terminal-coordinate observation

    O_t=(X_t+(T-t)V_t,V_t)+N_t.                     (CBO2)

Conditional on the ORIGINAL full source filtration at time t, N_t is
independent of that filtration. Its deterministic law is the true
remaining baseline increment law. If

    R_h(a,b)=(a-hb,b),

then `R_h N_t` has precisely the ETO m=0 law K_h. Indeed its phase
Levy measure is

    int_0^h beta_(t+u)(w) (D_(-u))_*nu(dw)du
       =b int_0^h exp[-|w|/(c s^(1/sigma))]
                                    (D_(s-h))_*nu(dw)ds,
    D_s w=(s w,w),

after the substitution s=h-u. Therefore

    R_h O_t=Z_t+R_h N_t,
    Law(R_h O_t | original F_t)=K_h translated by Z_t. (CBO3)

Here `original F_t` denotes the original filtration; N_t denotes the
future baseline increment. No original phase density is asserted.

The physical forecast has jump `(h w,w)` at each velocity jump and
has no continuous transport increment between jumps. At a beta-noise
jump the same vector is removed from N_t. Consequently these jumps
CANCEL EXACTLY in O_t. The remaining increments of O are precisely
the residual physical jumps, mapped to `(h w,w)`. This is a pathwise
semimartingale identity, obtained with full paired truncations and then
their L2 limit. It does not identify the residual jump coefficient as
a function of O alone.

## 3. The increasing enlargement has a genuine bridge correction

Let `J_t(a,b)=K_h(a-hb,b)` be the density of the remaining terminal-
coordinate baseline noise. This formula has determinant one. ETO
gives a positive smooth density at every h>0. The variables O_t become
adapted if the original filtration is initially enlarged by C_T.
Under a regular conditional law given `C_T=c0`, the beta-noise jump
intensity at a pre-jump time is

    beta_t(w) r_t(c0,w) nu(dw)dt,
    r_t(c0,w)=J_t(c0-C_(t-)-D_h w)/J_t(c0-C_(t-)).   (CBO4)

The residual additive noise and proposal clocks were independent of
the beta-noise before this conditioning. Their predictable rules still
use the same actual state; they acquire no analogous likelihood factor.

For completeness CBO4 follows directly by conditioning a baseline
jump on an annulus: its occurrence changes the remaining required
terminal increment from c0-C_(t-) to that vector minus D_h w. The
ratio of their positive future densities is exactly r_t. Applying
this to finite annuli and increasing their union gives the full
compensator, with the compensated small-mark drift retained.

For a bounded smooth physical feature g, the actual enlarged-filtration
generator therefore differs from the original generator by

    Corr_t^(c0) g(z)
      =int beta_t(w)[r_t(c0,w)-1]
                         [g(t,z+D0 w)-g(t,z)]nu(dw),
    D0 w=(0,w).                                     (CBO5)

This formula includes the bridge drift created by symmetric small-mark
compensation. Near zero both differences are O(|w|), so their product
is integrable for sigma<2. At a fixed positive age the denominator
J_t is positive and the outer integrals are finite by boundedness of
g, boundedness of the shifted J_t, and the finite outer beta measure.
Localizing the conditioning variable and state first makes these
justifications uniform; then use the actual conditional law.

Thus CCP's original optional source inequality cannot simply be
reused under the enlarged filtration with the same drift. Its full
signed correction is CBO5. Likewise, conditioning on the entire
future baseline path is not a legitimate way to declare the old
source generator unchanged.

## 4. Averaging the bridge correction is the exact live product term

Fix an original live sender z and a bounded smooth output loss
`a_i(y)` at this time and age. It may be the ACTUAL current-population
optimized Brier loss. Define its original backprojection

    A_i(z)=int K_h(xi) a_i(z+xi)dxi.                (CBO6)

Condition on the original filtration, and average CBO5 over the true
future baseline density J_t, multiplying by the SAME loss
`a_i(z+R_h N_t)`. A change of variables in the positive density term,
using `R_h D_h w=D0 w`, gives exactly

    E_beta[a_i(z+R_h N_t) Corr_t^(C_T) g_i(z)]
       =int beta_t(w) [g_i(z+D0w)-g_i(z)]
                            [A_i(z+D0w)-A_i(z)]nu(dw)
       =Gamma_beta_t(g_i,A_i)(z).                  (CBO7)

There is NO factor one half: Gamma here is the complete product-rule
remainder `L(gA)-g LA-A Lg`, whose full even-mark representation is
the integral of the product of first differences. Smoothness and
boundedness give the O(|w|^2) small-mark bound; outer beta integrability
justifies the full interchange. Actual Brier losses lie in [0,1] and
are smooth locally at every positive age, because their convolved
denominator is positive. Their global derivatives need not be bounded.
For CBO7 this is harmless: convolution with K_h gives A_i bounded
and smooth, with derivatives controlled by the L1 derivatives of K_h;
the native g_i derivatives are localized at the actual sender. Thus
one first localizes the sender and conditioning variables, and uses
boundedness for the full outer marks. Approximation can be used before
removal of the positive age floor.

Without the output loss the conditional mean of the correction is zero,
because `int [J_t(f-D_h w)-J_t(f)]df=0`. The nonzero term in CBO7 is
therefore a genuine correlation between the same output decision and
the same original receiving feature. It is not a new pointwise source
defect, and it is not paid merely by the unweighted zero mean.

This identifies exactly the first-difference live cross term that
appears in the analytic native current. In particular an absolute
second-difference reserve at the sender cannot be substituted for it
without an additional argument about actual receivers/history.

## 5. What remains for conditional capacity

CBO3 realizes the current backprojection as the conditional expectation
of a loss evaluated at the current noisy observation. Its loss function
and observation time both vary with t. It does NOT identify that process
with `E[L_T | original F_t]` for ONE terminal fine loss L_T. Future
residual jumps still change O, and their rates need not be functions
of O alone. No dynamic-programming comparison follows from the
pathwise cancellation of beta jumps.

For the two distinct deterministic native birth anchors, the danger of
revealing C_T is especially explicit: O_0-C_T is the invertible
ballistic forecast of the initial anchor. If BOTH O_0 and C_T are
declared observed, they determine the initial bit exactly. The positive
coarse noisy-state ambiguity is then gone. This is a statement only
about that proposed enlarged observation, not an obstruction to using
the original noisy observation or to the target theorem.

One may instead use the posterior from the entire history of O without
declaring C_T observed. That is a different conditioning problem from
the current-state posterior. The original full source filtration and
the full observation-history filtration are not interchangeable, and
CCP's terminal-predictor domination still has to be proved for the
particular loss used in the actual current.

The concrete unresolved obligation is now the same-output estimate for
CBO7, or an actual-history domination that retains its bridge correction.
The representation neither drops full physical marks nor changes source
stops, and it isolates the exact term instead of treating a causal
observer identity as a free filtration identification.
