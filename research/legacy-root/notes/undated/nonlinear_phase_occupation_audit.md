# Review of nonlinear scalar-phase occupation

**Candidate:** complete NPO1--NPO4 in `nonlinear_phase_occupation.md`,
frozen Git blob `08972a5d854e4b7884cec3529deb61c41c15024b`.

**Verdict: NO_GAP_FOUND in the stated scalar-image scope.**

Reviewer: theorem-interface worker, 2026-10-24. The reviewer read the
complete candidate, complete `terminal_affine_barrier.md` at
`6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`, and the complete TNG
audit at `f892fce7c95acd16528603ff6d8336231b821f87`, and reconstructed
the changed arguments. The reviewer did not author NPO or TAB, but
has worked on the same project and its occupation interfaces. This
is a separate shared-context written review, not a blind review,
formal verification, or a full-target verdict.

## 1. Conditional freezing and the initial time layer

For each deterministic terminal time, conditioning at t-delta makes
the ballistic center, frozen covector and frozen scalar offset known.
On survival the terminal velocity is bounded by R, so the variation
of the covector costs exactly `R H_a |X_t-x_c|^p`; the scalar field
costs `H_c |X_t-x_c|^p`. No bound on the unfrozen field values is
needed. The normalized frozen covector is a unit vector and its
length is at least a_*, so TAB's velocity slab estimate has a
constant uniform over all realized centers and covectors. The
future law is not replaced by a stopped or frozen-coefficient law.
If survival has already failed, the target event is empty.

The centered position remainder is the integral of V_r-V_s. The
conditional upper stable bound and increment evenness give its tail
`C min(1,delta^(1+sigma)L^(-sigma))`. This uses a large-jump count
and a centered small-jump L2 maximal estimate, and hence needs no
first moment of the untruncated stable law. With
`L=(r/(RH_a+H_c))^(1/p)`, this proves NPO1.7. The zero-remainder case
is handled by its first term alone.

Substituting the displayed b_0 gives both powers equal to kappa_p.
The condition p>1/(1+sigma) makes kappa_p positive. For p<=1,
sigma<2 and alpha<1,

    (1+alpha)/p-alpha sigma >= 1-alpha(sigma-1)>0.

Thus b_0>kappa_p, and discarding the initial layer of length r^b_0
costs at most r^kappa_p. This verifies the time-integrated estimate
even when the entire horizon is shorter than that layer. All
arguments restart at deterministic translated times with the same
constants.

## 2. The primitive test genuinely controls arbitrary scalar sets

For the global C2 phase, a=grad_x psi and c=psi_t satisfy the p=1
input with constants controlled by its second derivatives. Before
exit, the exact derivative

    T(D psi)=psi_tt+2v dot grad_x psi_t+v^T D_x^2 psi v

is bounded. The test `H(psi)b_delta(D psi)` is bounded, C1 in the
transport variables, and C2 in velocity. Its transport derivative
contains `g(psi)chi(D psi/delta)` plus the stated bounded remainder;
it introduces no derivatives of g. At fixed (t,x), only the affine
velocity argument of b_delta enters the collision. Projection of
the stable upper measure therefore gives the exact scale
`||g||_1 delta^(-1-sigma)`, with constants depending on the upper
bound for grad_x psi. Neither a derivative of the original kernel
nor a derivative of g is needed.

The transport remainder costs `||g||_1 delta^(-2)` and the two
endpoints cost `||g||_1 delta^(-1)`. This explains the maximum
`m=max(2,1+sigma)`. Velocity overshoots cause no additional term:
the test is bounded globally in v, and its true stopped value is
used. Compact localization is legitimate since transport estimates
are required only before exit and the full collision increment
integral is controlled by the stable bound.

The complementary near-resonance region has cost C delta^kappa.
Smooth functions supported in any finite-measure open scalar set
can approximate its indicator pointwise with integrals bounded by
its measure. Dominated convergence in expected occupation gives
the open-set inequality. Lebesgue outer regularity and positivity
then give the same bound for any Borel set, including null sets;
no density of the image law has been assumed. The optimization in
delta yields precisely eta=kappa/(kappa+m). Infinite-measure sets
and measures exceeding one use the time bound.

The local phase formulation has its advertised qualification: all
derivative, nonvanishing-gradient, and Hölder comparisons needed
for the stopped paths and their possible ballistic centers must
hold on the chosen fixed neighborhood. No uniform extension of an
arbitrary local phase outside that region is being asserted.

## 3. Density, conditional oscillation, and the square function

The arbitrary-set estimate implies absolute continuity directly.
Applying it to superlevel sets of the density gives the weak-L^q
bound with q=1/(1-eta); finite-measure truncation and the total mass
bound justify the usual passage to unbounded superlevel sets and
the strong L^r bounds for 1<r<q.

For the oscillatory test, the primitive has supremum 1/n and its
derivative has modulus one. The same stopped calculation therefore
costs `C delta^kappa+C n^(-1)delta^(-m)`, and the selected delta
gives n^(-eta). Uniform conditional restart is valid from every
state in the same rectangle and for every remaining deterministic
time window. It does not assert that the scalar phase itself is a
Markov process.

Expanding the squared time integral over the two ordered time
triangles, condition at the earlier time s. The past phase factor
has modulus one; the conditional future integral is bounded by
C n^(-eta). Integrating the survival indicator over s costs at
most T, and the diagonal has zero planar time measure. This proves
NPO3.2 with a harmless factor two. It is not an inference from
Fourier decay to arbitrary-set density: that density was proved
independently by the nonnegative primitive test.

## 4. Exact remaining limitation

The receiving set is the inverse image of a Borel subset of R under
one deterministic smooth scalar phase with controlled derivatives
and nonvanishing spatial gradient. Its density estimate concerns
that scalar image only. It gives no summability of all spacetime
frequencies, no reconstruction of arbitrary projected receiving
sets, and no regularity of a merely measurable conditional velocity
center. The original exact kinetic transport and full kernel class
are retained, but the target Holder problem remains unresolved.
