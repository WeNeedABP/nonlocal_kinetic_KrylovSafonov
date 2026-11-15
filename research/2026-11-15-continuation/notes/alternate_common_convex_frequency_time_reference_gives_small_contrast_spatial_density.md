# A common convex frequency-time reference gives a spatial L2 column estimate at small contrast

Date: 2026-11-15 UTC.
Authors: /root/independent_route and /root.
Abbreviation: **CFR**, version 1.
Status: complete candidate theorem; fresh independent audit requested.

Provenance: /root/independent_route proposed recording convex cells in the
JOINT frequency-time input, using affine level sets instead of separate
frequency references. /root proposed the scalar log-concavity route,
independently reconstructed its elementary estimates, and independently
checked the conditional-volume and common-output calculation. The authors
jointly checked the resulting small-contrast exponent. This is a joint
derivation, not an independent audit. WPI and HTI retain their earlier
joint provenance.

## 1. Actual-law theorem, and the precise restriction on the row

Use the full-space, globally linear-transport class WPI1:

    X'=V,  0<sigma<2,
    q(t,x,v,w)=a_0+epsilon sum_(j=1)^J 1_(B_j)(w)
          cos[xi_j.x+(zeta_j-t xi_j).v+theta_j].                (CFR1)

The complete stable reference measure nu_sigma has symbol |eta|^sigma.
The finite even sets B_j are pairwise disjoint and their union has finite
intensity. All remaining physical marks keep the baseline a_0. Frequencies,
phases, mark positions and the finite number J are arbitrary. The SAME
original row drives the whole law. This statement is on R_x^d times
unwrapped R_v^d, with the literal global transport; no periodic velocity
or modified transport is substituted.

There exists epsilon_*=epsilon_*(d,sigma,a_0)>0 such that, if
|epsilon|/a_0<=epsilon_*, the spatial marginal of the actual conservative
law started from ANY finite signed phase measure mu_0 of total variation
at most M has a density rho(t,x) on every strip h<t<2h, and

    integral_h^(2h) ||rho(t,.)||_(H^s(R^d))^2 dt <= C_s M^2,
                         0<=s<1/8.                          (CFR2)

Here h>0 is fixed. The constants may depend on d,sigma,a_0,h,s and the
chosen contrast bound, but are independent of J, the full finite mark
intensity, all frequencies and phases, and the initial velocity or
position distribution. In particular, no initial moment is assumed.

For positive initial data, every measurable spacetime set E of finite
Lebesgue measure satisfies the genuine column/occupation upper estimate

    integral_h^(2h) mu_t^X(E_t)dt <= C M |E|^(1/2).             (CFR3)

CFR3 applies to arbitrary measurable sets, not just balls. It does not
give a lower bound, overlap of two colored laws, bounded-data Holder
smoothing, or the unrestricted mathematical target. Small contrast and
the explicit Fourier-template row remain hypotheses. No torus conclusion
is inferred from the continuous-frequency proof below.

A more general quantitative block estimate is proved first. For any
|epsilon|<c<a_0, any 0<beta<1, and any p'>1, put

    theta=beta/p'.

There are structural constants D>=1 and C_beta<infinity such that, when

    (|epsilon|/c)(D C_beta)^(1/p')<1,                          (CFR4)

the actual spatial Fourier transform Phi(t;k) satisfies, for N>=1,

    integral_h^(2h) integral_(N<=|k|<2N) |Phi(t;k)| dk dt
                          <= C M N^[d-(d+1)theta],
    integral_h^(2h) integral_(N<=|k|<2N) |Phi(t;k)|^2 dk dt
                          <= C M^2 N^[d-(d+1)theta].          (CFR5)

For a fixed large contrast the available theta may be small, and CFR5
then does not imply a spatial L2 density. That distinction is retained.

## 2. A scalar affine-image lemma without a symmetry premise

Let Y be either a nonzero constant or a real random variable with a
log-concave density, and set m=E|Y|, assumed finite and positive. There
are numerical constants C,c>0 such that

    P(|Y|<=u m)<=C u,                   0<u<=1,
    P(|Y|>u m)<=C exp(-c u),            u>=1.                 (CFR6)

These estimates do not assume that the law is symmetric or that its
mode or support contains the origin.

Here is an elementary proof. In the density case let M_f=sup f and
let a be a mode of its upper semicontinuous version. Normalize

    g(z)=f(a+z/M_f)/M_f.

Then g is log-concave, has integral one and maximum g(0)=1. It is
nonincreasing on either side of its mode when read away from zero.
Consequently g(2)<=1/2 and g(-2)<=1/2: otherwise the integral on the
corresponding interval of length two exceeds one. Concavity of log g
then gives, with c_0=(log 2)/2,

    g(z)<=2 exp(-c_0 |z|).

This also covers a zero endpoint by the interval support property.
In particular E|Y-a|<=A/M_f for a numerical finite A.

The density cap gives

    E|Y| >= integral_0^[1/(2M_f)] (1-2M_f r)dr
          =1/(4M_f).                                         (CFR7)

Thus |a|<=m+A/M_f<=(1+4A)m, and the exponential tail about a gives
the second estimate in CFR6 after enlarging the constants.

For the first estimate, consider |y|<=m/2. If |a|>=3m/4, the segment
between y and a has length at least m/4, and log-concavity implies
f>=f(y) on that segment. Hence f(y)<=4/m. If |a|<3m/4, the inequality
m<=|a|+A/M_f gives M_f<=4A/m. In either case f(y)<=C/m on
[-m/2,m/2]. Integrating proves CFR6 for u<=1/2; the remaining u use
the trivial probability bound. A nonzero constant satisfies CFR6
directly after increasing the same constants. The identically zero
variable is omitted whenever this lemma is applied.

If Z is uniform on a bounded convex set of positive volume, every
scalar affine function of Z is either constant or has a log-concave
density. For completeness, parallel sections of a convex set satisfy
the Minkowski inclusion between interpolated sections; the
Brunn--Minkowski inequality in the section hyperplane shows that
section volume to the reciprocal section dimension is concave.
It is therefore log-concave, and is exactly the affine marginal
density up to normalization. The one-dimensional ambient case is
uniform on an interval. Half-open boundaries do not affect the law.

A primary reference for this inherited marginal fact, including a
more general statement and proof, is Gardner, The Brunn--Minkowski
Inequality, author preprint dated 25 October 2001, Theorem 11.2,
printed pp. 22--23:
https://faculty.gardner.wwu.edu/gorizia12.pdf .
Only the marginal fact is used; CFR6 and the following partition
estimate are proved here.

## 3. A uniform-entropy convex partition for the affine kinetic radius

Let Omega be any bounded convex set of positive (d+1)-dimensional
volume in variables z=(k,t). It need not be symmetric, thick, or
separated from a particular affine hyperplane. Let eta(z),H(z) be
two vector-valued affine functions. Define

    R(z)=|eta(z)|+|H(z)|^[1/(1+sigma)],
    varrho(z)=max{max_i |eta_i(z)|,
                        [max_i |H_i(z)|]^[1/(1+sigma)]}.

Then

    varrho<=R<=A_(d,sigma) varrho,
    A_(d,sigma)=sqrt(d)+d^[1/(2(1+sigma))].                    (CFR8)

Suppose R is not zero almost everywhere. With expectation under
the uniform law on Omega, set

    R_0=max_i {E|eta_i|, [E|H_i|]^[1/(1+sigma)]}>0.

Choose an affine component that attains this maximum. CFR6 applied
to that component gives, for 0<u<=1,

    P(varrho<=u R_0)<=C u.

If the maximizing component is one of H, it actually gives the
stronger upper bound C u^(1+sigma). The union bound and CFR6 applied
to all nonzero components give

    P(varrho>u R_0)<=C_d exp(-c u),             u>=1.           (CFR9)

Constant components are allowed. In particular neither estimate
requires an origin-centered cell or a centered affine map.

Put r_m=2^m R_0, m in Z, and let

    A_m={ |eta_i|<r_m and |H_i|<r_m^(1+sigma) for every i }.

This is the intersection of 4d affine half-spaces. Partition
Omega intersect (A_(m+1) minus A_m) by the FIRST violated defining
half-space of A_m, using any fixed order of those 4d inequalities.
Each resulting cell C is convex: it is the intersection of Omega,
the outer half-spaces, the previously satisfied inner half-spaces,
and one reversed inner half-space. There are at most 4d cells per
level. Use strict inequalities on the satisfied side and their
complements on the first violated side; this also covers an affine
component that is constant exactly at a threshold. Discard cells
of zero volume.

The cells form a countable partition up to the set R=0. In the
application below H=k+S, so that exceptional set has zero ambient
volume. On every cell at level m,

    r_m<=varrho<2r_m,
    r_m<=R<2A_(d,sigma)r_m.                                   (CFR10)

Write p_C=|C|/|Omega|. For every 0<beta<1 there is a finite
C_beta=C_(d,sigma,beta), uniform over Omega and the affine maps, with

    sum_C p_C^(1-beta)<=C_beta.                               (CFR11)

Indeed, CFR9 gives a geometric bound on the negative-level
probabilities and a supergeometric bound on positive-level
probabilities. Their (1-beta)-powers are summable. Splitting any
one level into at most 4d cells multiplies that sum by at most
(4d)^beta, by concavity. Also C_beta may be chosen to satisfy
C_beta<=exp(C beta) for 0<beta<=1/2: first obtain a uniform bound
at beta=1/2, and interpolate the exponential moment of
-log p_C between orders zero and 1/2. We only need finiteness
when beta is close to one.

All these partitions are measurable in the affine coefficients
and the previously recorded polytope: their defining levels use
integrals of continuous affine absolute values on a bounded
measurably specified set, followed by a countable list of affine
inequalities. Thus they specify legitimate reference kernels.

## 4. The common reference, and its exact posterior geometry

Fix a convex frequency cube Q_N with

    c_d N<=|k|<=C_d N on Q_N,  |Q_N| comparable to N^d.

A bounded number, depending only on d, of such cubes covers the
annulus N<=|k|<2N; the cubes may overlap. Start the external pair
(k,t) uniformly on

    Omega_0=Q_N times [h,2h].

Use the positive word weights, the damping split a_0=c+d_0, and
the exact prefix clocks of WPI4--5. At an incoming backward age a
with recorded phase sums S,Z,

    H(k)=k+S,
    eta(k,t)=a(k+S)+Z-tS.                                     (CFR12)

Both are affine in the JOINT latent input (k,t). The next full
holding/mark kernel K_(k,t) is exactly WPI5. WPI6--7, inherited
from HTI, give

    K_(k,t)<=C_0 Q_[R(k,t)],
    Q_r>=(r/R)^2 Q_R for 0<r<=R,

    Q_R(ds,dw)=(kappa/Z_sigma) exp(-kappa R^sigma s)
                      min(R^2|w|^2,1) ds nu_sigma(dw).        (CFR13)

Each Q_R is a probability on the complete waiting-time/physical-mark
space; no small or large physical marks have been omitted.

Suppose the current alive reference history has (k,t) uniform on
a recorded convex cell Omega. Partition Omega using Section 3.
Record the cell C containing (k,t); on a cell of level m take the
common reference Q_(r_m/2), independently of (k,t) conditional on C.
By CFR10 and CFR13,

    K_(k,t)<=D Q_(r_m/2),    (k,t) in C,
    D=C_0[4A_(d,sigma)]^2.                                  (CFR14)

Sample the independent sign and apply exactly the same physical
mark routing as WPI: a mark in B_j records j and updates S,Z;
a mark outside their union kills the word. Retain the transition
only if the new absolute age b=a+s is less than t. Conditional
on the sampled output and retention, the new input law is uniform
on the recorded convex cell

    Omega_new=C intersect {t>b}.                             (CFR15)

The reference wait/mark law is constant as a function of (k,t)
inside C. The fixed mark label and sign have no latent dependence.
The true-horizon test is precisely one affine half-space. These
facts prove CFR15 directly; the actual clock posterior is not
asserted to be uniform.

This is the reason for keeping fixed outgoing phase centers in
CFR1. Arbitrarily physical-time-dependent centers or a routing
measure depending on physical time t-a need not be output-only
in this backward-age reference. The later PTF/FMR single-frequency
extension is therefore not imported here.

## 5. Negative volume and likelihood moments, without renormalizing survival

Let V_j be the volume of the recorded alive cell after j transitions.
Dead histories contribute zero to all alive-weighted expectations.
For one child C and one fixed sampled reference output, put
q=|C intersect {t>b}|/|C|. The contribution to the conditional
negative-volume expectation is

    (|C|/|Omega|) q (q|C|)^(-beta)
       =|Omega|^(-1)|C|^(1-beta)q^(1-beta)
       <=|Omega|^(-1)|C|^(1-beta).

A zero-volume surviving slice contributes zero, by the limit at
q=0; there is no division by its survival probability. Integrating
the probability reference, applying the mark retention and summing
CFR11 proves

    E_Q[1_alive V_j^(-beta)]
                          <=C_beta^j |Omega_0|^(-beta).       (CFR16)

Augment the true positive clock with the same deterministic cell
labels and same updates. On the JOINT input/history space let
L_j=dP_j/dQ_j, with initial input uniform on Omega_0 under both.
Cell-label probabilities create no extra likelihood: conditional
on the full latent input the label is deterministic under both
laws. The next wait/mark likelihood is at most D by CFR14.
Conditional on the full prior input/history, its retained first
moment is at most one. Therefore for every p>1,

    E_Q L_j^p<=D^[(p-1)j].                                   (CFR17)

This is a bound under the joint reference law, not a product of
information bounds evaluated under varying actual posteriors.
Equations CFR15--17 hold at every depth, even if the actual
posterior is sharply concentrated or the surviving cell is tiny.

## 6. Common long-interval localization over an entire frequency block

Let W_K(t,k) be the positive order-K weight from WPI4, with the
coefficient convention there. Partition the age simplex by the
FIRST free interval of length at least t/(K+1). If that interval
comes after j>=1 interactions, WPI15--16, with the unused damping
d_0=a_0-c, give

    W_K^j(t,k)<=c^(-K) E_(P^(k,t))
         [1_alive after j steps F_(K,j)(k,t)],

    F_(K,j)=exp{-b_K[|k+S_j|^sigma+|Z_j-tS_j|^sigma]},
    b_K>=c_(sigma,h,d_0)(K+1)^[-(1+sigma)].                  (CFR18)

As in WPI, the localization is extracted BEFORE dropping the
simplex-piece condition; every older suffix is then summed with
the exact clock row bound. This leaves the true j-step prefix
probability, including all horizon retention. The j=0 piece keeps
the stronger baseline factor exp(-b_K|k|^sigma).

For ANY fixed history S,Z, and any p'>1,

    integral_(Q_N) integral_h^(2h) F_(K,j)^p' dt dk
                            <=A_K/N,
    A_K<=C(K+1)^[(d+1)(1+sigma)/sigma].                      (CFR19)

To check the history-uniform bound, first suppose |S|>=c_d N/2.
Projecting Z-tS on S bounds its full time integral by
C b_K^(-1/sigma)/|S|. The full translated frequency integral of
exp(-b_K|k+S|^sigma) is C b_K^(-d/sigma). Their product gives
CFR19. If |S|<c_d N/2, then |k+S|>=c_d N/2 throughout Q_N.
Split its exponential into two equal factors, use one for this
lower bound and integrate the other over the full frequency
space. The result is at most
C h b_K^(-d/sigma) exp(-c b_K N^sigma), which is bounded by
C h b_K^[-(d+1)/sigma]/N. Increasing p' only improves these bounds.

Conditional on any alive reference history, the input is uniform
on Omega_j, and that cell is contained in Omega_0. Consequently

    E_Q[F_(K,j)^p' | history]
       <=min{1,A_K/(N V_j)}
       <=(A_K/N)^beta V_j^(-beta).

Together with CFR16,

    E_Q[1_alive F_(K,j)^p']
       <=A_K^beta N^(-beta) C_beta^j |Omega_0|^(-beta).
                                                                    (CFR20)

Let p,p' be conjugate and put theta=beta/p'. Holder's inequality
and CFR17 now give

    E_P[1_alive F_(K,j)]
       <=A_K^theta N^(-theta)
             (D C_beta)^(j/p') |Omega_0|^(-theta).            (CFR21)

Restore the volume of the initial uniform input. Since
|Omega_0| is comparable to h N^d, sum j=1,...,K in CFR18:
    
    integral_h^(2h) integral_(Q_N) W_K(t,k) dk dt
       <=C c^(-K)(K+1)^[1+theta(d+1)(1+sigma)/sigma]
            (D C_beta)^(K/p') N^[d-(d+1)theta].              (CFR22)

The j=0 piece satisfies the same estimate by its exponential
localization. This is a COMMON block budget: k has remained part
of the same latent reference input at every transition. No
separate-frequency likelihood bounds were summed after taking
incompatible suprema.

## 7. Actual all-order summation and an explicit small-contrast choice

The exact finite-row expansion gives

    |Phi(t;k)|<=M sum_(K>=0)|epsilon|^K W_K(t,k).

Pointwise absolute convergence also follows independently from
W_K<=a_0^(-K). Multiply CFR22 by |epsilon|^K and sum. Under CFR4
the geometric factor absorbs the polynomial in K. Cover the
annulus by the fixed number of cubes described above. This proves
the first estimate in CFR5. Positivity and conservativity of the
original row imply |Phi|<=M for signed initial measures by total
variation contraction, which proves the second estimate.

For the stated L2 theorem fix c=a_0/2, and choose

    beta=(2d+1)/(2d+2),
    p'=(4d+2)/(4d+1),
    theta=(4d+1)/(4d+4).

Then beta<1, p'>1, and

    (d+1)theta-d=1/4.

CFR11 supplies a finite C_beta at this beta. Choose the structural
epsilon_* small enough that
(|epsilon|/c)(D C_beta)^(1/p')<=1/2. This also ensures
|epsilon|<c<a_0. We have proved

    integral_h^(2h) integral_(N<=|k|<2N)|Phi(t;k)|^2 dk dt
                                      <=C M^2 N^(-1/4).      (CFR23)

At |k|<=1 use |Phi|<=M. Dyadic summation of (1+|k|^2)^s times
CFR23 is finite whenever 2s<1/4. Plancherel gives a spacetime
L2_t H_x^s function rho. It is the spatial law: test against
products of bounded time functions and Schwartz spatial functions,
use Fourier inversion and Fubini, and identify the finite measure
mu_t^X dt with rho(t,x)dt dx. Thus the spatial marginal has that
density for almost every time, proving CFR2. Cauchy--Schwarz on
E gives CFR3. Neither argument assumes a density in advance.

## 8. What this closes, and what it leaves open

The earlier WPI gap was a reference that depended on one queried
frequency. Recording convex cells in the joint real-frequency/time
input supplies a common budget over a full block. At sufficiently
small contrast it yields an actual arbitrary-set column estimate
uniformly in the finite mark/frequency complexity.

It does not supply colored overlap or the target Holder theorem.
An upper occupation estimate allows two laws to have disjoint
supports. At general fixed contrast CFR4 may force theta below
d/(d+1), so this proof then supplies no positive spatial L2
regularity. The row class is also still an explicit bounded
Fourier-template class. No assertion is made that arbitrary bounded
measurable original rows admit its representation with uniform
complex amplitude reserve.

The continuous-input convex geometry is essential as written.
A discrete-frequency torus analogue, arbitrary physical-time
centers, removal of finite physical activity, or a general-row
approximation is not silently included.

## Exact inherited versions

- WPI v1, alternate_whitney_reference_intervals_give_full_law_spatial_power_nonconcentration.md,
  blob 2973016110a34394105d2222f94bbc72d4601e3b.
- Its fresh independent audit, spatial_audit_whitney_reference_spatial_power_nonconcentration.md,
  blob f12d96b5b8c2bfdd863e2387b691e5891c1d4251.
- HTI v1, alternate_full_affine_holding_transitions_have_bounded_external_time_information.md,
  blob 0b8044d177f4f4d61410c673bde3827a345b3464.
- DWG v1, alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md,
  blob b3c885b1c7139248ccd5c09a50dadd30cf8cbd82.
- Its fresh independent audit, spatial_audit_dense_interaction_word_geometry.md,
  blob 1211acfa50d75c65cca5a4437ee83ab6269b3dd2.
- FIO v1, lag_all_finite_interaction_coefficients_have_uniform_spatial_occupation_bounds.md,
  blob 6331c39242d9ddd3b143cc7366762bc13d6bc410.

Saving note: the executor became unavailable during this run. This
version was written directly through the authorized GitHub connector,
not recovered as old local bytes. Its returned blob is the authoritative
version for the requested new independent audit.
