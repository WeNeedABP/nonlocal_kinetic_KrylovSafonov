# HCV35 — Hypoelliptic covariance of the genuine dynamic contact current

20 November 2026. Author: `/root`.
**Conditional auxiliary consequence of the complete DMT current.**
Independent audit requested. The unrestricted target remains open.

Input: DMT35, `envelope_dynamic_moment_targets_and_synchronous_residual_current.md`,
version 2 `79fd02a2ca2385fb08a6f745c8c6ab1846f75d01`,
specifically its complete-current hypothesis D30, not just its finite
list of moment equations. Later construction clarifications do not
weaken the hypotheses stated explicitly below. The finite source ledger
was independently reviewed in `alternative_audit_dynamic_moment_source_ledger.md`,
`157056e5a2412339c75d6309d45af5ca3e204403`.

This note computes an actual full-phase covariance floor and quantitative
directional spread for the GENUINE contact probability on each common-noise
history. The calculation is the ordinary moment consequence of a uniformly
elliptic residual jump current; it is not claimed as a new general
Hörmander theorem. Its use here depends on establishing DMT's complete
measure current and its native source passage.

## 1. Precisely assumed current

Fix `0<sigma<2`, an original mark radius R>0, and `lambda_0=lambda/2`.
Let Z=(X,V) be the DMT common center, driven by the compensated Poisson
measure N with intensity `lambda_0 1_(|w|<R) nu(dw)dt`,
`nu(dw)=|w|^(-d-sigma)dw`. Let mu_t be a probability-valued adapted
process with initial value `delta_(Z_0)` and finite second moments.
On a declared live source interval assume, for every compact smooth test,

    d<mu_t,psi>
      =<mu_t,(partial_t+v.grad_x)psi+L_(k_t,<R)psi>dt
       + integral_(|w|<R)<mu_(t-),Delta_w psi>
                                [N-dt lambda_0 nu],       (C1)

where the actual possibly random predictable source rows obey

    lambda<=k_t(a,w)=k_t(a,-w)<=Lambda.                    (C2)

All quantities in C1 refer to the same genuine probability. In particular,
the jump of mu at a shared mark w is the synchronous translation
`mu_t=(a -> a+(0,w))_#mu_(t-)`. An independently randomized mixture of
finite-feature optimizers is not silently identified with this current.
The complete separating-moment passage must justify this identity.

The first-moment conclusion of C1 is `<mu_t,a>=Z_t`. It follows by
cutting off linear tests, using uniform first-moment integrability,
the bounded mark radius, and increment evenness. This equality does
not say that mu is a point mass.

Every statement below is on the live interval. After a source-domain
exit no continuation of C1 is asserted. The original `|w|>R` receiving
F values are still the positive debit in DMT; the moment process in C1
is, as explicitly stated there, the truncated residual construction.

## 2. Centered current and its exact covariance equation

Translate by the SAME center and write

    mu_t^c=(a -> a-Z_t)_#mu_t,
    a-Z_t=(y,u),
    C_t=<mu_t^c,(y,u) tensor (y,u)>.

Shared jumps translate a and Z by the identical amount, so they leave
mu^c and C unchanged. In the compensated equation the remaining velocity
row is

    k_res(t,y,u,w)=k_t((y,u)+Z_t,w)-lambda_0,
    lambda/2<=k_res<=Lambda-lambda/2.                     (C3)

The relative transport is `partial_t+u.grad_y`. Thus, in the weak
polynomial calculation, mu^c has this kinetic drift and residual jump
generator, with no common-noise jump term. One can check the assertion
first with a positive inner mark cutoff, where it is the ordinary
finite-jump translation identity, then pass to zero by the quadratic
small-mark majorant. This does not differentiate the rough row.

Define the positive d-by-d matrix

    Q_t=<mu_t^c, integral_(|w|<R) w tensor w
                                       k_res(t,y,u,w)nu(dw)>.

Let `beta=2-sigma` and `c_dsigma=|S^(d-1)|/[d(2-sigma)]`. Then

    c_dsigma (lambda/2) R^beta I <= Q_t
                     <=c_dsigma Lambda R^beta I.         (C4)

With `B=[[0,I],[0,0]]`, the covariance obeys the exact finite-variation
identity

    dC_t/dt=B C_t+C_t B^T+[[0,0],[0,Q_t]],   C_0=0.      (C5)

Equivalently,

    C_t=integral_0^t [[(t-s)^2 Q_s,(t-s) Q_s],
                     [(t-s) Q_s,       Q_s]] ds.         (C6)

The coefficient Q_s may depend on the complete common-noise history;
the bounds hold pathwise for almost every s. Consequently

    c_dsigma (lambda/2) R^beta G_t <= C_t
                                  <= c_dsigma Lambda R^beta G_t,
    G_t=[[t^3 I/3,t^2 I/2],[t^2 I/2,t I]].               (C7)

This is a genuine kinetic covariance floor. In particular C_t is
positive definite at every positive live age. For each coordinate pair
the determinant of G_t is `t^4/12`, and the Schur complement of its
velocity block is `t^3 I/12`.

The Schur complement is a matrix/linear-regression statement. It is
not a conditional covariance at a fixed physical position.

## 3. Fourth moments and directional nonconcentration

Bounded marks and a Dirac entrance propagate finite fourth moments.
For a scalar linear test U use `f_N(U)=U^4/(1+U^2/N)`. This increases
to U^4, is bounded by N U^2, and has `|f_N''(U)|<=C U^2` uniformly
in N. Its paired jump increment is therefore at most
`C[U^2(a.w)^2+(a.w)^4]`. A further spatial cutoff is removable by
the known second moments. Integrating the resulting bound, then using
monotone convergence, supplies the fourth moment from the already
known second moment. This justifies the exact fourth-power calculation
below. No fourth moment of the ORIGINAL full stable law is assumed.

Here is a sharper directional calculation. Fix a final live age t>0
and vectors xi,eta in R^d, not both zero. At intermediate age s put

    a_s=eta+(t-s)xi,
    U_s(y,u)=xi.y+a_s.u,
    J_t=integral_0^t |a_s|^2 ds.

The relative material derivative of U_s is zero. The even residual
generator gives the exact identities

    L_res U_s^2=integral(a_s.w)^2 k_res nu,
    L_res U_s^4=6 U_s^2 integral(a_s.w)^2 k_res nu
                         +integral(a_s.w)^4 k_res nu.   (C8)

Terms of odd degree in w vanish at THEIR original source. In particular,
with `M_j=<mu_t^c,|xi.y+eta.u|^j>`,

    c lambda R^beta J_t<=M_2<=C Lambda R^beta J_t,
    M_4<=C[Lambda^2 R^(2 beta) J_t^2
                   +Lambda R^(4-sigma) integral_0^t |a_s|^4 ds]. (C9)

The quadratic term follows by integrating the previously bounded second
moment of U_s against `C Lambda R^beta |a_s|^2`. For the affine vector
function a_s, equivalence of polynomial norms on [0,1] yields

    integral_0^t |a_s|^4 ds<=C J_t^2/t.                 (C10)

For example its supremum is bounded by `C J_t/t`, as follows directly
from the positive two-by-two Gram matrix of the functions 1 and s/t.
Hence, with constants depending only on d,sigma,lambda,Lambda,

    M_4/M_2^2<=C(1+R^sigma/t).                          (C11)

Paley--Zygmund applied to the nonnegative variable
`|xi.y+eta.u|^2` under the SAME probability mu_t^c gives

    mu_t^c{|xi.y+eta.u|>=sqrt(M_2/2)}
                           >=c t/(t+R^sigma).          (C12)

The conclusion also has a uniform affine-plane form. For any real b,
the second moment of `xi.y+eta.u-b` is `M_2+b^2`, since the mean is
zero, while its fourth moment is at most `8(M_4+b^4)`. A second
application of the same inequality gives

    mu_t^c{|xi.y+eta.u-b|>=sqrt(M_2/2)}
                           >=c t/(t+R^sigma),          (C13)

after changing the structural constant. Thus no affine phase hyperplane
can carry this genuine probability. At ages at least a fixed multiple
of R^sigma the lower mass fraction is uniform.

## 4. What this does and does not regularize

C7 and C13 apply to the actual contact probability conditional on the
common center history. They do more than control its phase mean: its
internal velocity and transported position dispersion are quantitatively
nondegenerate. They require the complete DMT current, including its
actual compatible-row construction/limit hypotheses and native ordering.

They do NOT imply that the conditional velocity law at a given physical
x has positive covariance. That distinction is decisive for the old
PSH/MSR singular-spatial-base reduction. A simple static diagnostic in
one dimension is

    U uniform on [-1,1],
    y=a U,
    u=b U+c(U^2-1/3),       a c!=0.

Its full phase covariance is positive definite and it has quantitative
directional fourth-moment bounds, but u is a deterministic function of y.
By choosing a,b,c one can realize ANY positive definite two-by-two
covariance matrix: take `a=sqrt(3 C11)`, `b=3 C12/a`, and
`c^2=(45/4)(C22-C12^2/C11)`.
The uniform example disproves the inference to conditional fibre
spread. To test spatial density as well, take instead a bounded symmetric
nonatomic Cantor variable U with mean zero, positive variance, and
positive Var(U^2), and put y=U, u=U^2-E U^2. Its covariance is diagonal
and positive definite, its fourth moments are finite, and its spatial
base is singular. Both are STATIC algebraic diagnostics, not kinetic-law
counterexamples. Thus a full covariance floor and directional moment
bounds alone give neither conditional fibre spread nor spatial density.

The next substantive use must retain C1's temporal/source structure,
not only C7: establish a conditional-velocity or spatial communication
estimate for the two native genuine image measures. Their full far
receivers, real source constants and source-domain exits remain paid
as in DMT. No target exponent is asserted here.

