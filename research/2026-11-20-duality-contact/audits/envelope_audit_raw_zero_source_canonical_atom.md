# Independent audit of RZA35

20 November 2026. Auditor: `/root/envelope`.

Candidate: `../notes/original_raw_zero_source_canonical_atom_construction.md`,
exact Git blob `1bcea6e89cf99394b62190af8ac76e575b32312b`.

**Verdict: NO_GAP_FOUND within the stated auxiliary scope.** The example
is an actual uniformly bounded, uniformly Lipschitz family of classical
zero-source solutions for one fixed admissible interval `1<=k<=3`.
Its associated full-phase convex normal image concentrates spatially.
This does not contradict the target Hölder theorem and does not furnish
the native complementary failure configuration.

## 1. Original equation and full tails

The identities for the bounded cusp profile are exact:

    F_e''=e^2/(x^2+e^2)^(3/2)-1/(x^2+1)^(3/2),
    0<=F_e<=1,  |F_e'|<=1.

The first nonnegative Hessian summand has total mass two and converges
weakly to `2 delta_0`. Uniform convergence of `F_e` and bounded convergence
of `F_e'` away from zero establish the other limits used in the note.

For each cosine mode, paired stable integration gives
`L_2 cos(nv)=-2 gamma_sigma |n|^sigma cos(nv)` under the note's convention
`L_k=(1/2) integral delta^2 k nu`. Thus the two-mode background is an exact
solution of the constant-row equation. Its absolute paired curvature has
a uniform positive lower bound on every fixed finite time strip: the two
functions `cos w-1` and `cos(2w)-1` are linearly independent in `L1(nu)`,
and the two coefficient functions cannot vanish simultaneously. Finite
dimensional norm equivalence proves the asserted bound with no pointwise
sign assumption on the sum of modes.

Both the near-zero integral of a bounded second difference and the
far-field integral of a bounded function are finite for every
`0<sigma<2`. These splits verify all absolute curvature bounds for `a`
and the background. The lower bound

    E_e>=A c_T-E_a>=4B+1

is therefore uniform in all original source variables and in `e`.
The correction coefficient satisfies
`|2D_e/E_e|<=2B/(4B+1)<1/2`. Since the paired second difference is even in
the increment, the constructed row is measurable and increment-even.
Its correction to the operator is exactly

    (1/2) integral delta^2 R_e theta_e sign(delta^2 R_e) nu
      =(theta_e/2) E_e=D_e.

This proves the original equation with zero source and the full original
receiving fibers. For `sigma>=1`, evenness gives the legitimate symmetric
principal value from the absolutely convergent paired expression.

## 2. Convexity, genuine contacts, and the current

The transported quadratic has `Yq=0`. Its Hessian has determinant `L^2`
and trace `L(2+t^2)`, so its least eigenvalue is at least
`L/(2+T^2)`. After removing the nonnegative rank-one term
`a(v)b_e(x) e_x tensor e_x`, every entry of `D^2 R_e` is bounded uniformly
in `e`, globally on the strip. One fixed sufficiently large `L` therefore
makes `D^2(q+R_e)>=I`. All phase points are genuine contacts, and the
original receiving gap is exactly zero everywhere.

Strict convexity and quadratic growth make the gradient map globally
invertible. The ordinary normal-image density is consequently
`det D^2 Gamma_e`. For `H=D^2 Gamma_e`, the exact commutator is

    YH=D^2(Y Gamma_e)-B^T H-HB,

where `Bz=(v,0)`. Contracting with `cof H` gives no extra zeroth-order
term because `tr B=0`. The Piola identity for a Hessian then yields

    Y det H=div^2[(C+Y Gamma_e) cof H].

Here `Y Gamma_e=Y R_e`, and `C` can be fixed independently of `e` so that
the multiplier is at least one. This verifies the sign and the exact
cofactor current directly, without a singular normal-map limit.

The coefficient matrix relative to the occupation is
`(C+Y R_e) H^{-1}`. It is uniformly bounded above because `H>=I`, and its
velocity diagonal has the asserted positive lower bound by the Schur
complement inequality `(H^{-1})_vv>=1/H_vv`. This is a statement about
the auxiliary second-order current. It does not identify it as an
original kinetic stable generator or give control of spatial and mixed
current terms beyond the bounds actually stated.

## 3. Concentration and scope

In the determinant expansion the only concentrating term is
`a(v)b_e(x)B_e(t,x,v)`. The multiplier `B_e` is uniformly Lipschitz in
`x` and equals `L(1+t^2)+A phi_vv(t,v)` at zero, independently of `e`.
Thus its weak limit is exactly

    2a(v)[L(1+t^2)+A phi_vv(t,v)] delta_0(dx) dv.

The remaining terms converge in local `L1`. The singular coefficient is
strictly positive. On every fixed compact velocity interval, the
determinant is bounded below by a positive multiple of `1/e`, up to a
uniform additive constant, when `|x|<=e`. This proves failure of uniform
integrability and divergence of each local `Lq` norm for `q>1`.

The original fields themselves have uniform bounds on their first time,
space, and velocity derivatives. They consequently have uniform Hölder
bounds and cannot refute the target. The quadratic is fixed and chosen
large relative to the background. Changing that quadratic by scaling the
entire original field changes the profile; it does not establish a
uniform small-quadratic obstruction for one fixed native failure family.

The supported conclusion is precise: the exact zero-source original
equation, bounded original velocity curvature, zero receiving gap, and
this positive canonical current do not, by themselves, imply spatial
absolute continuity of the uncoloured canonical normal image. An argument
using the native complementary heights or stronger original-law
communication remains outside the construction.
