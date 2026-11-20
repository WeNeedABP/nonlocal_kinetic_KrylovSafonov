# A finite-control union optimum and a value gap for the same actual tests

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **UCO34**.
Status: exact fixed-classical-box, positive-observation-age
variational lemma. It licenses comparisons with arbitrarily fast
but finite controls for the SAME first variations. It does not
remove native source-box, receiving-height, or multiplier costs.

Complete inputs read: GOC34
**e31942b2b0dc01ff1dc2ca2e84f7cd4bf1d92f97**; DCC34
**813ea29d621ab081a8ae44ffb27cabaed1ffaf48**; OHC34
**e38bb658a7c8500fd45cbc5ada16245785c23a00**; and FPO34
**2c3836d0ad624be0b9ef620e2a00d2d6e000b9a0**. GOC's later
provenance/wording revision does not enter the argument below;
the displayed finite-classical occupation/source construction is
the one read in the cited exact version.

## 1. Optimize over a convex union, without asserting attainment

Fix GOC's classical nonnegative full fields F_i=H_i+P, a true
source box D, source horizon T_*, complete source functional C,
and allowance d. Keep one strict feasible original-row reference
with C_ref<=d-m, m>0. Its literal outside-annulus source debt is
included in C_ref. Let the observation reward be supported in an
earlier time interval [0,T], T<T_*, and use one fixed positive
observer age, or a fixed compact interval of positive ages.
Here the observer is specifically the established TDP triangular
stable kernel family, or another declared kernel family satisfying
the compact-shift comparison U4 below. Positivity and a positive
age alone are NOT enough: a Gaussian does not have those uniform
output ratios for arbitrary distinct compact source shifts.

Let K_infinity be the UNION of the actual occupation-control
sets over all finite upper rows U and finite symmetric controlled
annuli. Every member is an honest finite experiment, with the
constant ell baseline outside its finite annulus and true box
killing. The two cohorts may have separate rows.

This union is convex. A convex mixture of two occupation/rate
pairs satisfies the same linear forward equation and bounds with
the larger of their finite upper rows and the union of their
finite annuli. The per-cohort finite-rate realization in GOC/DCC
then realizes that mixed pair. No infinite-rate process has been
introduced merely by using this variational union.

The complete source C is linear on this set. Stopped Dynkin and
F_i>=0 also give a finite lower bound C>=-C_0 at this fixed stage:
the weighted source equals stopped height occupation minus its
initial height term and the bounded original-source occupation.
There is no missing negative source direction at infinity.

Define

    J(mu)=int omega(t) M(K_t mu_0,K_t mu_1)dt,
    J_* =sup {J(mu):(mu,m) in K_infinity, C<=d}.      (U1)

The objective is bounded. Choose an ACTUAL feasible finite pair
(mu_epsilon,m_epsilon) with

    C_epsilon<=d,     J_epsilon>=J_*-epsilon.        (U2)

Existence follows from the definition of supremum. Its finite
upper bound is allowed to depend on epsilon. No optimizer of
the union is asserted.

## 2. A uniform quadratic remainder at the chosen finite stage

The actual feasible flow has a positive live mass lower bound
on [0,T], by the source-controlled exit estimate and a sufficiently
large fixed box. Let a_i=K_t mu_i^epsilon and define its actual
tests

    T_0=(a_1/(a_0+a_1))^2,
    T_1=(a_0/(a_0+a_1))^2,
    f_i=omega K_t^*T_i,
    L_epsilon(mu)=sum_i int f_i dmu_i dt.            (U3)

Euler's identity gives L_epsilon(mu_epsilon)=J_epsilon.
For ANY other finite candidate pair in the same source box,
whether or not source-feasible, compact-shift comparability gives

    a_0+a_1>=c K_ref,
    0<=a_i'<=C K_ref.                              (U4)

The lower bound is needed only for the chosen actual pair. All
constants are finite at the fixed box and positive age; they may
be very large as that age decreases. The other candidate may
have lost an entire cohort.

For M(a,b)=ab/(a+b), its exact Hessian form is

    D^2M(a,b)[u,v]^2=-2(bu-av)^2/(a+b)^3.

Along the population segment of length 0<=lambda<=1/2, U4
bounds the integrated Hessian by one finite constant C_obs,
independently of the competing finite upper row. Thus

    J((1-lambda)mu_epsilon+lambda mu')
       >=J_epsilon+lambda[L_epsilon(mu')-J_epsilon]
                                           -C_obs lambda^2. (U5)

This is a genuine source-box observation estimate, not an
assumed uniform bound for arbitrary unobserved densities.

## 3. Near-optimal nonlinear reward gives a small full linear gap

If C(mu')<=d, the mixture in U5 is feasible. By U1--2,

    L_epsilon(mu')-J_epsilon
                         <=epsilon/lambda+C_obs lambda.

For epsilon small enough take lambda=sqrt(epsilon/C_obs)<=1/2.
Set delta_epsilon=2sqrt(C_obs epsilon). Then

    J_epsilon<=V_epsilon(d):=
       sup_(K_infinity,C<=d) L_epsilon(mu)
                         <=J_epsilon+delta_epsilon.      (U6)

The same actual tests now control comparisons with EVERY finite
upper row and annulus. At each fixed observation experiment,
epsilon can be chosen as small as needed relative to C_obs.
No uniform observation-age Taylor constant is required.

## 4. Exact scalar duality and approximate complementarity

The value function

    V_epsilon(c)=sup_(K_infinity,C<=c) L_epsilon

is nondecreasing and concave on its finite domain. It is bounded
above because 0<=f_i<=||omega||_infinity and total live mass is
at most one. The strict feasible reference places d in the
interior of this domain. A supporting supergradient at d gives
a finite tau_epsilon>=0 with

    L_epsilon(mu)-tau_epsilon C(mu,m)
          <=V_epsilon(d)-tau_epsilon d
                           for EVERY finite candidate pair. (U7)

Equivalently,

    V_epsilon(d)=tau_epsilon d+
          sup_(K_infinity)[L_epsilon-tau_epsilon C].     (U8)

No closedness or attainment of the control union is used. The
finite concave value function and the strict reference margin
are sufficient for this one-dimensional dual formula.

Since the reference has nonnegative linear reward, U7 gives

    0<=tau_epsilon<=
       [J_epsilon+delta_epsilon]/(d-C_ref).            (U9)

For the ACTUAL finite epsilon-optimal pair, U6--8 imply both

    tau_epsilon(d-C_epsilon)<=delta_epsilon,
    0<=sup_(K_infinity)[L_epsilon-tau_epsilon C]
          -[J_epsilon-tau_epsilon C_epsilon]
                                      <=delta_epsilon. (U10)

Thus its complete same-test control value gap is small, and
its source complementarity defect is small. These are properties
of this newly selected finite pair; they are not retrospectively
imposed on a previous fixed-U optimizer.

## 5. Same-test costates permit genuinely faster finite operations

For the fixed f_i and tau_epsilon in U3/U9, take the supremum
of GOC's finite-control values over all finite upper bounds and
annuli, with the SAME true source box and exit values. Denote
the resulting value by v_i^infinity. This is a supremum of honest
finite-control values, not the value of an assumed infinite-rate
Markov process. Its gauge has the exact original running price

    psi_i^infinity=v_i^infinity-tau_epsilon chi F_i,
    f_i+tau_epsilon chi A_i-tau_epsilon F_i.          (U11)

The two unconstrained Lagrangian control classes are a product.
Monotone exhaustion by finite upper bounds and annuli therefore
identifies the supremum in U10 with the sum of these initial
values. At a compact initial law the usual monotone exhaustion
justifies interchanging the supremum and its integral; each
finite value is a measurable mild Bellman value, and uniform
upper/lower bounds follow from the full source gauge.

Consequently the sum of the actual cohorts' value deficits is
at most delta_epsilon. Any alternative finite operation, followed
by any finite declared continuation, is a legitimate comparison
in this SAME value problem. Its upper row may exceed the upper
row of the chosen actual flow. The exact source and true exit
prices of that operation must still be included.

For example FPO's two-tree comparison can now be used without
the logically invalid step of replacing f_i by the different
tests of a newly optimized larger-U flow. The operation must
still fit the fixed native box, or have its actual exit/source
cost paid before any box-expansion limit. This lemma removes
the upper-rate comparison issue, not that geometric obligation.

One may also obtain the usual value-supermartingale comparison
along the actual finite row by first using any sufficiently large
finite-control value and then increasing the exhaustion. This
retains the literal GOC source reward. No native current or
birth estimate from NCB is imported into this separate law.

## 6. Native fine scale and remaining gate

If the native fine classifier gives J_*<=C alpha, choose the
finite near-optimizer so that delta_epsilon=o(alpha), by taking
epsilon sufficiently small AFTER fixing the box and positive
observation age. Then U9 gives tau_epsilon=O(alpha). This is
compatible with the exponentially small fine age used in CHR;
no uniform C_obs bound across alpha is asserted or needed.

The resulting pair is still an actual finite experiment and
retains the original full-height source budget. Its actual tests
have a small value gap against every finite faster operation.
What remains is a quantitative native receiving/anchor comparison
with the full source price, true box exits, and the changing
native fields. Neither tau/alpha->0 nor native communication is
proved by U9. The original Hölder target remains unresolved.
