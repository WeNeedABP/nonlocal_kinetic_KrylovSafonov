# A convex temperature defect with a finite rank hierarchy

Date: 2026-10-30. Author: `/root/clock_replica_regularization`.
Status: complete matrix-algebra construction, including a small Hessian
flux estimate and source-rank asymptotics. It does not exchange the
physical source, temperature, scale, or base-heat limits.

Let D>=2, let M be a positive definite D-by-D real symmetric matrix,
and put

    t=tr M,       f(M)=det(M)^(1/D),
    T_eta M=M+eta(tr M)I,       0<eta<=1.

The application has D=d+1 and M a compact projective moment matrix.
All derivatives below are ordinary matrix derivatives on the positive
definite cone. Boundary conclusions are explicitly obtained by limits.

## CTR1. The naive defect is not convex in dimensions D>=3

Consider

    Phi_eta(M)=f(T_eta M)-f(M)-eta tr M.

For D>=3 take `M=diag(1,1,delta,1,...,1)` and
`H=E_12+E_21`. Since tr H=0, `T_eta H=H`. The determinant curvature
is

    B_f(M)[H,H]:=-D^2f(M)[H,H]
                       =2f(M)/(D lambda_1 lambda_2).

As delta decreases to zero, B_f(M)[H,H] tends to zero. At fixed
eta>0, B_f(T_eta M)[H,H] tends to a strictly positive number.
Therefore

    D^2 Phi_eta(M)[H,H]
       =B_f(M)[H,H]-B_f(T_eta M)[H,H]<0

for sufficiently small delta. The bad direction mixes two nonvanishing
eigenvalues while a third eigenvalue approaches zero. This is a direct
counterexample to the proposed general-dimensional convexity.

When D=2 that configuration is unavailable and Phi_eta is convex.
Indeed, on tr M=t,

    Phi_eta=t[ sqrt((f(M)/t)^2+eta(1+eta))-f(M)/t-eta ].

The scalar bracket is convex and decreasing in its first argument,
while f is concave. Homogeneous perspective extends the trace-one
convexity to the positive cone. The construction below gives the same
Hessian in D=2, but also works in every larger dimension.

## CTR2. Elementary symmetric roots: a self-contained concavity check

Let e_k(M) be the k-th elementary symmetric polynomial of the
eigenvalues, equivalently the sum of all principal k-by-k minors,
and set e_0=1. For 1<=k<=D the function

    g_k(M)=e_k(M)^(1/k)

is positive, concave, homogeneous of degree one, and increasing in
Loewner order on the positive definite cone. Here is a direct
real-rootedness proof of the needed concavity.

Fix a positive definite M and symmetric H. For a complex z with
Im z>0, every eigenvalue of H+zM has strictly positive imaginary part:
apply an eigenvector to the positive imaginary part `(Im z)M`.
Thus all zeros in s of

    P_z(s)=det(H+zM+sI)

lie strictly in the lower half-plane. Every nonconstant derivative
of a polynomial whose zeros lie there also has all its zeros there.
To verify this last fact without a closure theorem, at Im s>=0 the
identity `P'(s)/P(s)=sum_j 1/(s-r_j)` has strictly negative imaginary
part, so P' cannot vanish there; repeat for each derivative.

Consequently

    (D-k)! e_k(H+zM)
                  =partial_s^(D-k)P_z(s)|_(s=0)

is nonzero when Im z>0. Since it has real coefficients as a polynomial
in z, all its roots are real. Homogeneity gives
`e_k(M+uH)=u^k e_k(H+u^(-1)M)`, so the nonzero roots of this latter
polynomial in u are real as well. Near u=0 it can be written

    e_k(M+uH)=e_k(M) product_(j=1)^k(1+a_j u),

with real a_j; insert zeros among the a_j if its degree is smaller.
Its k-th root satisfies

    g_k''(0)/g_k(0)
       =(1/k)[(sum_j a_j)^2/k-sum_j a_j^2]<=0.

This proves concavity in every symmetric direction at every positive
definite M. Homogeneity is immediate. Loewner monotonicity follows
from the principal-minor formula: for a positive increment, the
derivative of each positive principal determinant is nonnegative.

## CTR3. The corrected defect

Define, for k=0,...,D,

    h_k(M)=eta^((D-k)/D) t^((D-k)/D) e_k(M)^(1/D).

In particular `h_0=eta t` and `h_D=f(M)`. For 1<=k<D,
h_k is the weighted geometric mean of the two positive concave
homogeneous functions t and g_k, multiplied by a positive constant.
It is therefore concave, homogeneous and Loewner increasing. For a
direct second-derivative check, if h=a^theta b^(1-theta), then

    h''/h=theta a''/a+(1-theta)b''/b
             -theta(1-theta)(a'/a-b'/b)^2<=0.

The determinant expansion gives the EXACT identity

    H_eta(M):=f(T_eta M)
                     =[sum_(k=0)^D h_k(M)^D]^(1/D).

Set

    Psi_eta(M)=H_eta(M)-sum_(k=0)^D h_k(M).               (CTR1)

The function `F(z)=||z||_D-||z||_1` on the positive orthant is convex
and coordinatewise nonincreasing, because
`partial_i F=(z_i/||z||_D)^(D-1)-1<=0`. Composing it with the
concave h_k proves that Psi_eta is convex. Indeed, concavity of every
h_k followed by coordinatewise decrease gives the first inequality
in the convexity test, and convexity of F gives the second.

Furthermore Psi_eta is homogeneous of degree one, nonpositive and
Loewner nonincreasing. Its size obeys

    0<=-Psi_eta(M)<=sum_(k<D)h_k(M)
                         <=C_D eta^(1/D) tr M.          (CTR2)

For the last bound use `e_k(M)<=C_D t^k` and eta<=1. The continuous
extension to positive semidefinite matrices follows from this formula.

For D=2, `h_1=sqrt(eta)t`, so Psi_eta differs from Phi_eta only by
the linear term `-sqrt(eta)t`. For D>=3, the additional lower-rank
potentials are essential to the convexity just proved.

## CTR4. Exact positive Hessian decomposition

Along a direction J write primes for the corresponding derivatives,
and put

    H=H_eta,       r_k=h_k/H,       w_k=r_k^D,
    a_k=h_k'/h_k,             sum_k w_k=1,
    B_(h_k)[J,J]=-h_k''>=0.

The exact Hessian formula is

    D^2 Psi_eta[J,J]
       =sum_k (1-r_k^(D-1)) B_(h_k)[J,J]
                         +(D-1)H Var_w(a_k).            (CTR3)

Both terms are nonnegative. In particular the Hessian of Psi_eta is
a genuine positive quadratic form; subsequent Cauchy--Schwarz
estimates do not rely only on the small value in CTR2. Homogeneity
also gives `D^2Psi_eta[M,J]=0` for every J.

## CTR5. Small curvature on relatively bounded fluxes

Assume `-c M<=J<=c M`. Loewner monotonicity and homogeneity imply

    |h_k'|<=c h_k.                                      (CTR4)

There is also a structural bound

    0<=B_(h_k)[J,J]<=C_D c^2 h_k.                       (CTR5)

For completeness, expand e_k(M+uJ) into principal determinants.
Each positive principal M_I has
`||M_I^(-1/2)J_I M_I^(-1/2)||_op<=c`. The logarithmic derivative of
its determinant at zero has absolute value at most kc, and its
second derivative divided by its value is bounded by k(k-1)c^2.
The positive weighted sum over I therefore satisfies

    |e_k'/e_k|<=kc,
    |(log e_k)''|<=2k^2c^2.

The analogous bounds for t are c and c^2. Applying these to
`log h_k=((D-k)/D)log t+(1/D)log e_k+constant` proves CTR5,
with concavity supplying its sign.

Let f=h_D and deltaH=H-f. For k<D, the first term of CTR3 is bounded
by `C_D c^2 sum_(k<D)h_k`. For k=D use

    f[1-(f/H)^(D-1)]<=(D-1)(H-f),

together with CTR5. For the variance term, CTR4 gives |a_k|<=c, so

    Var_w(a_k)<=sum_k w_k(a_k-a_D)^2
                    <=4c^2(1-w_D),
    H(1-w_D)=H[1-(f/H)^D]<=D(H-f).

Finally `H-f<=sum_(k<D)h_k`. These bounds prove

    0<=D^2Psi_eta(M)[J,J]
                    <=C_D c^2 eta^(1/D)tr M.            (CTR6)

For several physical fluxes satisfying `-c_i M<=J_i<=c_i M`, sum
CTR6 with the factor `sum_i c_i^2`. In the compact projective
application each c_i<=2, so a dimension-dependent bound suffices.

### CTR5a. Stronger bound by the actual defect

The same calculation in fact proves the more useful uniform bound

    D^2Psi_eta(M)[J,J]<=C_D c^2[-Psi_eta(M)].             (CTR6a)

For the first term of CTR3, use the EXACT identity

    sum_k (1-r_k^(D-1))h_k
       =sum_k h_k-sum_k h_k^D/H^(D-1)
       =sum_k h_k-H=-Psi_eta.

Together with CTR5 this pays that whole term by the right side of
CTR6a. For the variance term, choose j maximizing w_j and use
`Var_w(a_k)<=4c^2(1-w_j)`. Put m=max_k r_k. Since

    1=sum_k r_k^D<=m^(D-1)sum_k r_k,
    sum_k r_k-1>=m^(1-D)-1>=(D-1)(1-m),
    1-m^D<=D(1-m),

one obtains

    H(1-max_k w_k)
       <=[D/(D-1)](sum_k h_k-H)
       =[D/(D-1)](-Psi_eta).

This bounds the remaining term of CTR3 and proves CTR6a. It is
uniform in eta and in the condition number of M. In particular,
the source/current comparison may use the actual defect rather than
replace it prematurely by the cruder trace upper bound CTR2.

## CTR6. Source derivative and rank asymptotics

For a positive semidefinite source A, Loewner decrease gives
`D Psi_eta(M)[A]<=0`. Its exact derivative is

    -D Psi_eta[A]
      =sum_k D h_k[A]-D f(T_eta M)[A+eta(tr A)I],        (CTR7)

where

    D f(N)[B]=(f(N)/D)tr(N^(-1)B),
    D h_k[A]=h_k[(D-k)/D (tr A)/t
                                  +(1/D)D e_k[A]/e_k],

with the obvious linear formula at k=0. The derivative of e_k is
its Newton-transform derivative, or directly the sum of derivatives
of the principal minors. Formula CTR7 retains every lower-rank term.

For a rank-(D-1) approach `M=diag(lambda_1,...,lambda_(D-1),z)`,
keep the first D-1 eigenvalues in a compact positive interval. At
fixed eta>0 and for a fixed positive A with A_DD>0,

    -D Psi_eta(M)[A]
       =[(product_(j<D)lambda_j)^(1/D)/D]
                  A_DD z^(-(D-1)/D)+O_eta(1).            (CTR8)

All terms except the derivative of h_D=f are bounded in this limit.
The same leading comparison holds when eta also decreases but
z/eta tends to zero, with the displayed leading term dominating the
temperature-regularized determinant derivative. It must not be used
when z and eta have an uncontrolled relative rate.

More generally, suppose M has r fixed positive eigenvalues and
q=D-r eigenvalues all equal to z, with 1<=r<D. At fixed eta>0 the
first singular lower-rank term is h_(r+1). Since
`e_(r+1)(M)=C z+O(z^2)` with C>0, its derivative in a positive source
direction on the null block has order

    eta^((D-r-1)/D) z^(-(D-1)/D).

The remaining terms are nonnegative in the source formula only after
the full expression is retained; the smooth temperature determinant
cannot cancel this leading singularity. This supplies a finite rank
hierarchy, not a statement at the zero matrix where all eigenvalues
vanish proportionally.

## CTR7. Exact heat/current use and the unclosed boundary

For a smoothed matrix balance

    (partial_t+a.grad_x)M+r div_x J=S,

the constant-velocity part drops out of the entropy Hessian by
homogeneity. Write `E_eta(epsilon)=integral Psi_eta(M_epsilon)` for
common base heat with generator Delta. Convexity gives

    -partial_epsilon E_eta
         =integral sum_i D^2Psi_eta[partial_i M,partial_i M]>=0.

The actual transport production is controlled by Hessian
Cauchy--Schwarz and CTR6:

    |r integral sum_i D^2Psi_eta[partial_i M,J_i]|
      <=C r eta^(1/(2D))
           sqrt[(integral tr M)(-partial_epsilon E_eta)]. (CTR9)

This pays a real current derivative by a real heat dissipation. It is
stronger than claiming that a small current norm has a small
divergence. The positive source has the favorable sign from CTR7,
and a bounded scalar loss contributes at most a constant times
`-E_eta`, which is small by CTR2.

Using CTR6a instead gives the stronger exact-debit form

    |transport|<=C r sqrt[(-E_eta)(-partial_epsilon E_eta)].
                                                               (CTR9a)

If a separate positive-source estimate quantitatively controls
`r^(-sigma)(-E_eta)`, Young's inequality can pay part of that source
and leave a heat debit of size
`C r^(sigma+2)(-partial_epsilon E_eta)`. The actual scalar-loss
coefficient and the source coefficient must still be compared;
positivity alone does not justify absorbing a larger loss.

Integrating heat over a finite interval pays its total dissipation
by the small amplitude CTR2. Nevertheless, a heat-averaged source
estimate still has a scale debit of order

    r^(sigma+1) eta^(1/D)/sqrt(epsilon).

The source-rank divergence in CTR8 is an ordered limit at fixed
velocity scale and fixed positive temperature. It supplies no rate
for a simultaneous base-heat/velocity-scale/temperature limit. This
matrix construction does not remove that remaining boundary or
establish the required source-relative uniform integrability.
