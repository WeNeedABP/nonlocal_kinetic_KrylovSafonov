# Weighted projected integrability away from conditional velocity degeneracy

Date: 2026-10-27. Author: `/root/actual_evolution`.
Status: complete auxiliary candidate using the sourced compensated-integrability
theorem stated below; independent reconstruction requested. The conditional
nondegeneracy premise needed for unweighted uniform integrability is NOT proved.

Input: `projected_singular_velocity_hyperplane_20261027a.md`, frozen
`cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07` (PSH). Its entire actual Ito/current
construction is used, with the same stopping and finite-reset conventions.

## PWI1. Quantitative statement

Let mu be the physical-time-retaining projected occupation of any actual
law in PSH1, with arbitrary stop tau<=T. Put m=d+1, w(v)=exp(-|v|^2),
a(v)=(1,v), and disintegrate its phase occupation as mu(dt,dx)pi_(t,x)(dv).
Define

    A(t,x)=integral w(v) a(v) tensor a(v) pi_(t,x)(dv),
    M=A mu.

Write mu=rho(t,x)dt dx+mu_s. Let

    D=||Div M||_(finite vector measures on R^(1+d)).

PSH2 proves that M is a finite positive symmetric matrix measure and D is
finite, with

    D<=C_(d,sigma)[1+Lambda T]                                  (PWI1.1)

for the original even stable upper bound. A finite receiving reset of rate
at most q changes this to `D<=C[1+(Lambda+q)T]`. The true stopped endpoint
is included in D. No unweighted velocity moment or phase density is needed.

Then

    integral_(R^(1+d)) rho(t,x)^(1+1/d)
                               [det A(t,x)]^(1/d) dt dx
       <=C_d D^(1+1/d).                                      (PWI1.2)

Moreover `det A=0` at mu_s-almost every point, consistently with PSH.
For every kappa>0 let G_kappa={det A>=kappa}. For every Borel spacetime
set E of finite Lebesgue measure,

    mu(E intersect G_kappa)
       <=C_d D kappa^(-1/(d+1)) |E|^(1/(d+1)).                 (PWI1.3)

This is a structural L^(1+1/d) estimate weighted by the determinant of
the conditional velocity moment matrix. It is not an unweighted density
estimate on all of mu.

## PWI2. Verified external compensated-integrability theorem

External input: Denis Serre, *Compensated integrability. Applications to
the Vlasov--Poisson equation and other models in mathematical physics*,
[arXiv:1803.02641v3](https://arxiv.org/pdf/1803.02641), Theorem 2.2 and the
measure-valued extension immediately following it, printed page 6; the
definition of the determinant measure is on printed page 5. The author
read these exact statements and the surrounding proof. They imply the
following form: if S is a finite positive symmetric m by m matrix measure
on R^m and Div S is finite, the determinant measure (det S)^(1/m) has an
L^(m/(m-1)) density, with its norm bounded by C_m||Div S||.

Here is the whole-space reduction from that bounded-domain statement.
Choose smooth cutoffs phi_R, equal to one on B_R, supported in B_(2R),
with 0<=phi_R<=1 and |grad phi_R|<=C/R. Apply the bounded-domain theorem
to phi_R S in a larger ball, where its normal trace is zero. Its divergence
has total variation at most

    ||Div S||+C R^(-1)||S||.

The determinant density of phi_R S is phi_R times that of S; restriction
to B_R therefore gives the whole-space estimate by Fatou as R tends to
infinity. This also proves the local absolute-continuity assertion for
the determinant measure. The quoted result is an external theorem, not
reproved by a formal determinant manipulation here.

## PWI3. Apply the theorem to the actual weighted moment matrix

By PSH2, all entries of M and its row divergence are finite measures on
the entire spacetime after extension by zero outside the stopped time
interval. The endpoint terms in its divergence are already included,
so no additional boundary regularity is assumed. The positive symmetry
is immediate from the integral of w(v)a(v) tensor a(v).

The determinant measure is independent of the chosen dominating positive
measure. Using mu as that measure gives exactly

    Delta:=(det M)^(1/m)=(det A)^(1/m) mu.                       (PWI3.1)

For example this agrees with Serre's trace convention by substituting
`M=(A/Tr A)(Tr A mu)`; strict positivity of A_00 makes Tr A positive
mu-almost everywhere. The external theorem implies

    Delta=g(t,x)dt dx,
    ||g||_(L^(m/(m-1)))<=C_m D.                               (PWI3.2)

Comparison of the Lebesgue decompositions in (PWI3.1) gives

    (det A)^(1/m) mu_s=0,
    g=(det A)^(1/m) rho almost everywhere.                     (PWI3.3)

Raising the latter identity to the power m/(m-1) proves (PWI1.2), since
m-1=d. The singular determinant conclusion follows at the same time.

On G_kappa, the singular part vanishes and

    integral_(G_kappa) rho^(m/(m-1))
       <=kappa^(-1/(m-1)) C_m D^(m/(m-1)).                    (PWI3.4)

Holder's inequality on E intersect G_kappa gives (PWI1.3): the exponent
of kappa becomes -1/m and that of |E| becomes 1/m. In particular the
power and normalization do not confuse a velocity dimension d with the
spacetime dimension m=d+1.

## PWI4. The determinant is weighted conditional velocity covariance

At a fixed base point set

    z_0=integral w(v)pi(dv)>0,
    pi_w(dv)=w(v)pi(dv)/z_0,
    b=integral v pi_w(dv),
    Sigma=integral (v-b) tensor (v-b) pi_w(dv).

All moments are finite because of the Gaussian weight. Direct block
factorization gives

    A=z_0 [[1,b^T],[b,Sigma+b tensor b]],
    det A=z_0^(d+1) det Sigma.                               (PWI4.1)

Thus (PWI1.2) is equivalently

    integral (rho z_0)^((d+1)/d) (det Sigma)^(1/d)
                                            <=C_d D^((d+1)/d). (PWI4.2)

It pays concentration wherever the conditional velocity covariance has
full rank and the Gaussian-weighted mass is not too small. Degeneracy of
Sigma is exactly the affine-hyperplane support identified in PSH; the
strictly positive weight does not change which affine hyperplanes support
the conditional law.

For d=1 this becomes an explicit same-spacetime velocity-pair functional.
Writing the conditional moment entries of the absolutely continuous part
of M as a_0,a_1,a_2, one has

    integral (a_0 a_2-a_1^2) dt dx<=C D^2,

and, fibrewise,

    a_0 a_2-a_1^2
       =(rho^2/2) integral integral
          exp(-v^2-u^2)(v-u)^2 pi(dv)pi(du).                  (PWI4.3)

If a full phase density exists, rho pi(dv) may be written as that density
times dv. This extra density is not assumed in (PWI4.3); the disintegrated
formula remains meaningful on the absolutely continuous projected part.

## PWI4a. Actual velocity moments already pay degeneration of the Gaussian mass

The following refinement was supplied and independently checked by
`/root/fresh_noise`. Suppose the occupation has a finite beta moment

    M_beta=integral |v|^beta rho(dt,dx,dv)<infinity.

For 0<epsilon<1 choose R^2=(1/2)log(1/epsilon). At a base point where
z_0<epsilon,

    pi{|V|<=R}<=exp(R^2)z_0<sqrt(epsilon).

Thus at least 1-sqrt(epsilon) of that conditional velocity law lies beyond
R. Integrating its beta moment gives the exact bound

    mu{z_0<epsilon}
       <=M_beta / [(1-sqrt(epsilon))
                         ((1/2)log(1/epsilon))^(beta/2)].       (PWI4a.1)

In particular this tends to zero uniformly for a family with a uniform
occupation beta moment. The stable upper-bound maximal estimate supplies
such moments for beta<min(1,sigma) from uniformly bounded initial beta
moments on a fixed horizon. Therefore the Gaussian weighting itself is
not an additional uncontrolled concentration mechanism in that family.
The remaining determinant degeneration concerns the conditional covariance.

For the stopped CSO geometry, the simplification is stronger: |V|<=V_*
throughout pre-exit occupation. Let C_v(t,x) be the ordinary unweighted
conditional covariance of V. All its entries are finite, and the positive
matrix inequality

    A(t,x)>=exp(-V_*^2)
                     integral (1,v) tensor (1,v) pi_(t,x)(dv)

implies

    det A(t,x)>=exp(-(d+1)V_*^2) det C_v(t,x).                  (PWI4a.2)

Here the determinant of the unweighted block moment matrix is exactly
det C_v because pi has mass one. Determinant monotonicity for positive
matrices proves the inequality, including singular matrices by continuity.
Consequently (PWI1.2)--(PWI1.3) hold with det C_v in place of det A,
after a fixed change of constants depending on V_*. In the canonical
bounded-velocity problem, the extra unproved premise can therefore be
stated directly as a tail bound for the ordinary conditional covariance
determinant, with no Gaussian-mass condition.

One may avoid the exponential comparison constant if desired: repeat PSH2
with a smooth velocity cutoff equal to one on B_(V_*) and zero outside
B_(2V_*+2). Its actual pre-exit moment matrix is the unweighted block
matrix above, while its smooth bounded test functions still have bounded
generators and bounded true endpoint values. The same Serre theorem gives
the unweighted-covariance conclusion directly, with constants determined
by that fixed cutoff. No modified process is used.

## PWI5. A precise sufficient criterion for uniform projected integrability

Consider a family of actual laws with D uniformly bounded. Their initial
laws, coefficients, and conditional matrices A_n may vary. Suppose the
following additional quantitative conditional nondegeneracy holds on the
observation region under study:

    omega(kappa):=sup_n mu_n{det A_n<kappa} ->0
                                      as kappa decreases to zero.          (PWI5.1)

Then for every Borel E in that region,

    sup_n mu_n(E)
       <=omega(kappa)+C kappa^(-1/(d+1)) |E|^(1/(d+1)).         (PWI5.2)

First choose kappa using (PWI5.1), then choose |E| small. This proves uniform
integrability of the projected occupations, including absence of singular
mass. If omega(kappa)<=C kappa^delta for some delta>0, optimizing gives
the power modulus

    sup_n mu_n(E)<=C |E|^(delta/((d+1)delta+1)).                (PWI5.3)

The determinant tail premise (PWI5.1) is not obtained from the target's
ellipticity assumptions here. In particular an unconditional velocity-slab
estimate does not control conditional concentration around a normal or
center depending on the same sampled (t,x). This is a concrete new target
for an actual-law estimate, not a hypothesis to silently assume.

## PWI6. Relation to the unresolved research target

The argument uses only the actual bounded-test generator and a positive
matrix of conditional moments. It leaves all small jumps in the original
law and retains every true stopped boundary. It is compatible with the
saved failures of velocity/full-phase receiving uniform integrability,
since those failures need not make the conditional velocity determinant
nondegenerate where projected mass concentrates.

PWI5 would supply the projected-uniform-integrability premise needed by
the saved conditional Holder bridge when established uniformly for its
actual laws. Neither PWI nor PSH proves that premise, and projected
absolute continuity for a single law alone would not yield same-clock
overlap of two branches. The strongest new unconditional statement is the
weighted determinant bound (PWI1.2), together with its nondegenerate-region
estimate (PWI1.3). The remaining estimate concerns arbitrary moving
conditional velocity hyperplanes.
