# Weak margins and rare strong populations rule out a standalone risk bound for W

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **HWC37**.
Status: proved generic Gaussian-posterior calibration; independent
audit requested. This is NOT a source-feasible native-history
counterexample and NOT a counterexample to the target or full current.

## 1. The narrowly tested shortcut

HCC37, `repair_joint_hinge_complete_current_and_raw_optimizer.md`,
exact `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with independent
audit `652943deb2e74e2d1736b35bb0d978ae25e29c83`, retains a signed
linear decision term W_r. ACD37,
`repair_annealed_gaussian_copy_dilation_and_hinge_energy.md`, exact
`b5bca306e9c93890bfcfb041b2de0dd6b20ba282`, with audit
`9b67e847d16224451470bd4d8d4038308ffed0e1`, gives a risk-weighted
first-gradient estimate for the implicit hinge decision.

That first-gradient fact does not imply an all-mark lower bound

    W_r >=-C kappa^sigma F [log(C/F)]^m                 (W1)

for a fixed finite m>=0. The countertest below uses the ACTUAL
minimizing hinge decision of its stated Gaussian experiment. It
does not assign an arbitrary bounded function as a decision.

The failure comes from large physical marks that visit outputs
dominated by rare strong-margin populations. All joint receiving
Bregman, source, optimizer and observer-copy terms are deliberately
left outside this narrow test of W1.

## 2. Four true source atoms and their complementary caps

Take one velocity dimension, current physical mark map Lw=(0,w),
and the product unit Gaussian in position and velocity. All source
positions are zero; the common spatial Gaussian factor then cancels
from the minimizing decision and integrates to one. The directional
scale is kappa=1. Write K for the remaining one-dimensional unit
Gaussian density.

Fix d=1/8, choose sufficiently small epsilon>0, and set

    delta=epsilon^4, D=sqrt(32 log(1/epsilon)).          (W2)

There are four distinct velocity atoms:

* velocity -d, color zero, mass (1-delta)/2;
* velocity +d, color one, mass (1-delta)/2;
* velocities -D and +D, color zero, mass delta/2 each.

Fix any L>0 and H>4L. At a main atom the own height is L(1-epsilon)
and the opposite cap is H. At each rare color-zero atom the own
height is zero and the opposite cap is H. These values satisfy
the exact complementary-cap condition. Smooth bounded cap fields
with these source values and max(f_0,f_1)=H can be realized in
disjoint neighborhoods, using a common H plateau outside them.
Only their values at these source atoms enter the present posterior
and W calculation. No source equation or native U representation
is asserted for the resulting fields.

The own affine hinge inputs are therefore epsilon for both main
populations and one for the rare color-zero population. For an
output y put

    m_0(y)=((1-delta)/2)K(y+d),
    m_1(y)=((1-delta)/2)K(y-d),
    r(y)=(delta/2)[K(y-D)+K(y+D)].                     (W3)

The exact minimizing decision theta(y) is the unique root of

    m_0(epsilon-theta)_+ + r(1-theta)_+
                                =m_1(epsilon+theta)_+. (W4)

Both main feature masses are positive, so HCC/HSL's strict interior
uniqueness applies. Evaluating the monotone balance at the endpoints
also shows, globally,

    -epsilon<theta(y)<1.                              (W5)

## 3. Central weak margins, distant strong decisions, and small risk

Uniformly for |y|<=1,

    exp(-1/4)<=m_0(y)/m_1(y)<=exp(1/4).

Moreover r(y) is smaller than any fixed multiple of epsilon m_i(y)
when epsilon is sufficiently small, by W2--W3. Evaluating W4 at
theta=epsilon/2 and theta=-epsilon/2 therefore yields

    |theta(y)|<=epsilon/2, |y|<=1.                     (W6)

In particular both main own hinge amplitudes are at least epsilon/2
on that output interval.

On the other hand, uniformly for |y|>=D-1, the rare-to-main ratio
r(y)/m_1(y) tends to infinity as epsilon tends to zero. For y>=D-1,
one of the two rare terms gives the lower bound

    r(y)/m_1(y)
       >=[delta/(1-delta)]
             exp[(D-d)y-(D^2-d^2)/2]
       >=[delta/(1-delta)]exp[D^2/2-C D].              (W7)

The other rare atom gives the same bound when y<=-D+1.
By D^2=32 log(1/epsilon) and delta=epsilon^4, W7 diverges.
At theta=3/4 the left side of W4 contains r/4 and the right side
is at most m_1, once epsilon<1/4. Hence

    theta(y)>=3/4 whenever |y|>=D-1                   (W8)

for all sufficiently small epsilon.

The legal constant trial theta=0 gives the simple GLOBAL risk bound

    F<= (1-delta)epsilon^2+delta<=2epsilon^2.           (W9)

Conversely W6 on a fixed Gaussian-mass interval shows F>=c epsilon^2.
Thus no uncomputed remote Gaussian overlap is hidden in the estimate:
the entire true risk is comparable to epsilon^2.

## 4. An even finite-annulus excess and its exact linear term

Let Q>0 be fixed. At the main color-zero source only, take the
excess row equal to Q on the symmetric finite annulus

    E_D={D+2<=|w|<=2D+2},                              (W10)

and zero elsewhere. At all other source atoms take excess zero.
It extends to an even Borel phase row in the usual box. A constant
background row may be added; its W term vanishes by the Euler
equation. No feasibility or optimization of this chosen excess is
claimed.

For every w in E_D and every |y|<=1, W8 gives
theta(y+w),theta(y-w)>=3/4. By W6,

    delta_w^2 theta(y)>=1,
    p_0(-d,y)=(epsilon-theta(y))_+>=epsilon/2.          (W11)

For any other y with p_0(-d,y)>0, W5 and theta(y)<epsilon give

    delta_w^2 theta(y)>=-4epsilon,
    0<=p_0(-d,y)<=2epsilon.                            (W12)

The interval [-1,1] has a fixed positive K(y+d) mass. Equations
W11--W12 consequently prove, uniformly in w in E_D,

    int K(y+d)p_0(-d,y)delta_w^2 theta(y)dy
                           >=c epsilon-C epsilon^2>=c' epsilon. (W13)

HCC's exact paired formula for W_r now gives

    W_r=-Q((1-delta)/2)int_(E_D)nu(dw)
                 int K(y+d)p_0(-d,y)delta_w^2 theta(y)dy
        <=-c_sigma Q epsilon D^(-sigma)
        =-c_sigma' Q epsilon[log(1/epsilon)]^(-sigma/2). (W14)

The stable mass of E_D is comparable to D^(-sigma). The calculation
is on an honest finite annulus, so there is no principal-value or
small-mark issue. Both signs of every controlled mark were retained.

## 5. The exact implication and its boundary

By W9 and W14, for every fixed finite m>=0,

    (-W_r)/(F[log(C/F)]^m) tends to infinity.           (W15)

Thus an all-row, all-prior risk-scale estimate for W_r alone is false,
even for the exact implicit hinge decision and a single unit Gaussian.
A local gradient estimate cannot be extended across the complete
stable tail without accounting for the distant strong-margin
populations.

This does NOT disprove any estimate for S_q+B_q+W_q minus the actual
copy. It does not construct the raw optimized row, a full source-feasible
trajectory, a native sharp profile or a counterexample to Holder
regularity. The complementary source values here do not satisfy the
native low-height geometry at equal positions for arbitrarily large H.
The purpose is precisely to prevent W1 from being inserted as an
unproved algebraic shortcut into that genuinely native argument.

The result is consistent with HLG37's small-amplitude scale
p/[log(C/p)]^(sigma/2). The retained joint receiving and native source
terms, together with actual raw optimality, remain the appropriate
objects for a positive current proof.
