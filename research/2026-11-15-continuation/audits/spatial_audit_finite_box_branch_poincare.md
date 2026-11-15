# Independent audit: finite-box product-fiber Poincare estimate

Date: 2026-11-15 UTC. Auditor: /root/spatial_trace.

CANDIDATE_VERSION:
research/2026-11-15-continuation/notes/alternate_finite_box_branch_poincare_for_product_fibers.md,
BFP version 1, exact Git blob 88e053e4f98cef9033cc2f64a1740464663c9db9.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
An actual separate worker read the entire frozen candidate and checked
every displayed estimate against the exact RVP/OPF branch formulas.
The worker suggested the lower/upper half-cell split before the author
derived the quantitative proof, then independently reconstructed the
translation-overlap constants, all bridges, the finite-box conversion,
and the claimed polynomial growth. This is not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
BFP3 and BFP5 for the stated exact one-dimensional product-fiber map.
The audit does not infer this map for arbitrary native kinetic laws,
compare different inherited paths, or remove the finite-box tails.

VERDICT: NO_GAP_FOUND within the stated auxiliary scope.

ISSUES:
No correction requested. The announced exponent m+4 is deliberately
coarse and follows from the stated cubic chain constant. It should not
be replaced by a whole-line spectral-gap assertion.

## 1. Translation-overlap estimate

For |z-z'|<w/2 the two translated intervals have intersection length
at least w/2. The squared triangle inequality through a common image
y gives twice each of the two edge errors. For fixed (z,y), the set of
allowed z' has length at most w. Integrating both terms therefore gives
(w/2)D<=4wE and D<=8E, including arbitrary signs of the interval Q.

With N=max(1,ceil(4L/w)), every within-cell or adjacent-cell pair has
distance at most 2L/N<=w/2. The excluded equality endpoints have measure
zero. The within-cell variance is bounded by D/(2ell). The mean-chain
term is bounded by N^2/(2ell) times the relevant pair integral, using
Jensen on each adjacent pair. Their sum is at most N^3 D/L.
This verifies BFP7 and K_w=16 ceil(2/w)^3 when L=1/2.

## 2. Exact admissible edges and finite endpoint domains

For v=b_s+D_s z, the original half-open branch is indexed by ceil(z).
Adding P/h(t)=D_s(1+u(t)) increases that index by exactly one when
the fractional part phi of z satisfies phi+u<1. The resulting physical
position is unchanged, because the P branch increment cancels
h(t)P/h(t). This checks BFP9 with the original integer convention.

On each lower half-cell phi<1/2, all u in (a,b) are admissible since
b<=1/2. On an upper half-cell phi>1/2, subtracting 1+u has fractional
part phi-u in (0,1), so every such incoming edge is also admissible.
The incoming change of variables has unit Jacobian. The extra three
cells in E_M contain all endpoints needed for the half-cells and their
connecting chains. Thus applying the interval lemma never drops a
required error outside the declared finite energy.

## 3. Lower-to-lower and lower-to-upper bridges

For m=(a+b)/2 and ell_0=(1/2-m)/2, a source fractional part in
(0,ell_0), shifted by u in (a,m), lands in (0,1/2) of the next cell.
Since b<=1/2, ell_0>=w/4. The rectangle area is at least w^2/8,
and each endpoint variance has multiplicity at most w/2. This proves
the coefficient 24(wK_w+1)w^(-2) in BFP11.

For a source fractional part in (1/2-a/2,1/2) in L_(k-1), adding
u in (a,b) gives a fractional part strictly between 1/2 and 1 in H_k.
Its rectangle area is aw/2. Each endpoint variance has multiplicity
at most w, giving 6(2wK_w+1)/(aw) in BFP12.

The positive lower bounds a_* and w_* are uniform in the birth s.
In particular w_s=(t_1-t_0)h_s/[h(t_0)h(t_1)], so no endpoint birth
can collapse the shift interval. The stated C_* bounds both bridge
coefficients, because w<=1/2 and K_w<=K_*.

All lower halves connect to L_0 along at most M+1 links; every upper
half has one additional bridge. Cauchy--Schwarz along these chains and
the half-cell variance bounds are dominated by
24(M+2)^3(K_*+C_*)E_M. The cubic constant safely exceeds the actual
count of half-cells and the squared chain length. This proves BFP13.

## 4. Original velocity coordinates and actual observation error

Since 0<=b_s<D_s and D_min<=D_s<=D_max, the choice
M=ceil(R/D_min)+2 contains every original |v|<=R. Conversely every
edge endpoint z in (-M-3,M+3) maps into
|v|<=D_max(M+4)=R'. This also gives R'>R.

The exact coordinate Jacobian is

    dz du = [h_s^2/(P h(t)^2)] dv dt.

At each fixed time, both edge endpoints have exactly the same observed
position. Inserting this common observation in the triangle inequality
gives BFP15. Each endpoint change of variables preserves dv; the two
factors of two give the coefficient four in BFP16. No derivative of
Theta, F, or the arbitrary measurable B_t is taken.

Multiplication by D_s||r||_infinity on the target box and division by
the positive r_{R'} on the finite error box prove BFP17. The mean in
BFP14 is a measurable integral and lies in [0,1]. Consequently it
can be used in a later path disintegration without a nonmeasurable
choice of constants.

Under the two-sided Student bound, R'=O(1+R), r_{R'}^(-1)=O((1+R)^(m+1)),
and C_M=O((1+R)^3). Their product is the claimed O((1+R)^(m+4)).
All other factors are fixed strip/receiver constants.

## 5. Remaining interfaces

The estimate controls the variation of a conditional mean in its
independent initial-velocity coordinate. It does not itself pay the
conditional randomness of an immutable label, compare constants from
distinct paths, or control removed velocity/path tails. Those are real
additional steps, explicitly left to the subsequent global argument.
The arbitrary B_t scope is valid because B_t cancels from every exact
same-output edge used here.
