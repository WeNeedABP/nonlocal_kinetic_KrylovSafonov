# Independent audit of quantitative rough-weight kinetic smoothing

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Frozen source: `root_rough_velocity_weight_smoothing.md`, blob
`048e229356a999d9a053f8f3677b2aa96134560b`.
Verdict: **NO_GAP_FOUND** for RWS2's stated linear integrability estimate
and RWS5's explicitly conditional propagator consequence. The actual
Borel evolution construction and local regularity consequence remain
separate obligations in that frozen source.

## Checks reconstructed

1. For `Tg=F`, the resonant slab of relative width epsilon contributes
   epsilon^(1/2)||g_hat||_2. The complementary test has squared H^s norm
   bounded by C R^(-2) epsilon^(-1-2s). Choosing
   epsilon=R^(-1/(1+s)) gives exactly the common squared decay
   R^(-1/(1+s)), hence alpha=1/[2(1+s)]. The large-|tau| region has a
   denominator bounded away from zero on the fixed velocity support
   and gives a stronger estimate. No regularity of g in v is used.

2. Weighted convolution reconstruction has a denominator between b0
   and b1. Jensen bounds its squared error by weighted averages of
   |f(v)-f(v-z)|^2; fractional translation control gives delta^(2s).
   The denominator depends only on v, so division does not alter the
   (t,x) Sobolev bound. The approximate-identity test has C1 norm
   O(delta^(-d-1)); M=d+2 is harmlessly weaker. Optimizing delta gives
   r=alpha s/(M+s), and passing to b=r/2 avoids the endpoint Besov
   integral. Since b<s, the separate H^b_(t,x) and H^s_v controls imply
   full isotropic H^b, sufficient for the displayed p>2.

3. The negative Sobolev localization estimate is a legitimate dual
   synthesis estimate. The sum of cutoffs times H^s test functions is
   bounded in H^s by finite overlap, uniform derivative bounds, and
   the integrable long-distance part of the difference quotient.
   Each cell's Galilean map uses its CONSTANT center v_i; it therefore
   preserves L2_(t,x)H^(+/-s)_v. It would not do so if the shift depended
   on the variable v, but no such shift occurs. The resulting Lp norms
   can be summed despite different Galilean coordinates in different
   cells, because each such coordinate change has unit Jacobian.

4. In the time-cutoff argument the energy part costs C||f(s)||_2,
   while theta' omega f costs C tau^(-1/2)||f(s)||_2. This bounds RWS9
   for tau<=1. Averaging the middle quarter costs tau^(-1/p), so the
   endpoint L2-to-Lp bound has gamma=1/2+1/p. Weighted and unweighted
   norms are equivalent under the displayed bounds of omega.

5. Interpolation of L2-to-Lp with Linfinity contraction gives exactly
   q-to-(p/2)q with norm exponent 2/q. On shrinking time intervals,
   both sums of 1/q_j and j/q_j converge. The endpoint Linfinity bound
   follows from weak L2 continuity: test the approximate endpoints
   against L1 intersect L2 functions and let q_j tend to infinity.
   The time-reversed adjoint has the required opposite transport sign;
   duality and midpoint composition produce L1-to-Linfinity.

## Scope and useful extension

The argument is linear throughout and contains no averaging assertion
for a nonlinear measure defect. It correctly does not treat a velocity
cutoff commutator as an Linfinity source.

The same linear estimate and conditional smoothing apply whenever
`T(omega f)=L_J f` with ONE fixed bounded positive velocity weight and
a symmetric stable-comparable conductance J(t,x,v,v'), because the
energy form directly bounds L_J f in H^{-s}. Increment-even rows may
be retained as an additional hypothesis. This extends the factorized
example in the frozen source but does not remove the fixed-weight
reversibility premise; general rows of the saved problem have no such
premise.
