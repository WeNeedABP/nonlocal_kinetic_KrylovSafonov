# Scalar stable terminal cascades defeat arbitrary-row endpoint overlap

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **STR35**.
Status: **complete finite-stage countertest; independent audit requested**.

For every fixed `0<sigma<2`, every strict contrast `0<lambda<Lambda`,
and every positive terminal horizon, two smooth-in-space SCALAR stable
rates in this fixed ellipticity interval can produce endpoint laws with
arbitrarily small common mass, even from the same deterministic starting
point. One of them can give arbitrarily small probability to a periodic
set occupying half of every unit interval. All stages are finite, all
stable receiving tails remain, and there is no drift or receiver cutoff.

The construction also realizes those endpoint laws as the spatial
marginals of two kinetic equations whose scalar rows depend on the
terminal forecast coordinate. The two rows are DIFFERENT. This is not a
counterexample to the target, which requires two native fields under one
common original row. It rules out obtaining arbitrary cross-row spatial
endpoint overlap merely by projecting each kinetic forecast to a
nonkinetic uniformly stable martingale.

The finite Riesz-product score calculation already occurs in MRR32,
`research/legacy-root/notes/2026-10-26b/moving_resonance_riesz_reset_budget_20261026b.md`,
`1ce481fe745790989402bd066086f72cf08ea47b`. The point here is an actual
scalar stable semigroup implementation of successive density factors,
not a claim that prescribing Riesz densities alone constructs a law.

## 1. A reversible scalar cell and its elementary mixing estimate

Work first on the unit torus with normalized Lebesgue measure. Let

    L f(x)=(1/2) int_R delta_w^2 f(x)|w|^(-1-sigma) dw,

using the complete periodic receiving extension. Fix

    epsilon=(Lambda-lambda)/(Lambda+lambda) in (0,1),
    gamma=2 lambda Lambda/(lambda+Lambda),
    b_±(x)=1±epsilon cos(2pi x),
    a_±(x)=gamma/b_±(x).                              (R1)

Then `lambda<=a_±<=Lambda`. Each smooth positive scalar rate defines an
actual stable-like Markov process: for example time-change a symmetric
stable process by the inverse of the additive clock with density `1/a`.
The clock density is bounded above and below, so the time change is
conservative. Its generator is `a(x)L`, with zero symmetric-truncation
drift and the full original stable tail.

Write P_s for this backward semigroup and P_s^* for its Lebesgue adjoint.
The probability `b(x) dx` is invariant and reversible because `a b=gamma`
and L is symmetric. Thus, for every bounded density f,

    P_s^* f=b P_s(f/b).                              (R2)

The weighted mean of `1/b` is one. The Fourier gap of L is
`ell_sigma=c_sigma(2pi)^sigma>0`, where
`c_sigma=int_R(1-cos w)|w|^(-1-sigma)dw`. If

    E_b(u)=int b[u-int b u]^2,
    D(u)=-int u L u,

then `E_b(u)<=b_max D(u)/ell_sigma`. Indeed weighted variance is the
minimum over constants, and the ordinary torus Fourier Poincare
inequality controls the unweighted variance. Along `u_s=P_s u_0`,

    d E_b(u_s)/ds=-2 gamma D(u_s)
                    <=-2 gamma ell_sigma E_b(u_s)/b_max.

Consequently, for structural `C,kappa>0`,

    ||P_s(1/b)-1||_(L2(b dx))<=C exp(-kappa s).       (R3)

This is sufficient for the construction; no heat-kernel estimate for a
rough adjoint is invoked.

## 2. One fine scalar stage almost multiplies a slow density

For an integer n define `b_n(x)=b(nx)` and `a_n(x)=gamma/b_n(x)`,
and denote its semigroup by `P_t^(n)`. Exact stable homogeneity on the
periodic extension gives

    P_t^(n)(1/b_n)(x)
          =[P_(n^sigma t)(1/b)](nx).                (R4)

Let f be a fixed continuous nonnegative density on the torus, and let
`omega_f` be its uniform modulus. Formula R2 gives

    (P_t^(n))^* f=b_n P_t^(n)(f/b_n).

For each sender x, freeze only the scalar number f(x) inside the
expectation. The source-even stable maximal estimate yields, uniformly
in n and x,

    |P_t^(n)((f-f(x))/b_n)(x)|
      <=C[omega_f(delta)+||f||_infinity t delta^(-sigma)]

for `0<delta<1/4`. On a displacement at most delta use the modulus;
on its complement use boundedness and the stopped large/small-mark
probability bound. All bounds use only the fixed row interval.

Integrating the remaining term using R3--4 therefore proves

    ||(P_t^(n))^* f-f b_n||_L1
      <=C omega_f(delta)
          +C||f||_infinity t delta^(-sigma)
          +C||f||_infinity exp(-kappa n^sigma t).     (R5)

The constants depend only on the fixed cell and ellipticity data.
Given any tolerance eta>0 and any upper duration bound t_max>0, first
choose delta for the modulus term, then S large for the exponential
term, and finally an arbitrarily large integer n with

    t=S/n^sigma<t_max

and sufficiently small middle term. Thus one can achieve

    ||(P_t^(n))^* f-f b_n||_L1<eta                   (R6)

while taking n as large as any previously imposed finite lower bound.
One may additionally require n to be odd. For finitely many f and both
signs in R1, the same n and t can be chosen by taking the worst of their
finite bounds.

Notice that R6 is not an assertion that the exact new law has density
`f b_n`. The discrepancy is explicitly controlled and will be retained.

## 3. A finite actual cascade at one fixed terminal horizon

Fix an integer N, a final time S_*>0 and a total L1 tolerance eta_N>0.
Choose odd positive integers `n_1,...,n_N` recursively, with

    n_j>4 sum_(l<j) n_l,                            (R7)

and define ideal densities

    f_j^±(x)=product_(l<=j)[1±epsilon cos(2pi n_l x)],
    f_0^±=1.                                       (R8)

Their integrals are exactly one: strong lacunarity makes zero the only
constant Fourier combination with digits in {-1,0,1}. At each step apply
R6 to the already fixed smooth ideal densities `f_(j-1)^+` and
`f_(j-1)^-`, choosing the common odd n_j and common duration t_j so that
both multiplication errors are below `eta_N/N` and

    t_j<S_*/2^(j+2).

Use the constant rate gamma from time zero until
`S_*-sum_j t_j`, and then apply the scalar rows `a_(n_j)^±` successively
for the durations t_j. The total cascade fits in the last half of the
fixed horizon. All coefficients are smooth and periodic in space and
piecewise constant in time. Such time measurability is allowed here.
The entire row at each stage is the scalar multiplier of every stable
mark; no narrow-shell replacement is made.

Start both laws from the uniform density. It stays uniform through the
initial constant-rate interval. Lebesgue adjoints are Markov contractions
in L1, so induction using R6 gives actual terminal densities rho_N^± with

    ||rho_N^±-f_N^±||_L1<=eta_N.                     (R9)

This is a literal finite product of conservative Markov semigroups.
The frequencies and durations may depend on N and the requested error;
the ellipticity interval and final horizon do not.

## 4. Opposite endpoint concentration on half-measure sets

Let

    Q_N(x)=sum_(j<=N) cos(2pi n_j x),
    A_N={x:Q_N(x)>0}.                               (R10)

All n_j are odd, so `Q_N(x+1/2)=-Q_N(x)`. A nonzero trigonometric
polynomial has a zero set of Lebesgue measure zero, and hence

    |A_N|=1/2.                                     (R11)

The finite Fourier calculation used in MRR applies here. For clarity,
lacunarity R7 also excludes every nonzero relation arising after one
or two score factors are inserted: the largest active frequency has
coefficient at most three, while the possible total lower-frequency
coefficient magnitude is at most three times their sum. Therefore

    E_(f_N^±) Q_N=±epsilon N/2,
    Var_(f_N^±)(Q_N)=N(1/2-epsilon^2/4).             (R12)

More explicitly, each cosine has mean ±epsilon/2, second moment 1/2,
and distinct cosines have covariance zero under the product density.
Chebyshev gives

    int_(A_N^c) f_N^+ <=2/(epsilon^2 N),
    int_(A_N)   f_N^- <=2/(epsilon^2 N).             (R13)

Retaining R9, the actual endpoint probabilities satisfy

    mu_N^+(A_N^c)+mu_N^-(A_N)
                    <=4/(epsilon^2 N)+2 eta_N=:e_N. (R14)

Their common mass is at most e_N, since
`int min(rho_N^+,rho_N^-)<=mu_N^+(A_N^c)+mu_N^-(A_N)`.
Choosing, for example, `eta_N=1/N` makes e_N tend to zero. In particular
there is no positive universal probability lower bound for every
half-measure endpoint set under arbitrary scalar stable rows.

## 5. The same deterministic starting point and the real-line lift

The preceding initial uniform law is an average over deterministic
starts. Let `P_x^±` denote the actual transition laws for the two finite
coefficient schedules. Averaging their classification error gives R14:

    int [P_x^+(X_(S_*) notin A_N)
                     +P_x^-(X_(S_*) in A_N)] dx<=e_N.

Therefore some common starting point x_N has the bracket at most e_N.
Translate BOTH coefficient schedules and the test set by x_N. The two
translated processes now start at the same fixed point zero and still
have classification error at most e_N. Row bounds, smoothness, time
horizon and the half-measure property are unchanged.

Use these periodic scalar coefficients on the real line with the full
stable generator. The projection modulo one is exactly the torus law.
The lifted periodic sets therefore give the same classification bound
for the real endpoint laws, so their full real-line common mass is also
at most e_N. Intersecting the bad periodic set with any fixed interval
of integer length gives a bounded measurable set occupying exactly half
that interval, whose probability under the unfavorable law is at most
e_N. No spatial restriction or receiver substitution is used in the law.

## 6. Exact kinetic forecast realization

Fix a physical kinetic terminal time T>0 and choose the preceding
nonkinetic horizon to be

    S_*=T^(sigma+1)/(sigma+1),
    tau(t)=int_0^t (T-r)^sigma dr.

Let `a_N^±(s,z)` be the translated real-line schedules just constructed.
Define two kinetic scalar rows

    k_N^±(t,x,v,w)=a_N^±(tau(t),x+(T-t)v),            (R15)

independent of w. Each lies in the same fixed interval [lambda,Lambda]
and is source-even. The actual laws are obtained from the explicit
smooth finite-stage scalar stable coefficients; equivalently their
forecast coordinate closes as the time change below.

For `dX=V dt` and the stable velocity process with this row, put

    Z_t=X_t+(T-t)V_t.

The transport cancels exactly and a velocity mark w becomes the forecast
mark `(T-t)w`. Its full stable intensity is multiplied by `(T-t)^sigma`.
Consequently `Z_(tau^(-1)(s))` has precisely the nonkinetic row
`a_N^±(s,Z)` for `s<S_*`. Its endpoint is `Z_T=X_T`; there is no jump at
the fixed final time. Starting the kinetic laws from `(X0,V0)=(0,0)`
therefore realizes the two real-line endpoint distributions above as
spatial marginals at the SAME physical T.

A direct existence description is also available. Start the corresponding
nonkinetic time-changed forecast process Z, define
`dV_t=(T-t)^(-1)dZ_t` before T and `X_t=Z_t-(T-t)V_t`. The transformed
velocity jump intensity is exactly the bounded scalar stable row R15,
so V has a finite cadlag realization on [0,T] in the usual symmetric
truncation convention. Its stable maximal estimate gives tight finite
terminal velocity; thus `(T-t)V_t` tends to zero and `X_T=Z_T`.
This interpretation uses the full stable tail at every stage.

## 7. Exact implication and limitations

The forecast identity itself is valid for a general original kinetic
law. However, projecting two different colored phase laws onto forecast
coordinates can produce different adapted or Markovian-projected rows.
R14--15 prove that arbitrary-row endpoint lower bounds or common mass
cannot be inferred solely from their identical ellipticity interval and
deterministic stable clock. Ordinary nonkinetic backward Holder or
Krylov--Safonov regularity does not supply that missing comparison.

This construction does NOT exhibit two such coded populations under one
common kinetic row, does not furnish the two global native height fields,
and does not refute the exact target. It also does not refute a paid
same-time occupation theorem for the original common-row family. The
coding is concentrated near one terminal time. The existing UTM theorem
`0e5f43bceb9c9a246216dde257a026596339b993` is explicitly time-erased,
and ETV's terminal small-shell perturbation is an earlier related endpoint
warning; neither is contradicted here.

No limit process with singular terminal law is needed for any conclusion:
the finite-N laws already rule out every structural positive endpoint
minoration or arbitrary-cross-row overlap constant of the stated kind.
