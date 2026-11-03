# The ancient homogeneous degree floor also holds in the viscosity class

Date: 3 November 2026. Author: `/root/copy_current`.
Status: complete auxiliary candidate; independent audit requested.
Source being extended: `copy_ancient_homogeneous_ornstein_uhlenbeck_gap.md`
(AHO), frozen blob `deac493c48f58a4eedffa7ce84dcab077b2ead56`.
This pays precisely AHO's previously explicit classical-test interface.
It does not provide homogeneity for a general ancient failure profile.

## VHO1. A one-sided approximation adapted to the OU drift

Use AHO's one-position/arbitrary-velocity geometry and extremals. Write
xi=(y,z) and B(xi)=L xi for its linear drift matrix:

    B=((1+sigma)y/sigma+z_1, z/sigma).

The same letter denotes the associated first-order differential
operator. Let G be bounded, nonnegative, globally uniformly continuous,
and a patched-viscosity lower supersolution of

    M^-G-B dot grad G<=H                            (VHO1)

on a neighborhood of a fixed compact comparison domain. H is a
constant. Then on every strictly smaller compact domain there are
globally smooth bounded NONNEGATIVE functions G_n such that

    G_n->G uniformly,
    M^-G_n-B dot grad G_n<=H+o(1) uniformly.        (VHO2)

All receiving velocities are retained in this assertion. It is a
one-sided approximation only; no preservation of a second inequality
or of a dilation derivative is asserted.

## VHO2. Euclidean inf-convolution has a favorable OU drift error

For epsilon>0 set

    G_epsilon(xi)=inf_eta [G(eta)+|xi-eta|^2/(2epsilon)].

It is bounded between zero and ||G||_infinity, is globally Lipschitz
and semiconcave for fixed epsilon, and converges uniformly to G.
Every minimizing displacement d=xi-eta has

    |d|<=sqrt(2epsilon osc G).

Let phi touch G_epsilon from below at xi, and choose a minimizer eta.
Comparison with the one fixed quadratic indexed by eta shows
`p=grad phi(xi)=d/epsilon`. Translating phi by d and subtracting the
minimizing cost gives a lower test of G at eta. For every physical
velocity mark w, using the same shifted competitor in the envelope
gives

    G_epsilon(xi+(0,w))-G_epsilon(xi)
           <=G(eta+(0,w))-G(eta).

Consequently monotonicity of the patched extremal yields

    M^-G_epsilon-B(xi) dot p
       <=H+[B(eta)-B(xi)] dot p
       =H-d^T L d/epsilon.                         (VHO3)

The OU matrix is monotone in these ORIGINAL `(y,z)` coordinates:

    d^T L d
       =(1/sigma)[(1+sigma)d_y^2
                       +sigma d_y d_(z,1)+|d_z|^2]>=0.

For example, completing the square in d_(z,1) leaves
`1+sigma-sigma^2/4>0`, since 0<sigma<2. Thus the envelope preserves
VHO1 with no adverse drift error. A general Lipschitz drift would
instead cost at most a constant times
`|d|^2/epsilon<=2 omega_G(|d|)`, also vanishing here, but that more
general assertion is not needed.

For small epsilon the minimizer remains within the original equation
region at every base in the chosen smaller domain. There is no need
to impose an equation at remote minimizing points.

## VHO3. The precise Jensen defect pays smoothing

Fix epsilon and abbreviate W=G_epsilon. The elementary properties of
Euclidean inf-convolution give a finite global Lipschitz bound L_e
and an upper Hessian bound C_e=1/epsilon. At almost every point W is
twice Alexandrov differentiable. Its quadratic lower tests there,
followed by shrinking the patched velocity ball, show

    M^-W-B dot grad W<=H                         a.e. (VHO4)

The full operator is locally integrable in the base variables. One
direct verification uses the locally finite Hessian measure of the
semiconcave function: on a compact K and for small w,

    integral_K |delta_w^2 W| dxi<=C_K |w|^2.

Integration against |w|^(-d-sigma) is finite at zero because sigma<2;
boundedness pays the tail. Thus convolution of VHO4 and Fubini are
legitimate. These are the same semiconcave a.e. and integrability
steps used in SNR/JSR; the linear first-order drift adds no new
nonlocal term.

Let W_delta=W*eta_delta for a nonnegative smooth Euclidean mollifier.
It remains globally nonnegative. If

    f(a)=lambda a^+-Lambda a^-
        =Lambda a-(Lambda-lambda)a^+,

the exact positive Jensen defect at a velocity mark is

    f(E a)-E f(a)
       =(Lambda-lambda)[E a^+-(E a)^+]
       <=(Lambda-lambda)min(C_e|w|^2,8L_e delta).    (VHO5)

Here `a=delta_w^2 W(xi-h)` under the mollifier. The first bound uses
only upper semiconcavity, so large negative second differences do
not spoil it. The second uses Lipschitz continuity and the
1-Lipschitz positive-part map. Its stable integral tends to zero:

    integral min(C_e|w|^2,8L_e delta)|w|^(-d-sigma)dw
       <=C_(d,sigma) C_e^(sigma/2)
                          (L_e delta)^(1-sigma/2). (VHO6)

The linear drift commutator is bounded by

    |B dot grad W_delta-(B dot grad W)*eta_delta|
       <=||L|| L_e delta.                          (VHO7)

Combining VHO4--7 gives the uniform one-sided error tending to zero
as delta decreases, for each fixed epsilon. First choose delta small
at that epsilon, then let epsilon decrease. This proves VHO2. The
approximation order is essential; no uniform bound on L_e or C_e as
epsilon tends to zero is required.

The exact Jensen identity and its radial integral are inherited from
`../../nonlocal_jensen_uniform_residual_20261026b.md`, JSR1--4,
blob `9c63ba6f8b53bc2c04584a7c1f2e65d29cfbdc38`, read in full.
The new check is the OU envelope/commutator interface VHO3/VHO7.

## VHO4. Passing the actual fixed-set hitting estimate

Take the literal cutoff processes and fixed-set hitting constant in
AHO4. If G is as in VHO1, choose approximants VHO2 on a neighborhood
of the whole comparison domain D. For each fixed approximant choose
its exact minimizing even row and replace it by lambda below a mark
cutoff zeta. The extra source is
`C_(G_n,D) zeta^(2-sigma)`, which tends to zero for that fixed test.

Suppose G>=a>0 on a closed set A in the starting box and G>=0 at
every phase point. Uniform approximation gives G_n>=a-o(1) on A;
global nonnegativity is exact. Dynkin at the genuine hit, exit, or
fixed horizon therefore gives

    G_n(start)>=(a-o(1)) c_H |A|
                   -[H+o(1)+C_(G_n,D)zeta^(2-sigma)]T_0.

First send zeta to zero for the fixed n, then n to infinity. The
result is the same lower growth estimate for G:

    G(start)>=a c_H |A|-H T_0.                    (VHO8)

The true post-exit phase is harmless because G_n is nonnegative
globally, not because that receiver was discarded. The process may
depend on n and zeta: the hit constant is uniform, and no limiting
rough-row process is needed for this comparison.

## VHO5. Continuous-viscosity AHO, including the one-sign case

Every step of AHO2--3, including its exterior quotient comparison,
already uses only smooth patched tests, continuity and the common
sub-stable growth envelope. Those steps apply to continuous viscosity
profiles F satisfying the two OU extremal inequalities.

For the one-scale argument AHO5, form exactly its nonnegative compact
cutoff G from F. At comparison bases the cutoff is one, so upper or
lower tests transfer to the corresponding test of F with the proper
sign. The full receiving-tail calculation AHO13 remains pointwise
and gives VHO1 with H=C gamma. Apply VHO8 instead of direct classical
Dynkin. Its contradiction is unchanged. Thus AHO1's sign-changing
positive-degree floor holds in the continuous patched-viscosity class.

AHO7 transfers as well. Minima of `F+delta rho^beta` provide the same
smooth lower tests, hence force an attained zero global minimum of a
nonnegative supersolution. The cutoff G=chi F has the favorable
receiving sign and satisfies VHO1 with H=0. A positive closed level
set and VHO8 then contradict that minimum. Therefore the one-sign
exclusion, and hence the degree floor for ALL nonzero profiles, also
hold for continuous viscosity F.

Finally an exactly parabolic-homogeneous continuous viscosity U gives
the OU profile inequalities without differentiation of U. Lift a
smooth upper or lower test phi of F by

    Phi(-tau,x,v)=tau^(gamma/sigma)
                    phi(x/tau^(k/sigma),v/tau^(1/sigma)).

Exact homogeneity makes this a test of U near tau=1. A vanishing
strictifying time quadratic is optional. The tested transport
derivative and the patched receiving values at tau=1 are precisely
those of AHO1. No contact at the kinetic origin is made. Thus AHO's
ancient theorem, with its same one-position geometry and nonzero
terminal-point continuity, is now proved for continuous viscosity
profiles as well as for classical ones.

## VHO6. Relation to the full Liouville obligation

The exact saved general obligation is GPO2's ancient viscosity
Liouville theorem, not merely this homogeneous subclass:
`../../good_parameter_openness_liouville_equivalence_20261027a.md`,
blob `71809348f85f612e0ac976abf217aff3200f60c5`, read in full.
FVO2 and GPO4 supply global small-power growth for blowup witnesses;
they do NOT supply exact homogeneity or a small Euler residual.

The checked TVA construction
`../../two_sided_classical_viscosity_approximation_20261027a.md`,
blob `4ea38731d3b7478b40173aba2bde5e2674200c79`, already closes the
older classical-to-viscosity approximation gap in FVO. VHO does not
claim that interface as new or assume TVA preserves homogeneity.
Instead it uses only the one-sided comparison actually required by
AHO, with its OU drift verified explicitly. The full kinetic growth
Liouville theorem, general multi-position geometry, and homogeneous
tangent extraction remain separate obligations.
