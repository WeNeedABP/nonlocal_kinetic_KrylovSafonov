# Holder regularity from bounded radial-channel complexity on long windows

Date: 2026-10-28. Author: `/root/entropy_approximation`; conditional
entropy closure developed with `/root/entropy_approximation/square_dini_audit`
and `/root`. Status: new complete theorem candidate; fresh audit requested.
This argument passes actual entropy bounds through weak limits rather
than identifying limiting reference geometry. The unrestricted target
remains unresolved.

## CWH1. Exact class and conclusion

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and finite M,C_0,B. Write
nu_rad(dr)=dr/r^(1+sigma), dmu_c(w)=|w|^(-d)dw=dq dtheta.
For a window E=[a,a+L], require the following DATA, not an unspecified
pointwise infimum over coefficient representations:

1. A deterministic standard Borel parameter space S with sigma-finite
   measure mu and measurable positive radial channels kappa_s such that

       nu_rad(dr)=int kappa_s(dr)mu(ds),
       kappa_s([R,2R])<=C_s R^(-sigma) for all R>0,
       int C_s mu(ds)<=C_0.                             (CWH1.1)

2. The induced deterministic probability kernel pi_r, defined by
   mu(ds)kappa_s(dr)=pi_r(ds)nu_rad(dr), and a JOINTLY measurable field
   A_E(z,theta,s), even in theta and bounded in absolute value by M.
   Define its bounded reference on ALL radii by

       a_E(z,r theta)=int A_E(z,theta,s)pi_r(ds).         (CWH1.2)

3. At every good base z, the ORIGINAL actual multiplier obeys

       int_Sphere int_E |k(z,exp(q)theta)-a_E(z,exp(q)theta)|^2
                                                    dq dtheta<=B. (CWH1.3)

The geometry (S,mu,kappa,pi) may depend on the chosen window and on the
coefficient, but for THAT window it is deterministic and shared by ALL
base rows. The field A_E is supplied jointly measurably; no selection
of a family of pointwise minimizing representations is assumed. Good
bases may be a full Lebesgue measure set, with the usual PDE repair.
For one length L, assume such data exist for EVERY window of length L.

Then there are finite L_*, gamma_*>0 and C_* depending only on
(d,sigma,lambda,Lambda,M,C_0,B), such that these hypotheses at L=L_*
imply the EXACT authoritative classical interior Holder estimate

    ||f||_(C^gamma_*(Q_half))
                   <=C_* (||f||_(L_infinity(D))+||h||_(L_infinity(Q))). (CWH1.4)

The full receiving strip, essential source norm, local classical
hypotheses, cylinder and Euclidean Holder convention are unchanged.
The sufficient window and regularity constants are qualitative.

Larger-window hypotheses imply smaller-window ones by restricting their
same reference. Kinetic dilation pushes channels to
kappa_s'(F)=r_0^sigma kappa_s(r_0 F), preserving C_s and their total.
It shifts the physical log window and preserves (CWH1.3). Thus the class
has the nesting and exact normalization invariance needed by STF.

## CWH2. Fixed-smoothing entropy pays an expanding window

The analytic input is `radial_channel_entropy_extension.md` (RCH).
For one actual phase prior and actual full multiplier, its reference
posterior error integrated over auxiliary smoothing h in (0,1) costs at
most C M^2 C_0. This remains true when the physical reference geometry
varies between different laws: the estimate depends only on C_0 and M.
All posterior terms use the SAME triangular smoother S_h and actual prior.

For a bounded remainder e, integrate the EAD/ARE displacement estimate
only over h in [epsilon,1], with epsilon>0 fixed. The exact resulting
increment weight is

    W_epsilon(w)=int_epsilon^1 min(1,|w|^2 h^(-2/sigma))dh. (CWH2.1)

It has both bounds

    W_epsilon(w)<=C_sigma min(1,|w|^sigma),
    W_epsilon(w)<=|w|^2 epsilon^(-2/sigma).             (CWH2.2)

The positive entropy rectangle therefore gives a bound on the ACTUAL
smoothed occupation p_epsilon=S_epsilon Law(Z_t):

    int_0^T int (1+p_epsilon)log(1+p_epsilon)
       <=C(1+T)+C int_0^T E int |e_t(w)|^2
                                      W_epsilon(w)nu(dw)dt,       (CWH2.3)

where C depends on the structural parameters, M and C_0, and on the
uniform normalized initial support/moment bound when needed. This is
just RCH's proof with its nonnegative h integral starting at epsilon;
no full square-Dini remainder is required for (CWH2.3).

Suppose a bounded original remainder has critical square cost at most B
on exp(-L/2)<|w|<exp(L/2). On that annulus, the first bound in (CWH2.2)
pays C B. Outside it, boundedness by Lambda+M and the second bound give

    int_(|w|<exp(-L/2)) |e|^2 W_epsilon nu
                          <=C epsilon^(-2/sigma) exp(-(2-sigma)L/2),
    int_(|w|>exp(L/2)) |e|^2 W_epsilon nu
                          <=C exp(-sigma L/2).          (CWH2.4)

These are deterministic bounds at every base, so they survive EVERY
conditioning on a positive-probability past event without a probability
divisor. The actual stable microcutoff below delta changes the remainder
by a bounded function supported there. Its additional squared payment
is at most

    C epsilon^(-2/sigma) delta^(2-sigma).               (CWH2.5)

A factor of two in splitting remainders is absorbed into C. Crucially,
for EACH fixed epsilon, all errors in (CWH2.4)--(CWH2.5) vanish as
L tends to infinity and delta tends to zero, regardless of their relative
rates. It is not necessary that delta exceed the window's lower radius.

After any FIXED kinetic restart scale r_0>0 the reference channels still
have the same cost, the central window is shifted by log r_0, and delta
is replaced by delta/r_0. The same errors tend to zero. The uniform
limiting entropy bound depends only on normalized initial support,
B,M,C_0 and the stable parameters; it does not depend on r_0 or on the
probability of the past event.

## CWH3. Original-classical fixed-alpha realization

Assume for contradiction that no finite L gives any positive uniform
Holder estimate in CWH1. Fix 0<beta<min(1,sigma). For EACH fixed
0<alpha<beta/4 choose L_j tending to infinity and original classical
failures with divergent same-time alpha seminorm. Keep alpha fixed
throughout this inner sequence. STF's exact normalization and compactness
give an ancient continuous sharp profile u_alpha, with the same near-
maximizing same-time anchors and STE overshoot control as in OCM.

For each normalized original kernel choose the supplied central-window
reference data of CWH1. It is allowed to be completely different for
different j. No compactness of S_j or its channel geometry is claimed.
Extend the original kernel by lambda outside the growing classical region
and on repaired bad base sets. Extend its reference by taking every label
A_s=lambda there; this is possible after replacing M by max(M,Lambda),
a harmless structural enlargement. The actual reference is then lambda,
so the window bound is preserved.

Apply OCM2--6 and OCM8--9 DIRECTLY to the original classical sequence:
compact classical tests, receiver-tail error, fixed-lambda microscopic
cutoff selected using each individual Hessian, finite independent large-
mark proposals, phase-null-set payment, stopped actual overshoots and
uniform stable moments. These steps do not use OCM's scalar row-budget
constraint. Retain only the actual bounded kernel controls in their
usual compact weak-star space. The ordinary tagged path/control limit
gives an actual stable kinetic law on which

    M_t=u_alpha(-t,X_t,V_t),       X'=-V,

is a true square-integrable martingale. The original source error tends
to zero. Reflect x for the forward X'=V convention when needed. The
clipped profile has the same O(alpha) source variation, full color energy
and initial/subsequent label deficit as OCM/MRP. No unrestricted Bellman
selector is used to realize the profile.

What is new is that this limiting law ALSO retains uniform conditional
entropy, although its coefficient need not retain any identified channel
representation. We prove that next.

## CWH4. Pass j first, then the auxiliary smoothing scale

For the actual finite-proposal laws of CWH3, fix a deterministic restart
time s, kinetic scale r_0, phase center and bounded continuous past-cylinder
weight g in [0,1]. Multiply it by a continuous phase cutoff so the
normalized starting phase is in a fixed compact box. If its limiting
mass is positive, the normalized reweighted laws have uniformly bounded
initial moments. A bounded past weight can equivalently be realized by
an independent initial uniform randomizer and conditioning on an event;
actual future characteristics and all row estimates are unchanged.

CWH2 supplies, for EACH fixed epsilon>0, a limsup-j bound for their
smoothed normalized occupation entropy by one constant H independent
of epsilon, the weight's positive mass and the fixed restart scale.
The finite-j bound may contain the vanishing errors (CWH2.4)--(CWH2.5);
we do NOT assert a uniform unsmoothed finite-j bound.

Under joint weak convergence of tagged paths and actual controls,
continuous past-cylinder weights and time-integrated continuous state
tests pass to the limit. Fixed-time evaluations are legitimate because
the uniform absolutely continuous stable characteristics exclude a jump
at any deterministic time. Smoothing by the fixed continuous kernel
S_epsilon also passes to the weak occupation limit. Convex lower
semicontinuity of the positive entropy therefore gives the SAME H for
the limiting smoothed conditional occupation at this epsilon.

Only AFTER this passage let epsilon decrease to zero. The approximate
identity and convex lower semicontinuity give a density and entropy bound
H for the limiting conditional occupation itself. No reference geometry,
coefficient label, or entropy of a substituted law has been identified.

Continuous cylinder weights are dense in L1 of the limiting past law.
For a general positive-probability past event whose starting phase is
in the desired compact box, use a fixed continuous cutoff equal to one
on that box and supported in a slightly larger fixed box, then approximate
its indicator in L1 by bounded continuous past-cylinder functions.
Normalized conditional occupations converge in total variation because
the event mass is positive. Another entropy lower-semicontinuity passage
gives the same bound with the slightly enlarged structural box. Thus the
limiting actual law has the full uniform deterministic-restart entropy
property needed by RCE. The detailed independent closure lemma is saved
in `uniform_conditional_entropy_closure.md`.

This argument works for each arbitrary fixed restart/scale, so no common
subsequence over an uncountable set of parameters is required. It is an
assertion about the already fixed limiting law, proved separately for
any such parameters using its convergent original sequence.

## CWH5. Removing J preserves conditional entropy without a reference class

LSP marks the one fixed finite even channel J from the actual law.
Write q=J(R^d)<infinity and let N_J be its selected point count. In the
independently marked filtration it has deterministic compensator q dt.
The no-selected-jump likelihood

    L_t=exp(qt) 1_{N_J(t)=0}

is a bounded martingale on every finite horizon. Define Q=L_T P.
For any positive Q-probability past event E in F_s and a future observable
up to s+h, exact martingale consistency gives

    Q(E)=exp(qs)P(E intersect {N_J(s)=0}),
    Q(future in . | E)
       <=exp(qh) P(future in . | E intersect {N_J(s)=0}). (CWH5.1)

Thus the relative density bound is exp(qh), independently of the event's
probability and of the global terminal horizon T. Independent past
marking does not invalidate the original entropy property: condition on
the original past to obtain a bounded past weight; those marking coins
carry no additional information about the original future given that
past. The weight version was explicitly included in CWH4.

If conditional occupation densities obey rho_Q<=D rho_P, D>=1, then
for Phi(u)=(1+u)log(1+u),

    Phi(Du)<=D Phi(u)+D u log D.                        (CWH5.2)

Indeed the derivative of the difference between the right and left sides
is D log[D(1+u)/(1+Du)]>=0 and the difference is zero at u=0.
On a normalized interval of length tau, integration therefore gives
the entropy bound DH+D tau log D; h in (CWH5.1) denotes PHYSICAL
duration. For a normalized horizon tau and a physical kinetic radius
r_0<=1, the density factor in (CWH5.1) is at most
exp(q tau), since physical time length is tau r_0^sigma. This is one
structural factor, uniform in every small radius used by communication.

Consequently the actual no-J laws in LSP retain uniform normalized
conditional entropy even though no channel geometry was retained in
their original limiting coefficients. This is an actual change-of-law
calculation, not an application of RCH to an unverified residual class.
Their residual stable bounds are lambda/2 and Lambda, exactly as in LSP.

## CWH6. The outer limit and the contradiction

Complete CWH3--5 at EACH fixed alpha before taking alpha_n to zero.
All resulting no-J laws have the same conditional entropy bounds from
CWH4--5, with constants independent of alpha. They retain the uniform
stable characteristics and the usual LSP tagged compactness and color
budgets. LSP gives a weak limit with a nontrivial initial tag visible in
current position for almost every physical time.

The conditional entropy closure from CWH4 applies once more to this
outer sequence, now with unsmoothed entropy already bounded. It gives
that limiting actual law the same uniform conditional entropy property.
Tagged actual full support and stable confinement hold for its residual
stable kernel. RCE's kinetic density-cylinder argument therefore forbids
the immutable spatial tag: enter a density cylinder of the tag-one set
under a positive tag-zero past event, use confinement for most occupation,
and the conditional entropy estimate to pay the small complementary
volume. This is the exact contradiction proving CWH1.4.

The proof's order is essential: original classical sequence at fixed
alpha; fixed auxiliary epsilon entropy bound; inner law limit; epsilon
to zero; then outer alpha limit and its entropy closure. It never treats
the cut-off prelimit law as having a global square remainder budget.

## CWH7. Scope and the remaining obstruction

This theorem includes LPW's optimized periodic references, and also
RCH's bounded-length aperiodic radial tilings, with their uniform total
channel cost, provided the stated measurable window data are supplied.
It does not require compactness of the tiling or other channel geometry.
The earlier explicit periodic-control proof remains an independent proof
for that subclass. Angular and bounded-Hilbert results already established
elsewhere keep their original provenance.

The criterion is not vacuous for long windows. RCH7 gives the precise
complexity obstruction: N independent full-amplitude coefficient labels
on disjoint unit-log blocks require

    (epsilon sqrt(N)-sqrt(E_tot))_+^2<=C M^2 C_tot.

With fixed approximation budget E_tot<=B and fixed M,C_tot, this fails
for sufficiently many independent blocks. Hence ellipticity alone does
not provide the new window hypothesis. Borel quasiperiodic torus notation
cannot evade it, because a fixed irrational two-frequency orbit can encode
arbitrary radial rows on a Haar-null set. The unrestricted target still
requires a new mechanism, possibly specific to actual failure occupation,
that handles this unbounded radial-label complexity.
