# Same-law entropy absorbs one-sided residuals for a coupled kernel class

Date: 2026-10-28. Author: `/root/reset_trace`. Status: complete auxiliary
candidate; fresh independent audit requested. This gives an alternative
reference viscosity-growth interface for a non-product global L2 control
class. It does not duplicate the original-classical actual-law realization
route and does not resolve the unrestricted target.

## UAT1. The fixed coupled class and the one-sided assertion

Fix 0<sigma<2, stable bounds lambda,Lambda, and a deterministic measurable
even a(w) in [lambda,Lambda], independent of time and phase. Let C_B(a)
be the set of even kernels k(w) satisfying

    lambda<=k<=Lambda,
    int |k(w)-a(w)|^2 |w|^(-d)dw<=B.                   (UAT1.1)

Use physical half-centered operators L_k and extremals

    M_C^-g=inf_(k in C_B(a)) L_k g,
    M_C^+g=sup_(k in C_B(a)) L_k g.

This is a coupled increment constraint, not a product of independent
intervals. The source a itself belongs to the class. The class is
translation invariant in the kinetic base variables, and invariant
under time/velocity reflection because a is even and time independent.

Let g be bounded, nonnegative at every receiving velocity, continuous
in an open equation region, and a patched-test viscosity supersolution

    T g-M_C^-g>=-H,       H>=0.                         (UAT1.2)

Keep the full receiving-velocity strip and interior/stopping margins
used in the saved SNR/HHC comparison construction. Then the same
stopped comparisons whose positive payoffs lie in compact continuity
regions, finite growth comparisons and the one-sided growth estimate
of HHC4--5 pass to g with constants depending
only on d,sigma,lambda,Lambda,B and the fixed normalized geometry.

The new payment is that the mollified residual is bounded and small in
L1, and is integrated against the SAME selected law by EAD. Uniform
convergence of the residual in supremum norm is not claimed.
At exterior jump exits the nonnegative payoff may be discarded. No
convergence to arbitrary Borel exterior values, and no unrestricted
comparison involving E g(stop) at such values, is asserted.

## UAT2. A compact control class and measurable approximate selectors

Put dmu_2=(1 wedge |w|^2)|w|^(-d-sigma)dw, a finite measure.
The uniformly bounded set C_B(a) is weak-star compact in L-infinity(mu_2).
To see closedness, restrict to compact increment annuli: weak-star
convergence gives weak L2 convergence for logarithmic measure there,
so the square budget is lower semicontinuous on each annulus. Increasing
the annuli gives (UAT1.1). Positivity bounds and evenness are also closed.
The L1(mu_2) predual is separable, so this compact set is metrizable.

For each bounded smooth g_delta with locally bounded velocity Hessian,
the functional k->L_k g_delta(z) is continuous on this compact control
set: its pairing function delta_w g_delta(z)/(1 wedge |w|^2) belongs
to L1(mu_2). Thus the infimum is attained. For a Borel selector it is
enough to fix a countable weak-star dense family {k_j} in C_B(a) and,
at each base z, take the first j with

    L_(k_j)g_delta(z)<=M_C^-g_delta(z)+eta.              (UAT2.1)

Each pairing is Borel in z; the infimum over the countable family is
Borel. Fixed even Borel representatives of k_j give a jointly Borel
selected coefficient, with (UAT1.1) at every base. Outside the desired
equation neighborhood it can be set to a. No global minimizer continuity
or finite-dimensional factorization is assumed.

## UAT3. The bounded residual is small in L1, without a coupled Jensen claim

Use the whole-velocity kinetic inf-convolution from SNR5, at a FIXED
envelope parameter epsilon, on a smaller time/spatial strip. It gives
W with 0<=W<=||g||_infinity, local uniform convergence to g as epsilon
decreases, and finite Lipschitz and semiconcavity bounds at that fixed
epsilon. The full-time group shifts preserve C_B(a), which is why a
was assumed time independent. Monotonicity in the receiving values
preserves (UAT1.2) for W.

At Alexandrov points, W has an absolutely finite velocity second-
difference integral and the usual patched lower test gives

    T W-M_C^-W>=-H                                     (UAT3.1)

almost everywhere. The Hessian-measure estimate in SNR4 also gives
local L1 integrability of the absolute second-difference integral.
These arguments need only the uniform stable bounds and monotonicity,
not a separable pointwise extremal formula.

Now take ordinary nonnegative full Euclidean mollifications U_delta
of W, with delta tending to zero at the fixed envelope parameter.
Define on a compact comparison region K

    R_delta=(M_C^-U_delta-T U_delta-H)^+.

Then

    0<=R_delta<=C_epsilon on K,
    R_delta->0 almost everywhere and in L1(K).          (UAT3.2)

Here is the exact proof, replacing the unavailable product-class Jensen
identity. Semiconcavity gives delta_w U_delta<=C|w|^2 at small increments,
and boundedness pays large increments. For every FIXED k in C_B(a),
these give an integrable upper bound for k delta_w U_delta, so reverse
Fatou gives

    limsup_delta L_k U_delta(z)<=L_k W(z).

Since M_C^-U_delta<=L_k U_delta for every k,

    limsup_delta M_C^-U_delta(z)
       <=inf_k limsup_delta L_k U_delta(z)
       <=M_C^-W(z).                                    (UAT3.3)

The first inequality is simply the bound by every fixed k, not an
exchange of infimum and a limit. At almost every point,
T U_delta->T W by Lipschitz differentiation and the standard transport
commutator. Combining with (UAT3.1) proves almost-everywhere convergence
of R_delta to zero. Moreover M_C^-U_delta is bounded above uniformly
in delta by the positive second-difference envelope, while T U_delta
is bounded on K by the fixed-envelope Lipschitz constant. This proves
the common bound in (UAT3.2); dominated convergence gives L1 smallness.
The bound C_epsilon may diverge as the envelope parameter decreases.
The order delta->0 first is essential.

## UAT4. Selected cutoff laws remain inside the budget

Choose the coefficient k_delta(z,w) by (UAT2.1). Then pointwise on K,

    T U_delta-L_(k_delta)U_delta>=-H-R_delta-eta.        (UAT4.1)

For a small jump cutoff r>0 set

    k_(delta,r)(z,w)=a(w) on |w|<r,
                    k_delta(z,w) on |w|>=r.

This lies in C_B(a) at every base: its remainder from a is merely
truncated, so the global square budget does not increase. There is
a literal conservative Markov construction, using additive even
density a(w)nu below r and finite proposals of density Lambda nu
above r, accepted with probability k_delta/Lambda. Independent future
noises give restart. No raw infinite-activity Borel uniqueness result
is assumed. Evenness gives zero symmetric truncation drift.

For supersolution comparison use the backward physical clock with
d t/ds=-1 and dX/ds=-V; the velocity collision generator is L_k.
Its generator on a test is -T+L_k. Reflecting position converts this
to the X'=V convention for EAD. The fixed baseline and its budget are
unchanged. EAD consequently gives one uniform phase occupation entropy
constant for these ACTUAL laws from all normalized compact starting
points and times. It is independent of delta, r, the selector, and eta.

Choose the compact velocity cutoff chi from HHC4, equal to one near
the closed stopping region, and put G_delta=chi U_delta. Because
U_delta is nonnegative at all receiving velocities,

    G_delta=U_delta,   T G_delta=T U_delta,
    L_(k_delta)G_delta<=L_(k_delta)U_delta

at comparison bases. Thus the lower inequality is preserved. For this
fixed smooth test the small-cutoff error is at most

    d_(delta,r)=C Lambda ||D_v^2G_delta|| r^(2-sigma)->0

as r decreases, with a slightly enlarged local velocity margin.
Spatial/time cutoffs can be placed outside the stopping region as in
HHC4. Exiting receivers retain nonnegative values; no artificial zero
boundary condition is imposed on the original g.

## UAT5. Uniform absorption on the same law and passage through growth

Let tau be any bounded stopping time before leaving the comparison
region, in one of the ACTUAL cutoff laws above. Its occupation is
dominated by the conservative law. The stopped jump formula gives

    G_delta(start)>=E G_delta(stop)
       -(H+eta+d_(delta,r)) E tau
       -E int_0^tau R_delta(physical_time_s,Z_s)ds.      (UAT5.1)

The sign follows from generator -T+L_k and (UAT4.1). This is the same
law used to integrate the residual; no free-process replacement or
coefficient-frozen occupation estimate is used.

If C_E is its uniform entropy constant, splitting its occupation
density at height M_0>1 yields

    E int_0^tau R_delta
       <=M_0 ||R_delta||_(L1(K))
                       +C_epsilon C_E/log M_0.        (UAT5.2)

First fix the envelope parameter. Choose M_0 large, then delta small
using (UAT3.2), and finally r and eta small. The error in (UAT5.1)
therefore tends to zero uniformly over the corresponding selected
laws and normalized starting points. No convergence of these laws
or uniform solution Hessian is needed. Finally decrease the envelope
parameter, using local uniform convergence to g.
Only stopping payoffs within compact interior continuity regions are
passed to g in this step. Nonnegative payoffs at arbitrary exterior
receivers are discarded before taking the limit; the whole-velocity
envelope need not converge to Borel exterior data there.

This pays the precise new interface in HHC4--5. Stable support and
confinement, the EAD projected small-set modulus, and Markov restarts
hold uniformly for the selected class. A high set of g on the compact
early region remains a high set of U_delta up to an arbitrarily small
threshold loss. Late comparison values converge uniformly to those
of g. For each finite expansion chain, perform the above approximation
limits before the deterministic covering recurrence, exactly as HHC5
does for its classical cutoff errors. The resulting one-sided growth
constants are structural; C_epsilon affects only how far the residual
approximation must be taken, not those constants.

Applying the same argument to the two signs of a bounded continuous
restricted sandwich gives the reference viscosity oscillation estimate.
The identity M_C^-(-u)=-M_C^+u supplies the opposite sign. Under kinetic
dilation the reference becomes a(Rw), still bounded and even, while
the GLOBAL budget B is unchanged. The saved tail-clipping/nested-box
induction uses only the stable upper bound and changes the function,
not the control class. Thus the HHC reference Holder conclusion, and
its same-time subcritical-growth Liouville consequence, extend to this
fixed coupled global-budget viscosity class.

The theorem is limited to a time-independent control set for the
full-time envelope step. It does not establish a product Jensen bound,
does not impose an envelope shared by the selected base coefficients,
and does not give the unrestricted kernel class a finite budget or an
entropy modulus. Those remain separate issues.
