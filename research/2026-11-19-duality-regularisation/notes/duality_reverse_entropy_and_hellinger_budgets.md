# Reverse entropy and fractional affinity budgets for the fixed Bessel pair

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: auxiliary estimates with self-contained derivations; independent
audit requested. These statements quantify possible changes of carrier
without claiming a physical-time coercive inequality.

Inputs: the Gaussian--Gamma representation of the fixed Bessel observation
in `challenge_all_order_bessel_matrix_potential.md` (blob
`8a6002d80add612cf5c4febb6b79dec46162d6fd`) and the common Gaussian auxiliary
flow used in `challenge_bessel_pair_kinetic_relative_entropy.md` (blob
`3a2f9c2341e592457f00e3a39e6ae46c079be981`). The sharpness example is
`duality_relative_fisher_carrier_obstruction.md` (blob
`669138f08cfec423d9d9f3421389d2abe2863165`).

## 1. Setting and the Gaussian translation inequality

Let `mu` be any finite nonnegative phase measure, with mass `M`, and let
`0<b<1`, `m>0`, `p>=1`. The zero-mass case is trivial. Put

    Q_p(h) = [[2h^(p+2) I, -h^(p+1) I],
              [-h^(p+1) I, h^p I]],
    B_p(h)=Q_p'(h)/2,
    f_h=G_(Q_p(h))*mu,
    g_h=Psi_m *_v f_h,
    r_h=f_h/g_h.

The kernel `Psi_m` is the centered Gaussian mixture whose variance
parameter has Gamma shape `b` and rate `m`. In particular its noise `W`
has covariance `(b/m)I`. Both densities solve the same positive auxiliary
diffusion `partial_h u=div(B_p grad u)`. Neither a density nor a moment of
the prior `mu` is assumed.

For any positive covariance `Q`, any finite prior `mu`, and any translation
`a`, the relative entropy satisfies

    D((G_Q*mu)(.-a) || G_Q*mu)
        <= (M/2) a^T Q^(-1) a.                         (E1)

To prove (E1), normalize `mu` by `M`, retain the latent prior point `Y`,
and compare the joint laws `(Y,Y+G+a)` and `(Y,Y+G)`. Their relative
entropy is the Gaussian translation entropy `a^T Q^(-1)a/2`. Taking
the second marginal decreases relative entropy. This is also a direct
application of the integral log-sum inequality. No moment of `Y` enters.

## 2. A sharp reverse-carrier weighted budget

Convexity of relative entropy in its first argument, followed by (E1),
gives

    D_rev(h):=D(g_h||f_h)
       <= E_W D(f_h(.-(0,W))||f_h)
       <= (M/2) E[W^T (Q_p(h)^(-1))_(vv) W]
       = Mdb/(m h^p).                                  (E2)

The estimate holds at every `h>0`; no restriction `mh^p<=1` is needed.
It is finite for arbitrary finite priors.

The same-heat relative entropy identity is now oriented in the reverse
direction:

    -D_rev'(h)=I_rev(h)
       := integral g_h |grad log(f_h/g_h)|^2_(B_p(h)).    (E3)

The sign inside the logarithmic gradient is immaterial after squaring.
On each positive auxiliary interval this identity follows from the
two-solution convex chain rule. For general finite priors it follows by
positive-time approximation and truncation of the relative entropy.
Finiteness of (E2) supplies the needed entropy boundary value; the
integrated identity allows the Fisher integrand initially to be an
extended nonnegative quantity. In particular it is finite for almost
every auxiliary time on each compact positive interval.

For every `theta>p` and `H>0`, integration of (E3) and (E2) yields

    integral_0^H h^theta I_rev(h) dh
       <= [theta/(theta-p)] (Mdb/m) H^(theta-p).         (E4)

Indeed the lower boundary `epsilon^theta D_rev(epsilon)` tends to zero,
and the nonpositive terminal contribution can be discarded. The exponent
condition is sharp for an all-prior claim: the centered point prior in
the companion obstruction has

    I_rev(h)=dbp/(m h^(p+1)) - d(p+1)/h + I_(B_p)(g_h),
    0<=I_(B_p)(g_h)<=d(p+1)/h.

Its weighted integral diverges whenever `theta<=p`. Smooth Gaussian
priors approximating that point mass also preclude a uniform bound at
or below this threshold.

Thus the reverse carrier can be paid, but it requires strictly more than
`p=2/sigma` powers at the natural stable kinetic covariance. The smaller
comparison exponent `pb=p-1` does not suffice.

## 3. An unweighted budget with an intermediate ratio factor

For `0<q<1`, define the fractional affinity and its convex deficit by

    A_q(h)=integral f_h^q g_h^(1-q)=integral g_h r_h^q,
    E_q(h)=M-A_q(h).

Hölder's inequality and nonnegativity give `0<=A_q<=M`, hence
`0<=E_q<=M`. The corresponding nonnegative pointwise perspective is

    F_q(f,g)=q f+(1-q)g-f^q g^(1-q).

Its Hessian evaluated on the two gradients gives exactly

    Hess(F_q)[grad(f,g),grad(f,g)]_B
       =q(1-q) g r^q |grad log r|^2_B.

Consequently the common auxiliary heat flow obeys

    -E_q'(h)=A_q'(h)
       =q(1-q) integral g_h r_h^q
                             |grad log r_h|^2_(B_p(h)). (E5)

One can justify (E5) first for ratios bounded away from zero and infinity,
then approximate the nonnegative convex perspective by convex functions
with truncated slope. The bound `F_q<=qf+(1-q)g` gives integrable mass
control, and monotone convergence recovers the nonnegative Hessian term.
This avoids a density or entropy assumption at auxiliary time zero.

Integrating (E5) over arbitrary positive intervals and then approaching
zero gives the all-prior, unweighted estimate

    integral_0^H integral g_h r_h^q
                      |grad log r_h|^2_(B_p(h)) dh
       <= M/[q(1-q)]                              for every H>0. (E6)

For ratios below one, `r^q` is larger than the forward relative-entropy
weight `r`. Thus (E6) moves partway toward the matrix carrier `g_h` while
retaining a necessary ratio factor. Taking `q` to zero does not give an
unweighted `g_h` estimate: the constant diverges, and the point-prior
example proves that such an endpoint is false.

## 4. Physical source and coercivity obligations remain

The gain in (E6) has an explicit cost in the physical equation. Up to
irrelevant linear mass terms, the derivatives of the convex deficit are

    partial_f F_q = q - q r^(q-1),
    partial_g F_q = (1-q) - (1-q) r^q.

The first is unbounded as `r` tends to zero. A generic signed finite-total-
variation source in the original equation therefore cannot be paired
with this derivative using only its total variation. The relative entropy
and power-perspective source rules must be recomputed for this functional.
Favorable signs, a stronger source density statement, or a controlled
truncation would be genuine extra input.

There is also no local physical coercivity conclusion from (E5). For
example, the original diffusion flux has form `div_v^2(A g_h)`, and its
contribution through `partial_f F_q` differentiates `r^(q-1)`, producing
a factor `g_h r^(q-1)` before the other component and the Bessel convolution
are combined. Dropping that factor or replacing the full pair operator
by a local elliptic one is not justified. The full physical derivative,
including the convolved second component, must be analyzed as a whole.

Equations (E4) and (E6) are available auxiliary resources. They identify
two precise alternatives for any proposed closure: pay more than `p`
auxiliary powers for the reverse carrier, or retain a positive ratio
power and account for its physical source and diffusion terms.
