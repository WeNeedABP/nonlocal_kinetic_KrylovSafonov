# Test-weighted selector optimization and an exact residual criterion

Date: 2026-10-28. Author: `/root/reset_trace`. Status: proved optimization
and conditional comparison criterion. The required small-residual estimate
for an unrestricted sharp failure family is NOT proved. This gives a
concrete next inequality to investigate, rather than inferring an entropy
budget from the unweighted complexity of the Pucci selector.

## WSB1. Exact optimal row under a fixed logarithmic-square budget

Let nu(dw)=|w|^(-d-sigma)dw, dmu(w)=|w|^(-d)dw, 0<sigma<2, and
Delta=Lambda-lambda>0. Fix a smooth bounded receiving-nonnegative test
G with compact velocity support, evaluated at an interior base z. Define

    h_z(w)=(delta_w G(z))^+ |w|^(-sigma).              (WSB1.1)

Then h_z belongs to L1(mu) intersect L2(mu). At small increments this
follows from the upper quadratic second-difference bound and sigma<2.
At sufficiently large increments delta_wG=-2G<=0, so h_z vanishes.
The constants may depend on the test. The same conclusion for h_z holds
at a semiconcave envelope point with a finite absolute operator, using
only its upper quadratic bound.

Consider all even rows k in [lambda,Lambda] with

    int |k-Lambda|^2 dmu<=B.                          (WSB1.2)

There is never a benefit in lowering k below Lambda on a negative
centered difference. On a positive difference set d=Lambda-k, so the
optimization becomes

    maximize int d h_z dmu,
    0<=d<=Delta,        ||d||_L2(mu)^2<=B.             (WSB1.3)

For B>0 its optimizer is

    d_B(z,w)=min(Delta,tau_z h_z(w)),
    k_B(z,w)=Lambda-d_B(z,w),                         (WSB1.4)

where tau_z is chosen so that ||d_B||_2^2=B if the budget binds. If
Delta^2 mu{h_z>0}<=B, use d_B=Delta 1_{h_z>0}; if B=0 use d_B=0.

To prove optimality in the binding case, d_B maximizes pointwise
`d h_z-d^2/(2tau_z)` over [0,Delta]. For every admissible d,

    int h_z(d-d_B)dmu
      <= (||d||_2^2-||d_B||_2^2)/(2tau_z)<=0.

The nonbinding case is immediate. Existence of tau follows from
continuity and monotonicity of
`F_z(tau)=int min(Delta,tau h_z)^2dmu`, dominated convergence on bounded
tau intervals, and its limit Delta^2 mu{h_z>0}. Measurability follows
by testing F_z at rational tau and taking an infimum. Thus for a Borel
smooth test the selector is jointly Borel and increment even. No
unverified global optimizer selection is used.

## WSB2. Exact error and the importance of supersolution slack

With the physical half-centered normalization,

    E_B(z):=L_(k_B)G(z)-M^-G(z)
      = (1/2) int h_z(w)[Delta-d_B(z,w)]dmu(w)>=0.     (WSB2.1)

This is the MINIMUM possible Pucci debit among rows satisfying WSB1.2.
For a putative inequality TG-M^-G>=-H, its available slack is

    S(z)=TG(z)+H-M^-G(z).

The actual residual needed for the entropy-controlled selector is exactly

    R_B(z)=(L_(k_B)G(z)-TG(z)-H)^+
          =(E_B(z)-S(z))^+.                          (WSB2.2)

This distinction matters. A large cost for approximating the full Pucci
minimum does not show that the one-sided PDE inequality needs that cost:
its existing slack can pay some or all of E_B. Conversely one may not
discard this debit merely because the original equation has a minimizing
row. The meaningful quantity is WSB2.2.

One elementary sufficient concentration certificate is also explicit.
If a measurable even increment set A_z has

    mu(A_z)<=B/Delta^2,
    int_(A_z^c) h_z dmu<=epsilon,

then the admissible choice d=Delta 1_(A_z) gives

    E_B(z)<=Delta epsilon/2.                          (WSB2.3)

Thus concentration of the POSITIVE COLLISION MASS on bounded logarithmic
measure, rather than concentration of the sign pattern itself, is a
possible useful estimate. No such uniform concentration is inferred from
smoothness alone.

## WSB3. These optimized rows have a uniform same-law entropy payment

For an actual comparison law, first replace k_B by Lambda on |w|<r.
The square budget decreases, and the modified row has the literal
additive Lambda-small-jump plus finite-proposal construction. Its EAD
occupation entropy constant depends on B and the structural parameters,
but NOT on r or on the particular test. For a fixed smooth G, the
cutoff debit is at most C ||D_v^2G|| r^(2-sigma). It can be sent to zero
after the other parameters without increasing the entropy constant.

This differs from the full minimizing-selector cutoff of FEC: there
the budget itself grew like log(1/r). Here the budget is fixed FIRST by
WSB1.2; the unpaid part appears transparently as R_B instead.

For a stopped conservative comparison law with occupation density rho
on a fixed compact region K, let C_E(B) bound

    int_K [rho log rho-rho+1].

The usual EAD bound for (1+rho)log(1+rho), and the finite volume of K,
give such a constant. Young duality for this convex entropy yields,
for every a>0 and every nonnegative Borel residual R,

    int_K rho R
      <= [C_E(B)+int_K (exp(a R)-1)]/a.               (WSB3.1)

This is a SAME-LAW estimate. It does not substitute a reference process
for the selected generator, and stopped occupation is dominated by the
conservative occupation.

## WSB4. A concrete sufficient residual limit for a failure-family argument

Suppose a normalized comparison/failure family has smooth nonnegative
tests G_n, high-set and late-value approximations as required by the saved
finite HHC comparison chains, and one FIXED structural budget B. Compute
R_(B,n) by WSB2.2, including any actual envelope/mollification PDE residual
in H or in R_(B,n) with the correct sign. A sufficient new estimate is

    for every fixed a>0,
    int_K [exp(a R_(B,n))-1] -> 0                     (WSB4.1)

on each normalized compact comparison region K. Cutoff errors are taken
to zero separately at each n. Under WSB4.1, first take n->infinity in
WSB3.1 and then a->infinity. This gives

    sup_(corresponding actual selected laws)
             E int_0^tau R_(B,n)(Z_s)ds -> 0.         (WSB4.2)

The stopped supersolution comparison then has vanishing error while
the entropy, support, confinement and growth constants all remain those
of the SAME fixed-B class. Each finite comparison chain passes before
the deterministic covering recurrence. This is precisely the uniformity
missing from the moving-cutoff argument in FEC.

A simpler but stronger sufficient condition is a common finite bound
on R_(B,n) together with L1 convergence to zero; then WSB4.1 follows by
dominated estimates. With envelope bounds diverging, ordinary L1
convergence by itself does NOT imply WSB4.1, and no such implication
is used. The exponential criterion is one sufficient route, not claimed
necessary for all successful proofs.

## WSB5. Exact remaining mathematical obligation

The optimizer and entropy duality are proved. What is missing is a
PDE-derived estimate of WSB2.2 for the relevant unrestricted sharp
failure family, with one fixed B, strong enough for WSB4.1 (or another
direct uniform actual-law bound giving WSB4.2). The relevant estimate
may use the original source, the supersolution slack, and the profile's
actual collision structure. It cannot be replaced by an assertion that
every smooth Pucci selector is angular or log-periodic: SRO and NPS
disprove that assertion, including the almost-everywhere base convention.

Nor is WSB4.1 asserted for every arbitrary classical supersolution. It is
an explicit sufficient property to test on a contradiction family; even
the exact restricted operator may differ from the full Pucci operator
for an individual smooth test. This note supplies a verifiable weighted
quantity and a paid consequence if that new estimate is established.
