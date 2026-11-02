# Power contacts pay every Gamma stage j>=2 with a sublinear collision cost

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: new exact auxiliary contact inequality, self-checked;
independent audit requested. The first stage and final localization
remain unpaid.

Use the finite-past Q_j and constant reference coefficient a_ref=lambda/2
from `direct_gamma_resolvent_collision_hierarchy.md` (GRC). This note uses
A>=1 for the POWER exponent, to distinguish it from a_ref.

## GPC1. Uniform second differences and first differences after stage one

Choose once and for all

    sigma<beta<min(2 sigma,2),       theta=sigma/beta<1.

For every j>=2, every mark w, and bounded data delta<=U<=M,

    |delta_w^2 Q_j|<=C M (r^(1/sigma)|w|)^beta,
    |Q_j(v+w)-Q_j(v)|<=C M (r^(1/sigma)|w|)^(beta/2).   (GPC1.1)

The constants are independent of j, r, T, delta, and derivatives of U.
The first estimate follows from GRC1 and

    min(1,|w|^2 s^(-2/sigma))
                      <=|w|^beta s^(-beta/sigma).

For p<2,

    integral_0^T h_j(s)s^(-p)ds
       <=r^p Gamma(j-p)/Gamma(j)
       <=r^p Gamma(2-p),              j>=2.             (GPC1.2)

The last inequality follows either from the Gamma recursion or from
stochastic addition of independent positive exponential variables.
Here p=beta/sigma<2.

For the first-difference estimate, the same conditional Gaussian proof
as GRC1 gives the total-variation translation bound
C min(1,|w|s^(-1/sigma)). Raise its argument to the exponent beta/2<1
and apply (GPC1.2) with p=beta/(2 sigma)<1. The constant cap delta p_j(T)
has zero increments. These arguments establish the estimates for
arbitrary bounded measurable data; smooth data are used below to make
the contact operations classical.

## GPC2. A structural denominator makes the logarithmic collision sublinear

At one fixed point suppose Q_j(v)=q>=b>0. Put

    P(v)=-A log Q_j(v),       A>=1.

The lower bound b is required ONLY at this source point. For
rho=r^(1/sigma)|w| sufficiently small depending on b,M and the structural
constants, (GPC1.1) gives |Q_j(v+/-w)-q|<=b/2. Taylor's elementary bound

    log(1+t)>=t-C t^2,       |t|<=1/2,

therefore gives

    delta_w^2 P(v)<=C_(b,M) A rho^beta.                 (GPC2.1)

Indeed the linear part is controlled by the second difference in
(GPC1.1), and the squared first differences are also O(rho^beta).

For any increment-even row R_v(w)<=Lambda nu(w), pairing its two marks
shows

    N_R P(v)
      =integral [1-exp(P(v)-P(v+w))]R_v(w)dw
      <=(1/2)integral 2[1-exp(-delta_w^2 P(v)/2)]R_v(w)dw.

For small marks the last bracket is at most
min(C_(b,M) A rho^beta,1); for all other marks it is at most one.
Radial integration, using beta>sigma, proves

    N_R(-A log Q_j)(v)<=C_(b,M) Lambda r A^theta,
    theta=sigma/beta<1,                 j>=2.          (GPC2.2)

The estimate is uniform in j and delta. It is an upper bound on the
SIGNED nonlinear log collision, not an absolute bound on all its
individual exponential increments. The latter would need additional
receiving information.

## GPC3. Exact reference-channel cancellation by power convexity

Suppose F=-log U and F+A log Q_j has an actual upper contact in the
original equation patch, with the global receiving comparison and the
correct past-time sign. Write P=-A log Q_j plus the touching constant.
Then

    U(v+w)/U(v)>=[Q_j(v+w)/Q_j(v)]^A.

The actual residual

    E=integral [U(v+w)/U(v)
                      -(Q_j(v+w)/Q_j(v))^A]K_v(w)dw

is nonnegative. All integrals are classical for the fixed smooth
positive data; constants in the final estimate do not use their
uncontrolled derivatives or positivity floor.

Split the ACTUAL row as K=a_ref nu+R, with a_ref=lambda/2 and R still
even and bounded above by Lambda nu. Define the nonnegative convexity
quantity

    B_A=a_ref integral [z(w)^A-1-A(z(w)-1)]nu(dw),
    z(w)=Q_j(v+w)/Q_j(v).

The identity

    N_K P+A a_ref L_nu Q_j/Q_j = N_R P-B_A             (GPC3.1)

is exact. It uses z^A>=1+A(z-1), valid for A>=1 and z>0. Thus the
reference collision contributes with a favorable sign and is not
estimated linearly in A.

Using TU=L_K U+h, the contact sign and the finite-past inequality
D_ref Q_j<=r(Q_(j-1)-Q_j) imply

    A r[1-Q_(j-1)/Q_j]+E+B_A
        <=N_R P+|h|/U.                                 (GPC3.2)

Hence, whenever j>=2 and Q_j>=b at the actual contact,

    A r[1-Q_(j-1)/Q_j]+E+B_A
        <=C_(b,M) Lambda r A^theta+|h|/U.              (GPC3.3)

This is the source gain with a sublinear, rather than linear, power cost.

## GPC4. A finite hierarchy excludes every stage after the first

Let c>0 and take an actual attained upper maximum over phase-time and
stages j=0,...,N of

    F+A log Q_j-A j c,       Q_0=U.                    (GPC4.1)

At a winning j>=1, comparison with stage j-1 at the SAME point gives
Q_(j-1)/Q_j<=exp(-c). If a structural lower bound Q_j>=b is available,
(GPC3.3) excludes EVERY winning stage j>=2 once

    C_(b,M) Lambda A^theta <= A(1-exp(-c))/4,
    |h|/U <=A r(1-exp(-c))/4.                           (GPC4.2)

Such a fixed structural A exists because theta<1. No lower bound on j
beyond j>=2 is needed.

For clarity, shared-data overlap can furnish the denominator with an
input at a fixed stage, for example k=2. Suppose some initial label and
phase point obeys U<=delta+epsilon and Q_2>=b_*, with epsilon<=delta.
Its value in (GPC4.1) is at least

    L-log2+A log b_*-2A c,       L=-log delta.

At ANY winning stage j, F<=L gives

    Q_j>=b_* exp((j-2)c) 2^(-1/A).                    (GPC4.3)

Thus every winner j>=1 has Q_j>=b_* exp(-c)/2, uniformly in delta.
The reference lower bound b_* may come from the common physical
receiving overlap for the two complementary data; only one label is
needed after that choice.

At j=0 the expression equals (1-A)F, whose upper bound is
(A-1)log M. Taking L sufficiently large compared with the displayed
fixed structural constants excludes j=0. Therefore, under the stated
contact/localization hypotheses and small source, this hierarchy forces
its winner to be EXACTLY j=1.

That is a narrowing of the unresolved interface, not a contradiction:
GPC1 is not asserted at j=1. Its small-mark regularity from the absolute
semigroup estimate reaches the critical exponent sigma, so the
positive logarithmic collision need not have the sublinear budget
(GPC2.2) by this argument.

## GPC5. What is and is not established

The proof pays all higher Gamma stages through actual even-row log
collision, the actual original residual, and exact reference convexity.
The comparison preserves the same original data at the same physical
receiving times; it introduces neither an independent endpoint law nor
an averaged source at another physical location.

A complete argument must now pay the actual j=1 contact, or construct
another comparison that excludes it without dropping its young-age
contribution. A finite or continuous hierarchy that merely hides the
first stage does not meet this obligation. Final initial/lateral
contact localization remains a separate required step.
