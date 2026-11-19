# The bounded outer entropy has an original-row collision deficit

Date: 2026-11-19 UTC. Author: `/root`.
Status: auxiliary candidate; independent audit requested. This identifies
an actual-collision inequality for the SAME bounded outer entropy whose
auxiliary spatial Hessian is coercive. It does not give an unsmoothed
spatial trace or close the target.

Inputs read in full:

- `duality_density_weighted_adaptive_deficit.md` (DW), blob
  `57e9e47ff52ad02ae0ad31d81cbf8d525e0978fd`;
- `duality_bounded_density_localization_and_auxiliary_entropy.md`
  (BE), blob `2a6ee3a3b7b6122b53bd7e9b89723665b355f978`, and its
  independent audit, blob `1b08747261e650da5ef65f6cc2dbcc4ad2b67104`;
- `duality_bounded_entropy_physical_transport_fisher.md` (BF), blob
  `a05f02b63c31b004a8515f623612d08cbdb1e325`;
- `root_moving_forecast_density_power_bound.md`, blob
  `cc6ab22c6c96a8f65c7b07a3d7188a8a9ca15f06`.

## 1. Definitions and the exact nonnegative first variation

Use BE's q=2 scalar observation with m epsilon squared=1 and a
Gaussian spatial observation of Y=X+cV with width delta=Lh epsilon,
where |c|<=2h. The scalar Bessel shape is b0=1-sigma/2. Denote its
point perspective by F>0, its conditional perspective density by e,
and the spatial mass density by rho. Then beta=e/(F rho) is in [0,1].
The scalar perspective's first variation u_y(V) has the point deficit

    d_y(V)=F-u_y(V)>=0,
    int d_y(V) nu_y(dV)=F rho(y)(1-beta(y)).          (O1)

The density weight is BE's

    w(r)=(r/(r+kappa))^a, 0<a<1,
    G(r)=r w(r), eta(r)=r w'(r)/w(r) in [0,a].       (O2)

Here a is a DENSITY elasticity, not the scalar q-1, which is one.
Let

    R=int G(rho),
    H=int G(rho)(1+beta)^2,
    E=4R-H=int G(rho)(1-beta)(3+beta).               (O3)

If D_w=int G(rho)(F-e/rho) is BE's ordinary weighted deficit,

    3D_w/F<=E<=4D_w/F,   0<=E<=3R.                 (O4)

The upper bound 3R uses beta in [0,1]. Both R and H are bounded
by fixed multiples of the actual mass. Fix any Borel normal field
while taking the first variation. Put zeta_y=1-beta(y), and define

    Q_y=zeta_y^2+eta(rho)zeta_y(4-zeta_y)>=0,
    C_y=4-2zeta_y=2+2beta(y) in [2,4].              (O5)

Differentiating BOTH rho and its conditional perspective gives

    e_mu(z)=DE(mu)[delta_z]
       =int A_z(y)w(rho(y))[Q_y+C_y d_y(V)/F]dy>=0. (O6)

In particular

    int e_mu dmu=int (1+eta(rho))G(rho)
                                      zeta(4-zeta)
                       <=(1+a)E.                  (O7)

For verification, the first variation of H is BE B20. Subtract it
from 4 times the variation of R, substitute u/F=1-d/F, and collect
terms. The term without eta and d is (1-beta)^2, not a signed
multiple of the ordinary deficit. Every term in (O6) is nonnegative.
The source test is bounded by C_(a,b0) because m epsilon squared=1.

## 2. Collision assertion

For every original predictable even row with lambda<=k<=Lambda,
there exist structural constants nu>0 and B<infinity, and a structural
Gaussian mark radius R0, such that for EVERY L>=2R0,

    Collision_k(E)>=epsilon^(-sigma)[nu R-B E].      (O8)

The collision is the genuine full receiving generator applied to
(O6), with negative paired parts controlled BEFORE k is bounded.
The constants are independent of kappa, the phase prior, m, epsilon,
h, and L>=2R0. They may depend on d,sigma,lambda,Lambda,a.

This is not inferred merely from O4: comparison of function values
does not compare their physical derivatives. The proof follows below.

## 3. Weighted scalar comparison with the bounded output factor C_y

Write A_C, alpha_C, beta_C for DW's A,alpha,beta source tests with
output weight w(rho)C_y, and Qconv for the positive spatial convolution
with weight w(rho)Q_y. Then

    e_mu=Qconv+A_C-(2W/F)alpha_C+(W/F)beta_C.         (O9)

The output coefficients are held fixed during source-state derivatives;
no derivative of beta(y), eta(y), or the selected normal field is taken.
BE B3 gives, for every translation and Gaussian widening P,

    int w(rho)P rho<=R.                             (O10)

Since 2<=C_y<=4, all source-integrated likelihood and widened Hermite
upper bounds in DW W12--W13 remain valid with at most a factor four.
Their Bregman error is the scalar component Bregman identity weighted
by w C_y, bounded by 4D_w. Therefore, with x=E/R and the scalar point
comparison frozen at each sending state, they give

    (2W/F)int |alpha_C(receiver)-alpha_C,point(receiver)|dmu
                              <=C_S R sqrt(x), |wmark|<=S epsilon,
    (2W/F)int |D_v^j(alpha_C-alpha_C,point)(receiver)|dmu
                 <=C R epsilon^(-j)sqrt(x), j=0,1,2,
                                              |wmark|<=epsilon. (O11)

The constants use F comparable to C0 and O4. On the complement of
a bounded Gaussian-mark set, the simple scalar ratio bound and O10
supply a tail cost bounded by a constant times its Gaussian probability
and R. Thus no integrability of a Gaussian likelihood on an unbounded
mark set is being assumed.

Take the same Gaussian mark distribution as DW, enlarging its structural
radius R0 if necessary. The conditional mark covariance given its
spatial output is at least R0^2 epsilon^2 I/2. DW's scalar point-profile
estimate makes the mean point alpha arbitrarily small relative to the
widened spatial mass by enlarging R0. Specifically choose it so that

    (2W/F)int dmu int Gaussian_mark alpha_C,point(receiver)
                                             <=R_wide/4,      (O12)
    R_wide=int w(rho)(G_(c^2 R0^2 epsilon^2)*rho),
    2^(-d/2)R<=R_wide<=R.                           (O13)

Here the upper comparison uses C_y<=4 in O12; the actual positive
A_C contribution is at least 2R_wide because C_y>=2. The normal may
still depend measurably on the output. Choose a finite Gaussian-mark
cutoff S and then x0>0 so that the tail and O11 comparison errors total
at most R_wide/4 for x<=x0. Dropping Qconv and beta_C at receivers,
and using O7 at senders, gives

    int dmu int Gaussian_mark
                      [e_mu(receiver)-e_mu(sender)]
       >=(3/2)R_wide-(1+a)E>=c_d R                 (O14)

after decreasing x0 if necessary. The Gaussian mark is even; the paired
second-difference work is twice the displayed work.

## 4. Full-row adverse parts, including the small core

Nonnegativity O6 immediately gives for every mark

    int (delta_wmark^2 e_mu)_- dmu<=2(1+a)E.         (O15)

This pays the entire exterior tail. The small core cannot use O15
alone because its stable mass is infinite.

For the frozen scalar point comparison, the alpha profile A(s) has
A(s)<=A(0)=F/W. Consequently, exactly as in DW W21 but with the
bounded output coefficient C_y,

    delta_wmark^2[A_C-(2W/F)alpha_C,point]
                                        >=-delta_wmark^2 A_C.

Its integrated adverse curvature is bounded by
C R |wmark|^2/epsilon^2, using the spatial Gaussian Hessian bound,
C_y<=4, and O10 AFTER Gaussian widening. This keeps the real spatial
weight curvature rather than dropping its signed integral.

Both Qconv and beta_C are positive convolutions of source Gaussian
kernels. The full source precision is at most C epsilon^(-2), even
with an arbitrary output normal. Their paired differences therefore
are bounded below by minus C |wmark|^2/epsilon^2 times their sending
values. Those values have the source-integrated bounds

    int Qconv dmu<=C_a D_w/F<=C_a E,
    (W/F)int beta_C dmu
        <=4[(2C0/F-1)R+D_w/F]<=C_(b0)(R+E).         (O16)

The last estimate is DW's exact beta identity and scalar upper ratio
bound, before replacing the bounded output coefficient by four.
The alpha transfer error is paid through the second-derivative version
of O11 at all intermediate receiver points. Altogether,

    int (delta_wmark^2 e_mu)_- dmu
       <=C R[1+x+sqrt(x)] |wmark|^2/epsilon^2,
                                     |wmark|<=epsilon.        (O17)

For any 0<r<=1, integration against the complete stable measure gives

    int dmu int (delta_wmark^2 e_mu)_- nu(dwmark)
       <=C epsilon^(-sigma) R
           [r^(2-sigma)(1+x+sqrt(x))+x r^(-sigma)]. (O18)

Use the stable Gaussian minorant from DW and the original lower bound
lambda on the Gaussian positive work O14. The remaining adverse
paired parts are bounded using Lambda and O18. First choose r small
so its constant term costs less than one quarter of that structural
positive work. Then shrink x0 so the sqrt(x), x, and exterior terms
cost less than another quarter. Thus for x<=x0,

    Collision_k(E)>=nu0 epsilon^(-sigma)R, nu0>0.    (O19)

For all x, rewrite O9 as the sum of the positive convolutions Qconv,
(2W/F)(r0 A_C-alpha_C), (W/F)beta_C, minus
(2C0/F-1)A_C. The same Gaussian lower second-difference comparison,
O10, and the positive-curvature estimate for A_C give the global bound

    Collision_k(E)>=-C epsilon^(-sigma)(R+E).        (O20)

This is an adverse-part bound before the variable row is inserted.
Since E/R<=3, O19 and O20 imply O8 by taking B sufficiently large,
for example B>=C+(C+nu0)/x0 and nu=nu0. No tail or source receiver
has been removed in this argument.

## 5. Same entropy, adaptive chain rule, and honest sources

The maximizing conditional perspective field also minimizes E, since
zeta(4-zeta) is increasing for zeta in [0,1]. For finite families of
fixed Borel fields, use the endpoint-active MINIMUM chain rule from
DW/AEC with the exact first variation O6. Its fixed-scale bounded
source tests, paired-increment bounds, and uniform continuity follow
from the same scalar ratio and Gaussian estimates; the additional
coefficients are bounded continuous functions of rho and beta on
positive-mass fibers. The pointwise envelope over a countable dense
family passes by the same bounded convergence. This proves the actual
lower-chain form of O8 for adaptive E, without differentiating the
normal or assuming convexity of E.

In particular, at current-position observation c=0 the collision of R
is exactly zero. Since H=4R-E, the same actual entropy satisfies

    Collision_k(H)<=epsilon^(-sigma)[-nu R+B(4R-H)]. (O21)

At nonzero c, BE's absolute density-reference bound instead gives

    Collision_k(H)<=epsilon^(-sigma)
             [-(nu-C Lambda L^(-sigma))R+B(4R-H)]    (O22)

for |c|<=2h. Choosing L larger can retain half the negative baseline.
This complements BE's favorable auxiliary spatial Hessian; its sign
is useful only near H=4R. It is not a globally decreasing entropy.

For any actual signed common source S, the exact contributions remain
<e_mu,S> for E and <4DR-e_mu,S> for H. The former is nonnegative
for positive injection, but neither a normalized quotient nor the
entropy itself inherits a source sign for free. Both tests have
structural bounded size at m epsilon squared=1. Honest large-mark
killing can alternatively be paid relatively using the true receiving
Gaussian translation as in the killed-cohort note; O6 and O10 give
C Lambda Rkill^(-sigma)epsilon^(-sigma)R. This is a full-generator
minus TRUE receiving-exit calculation, not future conditioning.

The inequality aligns original collisions, bounded density localization,
and the auxiliary Hessian on one explicit entropy. It does not repair
the zero-auxiliary-age boundary, remove fresh-cohort birth faces, or
supply two-color receiving overlap. Those remain separate obligations.
