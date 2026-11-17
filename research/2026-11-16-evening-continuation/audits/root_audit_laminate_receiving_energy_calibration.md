# Independent reconstruction of LRE26's full-tail energy calibration

Date: 2026-11-17 UTC. Reviewer: `/root`.
Status: CHECKED within the precise auxiliary scope below. This is a
written audit, not formal verification or external expert certification.

## Exact source and external input

Reviewed completely: LRE26 v1,
`../notes/challenge_laminate_full_tail_receiving_energy_and_forcing_gap.md`,
Git blob `b236402da3c40756ede72334e86e9a4ebb00fbf1`.

The finite template is Lemma 3.1 of Le--Sun--Tran,
*Unbounded variation solutions for uniformly elliptic equations in
nondivergence form in dimension three*, arXiv:2608.13380v1.
The root independently opened the arXiv record and the author-uploaded
full v1, then located the complete lemma, constants (23)--(27), proof
and iteration. The source supplies a smooth compact perturbation with
strictly indefinite Hessian, fixed compact child cubes, fixed positive
volume fraction and arbitrarily large fixed amplification c. Those
finite geometric facts suffice; its local PDE theorem is not being
mistaken for a theorem about jumps. The later v2 was not used.

Primary sources:
- https://arxiv.org/abs/2608.13380
- https://www.researchgate.net/publication/412248949_Unbounded_variation_solutions_for_uniformly_elliptic_equations_in_nondivergence_form_in_dimension_three

The extension to the full nonlocal original and natural generators is
the LRE argument audited below. Its contrast is fixed after the order,
template and spatial scale are selected, and can be very large.

## 1. Scale and collar reconstruction

The template may be fixed once, rescaled, and multiplied by alternating
signed amplitudes. Indefiniteness is invariant under a nonzero scalar
multiplier. Compactness of the one template, including its unchanged
boundary collar, gives strictly positive opposite-eigenvalue margins
and finite derivative constants. These constants need not be uniform
as c varies; c is fixed before N increases.

For any fixed order `0<sigma<2`, increasing c makes
`G=phi kappa^(4-sigma)c^(sigma/2)>1`. Since
`G=phi kappa^2 D`, it also gives `D=c rho^(2-sigma)>1`.
The condition `c rho>1` follows as well. Thus all prefix geometric
sums have the asserted direction, while profile amplitudes have
ratio `c rho^2=kappa^2<1`.

At a point whose last open active cube is generation k, the point
is outside every open child of generation k+1. Each future support
lies in the child's fixed interior collar. Its distance from the
point is therefore at least `eta0 r_(k+1)`, even at a child boundary
and even for another branch. At the last finite generation there
are no future terms. Outside the root the same argument uses its
fixed collar. This is sufficient for the claimed local prefix
identity; no lower bound on the distance to an open child boundary
itself is being assumed.

On that neighborhood, first and third derivative prefix sums are
bounded by `C |s_k|r_k` and `C |s_k|/r_k`; the opposite Hessian
eigenvalues have magnitude at least `c |s_k|`. Fixed eigenvector
cones and a sufficiently small fixed multiple of r_k give both
signed quadratic increment lower bounds in LRE10.

## 2. The full nonlocal tails

For each prefix perturbation, the exact split between the global
Hessian bound and the global amplitude bound gives absolute
increment mass at most `C |s_j|r_j^(2-sigma)`. Summation to k is
geometric because D>1. For j>k, the perturbation vanishes at the
evaluation point and its support has the collar separation just
proved. Its mass is at most `C ||F_j||_infinity r_(k+1)^(-sigma)`.
Summing AMPLITUDES gives LRE11, with a constant containing the
fixed D. Summing future Hessians would be invalid and is not done.

The cutoff quadratic contributes a fixed finite full-tail amount.
Integrating the positive and negative small cones and combining
these full upper bounds proves LRE12 with constants independent
of N. This is a genuine signed full-increment balance at a fixed
fractional order, not a second-order limit.

## 3. Exact natural ground and row selection

The paired natural increment in LRE13 is exactly the compensated
ground generator of an ORIGINAL even row. The small-scale error
from the two ground ratios is bounded by the first derivative
prefix estimate times an additional physical mark factor, plus
the second derivative term. A single sufficiently small physical
scale epsilon makes it smaller than the cone margin at EVERY
generation. The full upper bound follows from the exact product
identity LRE15, with the same prefix and separated future-amplitude
estimates. The ground denominator is bounded below on the declared
phase compact. No receiving tail is omitted.

For each fixed N, A_N and B_(N,b) are smooth in phase on a
neighborhood of the compact. Paired phase derivatives have an
integrable quadratic small-mark bound; far marks are integrable.
The positive approximation to the absolute increment is monotone
as b decreases. Compactness supplies uniform approximation in
phase, and the strict ratio margin supplies `|C_N|<1` uniformly
in N. This justifies the smooth positive original row, even in
the physical mark. Smoothness at the excluded point w=0 is not
claimed or needed: the stated bounded scaled mark derivatives
are the appropriate fixed-stage condition.

The phase cutoff is one on B_epsilon and all fine perturbations
are contained in epsilon Q, whose circumradius is less than
epsilon. Outside B_epsilon there is a fixed positive separation
from every perturbation. The full natural large-mark rate is
uniformly bounded for the Student ground. Consequently the
GLOBAL generator is uniformly bounded there; inside it vanishes
by the exact selector. This respects the maximum principle:
the bounded nonconstant profile is not declared harmonic globally.

An additional exact identity is available from the construction:

    L_(q_N)^g W_N=(1-zeta)L_1^g W_N.

It follows directly from `C_N B_N=A_N` on the cutoff support,
and q_N=1 outside. It is a useful source identity, not an estimate
on its actual future semigroup.

## 4. Receiving energy and actual future work

Within every generation-N cube the profile is quadratic plus an
arbitrary affine function. Simultaneously reflecting the two
integration variables makes their mixed quadratic/affine term
odd. The remaining quadratic squared increment has a strictly
positive finite reference integral for every sigma<2. Scaling
and summing the disjoint cubes gives exactly the factor
`phi^N c^(2N)rho^((4-sigma)N)=G^N`.

The Student product receiving weight is `q_N g(v)g(v+w)/Z`.
On those compact pairs it is bounded below by a fixed positive
constant. Thus the genuine complete receiving energy dominates
the calculated seminorm. All other receivers are nonnegative
and remain included.

At each finite stage, the declared smooth-row construction gives
the actual process. After multiplying by `a_N=G^(-N/4)`, the
field and its GLOBAL generator are at most C a_N. The exact
square formula therefore bounds future ordinary jump work by
C_H a_N^2. In the count-times-square formula a genuine reset
contributes the receiving square, not the sending square. Its
nonnegative sign allows it to be discarded in the asserted
upper bound for count-weighted future work. The constant-rate
compensator also gives the stated terminal-count version.

At the genuine product source the instantaneous energy is instead
at least `c a_N^2 G^N=cG^(N/2)`. The row and field are independent
of position and time, so using any actual source parent simply
multiplies this number by its true source mass. There is no
reference parent substitution.

## 5. Accepted scope and remaining obligations

No gap was found in the finite-N construction or its dynamic
one-color calibration. It rules out an energy-trace estimate
based only on bounded profiles, small bounded forcing, receiving
fidelity and ordinary/count-weighted future work. Its original
untransformed version also rules out a uniform full-order energy
bound for bounded classical locally harmonic jump profiles at
the chosen fixed contrast.

It does NOT establish failure of the actual NLA trace premise.
The exact fixed-gap harmonic correction in LRE23 has no proved
receiving-energy bound, the terminal payoff there is velocity
dependent, and the native two-color coarse face is absent.
The construction is also compatible with a sufficiently small
positive Holder exponent. None of these obligations is removed
by the present audit; the unrestricted target remains open.
