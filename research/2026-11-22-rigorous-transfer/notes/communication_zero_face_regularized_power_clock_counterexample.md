# Subtracting the pure-color baseline destroys the small-power clock

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **ZPC35**.
Status: **proved auxiliary current counterexample; independent audit requested**.

For every fixed nontrivial ellipticity contrast and every fixed stable
order, the baseline-subtracted regularized binary power has an adverse
Gaussian-observed full stable current of order its OWN entropy, uniformly
as its power tends to zero. This refutes the proposed O(p) clock for that
functional. The example uses one common smooth scalar source coefficient
and can use two finite, mutually singular colored priors of equal masses.
It is not a native PDE counterexample or a refutation of the Holder target.

## 1. The exact proposed repair and the claim being tested

The proposal was made by `/root` after GCP/DCC/IBC in this run. For a
posterior u in [0,1], a power 0<p<=1/4, and 0<delta<=1, set

    B=delta(1+delta),
    Phi_(delta,p)(u)=[B+u(1-u)]^p-B^p,
    R(P_0,P_1)=(P_0+P_1)Phi_(delta,p)(P_1/(P_0+P_1)).             (Z1)

This function is concave and homogeneous of degree one in its two
positive slots, has zero pure-color faces, and has bounded first
variations at every fixed p,delta. Hence literal removal measures can
be tested at fixed delta. The tempting extra claim is a GFC/DFG-type
lower current bound

    J_full >=-C p kappa^sigma E,
    E=int R,       kappa=||Gamma^(-1/2)L||,           (Z2)

with C independent of p, for a common actual Gaussian observation and
bounded even original rows. A retained positive Fisher term would be
an even stronger assertion.

The ancestry is GFC28
`../../2026-11-17-evening-continuation/notes/product_gaussian_finite_mark_binary_power_current.md`,
**2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd**, and DFG28,
`../../2026-11-17-evening-continuation/notes/root_defective_gaussian_fisher_bridge_and_kinetic_clock.md`,
**6c45f5ef67f64b5b5614a29d4c998a536cff4dde**. Those theorems retain the
positive regularization baseline. IBC35,
`communication_independent_base_three_slot_gaussian_clock.md`,
**31418d02df319ece6ac9cfbb29cd2e6f5697a258**, audited at
**7f277de28fcf5e9bfcdd634a94c2cdc1057502e6**, does not subtract it either.
The present note tests exactly the baseline subtraction, not the validity
of those retained-baseline theorems.

We will prove the following stronger negation. Fix any

    0<lambda<Lambda,       0<sigma<2.

There is c_*>0 depending only on this tuple such that, for every
0<p<=1/4 and 0<delta<=1, one can choose finite mutually singular priors,
one common smooth source row in [lambda,Lambda], and the unit Gaussian
observation for which

    J_full<=-c_* E<0.                                (Z3)

Thus any constant multiplying pE in Z2 must grow at least like c_*/p.
The example is first computed per period and then realized by finite
atomic priors on the real line.

## 2. Periodic observed fields and admissible source arrays

Work first with period 2pi and the Gaussian of variance one. Let

    lambda0=(lambda+Lambda)/2,
    eta=min(1/8,(Lambda-lambda)/(20lambda0))>0,
    A=eta exp(-1/2),       epsilon=B/100.             (Z4)

Consider periodic source measures having densities

    mu_0(v)=1,
    mu_1(v)=epsilon[1+eta cos v].                    (Z5)

Temporarily attach to their sources the scalar row values

    q_0(v)=lambda0,
    q_1(v)=lambda0[1-2eta cos v]/[1+eta cos v].       (Z6)

Both lie in [lambda,Lambda]. Indeed
`|q_1-lambda0|<=3lambda0 eta/(1-eta)<(Lambda-lambda)/2`.
Section 4 realizes these two arrays with a SINGLE common smooth row on
disjoint atomic sources; no color-dependent coefficient is left in the
counterexample.

Convolution with the actual unit Gaussian gives exactly

    P_0=1,       P_1=epsilon[1+A cos v],
    N_0=(q_0 mu_0)*g=lambda0,
    N_1=(q_1 mu_1)*g=lambda0 epsilon[1-2A cos v].     (Z7)

For the full stable generator

    L f=(1/2)int delta_w^2 f |w|^(-1-sigma)dw,
    c_sigma=int(1-cos w)|w|^(-1-sigma)dw in (0,infinity),

one has L cos v=-c_sigma cos v. Therefore the exact PHYSICAL derivatives
of these observed source arrays are

    dot P_0=L N_0=0,
    dot P_1=L N_1=2lambda0 c_sigma epsilon A cos v.  (Z8)

No finite-mark approximation is used in Z8: it is the complete small
and large stable current. The original coefficient is never differentiated.

## 3. Exact negative current and a uniform lower ratio

When P_0=1 define

    H_p(z)=(1+z)Phi_(delta,p)(z/(1+z)).

Writing u=z/(1+z), differentiation gives

    H_p''(z)=Phi_(delta,p)''(u)/(1+z)^3,
    Phi_(delta,p)''(u)
      =p[B+u(1-u)]^(p-2)
          [(p-1)(1-2u)^2-2(B+u(1-u))]<0.            (Z9)

The entropy and its exact observed full current per period are

    E_per=int_0^(2pi) H_p(P_1(v))dv,
    J_per=int_0^(2pi) H_p'(P_1(v)) dot P_1(v)dv.

Integrating `cos v=(sin v)'` once, with periodic boundary terms zero,
gives the exact identity

    J_per=2lambda0 c_sigma epsilon^2 A^2
                     int_0^(2pi) H_p''(P_1(v))sin^2 v dv<0.       (Z10)

Here z=P_1(v)<=B(1+A)/100<=9B/800 and, because B<=2,
z<1/40. Thus u<1/40 and

    B+u(1-u)<(41/40)B.

For 0<p<=1/4, Z9 consequently implies the deliberately coarse uniform
estimate

    -H_p''(z)>= (1/2)p B^(p-2).                    (Z11)

To check its numerical constant, retain only
`(1-p)(1-2u)^2>= (3/4)(19/20)^2` in Z9, then multiply by the lower
factors `(41/40)^(-2)` and `(41/40)^(-3)`. Their product exceeds 1/2.

Concavity of the scalar power at B also gives

    H_p(z)
       <=(1+z)p B^(p-1)u(1-u)
       =p B^(p-1) z/(1+z)
       <=p B^(p-1)z.

Using epsilon=B/100 and the mean of the cosine,

    E_per<=2pi p B^p/100,
    J_per<=-lambda0 c_sigma pi p B^p A^2/10000.     (Z12)

In particular

    J_per/E_per<=-c_per,
    c_per=lambda0 c_sigma eta^2/(200 exp(1))>0.     (Z13)

This constant is independent of BOTH p and delta. The rare posterior
is in the linear regime u<=delta/40 throughout the period. The entropy
itself is of order p B^p, so subtracting the baseline has removed the
factor that would otherwise pay the current with an O(p) relative cost.

## 4. One common smooth row on disjoint atomic sources

The separate densities in Z5--Z6 are only a convenient exact limiting
calculation. Fix an integer n and use the two interlaced periodic grids

    x_k=2pi k/n,
    y_k=x_k+pi/n,       k=0,...,n-1.

Replace the period densities by the mutually singular atomic measures

    mu_0^n=(2pi/n)sum_k delta_(x_k),
    mu_1^n=(2pi epsilon/n)sum_k[1+eta cos y_k]delta_(y_k),          (Z14)

with periodic repetitions. Choose ONE smooth 2pi-periodic scalar
function a_n(v) in [lambda,Lambda] satisfying

    a_n(x_k)=lambda0,
    a_n(y_k)=lambda0[1-2eta cos y_k]/[1+eta cos y_k].              (Z15)

For example, start with lambda0 and add disjoint smooth bumps centered
at the y_k, whose supports avoid all x_k and whose amplitudes equal
the displayed differences. All prescribed values lie strictly inside
the fixed ellipticity interval, so this construction preserves it.
Define the full common row

    q_n(v,w)=a_n(v)       for EVERY w!=0.             (Z16)

It is smooth in the source, even in the increment, and satisfies the
original ellipticity bounds on all small and large marks. At the atomic
sources, its exact arrays are precisely the Riemann-sum versions of
Z5--Z6. After Gaussian observation, both priors and both coefficient
arrays converge in every periodic C^m norm to Z7 as n increases. The
same is true after applying the full stable generator, by a bounded
second-derivative/sup-norm majorant for its two mark ranges.

At fixed p,delta the Gaussian-observed P_0 has a positive periodic
lower bound for all sufficiently large n. The entropy and its complete
current per period therefore converge to E_per,J_per. Choose n large
enough to retain, for example, the strict ratio

    J_per^n<=-(3c_per/4)E_per^n.                    (Z17)

The row q_n is common to both colors; their source supports are disjoint.
No distinction between a retained latent row and a physical source row
is needed in this realization.

## 5. Finite measures on the real line

Fix that n. Retain the atomic grids in the periods indexed by
-N,...,N and divide both measures by 2pi(2N+1). Denote the resulting
finite priors by mu_(i,n,N). Their masses are 1 and epsilon, respectively,
and they are mutually singular. Keep the SAME globally periodic row
q_n(v,w)=a_n(v). Use the ordinary Gaussian convolution on the real line.

The finite-measure entropy and full stable current converge as N grows
to the corresponding per-period values divided by 2pi:

    E_(n,N)->E_per^n/(2pi),
    J_(n,N)->J_per^n/(2pi).                          (Z18)

Here are the relevant domination details. The homogeneous function R
has bounded first variations at each fixed p,delta, because Phi and
Phi' are bounded on [0,1]. Thus its observed duals are uniformly bounded,
independently of n,N. Their Gaussian backprojections have uniformly
bounded second derivatives, giving a full paired mark bound

    C_(p,delta) min(|w|^2,1).

This bound is integrable against the FULL stable measure and independent
of N. At any fixed mark and a source whose period index has distance
going to infinity from the two truncation edges, the Gaussian densities,
their source arrays and the backprojected duals converge to their
periodic counterparts. The fraction of sources within any fixed number
of edge periods tends to zero. First applying this observation on a
fixed finite mark annulus and then using the common integrable mark
majorant proves the current limit in Z18. For entropy, use its bounded
first variations, homogeneity, and the Gaussian tail outside the retained
periods to obtain the same interior/edge decomposition.

Taking N sufficiently large yields genuine finite priors satisfying

    J_(n,N)<=-(c_per/2)E_(n,N)<0.                   (Z19)

These are actual source laws for a legitimate common process. For
example a scalar smooth positive row a_n(v)L is realized by the usual
strict time change of a symmetric stable process: if S has generator L,
set A_s=int_0^s a_n(S_r)^(-1)dr, invert A, and use V_t=S_(A^(-1)(t)).
The clock is bounded above and below by fixed linear functions. Adding
X_t=X_0+int_0^t V_s ds gives the corresponding ordinary kinetic law.
The current above is its actual instantaneous weak forward current at
the chosen finite priors, not a formal unsupported coefficient array.

If equal colored masses are desired, add mass 1-epsilon of color 1 at
a point translated arbitrarily far from the finite construction. Keep
the same common row. A pure isolated-color cluster has zero R and zero
current. Gaussian separation, bounded first variations, and the same
integrable full-mark majorant show that its interaction with the finite
main cluster tends to zero as the translation grows. Consequently the
strict negative ratio persists, with for example c_*=c_per/4, for two
mutually singular priors of mass one each.

## 6. Scaling and the kinetic Gaussian observation

The unit-Gaussian construction has kappa=1. Scaling the velocity period,
all source atoms and the Gaussian width by r gives the full current
factor r^(-sigma), while the homogeneous entropy is unchanged. Thus

    J_full<=-c_* kappa^sigma E                      (Z20)

for the corresponding arbitrary positive observation scale.

This is also a valid test inside a positive-definite full kinetic
Gaussian covariance. At a fixed calendar time place the priors on the
line `z=z_0+L_t v` in free kinetic coordinates, where L_t=(-t,1)^T.
After whitening by Gamma^(-1/2), all prior variation is along the one
direction Gamma^(-1/2)L_t; the perpendicular Gaussian factor is common
to both colors and integrates to one. The entropy and current reduce
exactly to the one-dimensional calculation at width
`r=||Gamma^(-1/2)L_t||^(-1)`. These sources have a common physical
position and different velocities. The original row can be taken to
depend only on the physical velocity, as above.

Moreover a decreasing actual backward Gaussian covariance contributes
the usual NONPOSITIVE Fisher term for this concave entropy. It cannot
repair the negative physical current in Z20. The proposed uniform
small-power Gaussian clock is therefore not restored by adding that
copy derivative.

## 7. Exact conclusion and remaining scope

For any fixed nonzero contrast, Z20 contradicts Z2 whenever p<c_*/C.
This remains so for every fixed delta in (0,1], and c_* can be chosen
independent of delta. A retained Fisher reserve would only strengthen
the contradicted lower bound.

The actual mechanism is rare-label linearity. In the regime
`u<<delta`, subtracting the baseline makes the entropy approximately
linear in the rare colored density. A small source-dependent coefficient
oscillation can increase that density's observed variance and decrease
the entropy at a fixed relative rate. For the un-subtracted expression,
the baseline B^p remains in E and the same negative current is only O(p)
relative to that larger quantity, exactly as the established GFC theorem
allows.

This counterexample rules out the proposed baseline-subtracted
small-power CURRENT lemma for arbitrary observed source laws. It does
not assert that these priors and coefficient arrays arise from a native
complementary height pair with its complete global source. A native-only
restriction could still exclude this configuration, but that would be
an additional load-bearing argument. No target counterexample is claimed.
