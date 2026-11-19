# Sharp power perspective: a quantitative point-prior collision test

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved auxiliary diagnostic for one explicit prior and every
admissible original jump row; independent audit requested. This is not
a general-prior coercivity theorem. It identifies positive physical
work that the original/Bessel pair retains after bounded observed-only
entropy corrections lose the thin original velocity information.

The sharp normalization was suggested by `/root`. Inputs are the fixed
Bessel representation and common-source theorem in
`challenge_all_order_bessel_matrix_potential.md`, blob
`8a6002d80add612cf5c4febb6b79dec46162d6fd`, and
`root_bessel_reciprocal_source_bound.md`, blob
`16b355f6f9e7ebe0b444a5687b4eab15ff7aa25c`.

## 1. The sharp weight and the explicit prior

Fix `d>=1`, `0<sigma<2`, `b=1-sigma/2`, and `m>0`. Write
`J=Psi_m *_v`, and let

    M(epsilon)=integral_(|w|<=epsilon) Psi_m(w) dw.

Use the kinetic Gaussian covariance

    Q_p(h)=[[2h^(p+2) I,-h^(p+1) I],
             [-h^(p+1) I,h^p I]],       p>=1,
    epsilon=h^(p/2)/sqrt(2).

For a finite positive phase measure `mu`, put

    f_h=S_h mu,       g_h=J f_h,
    F_h(mu)=W(h) integral f_h^q g_h^(1-q),
    W(h)=M(epsilon)^(q-1),             1<q<=2.          (P1)

We study the unit point prior `mu_0=delta_(0,0)`. At this prior, with
`y=v+x/(2h)`,

    f_h(x,v)=G_(2h^(p+2))(x) phi_epsilon(y),
    g_h(x,v)=G_(2h^(p+2))(x) k_epsilon(y),
    phi_epsilon=G_(epsilon^2),
    k_epsilon=Psi_m*phi_epsilon,
    r_epsilon=phi_epsilon/k_epsilon.                    (P2)

Thus the power perspective reduces exactly to

    P_q(epsilon)=integral phi_epsilon r_epsilon^(q-1),
    F_h(mu_0)=M(epsilon)^(q-1) P_q(epsilon).             (P3)

No spatial-density or moment hypothesis on a general prior is being
inserted; this section specifies one prior for an exact diagnostic.

## 2. Uniform kernel estimates in all dimensional regimes

There are positive constants depending only on `d,b` such that, for
`m epsilon^2<=1`,

    k_epsilon(0) is comparable to epsilon^(-d) M(epsilon),
    k_epsilon(y)>=c k_epsilon(0)
                         exp(-|y|^2/(4epsilon^2)),
    k_epsilon(y)<=k_epsilon(0).                          (P4)

For the first estimate, Gaussian small-ball probabilities are bounded
above AND below by dimensional constants times
`(1+q_Gamma/epsilon^2)^(-d/2)`. Integrating in the Gamma mixture shows
that `M(epsilon)` is comparable to the determinant comparison factor.
The value `k_epsilon(0)` is exactly a dimensional constant times
`epsilon^(-d)` times that factor.

For the second estimate, retain only mixing variances
`q_Gamma>=epsilon^2`. Their contribution to `k_epsilon(0)` is at least
a fixed positive fraction of the whole. Indeed the omitted integral
over `(0,epsilon^2)` is at most `C m^b epsilon^(2b-d)`, while the
integral over `(epsilon^2,2epsilon^2)` is at least a positive constant
times the same expression when `m epsilon^2<=1`. On the retained
variances the Gaussian covariance is at least `2epsilon^2`, giving
the displayed exponential factor. Radial monotonicity gives the last
estimate in (P4).

Consequently

    r_epsilon(y)<=C M(epsilon)^(-1)
                          exp(-|y|^2/(4epsilon^2)),       (P5)
    r_epsilon(y)>=c M(epsilon)^(-1),       |y|<=epsilon.

For `1<q<=2`, with constants uniform over that range,

    c M(epsilon)^(1-q)<=P_q(epsilon)
                           <=C M(epsilon)^(1-q).        (P6)

In particular `c<=F_h(mu_0)<=C`: the sharp face stays nonzero in every
case, including `2b=d` and `2b>d`.

For reference, as epsilon tends to zero at fixed m,

    M(epsilon) is comparable to
       epsilon^(2b),                    2b<d;
       epsilon^d log(1/epsilon),         2b=d;
       epsilon^d,                       2b>d.             (P7)

The powers carry fixed-m constants. The coarser weight
`epsilon^(2b(q-1))` would make this point-prior face vanish when
`2b>d`, and also lose the logarithmic factor at equality. This is
why the small-ball normalization is used in (P1).

## 3. Every original jump is nonpositive at the point prior

The functional `F_h` is convex and positively homogeneous in the
original measure: the perspective `(a,b)->a^q b^(1-q)` is jointly
convex, and both smoothing maps are linear. It is also invariant
under phase translations. Therefore, for every phase point z and
`0<=tau<=1`,

    F_h((1-tau)mu_0+tau delta_z)<=F_h(mu_0).

Its one-sided derivative at zero is nonpositive. In particular, for
an original velocity mark `w`,

    D F_h(mu_0)[delta_(0,w)-delta_(0,0)]<=0.             (P8)

The first variation is a bounded smooth original-measure test at each
fixed `h>0`. This follows directly from the bounded ratio at that
scale and Gaussian convolution, or from the common-source theorem.
At the symmetric point prior its velocity difference is even and is
`O(|w|^2)` at zero. Thus its full stable-row generator is well-defined.

## 4. A quantitative decrement outside the Gaussian core

Differentiating the two components of the perspective, define

    A(w)=integral phi_epsilon(y-w) r_epsilon(y)^(q-1) dy,
    B(w)=integral k_epsilon(y-w) r_epsilon(y)^q dy.

Both are nonnegative, and `A(0)=B(0)=P_q`. The exact original jump
derivative is

    D F_h(mu_0)[delta_(0,w)-delta_(0,0)]
       =W(h)[q A(w)-(q-1)B(w)-P_q].                    (P9)

Using (P5) and (P6), followed by the elementary Gaussian integral,

    A(w)/P_q
       <=C exp[-(q-1)|w|^2/(2(q+1)epsilon^2)],          (P10)

where `C` can be chosen uniformly for `1<q<=2`. Choose

    R_q=[2(q+1) log(2q C)/(q-1)]^(1/2),

enlarging `C` to at least one if necessary. Then
`R_q<=C_1(q-1)^(-1/2)`, and for every `|w|>=R_q epsilon`,

    D F_h(mu_0)[delta_(0,w)-delta_(0,0)]
          <=-(1/2)W(h)P_q <=-c_1.                    (P11)

This uses only `B(w)>=0`; no favorable unproved bound on its size is
needed. The nonpositivity (P8) controls every complementary mark.

## 5. Full original-row collision work

Let the actual row at the point satisfy the original bounds

    lambda |w|^(-d-sigma)<=K(w)<=Lambda |w|^(-d-sigma),

with increment evenness. Pair its full generator with the first
variation of `F_h`. Equations (P8)--(P11) yield

    Collision_h
      :=integral D F_h(mu_0)[delta_(0,w)-delta_(0,0)] K(w)dw
      <=-c_2 lambda R_q^(-sigma) epsilon^(-sigma)
      <=-c_3 lambda(q-1)^(sigma/2) epsilon^(-sigma).     (P12)

All receiving marks are retained. The upper row bound justifies the
integral; the lower bound supplies the negative contribution. No
source-receiver symmetry or regularity of the row is required.
This is the actual original-row collision work, before splitting
it into matrix potential and signed finite remainder.

At the natural kinetic scale `p=2/sigma`,

    Collision_h<=-c_4 lambda(q-1)^(sigma/2)/h.           (P13)

The source constant here is independent of the original row's
oscillation or contrast beyond its elliptic lower bound. Constants
may depend on the fixed `d,b,sigma`; `m epsilon^2<=1` is retained.

## 6. Critical reaction and the parameter q

The sharp weight has the exact logarithmic derivative

    W'(h)/W(h)
       = [p(q-1)/(2h)] epsilon M'(epsilon)/M(epsilon).  (P14)

Radial monotonicity gives

    0<=epsilon M'(epsilon)/M(epsilon)<=d.               (P15)

Indeed `M(epsilon)>=|S^(d-1)|epsilon^d Psi_m(epsilon)/d`.
Combining (P6), (P14), and (P15),

    0<=W'(h)P_q(epsilon)<=C p d(q-1)/h.                (P16)

The leading logarithmic derivative tends to `min(2b,d)`. At
`2b=d` its leading correction is `-1/log(1/epsilon)`, as follows
by integrating the logarithmic kernel; this does not change the
upper bound (P16).

At `p=2/sigma`, the collision scale `(q-1)^(sigma/2)/h` dominates
the critical reaction scale `(q-1)/h` as `q` decreases to one,
because `sigma/2<1`. For example, choosing `q-1` below a fixed
constant times `lambda^(1/(1-sigma/2))`, with the dimensional and
order constants retained, makes the magnitude in (P13) at least
twice the bound in (P16). The parameter is chosen first, and the
small auxiliary-time limit is taken afterward.

This comparison is a diagnostic about the two terms, not permission
to discard the reaction in a physical/auxiliary identity. Its sign
depends on which side of that identity contains the auxiliary
derivative, and the finite boundary face remains part of the ledger.

## 7. Exact limitation and next test

Convexity makes the point prior an extremum of the smoothing functional;
it does not make `F_h` decrease under every state-dependent row at a
general prior. In particular (P8) has only been proved at the point
prior. A general row can move mass between different source points,
and its positive part must be estimated using actual row structure.

The next concrete problem is to extend the useful negative collision
scale to a quantitative measure of conditional velocity concentration,
while controlling the positive row-adaptation contribution by a paid
finite-label or exact same-law budget. The present calculation shows
that the sharp original/Bessel perspective passes the point-prior
transport and critical-face diagnostic; it does not supply that
missing general-prior inequality.
