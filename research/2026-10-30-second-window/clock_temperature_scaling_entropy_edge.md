# Large observation temperature and the retained entropy edge

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: exact calculation. It quantifies ICE's constants and rules out
one proposed free-absorption inference; it does not rule out a new
chronological use of the identities with all edges retained.

## TEE1. The exact fraction integral

Retain ICE's covariance

    S(u)=S_*+theta q(1-u)L_0 L_0^T,
    ell_*=||L_0^T S_*^(-1)L_0||,
    z=q ell_*.

The weight in ICE13 integrates to

    W_theta(z)=integral_0^1
             min(1,q u ell(u))du/u,
    ell(u)=ell_*/[1+theta q(1-u)ell_*].

The exact value is

    W_theta(z)=theta^(-1)log(1+theta z),            0<=z<=1,

    W_theta(z)=theta^(-1)log(1+theta)
                +log[(1+theta)z/(1+theta z)],     z>=1.    (TEE1)

Indeed saturation begins only when
`u>(1+theta z)/[(1+theta)z]`. If z<=1 that threshold is at least one.
Otherwise integrate the rational part up to the threshold and 1/u
after it. In particular

    sup_z W_theta(z)
       =theta^(-1)log(1+theta)+log(1+theta^(-1)).          (TEE2)

The Young inequality in ICE13 has an additional factor C/theta:

    |integral K.grad log r|/(2u)
      <=(theta q/4)F_v
            +[1/(4 theta q u^2)]integral |K|^2/n.

Thus the complete single-bridge error coefficient is
`(C/theta)W_theta(z)`, whose supremum is asymptotic to
`C(log theta+1)/theta^2` as theta tends to infinity. This is a real
gain in this particular error, with no change in its sign accounting.

## TEE2. If the entire future covariance also has scale theta

Suppose `S_*=theta G`, where G>0 is fixed, and set
`ell_G=||L_0^T G^(-1)L_0||`. With y=q ell_G,

    q u ell(u)=theta^(-1) y u/[1+y(1-u)].

Using min(1,a)<=a and the stable clock density `c q^(-1-alpha)dq`,

    integral nu(dq) theta^(-1) W_theta(q ell_G/theta)
      <=c ell_G^alpha theta^(-2)
          integral_0^1 integral_0^infinity
                        y^(-alpha)/[1+(1-u)y] dy du
      =[c pi/(alpha sin(pi alpha))]
                             ell_G^alpha theta^(-2).     (TEE3)

The middle integral follows by y rescaling and the elementary beta
integral. Both endpoint integrals are finite because 0<alpha<1.
Restricting u to [1/4,1/2] and y to [1,2] gives a matching lower bound
of structural order `ell_G^alpha theta^(-2)` for theta>=1. Thus the
theta^(-2) scale is not merely a bound introduced by the fraction
split. A fixed upper clock cutoff can only improve the upper estimate.

TEE3 assumes the ENTIRE covariance scales with theta. It is not an
identity for a fixed terminal velocity variance plus only partly
theta-scaled future noise. In DLG the physical mixed production also
contains its fixed observation variance R^2; rescaling that variance
changes the quantity being estimated and must be tracked.

## TEE3. A sharp constant-row check on the entropy edge

The small error coefficient cannot by itself be treated as a small
coefficient of the terminal entropy. To see the distinction exactly,
take a constant Gaussian current bridge with covariance `a q u I`,
where a>0. Take any two incoming finite populations with a bounded
ratio, and the common future covariance of ICE10. The Gaussian current
identity is

    D_f=-a q u grad_v f,
    D_n-r D_m=-a q u m grad_v r.

Thus ICE12 becomes the exact formula

    H'(u)=((theta-a)q/2) F_v(u).                         (TEE4)

For theta>a, removing future Gaussian noise increases entropy. Its
positive Fisher expenditure obeys

    (theta q/2)integral_0^1 F_v(u)du
       =[theta/(theta-a)] [H(1)-H(0)].                    (TEE5)

The edge coefficient is STRICTLY GREATER THAN ONE and tends to one
from above as theta tends to infinity. It does not become a coefficient
less than one that could absorb the unknown terminal entropy. The
single-bridge error can shrink like theta^(-2) while this terminal edge
retains its full strength. This is already true for an exactly Gaussian
constant row, with no unobserved-history coefficient error.

For theta<a the sign in TEE4 reverses and a genuine entropy decrease
pays the Fisher term. This explains why the usual small-reference-
diffusion condition is materially different from simply choosing a
large smoothing temperature. The present check does not prohibit a
different signed rectangle argument. Such an argument must show its
actual terminal coefficient and cannot infer absorption from TEE2--3
alone. The spatial terminal face remains an explicit obligation.
