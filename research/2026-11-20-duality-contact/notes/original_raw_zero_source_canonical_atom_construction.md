# RZA35 — Zero original source and zero receiving gap do not exclude a canonical spatial atom

20 November 2026. Author: `/root/original_law`. **Explicit auxiliary
construction; independent audit requested.** This is a family of actual
bounded classical solutions, with one fixed ellipticity interval and zero
source. The family is uniformly Lipschitz, so it is **not** a counterexample
to the target. Its canonical normal-image measures nevertheless acquire a
spatial atom. Thus even the original equation, vanishing raw source, and
zero original receiving gap do not by themselves imply spatial absolute
continuity of this auxiliary measure.

This strengthens the diagnostic CSD35,
`root_canonical_current_spatial_atom_diagnostic.md`, exact blob
`6a18a7a05dd1770eca8fc4bde50017a9e9b53711`. It uses the canonical-current
identity of NMC35, `original_canonical_normal_positive_matrix_current.md`,
exact blob `a184897d6fc9dd7f61f0823978ad869e63374a71`, but the current can
also be verified directly by the cofactor differentiation identity below.

## 1. Fixed parameters and a bounded spatial cusp

Work in one spatial and one velocity dimension. Fix `0<sigma<2` and a
finite time interval `0<=t<=T`. Write

    nu(dw)=|w|^(-1-sigma) dw,
    delta_w^2 u(v)=u(v+w)+u(v-w)-2u(v),
    L_k u(v)=(1/2) integral delta_w^2 u(v) k(w) nu(dw).

The constant reference row is `k=2`. Put

    gamma_sigma=integral (1-cos w) nu(dw),

which is finite and strictly positive. For `0<epsilon<1`, define

    F_e(x)=sqrt(x^2+epsilon^2)-sqrt(x^2+1)+1-epsilon.

Then

    0<=F_e<=1,             F_e(0)=0,
    |F_e'|<=1,             F_e''=b_e-b_1>=-1,
    b_e(x)=epsilon^2/(x^2+epsilon^2)^(3/2).

For example, nonnegativity follows because
`r -> sqrt(x^2+r^2)-r` is decreasing for positive r. Moreover,

    F_e -> F_0=|x|-sqrt(x^2+1)+1 uniformly,
    F_e'' dx -> 2 delta_0-b_1(x) dx,
    F_e' -> sign(x)-x/sqrt(x^2+1) for x nonzero.             (R1)

The derivative convergence is bounded, and hence is strong in every
finite local Lebesgue norm. The measures `b_e dx` have total mass two and
form an approximate identity at zero.

## 2. A stable heat background with nowhere vanishing absolute curvature

Set `a(v)=exp(-v^2)` and

    phi(t,v)=exp(-2 gamma_sigma t) cos v
             +exp(-2 gamma_sigma 2^sigma t) cos(2v).

The exact identity

    partial_t phi=L_2 phi                                 (R2)

follows by the stable scaling substitution. Define

    E_phi(t,v)=integral |delta_w^2 phi(t,v)| nu(dw).

There are constants `0<c_T<=C_T<infinity`, depending only on sigma and T,
such that

    c_T<=E_phi(t,v)<=C_T  for every (t,v) in [0,T] x R.     (R3)

Here is a proof of the lower bound, including the issue of cancellation
between the two modes. The functions

    w -> cos w-1,            w -> cos(2w)-1

belong to `L1(nu)` and are linearly independent there. Indeed a linear
combination which vanishes `nu` almost everywhere vanishes everywhere by
continuity; evaluating at `w=pi` and then `w=pi/2` makes both coefficients
zero. Consequently their `L1(nu)` norm defines a norm on the
two-dimensional coefficient space and dominates a positive constant times
the Euclidean coefficient norm. The coefficients of `delta^2 phi/2` are

    exp(-2 gamma_sigma t) cos v,
    exp(-2 gamma_sigma 2^sigma t) cos(2v).

Both exponential factors have a positive lower bound on `[0,T]`, and
`max(|cos v|,|cos(2v)|)>=1/2`. These facts prove (R3). The upper bound
also follows directly from bounded second derivatives for `|w|<=1` and
bounded values for `|w|>1`.

The same elementary split gives finite constants

    E_a=sup_v integral |delta_w^2 a(v)| nu(dw),
    B=sup_v |v a(v)|+sup_v |L_2 a(v)|.                    (R4)

Choose a fixed `A>0` sufficiently large that

    A c_T-E_a >= 4B+1.                                   (R5)

No parameter in this choice depends on epsilon.

## 3. Exact cancellation by an admissible even original row

Consider the globally bounded classical field

    R_e(t,x,v)=F_e(x) a(v)+A phi(t,v).

Its defect under the fixed reference row is exactly

    D_e:=Y R_e-L_2 R_e
        =v F_e'(x) a(v)-F_e(x)L_2 a(v),
    Y=partial_t+v partial_x.                              (R6)

In particular `|D_e|<=B` everywhere. Its full absolute paired velocity
curvature satisfies

    E_e(t,x,v):=integral |delta_w^2 R_e(t,x,v)| nu(dw)
        >=A E_phi(t,v)-F_e(x) E_a
        >=4B+1.                                         (R7)

It also has a uniform upper bound `E_a+A C_T`. Now define the original row

    theta_e(t,x,v)=2D_e(t,x,v)/E_e(t,x,v),
    k_e(t,x,v,w)=2+theta_e(t,x,v)
                         sign(delta_w^2 R_e(t,x,v)),       (R8)

with `sign(0)=0`. This is a measurable row, even in w, and

    1<=k_e<=3                                           (R9)

uniformly in all variables and epsilon. Indeed (R7) gives the stronger
bound `|theta_e|<1/2`. Its full nonlocal integral gives

    L_(k_e) R_e=L_2 R_e+(theta_e/2) E_e
               =L_2 R_e+D_e=Y R_e.                     (R10)

Thus these are exact solutions with **h=0**, for the one fixed tuple
`d=1`, `s=sigma/2`, `lambda=1`, `Lambda=3`. Every true velocity receiver is
used in (R7)--(R10). There is no truncation, change of source law, hidden
forcing, or source/receiver symmetry assumption. For sigma at least one,
the original principal value exists because the row is even and the
paired second difference is absolutely integrable. Smoothness of the
solution is not impaired by mere measurability of its row, which is allowed
by the target hypotheses.

The family is uniformly bounded and uniformly Lipschitz in t, x, and v:
`F_e`, `F_e'`, `a`, `a'`, and all the required derivatives of phi have
uniform bounds. Therefore (R10) emphatically does not violate the desired
Hölder estimate. It only tests an auxiliary inference concerning normal
image measures.

## 4. A transported quadratic makes every point a genuine contact

Let

    q(t,x,v)=(L/2)[(x-tv)^2+v^2],
    Q(t)=D^2_(x,v) q
        =L [[1,-t],[-t,1+t^2]].                           (R11)

Then `Yq=0`. The least eigenvalue of `Q(t)` is at least
`L/(2+T^2)`. On the other hand,

    D^2 R_e = a(v)b_e(x) [[1,0],[0,0]] + H_e,

where the symmetric matrix `H_e` is uniformly bounded in operator norm,
independently of epsilon, on the entire strip. Explicitly its entries are

    (H_e)_xx=-a b_1,
    (H_e)_xv=F_e' a',
    (H_e)_vv=F_e a''+A phi_vv.

Choose a fixed L so large that

    D^2 Gamma_e >= I,        Gamma_e:=q+R_e.               (R12)

This works globally and uniformly in epsilon. Hence `Gamma_e` already is
its own convex envelope: every physical point is an original contact, and
the actual receiving gap `q+R_e-Gamma_e` is identically zero at every
receiver. There is no filled-face substitution in this construction.

The quadratic growth of q and boundedness of R give a globally smooth,
proper Legendre map with inverse gradient. In particular the ordinary
normal image under `nabla Gamma_e^*` is exactly

    mu_e=det(D^2 Gamma_e) dx dv.                           (R13)

## 5. The canonical positive current and its bounded matrix

Since `Yq=0`, the exact normal dual source is `-Y R_e` at its contact.
The quantity `Y R_e=v F_e'a+A phi_t` is uniformly bounded everywhere.
Choose a fixed constant C with

    W_e:=C+Y R_e >=1.

The canonical positive matrix is

    M_e=W_e cofactor(D^2 Gamma_e) dx dv.                  (R14)

It obeys, for all compactly supported physical tests in the open strip,

    partial_t mu_e+v partial_x mu_e=div_(x,v)^2 M_e.      (R15)

One direct verification uses the Piola identity for a smooth Hessian.
For the kinetic vector field `Bz=(v,0)` with `tr B=0`,

    Y det(D^2 Gamma_e)
       =cofactor(D^2 Gamma_e):D^2(Y Gamma_e),

because the two commutator terms contract to
`2 det(D^2 Gamma_e) tr B=0`. The divergence of each row and column of the
cofactor vanishes, so the right side is precisely `div^2 M_e`; the
constant C contributes a null cofactor current. This proves (R15) without
requiring any limiting normal-map theorem.

Moreover `M_e=A_e mu_e` with

    A_e=W_e (D^2 Gamma_e)^(-1).                           (R16)

By (R12), these positive matrices have a uniform finite upper bound. Put

    B_e(t,x,v)=L(1+t^2)+F_e(x)a''(v)+A phi_vv(t,v).

Their velocity diagonal has a uniform strictly positive lower bound:

    (A_e)_vv >=1/B_e >=1/sup B_e>0.                     (R17)

The first inequality follows from `(H^-1)_ii>=1/H_ii` for any positive
definite matrix H. Thus domination by the occupation, bounded matrix
coefficients, and a velocity diffusion floor all hold for this auxiliary
current, just as in CSD35.

## 6. The limiting normal image has a spatial atom

The exact Hessian determinant is

    det(D^2 Gamma_e)
       =[L-a(v)b_1(x)] B_e(t,x,v)
          -[-Lt+F_e'(x)a'(v)]^2
          +a(v)b_e(x) B_e(t,x,v).                        (R18)

The first two terms are uniformly bounded and converge in local L1.
At x=0, since `F_e(0)=0`,

    B_e(t,0,v)=B_*(t,v):=L(1+t^2)+A phi_vv(t,v)>=1.

The functions `B_e` are uniformly Lipschitz in x and uniformly bounded
on the whole strip. Hence their product with the approximate identity
`b_e dx` converges locally weakly, also after integration in t and v, to
`2 B_*(t,v) delta_0(dx)`. Formula (R18) therefore gives

    mu_e -> rho_ac(t,x,v) dx dv
               +2a(v)B_*(t,v) delta_0(dx) dv,            (R19)

where, for x nonzero,

    rho_ac=[L-a b_1][L(1+t^2)+F_0 a''+A phi_vv]
                      -[-Lt+F_0' a']^2.

The limiting absolutely continuous density is nonnegative, as can also
be seen by passing to the positive Hessian away from zero. The atom is
strictly positive for every t and every finite v. In particular the
spatial marginals of `mu_e` are not uniformly integrable on any compact
velocity interval. On `|x|<=epsilon`, their densities have a lower bound
of order `1/epsilon`, so their local Lq norms diverge for every q>1.

All these conclusions coexist with the exact original zero-source
equation (R10), uniform full velocity curvature, genuine contacts
everywhere, and a vanishing true receiving gap.

## 7. Exact scope and remaining native structure

The construction rules out the following generic route: infer spatial
nonconcentration of the canonical normal image merely from a bounded
original solution, raw source tending to zero, bounded full velocity
curvature, and zero or source-paid receiving gap. These properties can
hold with raw source exactly zero and gap exactly zero while the image
concentrates.

It does not rule out an argument using the native complementary
sharp-failure pair, its quantitative opposite-colour low-height witnesses,
its common original-prefix source law, or estimates uniform in a
separately variable small quadratic parameter for one fixed original
profile. Those ingredients are absent here. In particular L in (R11) is
fixed and chosen large enough to expose every contact. Scaling both the
field and quadratic by the same positive constant can make the quadratic
arbitrarily small and preserves the atom after the corresponding normal
normalization, but it changes the original profile together with that
parameter. It is not a uniform-in-c statement for a fixed profile.

Any successful duality/regularization proof must consequently retain a
genuinely complementary or original-law communication constraint, or
seek a weaker conclusion than absolute continuity of this uncoloured
canonical measure. The positive cofactor current alone, even supplemented
by the exact raw equation and zero receiving gap, cannot supply that
conclusion.
