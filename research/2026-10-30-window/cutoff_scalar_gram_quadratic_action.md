# Temporal Fourier control from scalar Gram decay and quadratic jump action

Date: 2026-10-30. Author: `/root/fixed_cutoff`.
The Gram-operator argument and its combination with the quadratic
likelihood budget were proposed by root. This file reconstructs the
full actual-law and measure-change interfaces independently.

Status: complete auxiliary theorem; independent audit requested.

The finite-band likelihood mechanism is inherited, for example BCR3 in
`../2026-10-29-window/coupling_borel_clock_reciprocal_holder_realization.md`,
blob `410ff5f5412a4c820db4fed9a6b8d607264bded4`. The new temporal estimate
uses the full scalar path Gram kernel. It strengthens FAT's finite-action
L2 consequence to arbitrary predictable perturbations and replaces its
absolute Fourier action by quadratic jump action. FAT's pointwise fixed
focal envelope remains a separate, more structured assertion.

## GQA1. Actual-law statement

Let P be any actual kinetic law on [0,T], T finite, with literal

    X_t=X_0+integral_0^t V_s ds,

no continuous velocity martingale, zero drift for the truncation
w 1_(|w|<=1), and predictable even jump multiplier k_t(w) satisfying

    0<lambda<=k_t(w)<=Lambda<infinity.

The multiplier may depend on the full retained past; it need not be a
state function or have any Fourier representation. Fix a0>0 and suppose
the deterministic pathwise bound

    A_T:=integral_0^T integral
                  |k_t(w)-a0|^2/a0 nu(dw)dt <= A <infinity,
    nu(dw)=|w|^(-d-sigma)dw,    0<sigma<2                 (GQA1.1)

holds P-almost surely. The initial phase distribution is arbitrary.
Let P0 be the scalar a0-stable kinetic law with that same initial law.
For any unit vector e, n!=0, and 0<tau<T, put

    D_n(t)=E_P exp(i n e.X_t)-E_P0 exp(i n e.X_t).

Then

    integral_tau^T |D_n(t)|^2dt
       <= C_sigma [a0 c_(d,sigma) tau]^(-1/sigma)
                              |n|^(-1) [exp(A)-1].       (GQA1.2)

The constant is independent of the actual predictable coefficient,
initial law, and T. No initial scalar interval is required of P: the
positive observation age tau is used only under the scalar reference.

If the law is continued after T with fresh scalar noise, the same bound
holds with infinity in place of the upper integration limit. The same
global conclusion also holds for an already defined infinite-horizon
actual law with A_infinity<=A. These statements use the same initial
law and the same fixed initial time zero.

## GQA2. A self-contained likelihood square estimate

The following elementary jump-exponential identity pays the probability
change. Suppose under a law Q that N has compensator m(dt,dw), theta is
predictable and bounded, 1+theta is bounded away from zero, and

    integral theta^2 dm <= B

pathwise on the horizon. Let

    Z=Ecal(integral theta (N-m)),
    U=Ecal(integral (2theta+theta^2)(N-m)),

where Ecal denotes the stochastic exponential. Standard finite-mark
truncation followed by square-integrable localization defines both;
the compensated integrands have finite square integral. Their jump
factors are 1+theta and (1+theta)^2, both positive. The elementary
product formula, first for finite jump sums and then by localization,
is

    Z_t^2=U_t exp(integral_0^t theta^2 dm).                (GQA2.1)

The process U is a nonnegative local martingale and therefore a
supermartingale. Applying (GQA2.1) to stopped exponentials gives

    E_Q Z_stop^2<=exp(B).

Consequently the localized Z are uniformly integrable, Z is a true
martingale, E_Q Z_t=1, and

    E_Q Z_T^2<=exp(B),
    E_Q |Z_T-1|^2<=exp(B)-1.                              (GQA2.2)

No incorrect unweighted Gronwall step involving a random action density
is used. The deterministic bound on its accumulated action is essential
in this argument.

Strict positivity on a finite horizon follows also from

    log Z=integral log(1+theta)(N-m)
           +integral [log(1+theta)-theta]dm.              (GQA2.3)

The first integrand is bounded in absolute value by C|theta|, and the
second by C theta^2. Thus both terms are finite after the usual
square-integrable construction. The logarithm has a finite terminal
value. Finite mark truncations provide a direct proof of all these
identities; no finite activity assumption is needed in their limits.

## GQA3. Obtain the scalar reference from the GIVEN actual law

Under P apply GQA2 with

    m=k nu dt,   theta_back=a0/k-1.

The backward action is bounded by

    integral |theta_back|^2 k nu dt
       =integral |k-a0|^2/k nu dt <=(a0/lambda) A.

The resulting strictly positive martingale Y has expectation one. Define
Q by dQ=Y_T dP. The compensated-jump product formula gives under Q
the jump compensator a0 nu dt. The initial phase law is unchanged,
because E_P[Y_T|F_0]=1.

The physical truncation-drift correction is

    integral_0^t integral_(|w|<=1) w[a0-k_s(w)]nu(dw)ds.
                                                               (GQA3.1)

It is absolutely integrable on every finite time horizon: Cauchy--Schwarz
uses (GQA1.1) and integral_(|w|<=1)|w|^2 nu(dw)<infinity. It is zero by
increment evenness. Transport is a pathwise identity and does not
change under equivalent measures. The continuous martingale part remains
zero. Hence, under Q, V-V_0 is the symmetric a0-stable Levy process with
fresh increments relative to the original filtration. This can be
verified directly from its conditional exponential martingale, since
its characteristics are deterministic. Thus Q is the required scalar
reference P0 on the observed kinetic coordinates, including its given
initial law. Extra retained variables cause no difficulty.

Because the laws are equivalent, (GQA1.1) also holds under Q. The forward
density Z=1/Y_T is the stochastic exponential under Q with

    theta_for=k/a0-1,   m0=a0 nu dt.

One may verify this either by multiplying the two finite-mark likelihoods
and passing to their positive limits, or by (GQA2.3). Its square action
is exactly A_T. Therefore

    E_0 |Z-1|^2<=exp(A)-1.                                (GQA3.2)

This constructs a scalar reference for each GIVEN actual law. It does
not assume uniqueness for a rough state martingale problem or replace
the actual coefficient by a newly selected law.

For an infinite-horizon law with bounded total action, the same stopped
square bounds give uniformly integrable Y_t and Z_t. Formula (GQA2.3)
has a finite limit, since its martingale has bounded total quadratic
variation and its finite-variation part has finite total variation.
Thus the limiting densities are strictly positive and provide the same
equivalent infinite-horizon change of measure. For a scalar continuation
after a finite T, simply retain the density Z_T and append fresh scalar
increments under both laws.

## GQA4. Scalar Gram decay

Write under P0

    V_t=V_0+L_t,
    X_t=X_0+t V_0+integral_0^t (t-r)dL_r,

where L is the symmetric scalar stable process and is independent of
the initial data. If t>=s>=tau, then

    X_t-X_s=(t-s)V_s+integral_s^t (t-r)dL_r.

The last integral is independent of F_s. Also V_s contains the fresh
stable increment L_s. Consequently, without any assumption on V_0,

    |E_0 exp(i n e.(X_t-X_s))|
      <=exp[-a0 c_(d,sigma)s |n(t-s)|^sigma]
         exp[-a0 c_(d,sigma)|n|^sigma
                                      (t-s)^(1+sigma)/(1+sigma)]
      <=exp[-a0 c_(d,sigma)tau |n(t-s)|^sigma].            (GQA4.1)

The symmetric statement holds for s>=t. Let

    K_n(t,s)=E_0 exp(i n e.(X_t-X_s)).

For t,s in any interval contained in [tau,infinity), its absolute row
and column integrals are at most

    M_n=integral_R exp[-a0 c_(d,sigma)tau |n u|^sigma]du
       =C_sigma [a0 c_(d,sigma)tau]^(-1/sigma)|n|^(-1).
                                                               (GQA4.2)

## GQA5. The Gram operator and its exact output

For F in L2(P0), set

    (T_n F)(t)=E_0[F exp(i n e.X_t)].

First take time tests g of compact support. Expanding the square of
the adjoint integral gives the Gram kernel K_n. The elementary Schur
estimate yields

    ||T_n^* g||_(L2(P0))^2
       <=integral integral |g(t)||g(s)||K_n(t,s)|dt ds
       <=M_n ||g||_(L2(dt))^2.

For example the last inequality follows by applying 2ab<=a^2+b^2
inside the double integral and using both bounds (GQA4.2). Hilbert-space
duality, then increasing finite time intervals, gives

    ||T_n F||_(L2([tau,infinity)))^2<=M_n E_0|F|^2.       (GQA5.1)

On a finite observed horizon use the corresponding restricted interval.
Take F=Z-1. The probability change gives D_n=T_n(Z-1), so (GQA3.2)
and (GQA5.1) prove (GQA1.2).

This argument does not require F to be adapted, independent of X, or
uncorrelated with its Fourier phase. In particular Z may be the full
terminal path likelihood, with arbitrary predictable feedback encoded
in it. It also gives, for every bounded time test g,

    |integral g(t)D_n(t)dt|
              <=M_n^(1/2)[exp(A)-1]^(1/2)||g||_2.        (GQA5.2)

## GQA6. One shell, arbitrary phase feedback, and its limitation

Suppose

    |k_t(w)-a0|<=epsilon b(t) rho(w/delta),
    0<=b<=1,   0<=rho<=1,

where rho is even and supported in {1/2<|w|<1}, b is deterministic,
and integral b(t)^2dt<=C_0 H. The perturbation itself can otherwise be
any predictable even feedback. Then

    A <=(epsilon^2/a0) delta^(-sigma)
                [integral rho(z)^2nu(dz)] C_0 H.          (GQA6.1)

At the kinetic choice H=delta^sigma and n=delta^(-1-sigma),

    integral_tau^T |D_n(t)|^2dt
                       <=C_tau epsilon^2 delta^(1+sigma)

for bounded epsilon. Its average over any interval of length H is at
most C_tau epsilon^2 delta. No sinusoidal row, focal schedule, Fourier
summability, scalar remainder during an initial buffer, or deterministic
phase dependence is required. The scalar remainder outside this one
shell and the finite total quadratic action ARE required here.

For a finite collection of shells the valid action is the actual
integral (GQA1.1). In particular, disjoint mark/time supports allow the
individual quadratic actions to be added. For SAC each fixed-amplitude
burst has an order-epsilon^2 upper bound of this kind, so the available
uniform action bound diverges with the number of bursts. Neither its
small pointwise logarithmic row-square norm nor its finite total mark
variation supplies a finite bound for (GQA1.1).

The theorem therefore quantifies the temporal cost of any finite-action
actual shell and identifies the precise stronger budget needed to pass
to arbitrary cascades. It does not close that budget for the unrestricted
research target, and it does not promote an expectation-only action
estimate to the pathwise bound used above.
