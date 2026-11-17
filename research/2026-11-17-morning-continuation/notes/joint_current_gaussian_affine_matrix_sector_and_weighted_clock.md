# The complete Gaussian affine clock has a sharp weighted sector remainder

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: GAC27, version 1.
Status: complete scoped auxiliary candidate; independent audit requested.
The clock below is a time-integrated square-root payment, not a bounded
Gronwall clock and not a resolution of the native communication problem.

## 1. The actual new Gaussian cohort

Use GSN27's NEW original Gaussian product source, its unchanged immutable
birth bit I and true birth record S, and its full Gaussian natural law.
Write

    g(v)=g_max exp(-a|v|^2),  p0=D+sigma,
    Q(t,X,v,dw)=q(t,X,v,w)g(v+w)/g(v)|w|^(-p0)dw,
    lambda<=q(t,X,v,w)=q(t,X,v,-w)<=Lambda.

The actual canonical drift is retained. The row contains the genuine
constant rate `a_* eta(dv')` reset, where eta is the centered Gaussian
proportional to g squared. All physical marks, including exit marks,
remain in Q. The source has already been constructed and its reward/
fidelity chain audited in GSN; it is not the old Student cohort.

Work on a physical interval [t0,t1] after all declared original births,
with every elapsed age in [tau,H], where tau>0 and H<infinity are fixed.
The original birth measure in (S,X_S,I) is arbitrary and finite. Normalize
its total mass once. The two colors can be normalized separately inside
the moment/covariance proofs; no inverse color mass enters their bounds.

Observe `Y=PX+epsilon Z_m`, where `PP^T=Id_m`, and use the SAME Student
kernel as GSN:

    k_epsilon(z)=c epsilon^(beta-m)
                              (epsilon^2+|z|^2)^(-beta/2),
    beta>m, 0<epsilon<=1, ell_epsilon=1+log(1/epsilon).

The regression feature in this note is the FULL V in R^D. A partial
feature PV follows by the same proof, but no projected natural-law
identity is used. Constants may depend on the fixed parameters
`D,m,sigma,lambda,Lambda,a,a_*,beta,tau,H`. They do not depend on the
original birth coordinates, color masses, or a fixed classical row's
derivative norms.

## 2. Sharp full drift and bracket geometry

Define the actual full velocity drift and matrix bracket

    m_Q(v)=L_Q V(v),
    Gamma(v)=int w tensor w Q(v,dw),
    s(v)=exp(a|v|^2)<v>^(-p0), D_v=Id+v tensor v.

Both quantities retain the small compensated drift and the complete
large receiving tail. There are structural c,C>0 such that

    c s(v) D_v <= Gamma(v) <= C s(v) D_v,
    m_Q(v)^T D_v^(-1)m_Q(v)<=C s(v)^2.              (GAC1)

Consequently the exact matrix sector factor satisfies

    K(v):=m_Q(v)^T Gamma(v)^(-1)m_Q(v)<=C s(v),
    |b dot m_Q(v)|^2<=K(v) b^T Gamma(v)b.           (GAC2)

Here K may also depend on (t,X); GAC2 is uniform in those parameters.

Proof of the matrix bounds. For R=|v|>=2, put e=v/R. On the receiving
ball |y|<=1, with y=v+w, the original mark density is comparable to
R^(-p0). The positive Gaussian integral of
`(y-v) tensor (y-v)` over that ball equals a positive multiple of Id
plus a positive multiple of `v tensor v`. This gives the lower bound
in GAC1. For the upper bound split marks into |w|>R/2 and |w|<=R/2.
On the first region,

    (b dot (y-v))^2 <=2(b dot v)^2+2|b|^2|y|^2,

and |w|^(-p0)<=C R^(-p0); integrate the full Gaussian receiver. On
the second region g(v+w) is exponentially small, and integration of
|w|^2|w|^(-p0) costs only a power of R. That exponentially small
quantity is bounded by C R^(-p0), uniformly in R>=2. Dividing by g(v)
gives the matrix upper bound.

For the drift, first multiply by g(v). On |w|<=R/2 pair w and -w:

    g(v)m_Q(v)=(1/2)int w[g(v+w)-g(v-w)]q(v,w)nu(dw).

The gradient of g on the joining segment has size at most a polynomial
in R times exp(-aR^2/4), so this entire part is exponentially small.
On |w|>R/2 use the full unpaired receiving integral, which is legitimate
there. Its radial component is bounded by C R^(1-p0), while its
orthogonal component is bounded by C R^(-p0), because
`(Id-e tensor e)(y-v)=(Id-e tensor e)y`.
After division by g this gives

    |e dot m_Q|<=C s R,
    |(Id-e tensor e)m_Q|<=C s.

These are exactly the second bound in GAC1. On a fixed compact velocity
set, compact positivity of g, paired small-mark bounds, and a fixed
receiving annulus give the same assertions with adjusted constants.
No derivative of q has been used.

The unbounded factor in GAC2 is real. For constant original q, radial
symmetry and Gaussian tail splitting give, as R tends to infinity,

    m_Q(v)=-c_1 s(v)v(1+o(1)),
    e^T Gamma(v)e=c_1 s(v)R^2(1+o(1)),
    K(v)=c_1 s(v)(1+o(1)),                          (GAC3)

for a structural c_1>0. Thus this particular pointwise sector cannot
be replaced by a uniform constant even for the constant original row.
This is a coefficient statement, not an actual-color counterexample.

GSN18 supplies the SAME-law restoring occupation bound

    E int_[t0,t1] F(V_t)dt<=C_H,
    F(v)=exp(2a|v|^2)<v>^(-p0).

Since s squared is at most F, GAC2 yields

    E int_[t0,t1] K(t,X_t,V_t)^2dt<=C_H.             (GAC4)

Unlike a bound for |L_Q V| squared, this needs no dimensional threshold.
For comparison, GSN21 does imply the latter occupation bound when
`D+sigma>=2`, because its squared bound divided by F is
`<v>^(2-D-sigma)`. Neither assertion is a conditional output bound.

## 3. A genuine reset gives an every-output Gaussian covariance floor

For each original color, GSN26 already proves

    E_i[|V|^q|Y=y]<=C_q ell_epsilon^(q/2), q>0.      (GAC5)

Here is a direct covariance lower bound for this new Gaussian law:

    Cov(V|Y=y,I=i)>=kappa_epsilon Id,
    kappa_epsilon=c epsilon^beta.                   (GAC6)

The floor is deliberately not identified with the sharper Student-law
MAL floor. It suffices for legality at each fixed positive epsilon.

Fix one true birth anchor (S,x,i). GSN's maximal Gaussian bound gives a
structural R with probability at least 3/4 that the pre-reset velocity
path up to any time of interest stays in B_R. Its position then stays
within distance HR of x. Choose a fixed small delta<tau/2. Retain the
ACTUAL last marked reset at a time
`s in [t-delta,t-delta/2]`, with prehistory in that compact event, fresh
receiver v in B_1, and no later reset before t. This is a restriction of
the original path law, not a new cohort or a newly disclosed anchor.

The constant reset clock gives its exact compensation factor
`a_* ds exp(-a_*(t-s))`, with the same prehistory law and the residual
post-reset law obtained by removing just that finite reset channel.
Equivalently, use the finite-clock density
`exp(a_*(t-s))1_(no later reset)` on the post-reset segment. The residual
law keeps all other full physical marks and its correct compensated
drift. On compact pre-states its full drift and quadratic bracket are
bounded. Starting at v in B_1, stopping on exit from B_2, Doob and the
drift bound therefore give, uniformly in that prehistory,

    E sup_(s<=r<=t)|V_(r wedge exit)-v|^2<=C delta,
    P(exit<=t)<=C delta.                            (GAC7)

The stopped estimate includes the exit overshoot; its expectation is
finite because the complete bracket is bounded on compact senders.
On no exit the post-reset position moves by at most 2delta.

For every scalar A and vector b, the restricted fresh Gaussian receiver
has `int_(B1)(A+b dot v)^2 eta(dv)>=c_0(A^2+|b|^2)`.
Using `(A+b dot V_t)^2 >=(A+b dot v)^2/2
                                     -|b|^2|V_t-v|^2`
on the no-exit event, GAC7 and a smaller structural delta give

    int_(B1) eta(dv) E[(A+b dot V_t)^2; no exit]
                                  >=c(A^2+|b|^2).  (GAC8)

All position displacements in this restricted contribution are bounded
relative to the SAME birth x. Thus Student comparison gives, uniformly
in y and epsilon<=1,

    E_anchor[k_epsilon(y-PX_t)(A+b dot V_t)^2]
      >=c epsilon^(beta-m) k_1(y-Px)(A^2+|b|^2).     (GAC9)

This includes the positive time interval of last resets and the compact
prehistory probability. The ordinary denominator satisfies

    E_anchor k_epsilon(y-PX_t)
                              <=C epsilon^(-m) k_1(y-Px),

by the displacement moments in GSN24. Integrate both sides against the
same actual birth measure for color i BEFORE dividing. The common
positive anchor integral cancels, giving
`E_i[(A+b dot V)^2|Y=y]>=c epsilon^beta(A^2+|b|^2)`.
Choose `A=-b dot E_i[V|Y=y]` to obtain GAC6. An arbitrary mixture over
the true S record is allowed in this proof; S has not been revealed.

## 4. Exact full affine identity, with all fixed-width terms legal

At each current output put

    p=E_y I, mu=E_y V, A_v=V-mu,
    Sigma=E_y[A_v tensor A_v],
    b=Sigma^(-1)E_y[(I-p)A_v],
    F_aff=p+b dot A_v, e=I-F_aff,
    R_y=E_y e^2, R=E e^2,
    J=E[b(Y)^T Gamma(V)b(Y)].

GAC5--6 make the zero-ridge fit legal and give uniform-in-output bounds
at fixed epsilon for b, its spatial derivatives, the intercept, and
their required conditional moments. For example

    |b|<=C kappa_epsilon^(-1/2),
    |grad_y b|<=C epsilon^(-1)kappa_epsilon^(-1/2).

The intercept is also uniformly bounded at fixed epsilon here, because
GAC5 bounds mu. The conditional normal equations are

    E_y e=0, E_y[e A_v]=0.

Let m_Y(y) denote the output density and

    H_(j,l)(y)=E_y[e(PA_v)_j(A_v)_l],
    T=2 int m_Y(y) H(y):grad_y b(y)dy.

On every fixed positive-width physical interval the COMPLETE immutable
ledger is

    -dR/dt=T+C_I,
    C_I=2E[e b(Y) dot m_Q(V)]-J.                    (GAC10)

This requires no global classical version of the new reward U. It uses
only the immutable bit, actual copied moments, and their generators.
To justify it, first localize output and velocity and differentiate the
first/second copied moments. Transport is integrable by GAC5 and GSN's
polynomial endpoint moments. For collision, the full derivatives of
V and `V tensor V` are `m_Q` and
`V tensor m_Q+m_Q tensor V+Gamma`. Their absolute expectations are
time integrable by GAC1 and GSN18. The fixed-width coefficient bounds
then remove all cutoffs. Locally in output, the positive Gram matrix
and its absolutely continuous moment entries justify differentiation
of its inverse; normal equations remove optimizer derivatives.

In the transport expansion, the intercept and conditional mean terms
vanish by `E_y e=E_y(eV)=0`, leaving exactly H above. In collision,
`L_Q(I-F_aff)^2=-2e b dot m_Q+b^T Gamma b` with current coefficients
held fixed. All full receiving tails in this identity are absolutely
time integrable as just checked. Thus GAC10 holds almost everywhere,
and also in integrated form.

Young's inequality and GAC2 give the retained bound

    C_I<=2 E[e^2 K]-J/2.                            (GAC11)

The new term `E[e^2 K]` has the SAME current output, error, and physical
state. GAC4 does not permit its replacement by R or by an unrelated
unweighted occupation average.

## 5. A rigorous integrated payment and its exact limitation

The original binary residual gives a useful higher-moment improvement.
At outputs with 0<p<1 put r=p(1-p), let mu_i,Sigma_i be the two
conditional color moments, and write

    W=(1-p)Sigma_0+p Sigma_1, Delta=mu_1-mu_0,
    tau_b=(1+r Delta^T W^(-1)Delta)^(-1),
    a_I=V-mu_I.

The exact OCL/PJD identities are

    e=tau_b(I-p)-b dot a_I,
    R_y=tau_b^2 r+b^T W b=r tau_b.                 (GAC12)

Here `W>=kappa_epsilon Id`. Conditional fourth moments from GAC5 give
`E_y|a_I|^4<=C ell_epsilon^2`. Since
`|b|^2<=R_y/kappa_epsilon` and `R_y<=1/4`, GAC12 implies

    E_y e^4 <=C[1+ell_epsilon^2/kappa_epsilon^2] R_y.
                                                               (GAC13)

Indeed `tau_b^4 E_y(I-p)^4<=tau_b^4 r<=R_y`, while
`E_y(b dot a_I)^4<=C ell_epsilon^2 R_y^2/kappa_epsilon^2`.
The p=0,1 cases have zero residual. Integrating GAC13 and then applying
Cauchy--Schwarz on the ACTUAL spacetime occupation, not separately
normalized output fibers, gives for every subinterval E of [t0,t1]

    int_E E[e^2 K]dt
       <= C [1+ell_epsilon/kappa_epsilon]
          (int_E R(t)dt)^(1/2)
          (int_E E K^2 dt)^(1/2).                  (GAC14)

Combining with GAC4 and GAC11 yields

    int_E C_I dt
       <=C_H[1+ell_epsilon/kappa_epsilon]
                     (int_E R dt)^(1/2)
          -(1/2)int_E J dt.                        (GAC15)

This is a genuine SAME-law full affine-current estimate. It avoids the
dimension restriction of the coarser |L_QV| squared bound and retains
negative full work. Its exponent is 1/2, and its fixed-width constant
has been displayed. Neither a bounded risk clock nor an Osgood clock
follows from it. For example, a differential upper bound by sqrt(R)
alone permits a positive risk to reach zero in finite physical time.

The same elementary Holder argument with only an L2 bound on K cannot
in general improve that exponent for an arbitrary bounded deficit:
on a set of mass delta, a weight of size delta^(-1/2) has unit L2 norm
and weighted deficit mass delta^(1/2). This calibration is only an
inequality diagnostic; no such set is asserted to arise from the
actual original-color affine optimizer.

## 6. The noise clock and coarse face are still retained

The purely algebraic two-color PJD pressure proof uses GAC5--6 and the
NEW Gaussian reset covariance. It gives, for the projected pressure
associated with H,

    Pcal<=C ell_epsilon R+C ell_epsilon^2 J,

with the structural reset constant retained in C. SSC's exact Student
scale identity and its localized negative term are unchanged. Along
`z=-log epsilon`, z'>0, the combined Gaussian inequality is therefore

    -dR/dt <=(beta-m)z'R+2E[e^2 K]
            +beta Pcal/(epsilon^2 z')-J/2-beta z'L2. (GAC16)

Choosing `z'>=C epsilon^(-2)ell_epsilon^2` absorbs only the displayed
J part of pressure and leaves

    -dR/dt <=[(beta-m)z'+C]R+2E[e^2 K]
                                      -J/4-beta z'L2.       (GAC17)

The weighted physical term is still present. Applying GAC14 along a
varying width requires keeping its varying coefficients inside the
spacetime integral; a fixed-width bound is not silently uniformized.

At any FIXED coarse width, a positive raw-position Brier face transfers
to this full-V affine risk by the original-color covariance floor and
ZAF's exact binary formula. Explicitly, with B the scalar Brier value
and M2 the actual second moment,

    R>=kappa_epsilon B^2/[kappa_epsilon B+M2/4].     (GAC18)

Both B and its source timing must be verified on this new Gaussian
cohort; GSN rebuilds the native decoder/fidelity interface for doing so.
The floor, Gaussian moments, sharp matrix geometry, and legal affine
ledger are now concrete. The remaining obligation is a useful estimate
for the SAME weighted signed physical/transport/scale combination in
GAC16, compatible with its native fine and coarse faces. Neither the
Student boundary power nor the general Borel graph gate is removed.

## Source versions and audit scope

- GSN27 v1, `52f55be84a1069fdd195627714488a30d665ca57`: new original source,
  forward law, exponential moments, restoring occupation, native decoder
  and probabilistic reward. Root audit `e84736bb76670498bb5881b9d3a90140f4f5b7c5`.
- GLG27 v1, `6b1c9bd46e05b4bc651b473158e90b86c73b57b8`: reciprocal for any
  given conservative natural law and exact Gaussian path likelihood.
  Independent audit `d851ab5170645ba0dfee6a0933eb4189abc50ef9`.
- ZAF26 v2, `d2c5c15fb8a85feff665ae64adb598835bb55ad9`: exact affine envelope
  and nonlinear original-bit coarse coercivity. Its Student sector is
  replaced here, not imported.
- PJD27 v1, `7c4456fac3bac84b92c570fd5897ce467114bdbb`: binary decomposition,
  conditional Bessel pressure payment, and retained negative work.
- SSC27 v1, `7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90`: exact Student scale
  production and complete pressure/scale Young inequality.

Root independently suggested the anisotropic matrix lower bound and
the K squared occupation payment. The author derived the matching
upper bound, direct actual-reset covariance floor, fixed-width legality,
and binary fourth-moment payment here. No general Gaussian classical
adjoint theorem or resolution of the unrestricted Holder target is
claimed.

Fixed authorized window: 2026-11-17 08:04:46--18:04:46 UTC.
