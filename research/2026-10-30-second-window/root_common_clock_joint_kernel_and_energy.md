# Joint stable bounds and conditional concentration under the common clock

Date: 2026-10-30. Author: `/root`.
Status: exact frozen-kernel calculation and consequences of the same-law
clock theorem SLC; independent audit requested. No spatial density or
Holder estimate is claimed.

Inputs: `root_all_dimensional_gaussian_tilt_clock.md` (GTC, Git blob
`86fa7af3b306a4043b5df81885b1d35ffba045de`) and
`clock_same_law_infinite_activity_lift.md` (SLC, Git blob
`0ac7846692123919dd33a0fde7ac3a9e86608b18`). Write sigma=2s,
alpha=sigma/2. All replicas below are actual original-law replicas under
SLC, rather than a weak limit whose measurable coefficient is unidentified.

## JKE1. The full simultaneous kernel has a stable density in dimension Nd

At a fixed collection of N pre-jump histories, put

    D=Nd, a=lambda^(1/alpha), b=Lambda^(1/alpha), r=lambda/Lambda.

GTC gives `a q<=Q_i(q)<=b q`. Each endpoint density satisfies

    r g_(Q_i(q))(w_i)<=P_(i,q)(w_i)<=r^(-1)g_(Q_i(q))(w_i).

Here g_u denotes the centered Gaussian with covariance u I in the
appropriate dimension. For J=(w_1,...,w_N), multiplying the Gaussian
bounds gives

    r^N(a/b)^(D/2) g_(a q)^(D)(J)
       <=product_i P_(i,q)(w_i)
       <=r^(-N)(b/a)^(D/2) g_(b q)^(D)(J).             (JKE1)

The inequality uses the larger allowed covariance in the lower
normalizing prefactor and the smaller one in the lower exponential;
the opposite choices give the upper bound. It is pointwise, with no
regularity of the rows in state or jump direction.

Let `c_(m,sigma)=pi^(m/2)/(2^alpha Gamma((m+sigma)/2))` be the Gaussian
mixture constant in dimension m. Integrating JKE1 against the ORIGINAL
d-dimensional clock `c_(d,sigma)q^(-1-alpha)dq` gives

    lambda_N |J|^(-D-sigma)<=M(J)<=Lambda_N |J|^(-D-sigma),    (JKE2)

where one explicit valid choice is

    lambda_N=r^N(a/b)^(D/2) [c_(d,sigma)/c_(D,sigma)] lambda,
    Lambda_N=r^(-N)(b/a)^(D/2) [c_(d,sigma)/c_(D,sigma)] Lambda.

Indeed changing variable u=a q produces a factor a^alpha=lambda;
the upper calculation produces b^alpha=Lambda. In addition M is even
under EACH individual block sign reversal, since every endpoint tilt
has that symmetry. Thus the common-clock product is an actual
full-dimensional stable-comparable joint velocity law. It is not the
independent product law, whose joint Levy measure lies on coordinate
subspaces. No absolute continuity between those two JOINT path laws is
asserted or needed.

The displayed contrast grows with N. For inverse-spread estimates one
should therefore use GTC's blockwise bridge covariance constants,
which do not worsen with N, rather than replace them by JKE2's much
weaker joint contrast.

## JKE2. Arbitrary existing marginal laws can share the same clock

SLC's causal kernel proof works with different conditional path kernels
K_i, all conditioned on a clock with the SAME Poisson law Pi:

    Pi(dn) product_i K_i(n,dx_i).                              (JKE3)

The Palm insertion identity is applied separately to each factor. Its
product gives the same simultaneous kernel with the i-th actual
predictable row, and each complete marginal path law is retained.
The copies need not have the same initial distribution or the same
own-history rule. Conditional iid is needed only for the concentration
consequence in the next section.

In particular conditioning an original law on an INITIAL bit is allowed:
the transformed Poisson clock is independent of the initial sigma-field,
so both conditional clock laws are Pi. This supplies actual opposite-bit
couplings as well as same-bit replicas. A terminal or future-dependent
path reweighting is different: it need not preserve Pi and is not
included in this statement. No conditioned row is silently declared
unchanged under such a reweighting.

## JKE3. A conditional-clock velocity energy estimate

Let the replicas be conditionally iid, and let rho_(t,n) be their common
velocity law given the COMPLETE common clock n. Put

    m=d(N-1),
    ell2=(lambda/Lambda)^2 lambda^(1/alpha),
    upp2=(Lambda/lambda)^2 Lambda^(1/alpha).

Choose beta>0 and N such that

    m ell2>=2(beta+2)upp2.                                  (JKE4)

SLC13 gives `E|PV_t|^(-beta)<=C_(N,beta)t^(-beta/sigma)`, where P
subtracts the replica mean. If all V_i lie within radius R of V_1,

    |PV|^2=min_z sum_i |V_i-z|^2
            <=sum_i |V_i-V_1|^2<=(N-1)R^2.

Conditional iid and Markov's inequality therefore imply

    E_Pi integral rho_(t,n)(B(v,R))^(N-1) rho_(t,n)(dv)
       <=C_(N,beta)t^(-beta/sigma) R^beta.                   (JKE5)

The harmless factor (N-1)^(beta/2) has been included in C. The measure
`Pi(dn)rho_(t,n)(dv)` is a probability. Holder's inequality on this
measure, followed by JKE5, gives a two-replica estimate

    E_Pi integral integral 1_(|v-w|<=R)
                      rho_(t,n)(dv)rho_(t,n)(dw)
       <=min(1,C_(N,beta)t^(-beta/[sigma(N-1)])
                                      R^(beta/(N-1))).      (JKE6)

Set kappa=beta/(N-1). Layer cake, splitting at R=t^(1/sigma), now gives
for every `0<gamma<kappa`

    E_Pi integral integral |v-w|^(-gamma)
                      rho_(t,n)(dv)rho_(t,n)(dw)
       <=C_(N,beta,gamma)t^(-gamma/sigma).                   (JKE7)

For example use the identity
`z^(-gamma)=gamma integral_z^infinity R^(-gamma-1)dR`;
JKE6 pays the lower integral because kappa>gamma, and the probability
bound one pays the upper integral. No velocity tail moment is needed.

By taking N sufficiently large, any fixed exponent

    0<gamma<d ell2/(2 upp2)                                 (JKE8)

can be obtained. Constants may depend on the selected N and gamma,
which in turn depend only on the displayed structural parameters and
the desired strict inequality. In particular the conditional velocity
law has finite gamma-energy for almost every clock, at every fixed
positive deterministic time. The stronger no-affine-hyperplane-mass
assertion in SLC7 is a separate consequence of projected replica
estimates; it should not be inferred merely from a small gamma-energy.

## JKE4. Exact limitation

All concentration statements above condition on the clock, not on
physical position. A velocity distribution can have finite fractional
energy, or charge no affine hyperplane, while its conditional law at
each position is a point mass or lies in a position-dependent
hyperplane. JKE7 therefore does not contradict the singular-base
hyperplane theorem and does not bound the spatial self-collision clock.

The gain is nevertheless different from the inherited independent-copy
inverse-moment argument: GTC supplies a POINTWISE superharmonic radial
inverse-spread test for an actual full-dimensional joint kernel. It
avoids the coordinate-jump line obstruction in NMR3 of
`../../normalized_multicopy_rank_20261025.md`. Whether that stronger
generator fact can pay spatial localization of all replicas remains a
mathematical obligation, not a consequence asserted here.
