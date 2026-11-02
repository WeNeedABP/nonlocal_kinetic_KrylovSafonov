# Independent audit of full-center terminal pinning

Date: 2026-11-02. Auditor: `/root/direct_route/audit_ock`.

Candidate: `direct_bounded_transport_terminal_pinning.md`, Git blob
`b92e2656804b88ef79735bf6de4de117a900f374`.
The preceding version `3d61d62198a6ac779bb66dbe2ed6f7df22f06a52`
has the same proof; the new version adds the retained-running-source
qualification recorded in BTA3 below.

Verdict: **PASS** as the stated controlled-model obstruction. Its
transport modification is essential; it is not an example in the
original kinetic class.

## BTA1. Pathwise construction and the correct coordinate

Fix r>0, epsilon=r/4, tau=ell/(2epsilon), and s_0=T-tau>=0.
The nearest lattice point to X_(s_0)+tau C_(s_0) is measurable at s_0.
Keep its index fixed thereafter. The feedback

    b_s=-r sat([X_s+(T-s)C_s-a-k ell]/[epsilon(T-s)])

is bounded and adapted. Using C_(s-) makes it predictable without
altering a dt integral. Given a cadlag center path, on every interval
[s_0,T-h] the vector field is measurable in time, globally Lipschitz
in X, and bounded by |C_s|+r. Standard elementary Caratheodory
iteration therefore gives a unique path, consistently as h decreases.
Its derivative has a pathwise integrable bound up to T, so X has an
absolutely continuous extension and a terminal limit. No future center
value is used to choose either the lattice point or the control.

On the quiet event |C_s-C_(s_0)|<=epsilon, the frozen-center variable

    Z_s=X_s+(T-s)C_(s_0)-a-k ell

is absolutely continuous, with

    Z'_s=e_s-r sat((Z_s/(T-s)+e_s)/epsilon),
    |e_s|<=epsilon.

The use of Z, rather than the jumping focal coordinate involving C_s,
is crucial. At Z=epsilon(T-s), let A=epsilon+e_s in [0,2epsilon].
Then

    Z'_s=-epsilon+A-r min(A/epsilon,1)<=-epsilon.

For A<=epsilon this uses r>=epsilon; for A>=epsilon it uses
r>=2epsilon. Both hold. At Z=-epsilon(T-s), the reflected bound is
Z'_s>=epsilon. These are exactly the inward inequalities relative
to the derivatives of the two moving boundaries. Scalar comparison
on every compact interval before T proves invariance even with a
merely measurable e_s. Initially |Z_(s_0)|<=ell/2=epsilon tau.
Hence |Z_s|<=epsilon(T-s), and the terminal spatial point is exactly
the selected lattice point.

This avoids the genuine ambiguity of a discontinuous sign feedback
at zero and requires no finite-activity approximation of the center.

## BTA2. Probability and the shared-data statement

The conditional upper maximal estimate gives

    P(quiet event fails | F_(s_0))
       <=C_* tau epsilon^{-sigma}
       =C_* 2*4^sigma ell r^{-1-sigma}.

This bound is uniform in the prior history and initial state. A fixed
constant-coefficient symmetric stable center supplies the required
input, so no new state-dependent controlled martingale problem must
be solved to obtain the countertest.

The two shifted target lattices are disjoint. A common submeasure of
their spatial endpoint laws has mass at most the sum of the two
off-target probabilities, giving the claimed O(ell r^{-1-sigma})
overlap bound. Projecting any common phase submeasure shows the same
upper bound for phase overlap. No assertion about ever hitting a
diagonal is involved.

For f_ell=cos(2pi x/ell), each of the two complementary functions
1-f_ell+delta and 1+f_ell+delta equals delta on its own target lattice
and is at most 2+delta elsewhere. The stated separate infimum control
expectation bound follows with an extra factor two in the harmless
constant. The data are one shared smooth function. The controls are
allowed to differ, exactly as in the two separate infima.

## BTA3. The precise obstruction and a retained-source qualification

The argument rules out uniform endpoint overlap and a uniform terminal
complementary-data gain for the relaxed model X'=C+b with arbitrary
fixed |b|<=r. It does so even when C retains full stable activity.
Setting V=C+b would change the velocity dynamics; the original
drift-free increment-even class is not recovered by that relabeling.

There is a further useful distinction. CBH's full receiving sources
for two complementary deficits satisfy A_0(t,x)+A_1(t,x)=constant
when the same receiving ball is used. Replacing those sources by
lower bounds in terms of their separate velocity envelopes discards
that identity. BTP refutes importing terminal reference overlap after
this control relaxation; it does not prove that both complementary
RUNNING source costs can be small over a fixed time interval. Any
argument that retains the full actual sources during the evolution
requires a separate analysis. The candidate makes no such stronger
claim, and this qualification does not change its verdict.
