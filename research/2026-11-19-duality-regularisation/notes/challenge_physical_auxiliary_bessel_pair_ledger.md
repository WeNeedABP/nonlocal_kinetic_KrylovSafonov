# Exact physical and auxiliary ledger for the fixed Bessel pair

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: algebraic identities and auxiliary bounds with reconstructed proofs;
independent audit requested. No physical coercivity inequality is claimed.
This note records every term of the proposed two-density entropy before
attempting absorption. In particular it retains the actual original mass,
the Bessel transport commutator, and the derivative of a critical weight.

## 1. Fixed Bessel scale and a separate fractional kinetic Gaussian

Let `0<sigma<2`, `b=1-sigma/2`, and fix `m>0`. Write `J=Psi_m *_v`,
where the probability kernel has multiplier

    (1+|eta|^2/(2m))^(-b).

The all-order positive matrix representation, proved in
`challenge_all_order_bessel_matrix_potential.md`, frozen blob
`8a6002d80add612cf5c4febb6b79dec46162d6fd` and independently audited in
`../audits/duality_audit_all_order_bessel_potential.md`, yields

    T mu = c_m D_v D_v:(A g) + S,       g=J mu,               (L1)
    T=partial_t+v.grad_x,               c_m=Z_m/2>0,
    lambda0 I<=A<=Lambda0 I.

Here `S` is the original common signed source, including the finite signed
Bessel remainder and any actual stopping/source terms. It is not replaced
by a source for a modified process. The time and transport derivative in
(L1) acts on `mu`, not on `g`.

For `p>=1` define the Gaussian convolution `S_h` with covariance

    Q_p(h) = [[2h^(p+2) I, -h^(p+1) I],
              [-h^(p+1) I, h^p I]],
    B_p(h)=Q_p'(h)/2.                                      (L2)

Both `Q_p` and `B_p` are positive definite. After rescaling x-gradients
by `h` and factoring out `h^(p-1)`, twice `B_p` becomes

    [[2(p+2) I, -(p+1) I],[-(p+1) I,p I]],

whose determinant per coordinate is `p^2+2p-1>0`. Consequently

    |(xi,eta)|^2_(B_p)
      is comparable to h^(p+1)|xi|^2+h^(p-1)|eta|^2,         (L3)

with constants depending only on p. The natural stable covariance is
`p=2/sigma`; throughout this note the Bessel parameter m remains fixed.
Changing p does not mean setting `m=h^(-p)`.

Set

    u=S_h mu,         z=S_h g=J u,       r=u/z,
    A_h z=S_h(A g),   e=S_h S.                              (L4)

For positive auxiliary time and nonzero finite original mass, u and z
are positive smooth densities. Ellipticity is preserved in `A_h` by
positive weighted averaging. Both `A_h z` and z solve the same auxiliary
heat equation; this is a valid passive label because m is fixed.

## 2. Both exact physical equations and the two commutators

For a Gaussian kernel with covariance Q,

    [T,S_Q]mu=-(Q_vx:D_x^2+Q_vv:D_x D_v)S_Q mu.

Indeed the transport difference is convolution against
`w_v.grad_x G_Q`; the Gaussian identity
`w_v G_Q=-Q_vx grad_x G_Q-Q_vv grad_v G_Q` gives the formula.
Therefore define

    C_h=h^(p+1)Delta_x-h^p D_x.D_v
       =div_(x,v)(Cmat_h grad_(x,v)),
    Cmat_h=[[h^(p+1) I,-h^p I/2],[-h^p I/2,0]].              (L5)

The matrix Cmat_h is indefinite. Its positive spatial block is the
possible source of hypoelliptic coercivity; its mixed term must be kept.

Let `P_m=(1-Delta_v/(2m))^(-1)`. The Bessel Fourier multiplier gives

    (w Psi_m)*_v mu=-(b/m) grad_v P_m g,
    [T,J]mu=-(b/m)D_x.D_v P_m g.                            (L6)

Thus the two physical equations at fixed h are exactly

    T u = c_m D_v D_v:(A_h z)+C_h u+e,                     (L7)
    T z = c_m D_v D_v:J(A_h z)+C_h z
                          -(b/m)D_x.D_v P_m z+J e.         (L8)

In (L8) the matrix flux is convolved in velocity. Dropping J there would
replace the original equation. The additional Bessel mixed transport
term in (L8) has coefficient independent of h and is not declared a
lower-order error.

## 3. A nonnegative entropy and a weighted convex perspective

For `q>1`, set

    eta(z)=(1+z)log(1+z)-z,
    F_h(u,z)=eta(z)+w(h)u^q z^(1-q),
    Phi_h=integral F_h(u,z),
    P_q(h)=integral u^q z^(1-q)=integral z r^q.              (L9)

Here w is any positive C1 function. The choice of eta avoids the possibly
infinite negative part of `integral z log z` for arbitrary finite priors.
Its derivatives are `eta'(z)=log(1+z)` and `eta''(z)=1/(1+z)`.
At fixed h the two independent partial derivatives of F_h are

    F_u=w q r^(q-1),
    F_z=log(1+z)-w(q-1)r^q.                                (L10)

Since a perturbation of the original mass changes the pair as `(nu,Jnu)`,
the test acting on that common perturbation after Gaussian smoothing is

    U_h=F_u+J F_z
       =w q r^(q-1)+J log(1+z)-w(q-1)J(r^q).              (L11)

The test on the unsmoothed original source is `S_h^* U_h`. Both convolutions
here are self-adjoint probability kernels. Retaining (L11) as one test
is essential for the improved signed-source estimate below.

Define the nonnegative phase-gradient tensor

    M_h = eta''(z) grad z tensor grad z
             +w q(q-1)z r^(q-2) grad r tensor grad r.      (L12)

This is the exact Hessian contraction of F_h under any common second-order
operator acting on u and z. There are no omitted mixed u,z terms: they
combine into the single ratio-gradient tensor in (L12).

## 4. The full physical identity

Initially assume smooth nonnegative original data compactly supported in
phase, a smooth bounded label, and smooth physical source, on a compact
physical-time interval where the equations hold. Standard cutoffs then
justify the following integrations by parts. More general actual stopped
laws require the corresponding weak/truncation argument; that extension
is not silently inferred from the all-prior auxiliary estimates.

Applying the chain rule to (L7)--(L8), moving the self-adjoint J in the
matrix term, and integrating the transport divergence gives

    partial_t Phi_h
      = c_m integral A_h z:D_v D_v U_h
          -integral Cmat_h:M_h
          +R_B(h)+<e,U_h>,                                 (L13)

where the complete Bessel transport term is

    R_B(h)=-(b/m) integral F_z D_x.D_v P_m z
          =(b/m) integral grad_v P_m z .
              [eta''(z)grad_x z
                      -w q(q-1)r^(q-1)grad_x r].           (L14)

Only one integration by parts in x is used in the second expression.
The sign of each term in (L13)--(L14) follows directly from (L7)--(L8).
In particular the potential flux in (L13) differentiates the full U_h,
not just `log(1+z)`, and the Bessel commutator occurs only in the z member.

Formula (L13) is an equality, not a coercivity claim. The matrix derivative
term can be written with first derivatives by one integration by parts,
but that exposes the gradients of U_h and A_h rather than eliminating
them. The effect of the convolution and the ratio weights must then be
proved quantitatively.

## 5. Auxiliary identities, with the critical weight retained

At a fixed physical time, u and z solve the common equation

    partial_h u=div(B_p grad u),
    partial_h z=div(B_p grad z).

Thus

    partial_h Phi_h=-D_h+w'(h)P_q(h),
    D_h=integral B_p:M_h.                                  (L15)

The passive finite-dimensional coefficient label has the independent
identity

    -partial_h integral z|A_h|_F^2
       =2 integral z|grad A_h|^2_(B_p).                     (L16)

For mass M and bounded elliptic A, the integral in h of the right side
is bounded by `d Lambda0^2 M`. No derivative of the original measurable
coefficient is required. This is exactly the fixed-m passive-label use;
there is no assertion about an m-dependent numerator following this flow.

The Gaussian--Gamma comparison, with `q_Gamma<=h^p/2`, yields

    z>=c_(d,b)(m h^p)^b u,        m h^p<=1,
    r<=C_(d,b)m^(-b)h^(-k),       k=pb.                     (L17)

The determinant ratio in that comparison is `(1+2q_Gamma/h^p)^(-d/2)`;
this verifies the extension of the earlier p=1 argument without changing
m. Hence

    P_q(h)<=C M m^(-b(q-1))h^(-k(q-1)).                     (L18)

For `w(h)=h^theta`, the established auxiliary power budget is finite when
`theta>k(q-1)`. At the critical weight

    theta=k(q-1),                                           (L19)

the boundary quantity `w(h)P_q(h)` remains uniformly bounded by (L18),
but the separately estimated positive reaction `w'P_q` is only `O(1/h)`.
Therefore it is not legitimate to claim integrability of D_h at (L19)
by integrating (L15) and discarding the reaction. A critical argument
must retain the signed derivative, its finite boundary face, and the
reaction together, or prove a new cancellation/absorption.

At the natural stable exponent `p=2/sigma`, `k=pb=p-1`. The fine-face
entropy `integral eta(z)` could still diverge for an arbitrary prior
singular in x; that is the quantity an actual physical evolution would
have to control. The uniformly bounded power face alone does not do so.

## 6. Exact signed-source cost at the critical power

The root's separate reciprocal-potential theorem
`root_bessel_reciprocal_source_bound.md`, frozen blob
`16b355f6f9e7ebe0b444a5687b4eab15ff7aa25c`, has been independently audited
by `/root/adjoint_duality`. It proves, for the present Q_p and every finite
nonnegative prior,

    ||Jr||_infinity<=C[1+|log(mh^p)|].                       (L20)

Together with (L17), at the critical weight (L19),

    ||w[q r^(q-1)-(q-1)Jr^q]||_infinity
       <=C_(d,b,p,q,m)[1+|log h|].                          (L21)

Indeed retain one unsupremised ratio in `Jr^q<=||r||_infinity^(q-1) Jr`.
This is stronger than separately estimating the two components of the
source before using their common origin.

For masses bounded by M0, Gaussian smoothing gives

    ||z||_infinity <= M0 (2pi)^(-d)h^(-d(p+1)),

because `det Q_p(h)=h^(2d(p+1))`. Therefore

    ||J log(1+z)||_infinity<=C_(d,p,M0)[1+|log h|].           (L22)

Combining (L11), (L21), and (L22),

    ||S_h^*U_h||_infinity<=C[1+|log h|].                     (L23)

Any finite signed original source, including finite-total-variation
spacetime sources, is therefore paid after integration over `0<h<=H`:

    integral_0^H |<S,S_h^*U_h>|dh
       <=C H(2+|log H|)||S||_TV.                            (L24)

No velocity moment of the source appears. This source bound is available
for every `0<sigma<2`. It does not itself estimate the physical matrix
term or the Bessel transport term in (L13).

## 7. Precise remaining analytic step

To obtain an actual dual spatial regularisation estimate from this ledger,
one must bound the sum

    c_m integral A_h z:D_v D_v U_h
       -integral Cmat_h:M_h+R_B(h)                           (L25)

by a coercive combination of the signed auxiliary derivative in (L15),
the paid finite-label term (L16), and genuinely integrable remainders.
The ratio factors in U_h and M_h must survive all Cauchy--Schwarz steps.
The reverse-carrier obstruction in
`duality_relative_fisher_carrier_obstruction.md`, frozen blob
`669138f08cfec423d9d9f3421389d2abe2863165`, rules out replacing a paid
u-carrier relative Fisher term by the corresponding z-carrier term.

A separate possible resource is a shift-relative-entropy functional of
z=J u. It may control the variational gradient mismatch `J grad log z -
grad log z` with the correct z carrier. Such a resource, even if proved,
must still be combined with the principal Bessel mixed term (L14).
Neither that combination nor a local-in-space occupation estimate is
claimed in this note.
