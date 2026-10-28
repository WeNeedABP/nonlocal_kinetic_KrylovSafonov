# Independent audit of the original selected-jump skeleton

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION: `entropy_approximation_original_jump_skeleton.md`,
OJS1--OJS4, source blob `35fb61390dc56057e8aaf2f48556d44e4186c103`.
This includes the author's final explicit q>0, initial-data conditioning,
and fixed-observation-time diagnostic clarifications, inspected by the reviewer.

DEPENDENCIES INSPECTED: complete OJS note and complete
`limiting_spatial_label_partition_20261027a.md` (LSP), especially its actual
predictable characteristics and compact initial data in LSP7. The selected
Poisson and enlargement arguments below are reconstructed directly. No
external theorem with unchecked hypotheses is needed for these steps.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction of the marked
compensators, conditional Poisson law, orthogonality under initial enlargement,
conditional quadratic identity, suppression likelihood, finite-dimensional
reference density, and endpoint diagnostic. This is not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: exact decomposition and conditional moment
statements for the original actual jump law, with the bounded-jump reduction
as stated. This does not give absolute continuity, label mixing, endpoint
overlap, or regular dependence of the actual endpoint on selected marks.

VERDICT: NO_GAP_FOUND in that scope, with the explicit conditioning and
fixed-time conventions in Sections 5--6 below. The harmless wording
clarifications sent to the author have been incorporated in this version.

## 1. The selected process is Poisson relative to the full original past

Reveal independent marking uniforms at the original jump times. On finite
annuli the usual conditional marking calculation gives the compensator
`J(w) dw dt`; increasing the annuli is legitimate because `integral J<infinity`.
The selected process is a finite, simple-in-time marked point process. Its
complement has compensator `(K_t-J) dw dt`, and selected and residual jumps
cannot occur at the same time.

For every nonnegative bounded deterministic test f of the future selected
points, the finite-point exponential martingale gives

    E[exp(-integral_(s,t] f(r,w) N(dr,dw)) | F_s]
      =exp(integral_(s,t] (exp(-f(r,w))-1)J(w)dw dr).

One obtains this first for step functions, or by the exponential test
martingale with deterministic compensator; its boundedness gives the true
martingale property. Laplace-functional uniqueness and monotone classes
give the Poisson law of future selected increments, independent of ALL
F_s, not merely their own selected past. In particular N is independent
of F_0. This fact does not make the residual motion independent of N:
the later residual coefficient may depend on selected points already seen.

## 2. Revealing the whole skeleton preserves residual martingales

For bounded H measurable with respect to the entire selected skeleton
on [0,T], let `Z_t=E[H|F_t]`. The preceding conditional independence gives

    Z_t=E[H | sigma(N restricted to [0,t])].

The natural-filtration Poisson martingale Z has no continuous martingale
part and jumps only at selected times. For bounded cylinder H this follows
by direct backward Poisson conditioning; approximation in L2 yields the
general bounded H case. Any square-integrable compensated residual-jump
martingale M is purely discontinuous and jumps only at residual times.
Consequently `[M,Z]=0`.

The product MZ is a true martingale: integration by parts gives a local
martingale, and bounded Z together with the L2 maximal bound for M gives
uniform integrability of its stopped values. Thus, for bounded G in F_s,

    E[G(M_t-M_s)H]
      =E[G(M_t-M_s)Z_t]
      =E[G M_s Z_s]-E[G M_s Z_t]=0.

The last equality uses the original martingale property of Z. Products
`G H` generate `F_s vee sigma(N|_[0,T])`; their monotone class proves that
M remains a martingale in the enlarged filtration. The full future skeleton
is disclosed at time zero here. No causal change of the original law or
independence assertion has been introduced.

Applying this to finite-annulus compensated residual integrals identifies
the same residual compensator after enlargement. L2 completion then covers
the small-jump martingale integrals used in OJS2. Enlarged-filtration
predictable tests are obtained from predictable original tests times
bounded full-skeleton functionals by another monotone class. On a canonical
standard Borel realization, disintegration yields the corresponding
martingale statements under almost every conditional skeleton/initial-data
law. Statements can first be imposed at rational times and then extended
using the right-continuous versions. Exceptional conditional laws are not
claimed to satisfy them.

## 3. Conditional ballistic mean and kinetic covariance

Suppose all jumps satisfy |w|<=R. Evenness cancels the compensators of
the selected vector sum and of every symmetric velocity truncation.
The velocity decomposition is therefore exactly

    V_t=V_0+integral_(0,t] w N(ds,dw)+M_t^R.

The bounded stable upper second moment makes M^R square-integrable.
Integrating the velocity identity in physical time, or stochastic Fubini
for its L2 term, gives (OJS2.1) with factor t-s for every selected jump.
Since M^R starts at zero and remains a martingale after revealing N and
F_0, both residual conditional means vanish. For the position, this is
understood conditional on the finite initial position; no unmentioned
unconditional first moment of X_0 is needed.

For fixed t and deterministic xi,eta, put `f_r=(t-r)xi+eta`. The scalar
residual error is `integral_0^t f_r dot dM_r^R`. Its predictable quadratic
variation is

    integral_0^t integral (f_r dot w)^2 [K_r(w)-J(w)]dw dr
      <= C_R integral_0^t |f_r|^2 dr,

where

    C_R=Lambda |S^(d-1)| R^(2-sigma)/(2-sigma).

This is a valid (possibly nonsharp) matrix bound; the trace estimate is
at least as strong for the separately stated vector second moments.
The compensated squared-jump integral is square-integrable because its
fourth-jump compensator is finite under the bounded-jump upper bound.
Equivalently, the square-minus-bracket martingale follows from the usual
localized product identity and L2 estimates. It retains the martingale
property after skeleton enlargement by Section 2. Conditional isometry
therefore proves exactly (OJS2.2). A second application to deterministic
linear combinations verifies the full kinetic covariance assertion.

This calculation uses an upper bound valid pointwise along every history.
It never averages K against an independent selected-mark law.

## 4. Suppression is a genuine bounded change of measure

Let A count the original jumps with |w|>R, with predictable rate
`a_t=integral_(|w|>R) K_t(w)dw`. Its rate is bounded above by
`Lambda |S^(d-1)| R^(-sigma)/sigma`. Define

    L_t=exp(integral_0^t a_s ds) 1_(A_t=0).

It satisfies `dL=-L_- (dA-a_t dt)` and is bounded on [0,T]. Hence it is
a true mean-one martingale, with `E[L_T|F_0]=1`. The changed law preserves
the full initial tagged distribution, not only its total mass. Direct
integration by parts shows that the original jump compensator becomes
`1_(|w|<=R)K_t(w)dw dt`. The possible change of velocity truncation drift
is the integral of wK over a symmetric bounded annulus, which is zero
by evenness. Large-jump first moments are not used.

This law is absolutely continuous and generally not equivalent to the
original law. Every original almost-sure label identity, including the
dt-times-law identity in LSP, is retained. The lower bound for |w|>R is
indeed lost; OJS does not invoke a theorem requiring it afterward. One
may mark a selected channel supported within |w|<=R after making this
change. LSP7 supplies the compact initial receiving velocities needed
for the stated unconditional velocity second moment.

## 5. The reference density has the stated determinant

Take a selected channel with `0<q=integral J<infinity`. Conditional on
the selected count being two, their ordered times s_1<s_2, AND the
initial data, the two marks have product density `J(w_1)J(w_2)/q^2`.
The velocity/position map has block matrix

    [ (t-s_1)Id  (t-s_2)Id ]
    [     Id           Id  ].

Subtracting a multiple of the second row gives absolute determinant
`(s_2-s_1)^d`. Thus (OJS3.1) is exactly the conditional density of the
ballistic barycenter. If initial data have not been conditioned on, one
must average that displayed density over their unchanged distribution.
The analogous one-jump spatial Jacobian is `(t-s)^d`.

These are densities of a reference function of selected marks. They are
not densities of the actual endpoint after the generally dependent
residual error. Conditioning on the FULL skeleton in Section 2 and
conditioning only on its count/times in this paragraph are distinct,
compatible operations.

## 6. The endpoint diagnostic correctly separates moments from overlap

For a lattice interval [a,b] of length delta containing y, the proposed
two-point distribution has mean y and variance `(y-a)(b-y)<=delta^2/4`.
Using the two shifted grids gives disjoint endpoint carriers even when
both reference Y laws coincide. The construction remains centered at
EVERY reference value and tag.

For the phase diagnostic the covariance of `(Delta X,Delta V)` is the
rank-one matrix `Var(Z-Y) (1,1/a)(1,1/a)^T` in one dimension. At each
fixed observation time t>0 the kinetic Gramian

    G_t = [ t^3/3  t^2/2 ]
          [ t^2/2     t  ]

is positive definite (determinant t^4/12). Consequently this rank-one
matrix is bounded above by any prescribed positive multiple of G_t
when delta is sufficiently small. This is the precise fixed-time sense
in which the diagnostic can satisfy the upper bound (OJS2.2). It is not
a construction satisfying one uniform bound at all t down to zero,
and no such assertion is needed or justified.

The diagnostic omits the actual stable characteristics and the conserved
spatial label over a physical-time interval. It therefore refutes only
the proposed inference from reference Jacobians and conditional small
centered errors to endpoint overlap. It is not a counterexample to the
research target or to a possible rigidity theorem using the residual
dynamics.

## Conclusion of this scoped audit

OJS supplies legitimate conditioning on one or two selected ORIGINAL
jumps without freezing or making independent the actual residual motion.
The exact conditional ballistic barycenter and covariance survive that
conditioning. The unresolved step remains a dynamical or time-integrated
carrier argument converting this information into genuine label mixing;
the reference density alone does not do so.
