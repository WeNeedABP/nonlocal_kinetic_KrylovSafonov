# Large sheared Gaussian noise: coefficient budgets and a matrix obstruction

Version ROG1, 2026-10-24. Written auxiliary candidate, self-checked;
separate review pending. This note records a positive relative-Fisher
bound and the exact obstruction to the proposed instantaneous matrix
closure. It does not establish a projected occupation estimate.

Work in d=1. Use the positive-potential interface of BP and GLP with
`1<sigma<2`, `beta=2-sigma`, a prior mu of mass M<=1, and

    T mu=beta^(-1) partial_vv(a J_beta mu)+R,
    0<ell<=a<=U.

For the estimates involving latent velocity moments, assume that mu
is supported on |v|<=R_0, as for a velocity-killed law. The coefficient
and measure source conventions are exactly those in BP2. Fix m>0
and put P=G_m mu, Q=G_m(a J_beta mu), with Var(G_m)=m. GLP gives

    Q>=ell exp(-beta/(2m))P,
    D(Q|P)<=K M,
    K=max_(ell<=r<=U)(r log r-r+1)+U beta/(2m).       (ROG0.1)

Generalized KL is used throughout, so the masses of P and Q need
not agree. The mass of Q lies between ell M and U M.

## ROG1 — The sheared family and its exact negative-direction budget

Fix c,kappa>0 and 0<theta<2. For 0<h<=1 let

    A(h)=c h^(theta-2),
    S_hhat(xi,eta)=exp[-A(h)(eta-h xi)^2-kappa h eta^2],
    p_h=S_h P, q_h=S_h Q, b_h=q_h/p_h,
    D_h=partial_v-h partial_x.

The density is nondegenerate at every h>0. In probability terms S_h
adds an independent centered Gaussian of variance 2A along the vector
(-h,1), and an independent vertical Gaussian of variance 2kappa h.
Its covariance has spatial variance 2A h^2, which tends to zero,
and a velocity variance tending to infinity. These assertions concern
this new family, not the earlier positive auxiliary semigroup.

Change coordinates to `y=x+h v`, retaining v as the other coordinate.
Before adding the large Gaussian, call the velocity coordinate W.
For the P law,

    W=V_0+Z_m+Z_(2kappa h),
    y=X_0+hW,

where |V_0|<=R_0. For Q there is in addition a Bessel increment
W_beta of second moment beta, and the joint law has bounded weight
`a(X_0,V_0+W_beta)`. Denote these two finite latent laws on (y,W) by
P_h^lat and Q_h^lat. Their final observation is `(y,W+Z_(2A))`.
The coordinate derivative D_h is exactly differentiation of the
observation velocity while y is held fixed. Gaussian differentiation
therefore gives

    D_h log b_h
      =[E_Q(W|y,v)-E_P(W|y,v)]/(2A).                 (ROG1.1)

All conditional expectations are with respect to normalized
conditionals of the corresponding finite measures.

The Q latent second moment is bounded by C M, where C depends only
on R_0,m,kappa,beta,U. The P latent law has a uniform exponential
second moment: for a sufficiently small fixed tau>0,

    integral exp(tau W^2)dP_h^lat<=C M.              (ROG1.2)

For example `W^2<=2R_0^2+2(Z_m+Z_(2kappa h))^2` and the Gaussian
exponential moment prove this for tau depending on
`m+2kappa+R_0^2+1`.

Put `g(y,v)=E_P(W^2|y,v)`. Conditional Jensen gives
`int p_h exp(tau g)<=C M`. The generalized-KL Young inequality

    b u <= b log b-b+1+exp(u)-1

with `b=q_h/p_h`, `u=tau g`, and data processing applied to ROG0.1
give `int q_h g<=C M`. This argument does not normalize Q, assume
a bounded q/p, or assume an exponential moment for the Bessel law
under Q. Jensen in the two conditional means of ROG1.1 now yields

    integral q_h |D_h log b_h|^2 <= C M/A(h)^2.      (ROG1.3)

Consequently the component with coefficient -A'(h)>0 has the
integrable error budget

    integral_0^1 [-A'(h)]
                integral q_h |D_h log b_h|^2 dh
       <=C M integral_0^1 h^(1-theta)dh <infinity.  (ROG1.4)

The same reasoning for the single P law gives the directional Fisher
deficit identity and bound

    M/(2A)-integral |D_h p_h|^2/p_h
      =(1/(4A^2)) integral p_h Var_P(W|y,v)
      <=C M/A^2.                                  (ROG1.5)

This uses the shear direction D_h, not the ordinary vertical
derivative. A bound for the latter cannot be inferred by discarding
the off-diagonal covariance.

## ROG2 — Common fixed Gaussian smoothing also bounds vertical relative Fisher

There is a separate uniform fact that does not need compact support
of V_0. If p=G_m P_0 and q=G_m Q_0, where G_m acts only in velocity,
then

    integral q |partial_v log(q/p)|^2
      <=C_m [D(q|p)+P_0(total)+Q_0(total)].           (ROG2.1)

Here C_m can be taken to be a numerical constant times 1/m.
Both measures may have singular spatial marginals before convolution;
the expression is interpreted after any additional common full-space
Gaussian smoothing, as in the application.

Indeed the score of p is the conditional expectation of `-Z/m` for
an independent N(0,m) noise. For any fixed 0<gamma<1/2, Jensen gives

    integral p exp(gamma m |partial_v log p|^2)
       <=P_0(total) E exp(gamma Z^2/m)
       <=C_gamma P_0(total).

Generalized-KL Young bounds the integral of this squared p-score
against q by `[D(q|p)+C P_0(total)]/(gamma m)`. Fisher contraction
for the q-score gives `int q |partial_v log q|^2<=Q_0(total)/m`.
The square of their difference proves ROG2.1. Applied after any
S_h, translation convolutions commute with the fixed G_m, and KL
contracts. Thus for the present b_h,

    integral (p_h/b_h)|(b_h)_v|^2
       =integral q_h |partial_v log b_h|^2
       <=C_(m,K,U) M,                              (ROG2.2)

uniformly in h. This replaces a positive auxiliary-flow argument for
this coefficient error, but it does not control a spatial derivative.

## ROG3 — Exact auxiliary matrices and the fixed-label null direction

The derivative of the covariance exponent gives the auxiliary
operator

    B_h=A'(h)D_h^2-2A(h)D_h partial_x+kappa partial_vv.
                                                        (ROG3.1)

It is indefinite. In particular the rotating-direction cross term
cannot be dropped while retaining only the component A' D_h^2.
The formal common-flow KL derivative contains the full B_h quadratic
form. ROG1.4 bounds one negative component, and ROG2.2 bounds vertical
relative Fisher; they do not give a sign for the cross component.

The transport commutator of S_h followed by the fixed Gaussian G_m
has the diffusion matrix, in (x,v) coordinates,

    P_h=[[2A h, -A-kappa h-m/2],
         [-A-kappa h-m/2, 0]].

The factor m/2 here corresponds to the operator -m partial_xv.
The local positive-potential collision has vertical coefficient
`d_h=b_h/beta`. The matrix left after subtracting B_h is exactly

    P_h+d_h e_v e_v^T-B_h
       =[-A'(h)] [ [-h],[1] ][[-h,1]]
          +[[0,-kappa h-m/2],
            [-kappa h-m/2,d_h-kappa]].              (ROG3.2)

Test it on n=(1,h), which is in the null space of the first matrix.
Its quadratic form is

    (d_h-3kappa)h^2-m h.                           (ROG3.3)

Therefore an instantaneous positive-semidefinite-matrix absorption
would require `d_h>=m/h+3kappa`. The uniform lower bound furnished by
GLP is a fixed positive number; it does not imply this requirement.
The fact that the first matrix's xx entry tends to infinity when
theta<1 does not repair its null direction. This test is independent
of the size of A or of the exponent theta.

More generally, for `A(h)(eta-r(h)xi)^2` with a positive slope
`r(h)>0` tending to zero, the transport-minus-auxiliary
matrix from that term has zero quadratic form on `(1,r(h))`.
Its derivative-of-direction part also has zero quadratic form there.
The fixed Gaussian contributes `-m r(h)`, while a local vertical
coefficient contributes `d_h r(h)^2`. Thus varying the slope alone
does not remove the fixed-label condition `d_h>=m/r(h)` as r tends
to zero through positive values. No corresponding obstruction is
asserted here for negative slopes, for which `-m r(h)` has the
opposite sign.

## ROG4 — What entropy renormalization would recover

For completeness, suppose the original x support is also bounded,
as for the killed comparison laws, so that all fixed-h entropies
below are finite. Let rho_h(y) be the y marginal before or after the
large directional noise. Conditional on y, the observed velocity is
W+N(0,2A). The Gaussian entropy bound and the maximum-entropy bound
at fixed variance imply

    Ent(rho_h)-C M/A
      <=Ent(p_h)+(M/2)log(4 pi e A)
      <=Ent(rho_h),                                (ROG4.1)

where `Ent(f)=int f log f`. To check the error, the conditional
entropy excess above that of N(0,2A) is bounded by
`.5 log(1+Var(W|y)/(2A))`; integration and log(1+u)<=u bound it by
`(4A)^(-1) int W^2 dP_h^lat<=CM/A`.

The law rho_h is that of `X_0+h(V_0+Z_m+Z_(2kappa h))`; it tends to
the original spatial marginal as h decreases to zero. Hence a
uniform bound for the renormalized entropy in ROG4.1 would be useful
for projected occupation. No such bound is proved here. Subtracting
the large velocity-noise entropy does not itself eliminate the
spatial entropy or the null-direction defect in ROG3.3.

The positive conclusions of this note are the exact directional and
vertical relative-Fisher estimates, and the conditional entropy
comparison. The physical-time signed estimate needed to turn them
into a projected occupation theorem remains open.
