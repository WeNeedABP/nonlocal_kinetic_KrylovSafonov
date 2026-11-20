# Canonical Stein source and a posterior regularisation paid by that source

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **PSR34**, version 2. The exact first version is retained as
`versions/mollification_canonical_stein_posterior_source_regularisation_21780e8.md`,
blob **21780e87505514327c889c2502f7007e20e4ba83**. Version 2 explicitly
supplies continuity of the height martingale before identifying its
nonlinear source, as requested in the root audit.
Status: recovered canonical Markov input and new exact-source Gaussian
posterior inequalities, subject to independent audit. The final estimate
replaces one part of the actual history by a reduced positive functional
at an arbitrarily small fraction of its **actual tested source**. It
does not yet control the reduced functional across incoming histories.

## P1. A stronger Markov input already exists in the repository

The complete source
`research/2026-10-30-second-window/root_universal_markov_stein_realization.md`,
exact blob **1f43e4e251e40b96d9b2bfac37e827fccf7dbe1f** (UMR), and its
complete independent audit
`bridge_audit_universal_markov_realization.md`, blob
**ad452fbc42a39d79c3d62b8f8ba1083f8c3f5483**, were recovered and read.
They strengthen the earlier SDR source
**ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4** as follows.

For every bounded even Gaussian tilt `p=f gamma`, with fixed
`0<a0<=f<=b0`, the symmetric form

    E_f(h,k)=(1/2)int grad h.tau_f.grad k p,
    domain H1(gamma),       ell I<=tau_f<=L I,

has a conservative self-adjoint Markov semigroup `P_(f,t)`.
The smooth stationary SDR laws converge along their FULL sequence to
the stationary reversible Markov law of that semigroup, for every f.
This defines a universal Borel path-law kernel. In particular UMR5
identifies EVERY joint-parameter SDR limit as that same kernel averaged
over the given parameter law; no replacement physical law is made.

For reference, this identification does not need a black-box Mosco
theorem. UMR proves compact `H1(gamma)->L2(gamma)` by the estimate
`int |z|^2h^2 gamma<=2d int h^2 gamma+4 int|grad h|^2 gamma`, passes the
variational resolvents using strong L1 convergence of the bounded
coefficient matrices, conjugates the varying L2 weights by square-root
density multipliers, and uses the uniform scalar Euler approximation
to pass semigroups. Their iterated stationary formula then identifies
all finite-dimensional path distributions and hence the full path law.
The prior audit checks these points. No arbitrary-start uniqueness for
a Borel nondivergence martingale problem is asserted.

The further complete source
`root_endpoint_weighted_bridge_flux.md`, blob
**816b4fbec12fe4f69799c8a035574a5f46948465** (EWB), already derives the
weak current of a linear endpoint weight from this form. The new issue
here is an inverse-power arithmetic height and its actual observed
source, followed by a conditional Gaussian inequality. The earlier
`research/2026-11-19-duality-regularisation/notes/challenge_quadratic_weighted_stein_currents.md`,
blob **3ae3d26ac5e716c49ea0f886889981985a5e7a92**, W2--W3, uses a different
arbitrary-observation covariance estimate and an unweighted endpoint
variance budget. It does not give the posterior/source estimate below.

## P2. Arithmetic heights are genuine state semigroup functions here

Condition on one original incoming history j and its original exogenous
mark Q. Let theta_j be its transported Gaussian variance, so
`c_-Q<=theta_j<=c_+Q`. Its actual bridge is

    W_s=sqrt(theta_j s) Z_(log s),    0<s<1,

with the canonical stationary semigroup just recovered. At a finite
classical height cap, let `h_i(w)>=1` be the capped ORIGINAL endpoint
height `1+tau H_i(t,x_j,v_j+w)`, bounded above. UMR7's endpoint-disintegrated
attachment proves that the full-past arithmetic martingale is exactly

    U_(i,j,s)(w)
       =P_(f_j,-log s)[h_i(sqrt(theta_j) .)]
                                      (w/sqrt(theta_j s)).       (P1)

This identifies the old full-past conditional expectation, rather than
substituting its single-state projection. It applies to the literal
current physical height, which depends only on the incoming history
and its true current endpoint. On every compact subinterval of (0,1),
P1 is in the Gaussian form domain, is differentiable in semigroup time
in L2, and has its ordinary weak spatial gradient.

There is also a CONTINUOUS version on each compact subinterval of (0,1),
which is needed below. The bounded function `v(a,z)=P_(f,a)h(z)`, a>0,
is a local weak solution of the symmetric weighted heat equation.
On every compact spatial ball its speed density p and conductivity
p tau have uniform positive lower and finite upper bounds. The local
parabolic Harnack/regularity theorem therefore supplies a locally
Holder continuous version in (a,z). The precise primary input is
Lierl--Saloff-Coste,
[arXiv:1210.4586v2](https://arxiv.org/pdf/1210.4586), Definition 5.1,
Theorem 5.2(ii)--(iv), and the stated local Holder consequence immediately
before Theorem 5.2. These hypotheses and uniform compact constants
were independently checked in
`audits/mollification_audit_compact_stein_minorization.md`, blob
**ba9cf1c1b3ff61d056318b6e0088eb79481215ff**. Equivalently the weighted
Euclidean Moser theorem gives this regularity. No global adjoint density
estimate or regularity of the original kinetic solution is being used.

Composing this continuous version with the continuous canonical Z path
makes `v(-t,Z_t)` continuous at every interior stationary time t<0.
It agrees at fixed times with the bounded Doob martingale by P1, and
agreement on a countable dense set identifies its usual martingale
version. Thus that martingale has NO jumps on the open bridge. If a
jointly Borel representative is needed when incoming histories are
mixed, take limits of its space-time ball averages on a countable
shrinking sequence; local continuity identifies the same version and
the semigroup representatives make the averages jointly measurable.

UMR12's spectral-gap entrance bound makes the progressive conditional
height tend in L2 to the incoming endpoint mean as s decreases to zero.
Thus no nonconstant hidden entrance germ is present for this canonical
endpoint payoff. The more general KW/germ construction remains valid;
the present identification supplies extra structure for this particular
payoff without subtracting any source it had retained.

## P3. The actual projected curvature is the form curvature

Put `F(u)=u^(-p)`, p>0, and denote the exact current marginal by

    p_(j,s)(w)=f_j(w/sqrt(theta_j s)) gamma_(theta_j s)(w).

The projected current and source of `F(U_s)p_s` are

    J_(i,j,s)=p_(j,s) theta_j tau_j F'(U_s) grad_w U_s,

    B_(i,j,s)(w)
       =(theta_j/2) F''(U_s)|grad_w U_s|_(tau_j)^2 p_(j,s)(w).
                                                               (P2)

Here tau_j is evaluated at `w/sqrt(theta_j s)`, and B is a density
per bridge FRACTION ds, not per original physical dt. The weak equation is

    partial_s[F(U_s)p_s]
       =(1/2)D_w^2:[theta_j tau_j F(U_s)p_s]
          -div_w J_(i,j,s)+B_(i,j,s).                         (P3)

For clarity, P2 is the projection of the ACTUAL height-curvature birth,
not a new convenient energy. The following semigroup calculation
justifies this assertion without postulating a pointwise stochastic
gradient formula at a Borel coefficient.

Work first in stationary time t in a compact interval strictly before
the endpoint, and write `v_t=P_(-t)h`, `Y_t=v_t(Z_t)`.
Markov conditioning makes Y a bounded martingale. For a compact smooth
nonnegative state test psi, stationarity and symmetry give

    E[psi(Z_t)(Y_(t+h)-Y_t)^2]
      =int psi [P_h(v_(t+h)^2)-v_t^2]p.

Move P_h onto psi before dividing by h. Since psi is in the generator
domain and v_t is L2 differentiable away from the endpoint, the limit is

    int [v_t^2 L psi-2psi v_t L v_t]p
      =int psi |grad v_t|_(tau)^2 p.                         (P4)

The final equality is the weak product rule in the closed form; v_t is
bounded and in the operator domain. All products with compact smooth
psi belong to the form domain. On a compact time interval, the form
energies vary continuously by spectral calculus. Applying P4 on time
partitions and the bounded-martingale quadratic-variation identity
therefore identifies the measure

    E[d<Y>_t ; Z_t in dz]=|grad v_t(z)|_(tau)^2 p(z)dzdt.       (P5)

Equivalently one can first integrate P4 against smooth time tests;
the standard martingale partition limit and stationarity then give P5.
Smooth compact state tests determine this positive finite measure, so
P5 extends to nonnegative Borel state/time tests by measure equality.
In particular it may be tested by `F''(v_t)psi`. The continuity proved
in P2 is essential here: the nonlinear actual birth on this open
bridge is exactly `(1/2)F''(Y_t)d<Y>_t`. There is no jump Bregman term
being incorrectly replaced by a quadratic variation. The general
KW construction would have to retain such a term if it were present.

The analogous increment product with a compact smooth phi gives

    h^(-1)E[psi(Z_t)(Y_(t+h)-Y_t)
                             (phi(Z_(t+h))-phi(Z_t))]
       ->int psi grad v_t.tau.grad phi p.                    (P6)

To verify P6, expand
`P_h(v_(t+h)phi)-v_t P_h phi`; its derivative is
`L(v_t phi)-phi L v_t-v_t L phi=grad v_t.tau.grad phi`.
The product v_t phi is in the generator domain by this weak form
identity, and the cross term is L2 on the compact support.
Thus the actual projected cross-current is the gradient current too.

Changing variables to w and time to s gives P2. Alternatively the
whole weak equation follows directly from

    partial_t int F(v_t)phi p
       =E_f(v_t,F'(v_t)phi),

followed by the same dilation as EWB. This second derivation checks the
coefficient one half and the sign in P3. P5 is what additionally
identifies its nonnegative term with the original tested birth.

These identities are first on compact subintervals of (0,1). Their
nonnegative source extends to the whole bridge by monotone convergence;
its total mass is `E F(h(W_1))-F(E h(W_1))`, the original bridge birth.
For finite classical continuous endpoint heights the endpoint is the
actual receiving value. Any separate original-information revelation
can only add its already retained positive curvature; no such extra
term is needed for the fixed literal endpoint field used in P1.

## P4. A raw posterior is a bounded Gaussian tilt on every output

Fix an original clock/current/lag fibre. Let the common observation be

    y=z_j+D w+N_Sigma,       Sigma>0,

where Sigma is the ACTUAL Gaussian covariance and N is independent
of the height filtration. Retain every incoming-history row j. Define

    p_j^O(y)=int p_(j,s)(w) gamma_Sigma(y-z_j-Dw)dw,

    rho_(j,y)(dw)=p_(j,s)(w)gamma_Sigma(y-z_j-Dw)dw/p_j^O(y).

Completing the square shows that rho is a normalized tilt, by the SAME
f_j bounded between a0 and b0, of a Gaussian with mean depending on y
and covariance

    R_j=[(theta_j s)^(-1)I+D^T Sigma^(-1)D]^(-1).            (P7)

Consequently, with `C_tilt=b0/a0`,

    Var_rho(h)<=C_tilt int grad h.R_j.grad h d rho,

    Ent_rho(f)<=2 C_tilt int |grad sqrt(f)|_(R_j)^2 d rho.    (P8)

No normalized current-state core, output-location bound or likelihood-
ratio bound for a height-weighted posterior is assumed. P8 concerns
the RAW per-row posterior, before inserting F(U) and before forgetting j.
It would be false as a blanket assertion about an arbitrary coloured
or mixed-history posterior.

For completeness, the constants in P8 need no derivative of f_j.
Variance is an infimum over constants; entropy has the representation

    Ent_mu(f)=inf_(c>0) int [f log(f/c)-f+c]d mu.

The integrands are nonnegative. Compare first to the reference Gaussian,
apply its Poincare or logarithmic Sobolev inequality, then compare the
gradient integral back. The normalization factor cancels, leaving b0/a0.
The Gaussian entropy constant 2 follows directly from its Mehler
semigroup: entropy is the time integral of Fisher information,
`grad P_t=e^(-t)P_t grad`, and conditional Cauchy--Schwarz bounds that
Fisher by `e^(-2t)P_t(|grad f|^2/f)`. Integrating t in (0,infinity)
gives `Ent(f)<=2 int|grad sqrt(f)|^2`. Translation and the linear change
of covariance give R_j. Truncation and form closure extend P8.

## P5. Exact tested-source payment of within-row posterior variation

In the isotropic kinetic clock geometry used by the signed rectangle,

    D^T Sigma^(-1)D=kappa_s I.

This uses the full phase covariance and actual direction D, not merely
its velocity block. Also `theta_j tau_j>=lambda_* Q I`, with the same
original covariance lower bound as the local source action. Write

    f_(i,j)=F(U_(i,j,s)),
    n_(i,j)(y)=p_j^O(y) E_rho f_(i,j),
    b_(i,j)^O(y)=int gamma_Sigma(y-z_j-Dw)B_(i,j,s)(w)dw.

Since

    |grad sqrt(F(U))|^2=[p/(4(p+1))]F''(U)|grad U|^2,

P7--8 and P2 give the exact quantitative bound

    Q kappa_s p_j^O Var_rho(sqrt(f_(i,j)))
       <= [C_tilt p/(2(p+1)lambda_*)]
             [theta_j s kappa_s/(1+theta_j s kappa_s)]
                                               b_(i,j)^O.     (P9)

For the coefficient in brackets before b one may use the structural
upper bound one. More precisely the lambda_* estimate is uniform over
the transported theta_j/Q ratio; no original Q moment has been taken.

Let pi(dj) be the ORIGINAL incoming-history parent on this clock fibre,
and set `n_i=int n_(i,j)dpi`, `b_i^O=int b_(i,j)^O dpi`.
For any nonnegative actual output test T_i(y), multiply P9 by T_i,
integrate over y and j, and retain that same test on b_i^O. In particular
it applies to the ACTUAL Hellinger first variation

    T_0=(1/2)sqrt(n_1/n_0),   T_1=(1/2)sqrt(n_0/n_1),
    S_s=sum_i int T_i(y)b_i^O(y)dy.                         (P10)

At a common finite height cap these tests are uniformly bounded.
P10 then extends by the same positive-limit procedure as the local
action. Neither the output test nor its future-clock dependence is
factored off the source. This is the distinction from an unweighted
Dirichlet-energy or endpoint-variance budget.

## P6. A tunably small source cost using posterior power means

Fix `0<beta<1` and define, on each original row/output fibre,

    n_(i,j)^(beta)(y)
       =p_j^O(y)[E_rho f_(i,j)^beta]^(1/beta),
    n_i^(beta)=int n_(i,j)^(beta)dpi,
    E_beta=int sqrt(n_0^(beta)n_1^(beta)),
    E=int sqrt(n_0n_1).

These are positive reduced observed populations. They are functions of
the actual source/output experiment; no new physical jump or receiving
law is introduced. Since power means increase with beta,
`0<=n_i^(beta)<=n_i`.

For every probability rho and nonnegative f,

    E_rho f-[E_rho f^beta]^(1/beta)
       <=[(1-beta)/beta] Ent_rho(f).                      (P11)

Indeed normalize `E f=1` and use Jensen under the probability f rho:
`log E f^beta>=-(1-beta)E[f log f]`. Exponentiate, then use
`1-exp(-x)<=x`. Zero values follow by a positive regularization.
Combining P11 with the entropy bound P8 and P2 proves

    Q kappa_s[n_(i,j)-n_(i,j)^(beta)]
       <= [C_tilt p/((p+1)lambda_*)][(1-beta)/beta]
                                                    b_(i,j)^O. (P12)

For positive numbers `0<=v_i<=n_i`, elementary algebra gives

    sqrt(n_0n_1)-sqrt((n_0-v_0)(n_1-v_1))
       <=sqrt(n_0n_1)(v_0/n_0+v_1/n_1)
       =2 sum_i T_i(n)v_i.                              (P13)

Apply P13 AFTER mixing the rows, with
`v_i=n_i-n_i^(beta)`. P10 and P12 yield

    Q kappa_s(E-E_beta)
       <= C_P [(1-beta)/beta] S_s,
    C_P=2 C_tilt p/[(p+1)lambda_*].                       (P14)

This is a linear source-relative estimate with the EXACT first
variations from the original, unreduced n_i. It has no square root of
an unweighted source, no finite-state-core loss, and no current-mark
moment. Its coefficient can be made arbitrarily small by beta increasing
to one. The retained source itself is not changed to the first variation
of the reduced populations.

## P7. Direct use in the actual signed rectangle

Suppose the strengthened local Hellinger action is used in the form

    dE>=positive Fisher+eta_p dS-c_mat Q kappa_s E ds,
    eta_p=1/[2(p+1)],

where `c_mat=d(Lambda_*-lambda_*)/4` is valid by the centered-variance
signed identity V17--18 of
`duality_hellinger_centered_score_no_log.md`.
The Gaussian antiheat and the frozen-pre entrance heat retain their
separate original terms; P14 only concerns the actual coefficient
history in this display.

Choose beta so that

    c_mat C_P(1-beta)/beta<=eta_p/2.                     (P15)

When c_mat=0 there is no such history to pay. For c_mat>0, a sufficient
explicit choice is `(1-beta)/beta<=lambda_*/(8 c_mat C_tilt p)`.
Then the same actual action has the stronger source-relative form

    dE>=positive Fisher+(eta_p/2)dS
                         -c_mat Q kappa_s E_beta ds.    (P16)

This is an integrated measure statement for the absolutely continuous
bridge source. Any singular extra source is positive and can simply be
retained at its original coefficient. Integrating P14 against the
actual original mark measure, physical weight and lag measure is
legitimate by Tonelli. It produces exactly the corresponding fraction
of the SAME weighted rectangle source; no Palm independence of a
posterior has been asserted.

Work first with finite classical heights and their common cap. At fixed
positive lag the original leverage dominator controls both E and
E_beta, and the cap can be removed in the same scalar limit order as
the existing rectangle. The bound is uniform over original row labels
and requires no convergence to a new limiting process.

## P8. Precise remaining obligation

P16 is a source-paid posterior regularisation, not the communication
theorem. The reduced E_beta still mixes different incoming histories,
whose source locations, row parameters and endpoint heights can differ
arbitrarily within the exact target. P8's Gaussian inequalities cannot
be reapplied to that mixed-history posterior. Nor does E_beta vanish
merely because the two physical heights are pointwise separated.

The next concrete task is to combine this reduced experiment with a
same-channel receiving barrier (RVM34), the two-mark Schur geometry,
or a source-relative row covariance identity. Any new averaging or
second physical receiving operation must keep its true source parent.
This note supplies a usable exact weighted source budget for the
within-row step; it does not claim that the remaining history is a
strict fraction of coarse communication or that the target is proved.
