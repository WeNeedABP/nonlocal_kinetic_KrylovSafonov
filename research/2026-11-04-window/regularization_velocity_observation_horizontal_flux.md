# Faithful velocity observations and their exact horizontal flux

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: VOF. Status: complete auxiliary reduction; independent
audit requested. This does not prove that a small horizontal flux is a
harmless perturbation of a local kinetic equation.

Inputs read: BOD `root_bounded_jump_observation_diffusion.md`, frozen
`7a1983df2bb73ede502710dac10c5643bdd7f475`; TSC
`../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md`,
`1e1aabb824239c92006303a1ae982093520012d7`; AHB
`../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
`1f03dfed40ed048469ae409ca9921d6bc36be82c`; and UCT
`../2026-11-03-evening/defect_controlled_curvature_uncapped_spatial_trace.md`,
`1efa64a567829cba3b575c59c958dcdd58a5fbd6` with its audit.
The algebra below was independently proposed in parallel by
`/root/core_challenge`; the precise quadratic flux and decoder statements
here were derived before that message. No pointwise bound on the
posterior transport error is used.

## VOF1. Actual bounded-jump input and observation

On 0<=t<=1 let the actual process satisfy

    dX=V dt,             V=V0+M,
    n_t{|w|>epsilon}=0,
    lambda_0 I <= (1/2) int ww^T n_t(dw) <= Lambda_0 I,

where M is a square-integrable purely discontinuous martingale and
n_t(dw)dt is its predictable compensator. Retain an initial bit I with
P(I=0)=P(I=1)=1/2. All coefficients may depend on this bit and the past.
Assume a uniform second moment of the normalized initial phase.

Take an even positive probability density p on velocity space with
finite second moment and bounded logarithmic derivatives; for example

    p(v)=c_m(1+|v|^2)^(-m),        m>(d+2)/2.

Put p_delta(v)=delta^(-d)p(v/delta), with delta>=epsilon.
For a spatial positive even smooth probability density q of finite
second moment, let q_eta(x)=eta^(-d)q(x/eta). Spatial convolution may be
omitted, in which case the following equations are equations of measures
in x and densities in v. When eta>0 define the tagged subprobability
densities

    rho_i(t,x,v)=E[1_{I=i} q_eta(x-X_t)p_delta(v-V_t)].       (VOF1)

Every assertion is at ordinary deterministic times or integrated in dt.
No stopped observation law is identified with a diffusion.

## VOF2. The exact forward equation

Define the matrix current and horizontal vector current

    G_i(t,x,v)
      =E[1_{I=i} q_eta(x-X_(t-)) int ww^T
          int_0^1 (1-theta)p_delta(v-V_(t-)-theta w)dtheta n_t(dw)],

    B_i(t,x,v)
      =E[1_{I=i} (v-V_t)q_eta(x-X_t)p_delta(v-V_t)].        (VOF2)

The compensated Taylor segment identity, now in the physical velocity
coordinate, gives exactly

    partial_t rho_i+v.grad_x rho_i
                         =D_v^2:G_i+div_x B_i.             (VOF3)

Indeed the transport derivative before convolution is
-E[1_{I=i} V.grad_x q_eta p_delta]. Adding v.grad_x rho_i
leaves div_x B_i. The jump part is the same positive Taylor matrix
as in BOD, with no kinetic shear in its density argument. Testing
against a compact smooth function is justified by the bounded second
moment of the compensator and by the phase second moment.

The shift comparison for p_delta and |w|<=epsilon gives

    c lambda_0 rho_i I <= G_i <= C Lambda_0 rho_i I,          (VOF4)

with fixed c,C when delta>=epsilon. Thus G_i=a_i rho_i with a
uniformly elliptic matrix. Spatial derivatives of a_i need not have
uniform bounds as eta tends to zero. This formula is not an invocation
of the local kinetic density theorem: its exact transport is v-B_i/rho_i,
and that is a different equation.

## VOF3. The horizontal error has a quadratic actual-law payment

Pointwise Cauchy--Schwarz in the conditional observation experiment gives

    |B_i|^2/rho_i
       <=E[1_{I=i}|v-V_t|^2 q_eta(x-X_t)p_delta(v-V_t)].

Integrating x and v proves, at every deterministic time,

    sum_i int |B_i|^2/rho_i dx dv <= delta^2 int |h|^2p(h)dh. (VOF5)

The same holds after integrating t over the unit strip. In particular
the total variation norm of B_0+B_1 is at most C delta there. This is
an integrated estimate. Even for a point prior V=0, the posterior
transport error at observation v is v; hence there is no universal
pointwise bound |B_i|/rho_i<=C delta.

There are also exact cancellation identities. If
m_i(t,x)=E[1_{I=i}q_eta(x-X_t)] and Sigma_p=int hh^T p(h)dh, then

    int B_i(t,x,v)dv=0,
    int v tensor B_i(t,x,v)dv=delta^2 Sigma_p m_i(t,x).       (VOF6)

They follow by translating v=V+delta h and using the zero mean of p.
The mass equation thus keeps its original flux, while the added
velocity variance reappears in the momentum equation as the derivative
of delta^2 Sigma_p m_i. A small amplitude does not make that spatial
derivative a finite measure with a uniform bound.

## VOF4. A spatial decoder paid directly by TSC receiving work

Here is a convenient abstract formulation, independent of how the
actual bounded-jump family was obtained. Let U_n be the SAME continuous
raw field for both tags and F_n=clip_[0,1] U_n. Suppose that on the
unit normalized strip its actual laws have

    E int_0^1 |F_n(t,X_t,V_t)-I|dt <= D_n,
    E int_0^1 int |delta_w^2 U_n(t,X_t,V_t)|nu(dw)dt <= D_n, (VOF7)

where nu(dw)=|w|^(-d-sigma)dw. Suppose also that the source and literal
receiving overshoots are paid:

    E int_0^1 [o_n(t,Z_t)+int J(w)o_n(t,Z_t+(0,w))dw]dt
                                                          <=D_n, (VOF8)
    J(w)=c(1+|w|)^(-d-sigma),
    o_n=dist(U_n,[0,1]),           D_n ->0.

Finally assume E int_0^1 |V_t|^2dt<=C. UCT's even-pairing calculation
applies verbatim, without a new population, to give

    E int_0^1 int J(w)|F_n(t,X_t,V_t+w)-I|dw dt <= C D_n.    (VOF9)

For L>=1 define the COMMON spatial field

    a_(n,L)(t,x)=|B_L|^(-1)int_(B_L) F_n(t,x,u)du.

If |V_t|<=L, the density of this average, as a receiver increment
w=u-V_t, is at most C L^sigma J(w). Since absolute binary loss
commutes with a convex average,

    E int_0^1 |a_(n,L)(t,X_t)-I|dt
                                <=C L^sigma D_n+C L^(-2).  (VOF10)

Take L_n=max(1,D_n^(-1/(sigma+2))) and write a_n=a_(n,L_n). Then

    E int_0^1 |a_n(t,X_t)-I|dt <= C D_n^(2/(sigma+2))=:kappa_n. (VOF11)

This is an x-only decoder on the actual spatial law. It uses no spatial
Hölder modulus, spatial noise, or conditional density of the actual law.
It is a quantitative specialization of the inherited common-receiver
argument to the normalized bounded-jump second-moment bound.

Velocity observation leaves X unchanged, so (VOF11) holds exactly for
the velocity-observed tagged measures, at every positive delta. If a
full smooth density is desired, choose eta_n>0 AFTER a_n and the law
have been fixed, small enough that

    E int_0^1 |a_n(t,X_t+eta_n H_x)-a_n(t,X_t)|dt<=kappa_n,
    eta_n<=1/n.

Such a choice exists by continuity of a_n, boundedness by one, and
dominated convergence. No uniform spatial scale is asserted. Thus
the fully smoothed densities (VOF1) can simultaneously satisfy

    sum_i int_0^1 int |a_n(t,x)-i|rho_(n,i)(t,x,v)dx dv dt
                                                        <=2kappa_n. (VOF12)

The Bayes error and posterior variance of these particular observations
are therefore at most 2kappa_n. Unlike BOD's exact-diffusion observation,
this faithful observation keeps the nonzero horizontal current in (VOF3).

## VOF5. The paid deletion family meets these premises

Use BOD's deletion with R=1, T=N=c log(1/alpha), b=sqrt(N), and

    (t,x,v)=(physical_time/N, physical_x/N^(3/2), physical_v/sqrt(N)).

The normalized maximum jump is epsilon=N^(-1/2), and the covariance
bounds in VOF1 are structural. The changed law has a structural
normalized maximal second moment, directly from its bounded covariance
and the compact original initial law. This moment is obtained on the
changed law itself, without a likelihood transfer.

Let zeta_alpha be BOD11 times the physical TSC/AHB budget. With c
sufficiently small, zeta_alpha tends to zero. The normalized purity
budget is at most zeta_alpha. Changing variables in the FULL raw
curvature integral gives

    E_Q int_0^1 int |delta_w^2 U_alpha^normalized|nu(dw)dt
                     <=N^(sigma/2-1) zeta_alpha<=zeta_alpha. (VOF13)

The deterministic ancient overshoot bound, the normalized second moment,
and the finite sub-sigma moments of J pay (VOF8). On this normalization
its bound is at most

    C alpha[1+log(2+N)] N^(C alpha),

after decreasing the fixed upper range of alpha so that the spare moment
is available. This tends to zero and may be added to zeta_alpha in D_n.
Thus VOF7--8 hold with D_n->0. Choose delta_n=epsilon_n, construct a_n
by VOF4, and then choose the unrelated spatial eta_n there. Both initial
tagged normalized phase laws converge to the same point mass, and their
added observation widths tend to zero.

The resulting sequence has all four simultaneous properties:

1. uniformly elliptic local velocity matrix currents;
2. horizontal flux action tending to zero by VOF5;
3. a common x-only decoder with error tending to zero by VOF12;
4. both initial tagged laws converging to the same point.

They hold in the exact forward equation VOF3. No noise perturbation of
the decoder or path-budget transfer remains hidden in this reduction.

## VOF6. The remaining rigidity statement is not supplied

A sufficient new theorem would exclude the sequence in VOF5, retaining
the exact posterior-mean horizontal current (VOF2), or under a proven
larger class of admissible currents. The local continuous kinetic
Krylov theorem has transport v and does not automatically give this
statement for div_x B with only the action (VOF5).

In particular, horizontal differentiation has higher kinetic order
than velocity diffusion. An L2(rho) small transport error is not the
same premise as a bounded lower-order velocity drift. Moreover small
horizontal drift can produce exceptional spatial singular mass; a
full density theorem cannot be inserted without checking its scope.
The special posterior structure, the time-integrated spatial decoder,
or an additional robust mixing estimate would have to be used.

The current candidate supplies the exact alternative interface and
its own payments. It does not certify that the proposed rigidity
theorem is true, and it does not settle the original research target.

