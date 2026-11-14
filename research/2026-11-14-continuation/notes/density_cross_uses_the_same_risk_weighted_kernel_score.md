# The density cross uses the same risk-weighted kernel score

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **DSF**, version 2.
Status: positive complete-channel inequality. Neither arbitrary-contrast
absorption nor the full marked amplitude aggregation is claimed.

This is an addendum to RQB. Its density cross can be factored through
a kernel Hellinger score with the ACTUAL bit-loss weight. A square of
the scalar conditional variance is essential: discarding that square
would incorrectly produce a product of posterior averages.

## 1. Exact one-channel assumptions

Keep RQB's symmetric translation channel L, full even jump measure,
and moment densities p,n=pu,v=p E[q|O],w=p E[Iq|O]. Put

    m=w-u v,   rho=u(1-u),   lambda<=q<=Lambda,
    D_u=int v Gamma_L u,
    H=int (m/p)Gamma_L(p,u).                         (DSF1)

Here rho is the scalar conditional bit variance, not the velocity
ground used elsewhere in the repository. The underlying bit may be
arbitrarily correlated with every other latent variable. Conditional
on the output,

    m/p=u(1-u)(E[q|I=1,O]-E[q|I=0,O]),
    |m/p|<=(Lambda-lambda)rho.                        (DSF2)

The endpoint cases u=0,1 are read by continuity, giving m=0.

## 2. Density-score factorization with the square of rho

Factor each complete density increment as

    p(y+r)-p(y)
       =[sqrt(p(y+r))-sqrt(p(y))]
        [sqrt(p(y+r))+sqrt(p(y))].                  (DSF3)

By Cauchy--Schwarz, symmetry of the output translation measure, and
v>=lambda p,

    |H|
      <=2(Lambda-lambda)/sqrt(lambda)
        [D_u int rho(y)^2 Gamma_L sqrt(p)(y)dy]^(1/2).

Consequently, for every eta>0,

    |H|<=eta D_u
       +(Lambda-lambda)^2/(eta lambda)
                           int rho^2 Gamma_L sqrt(p). (DSF4)

The harmless numerical factor may equivalently be absorbed in eta.
To verify the displayed choice, the second squared factor in DSF3
satisfies

    int int [sqrt(p(y+r))+sqrt(p(y))]^2
                      [u(y+r)-u(y)]^2nu(dr)dy
       <=4 int p Gamma_Lu<=4D_u/lambda.

No receiving coefficient is changed and no mark is deleted. For a
finite channel all terms are finite under RQB's hypotheses. For an
infinite channel, first use symmetric cutoffs and then require the
displayed finite nonnegative forms; the absolute cross then converges
by the same factorization.

## 3. Hellinger contraction preserves the actual bit-loss weight

Suppose the SAME density is represented by positive likelihoods

    p(y)=int K_z(y)mu(dz),

where the latent variable z includes I. The kernels need not be
translates of one kernel for the next elementary inequality; the
channel L still shifts the output y in the same way for all of them.
The reverse triangle inequality in L2(mu) gives, for every mark r,

    [sqrt(p(y+r))-sqrt(p(y))]^2
       <=int [sqrt(K_z(y+r))-sqrt(K_z(y))]^2mu(dz).   (DSF5)

After integration over the FULL nonnegative mark measure,

    Gamma_L sqrt(p)(y)<=int Gamma_L sqrt(K_z)(y)mu(dz).

For BOTH possible labels, rho(y)^2<=|I-u(y)|^2. Therefore

    int rho^2 Gamma_L sqrt(p)
      <=int mu(dz)int K_z(y)|I-u(y)|^2
                         [Gamma_L sqrt(K_z)(y)/K_z(y)]dy.
                                                               (DSF6)

This is the original likelihood-weighted bit loss, with its original
correlation with the kernel score. It is NOT the product
p rho E[Gamma sqrt(K)/K|y]. Using rho rather than rho^2 before
DSF6 would not justify the displayed pointwise domination.

Combining DSF4 and DSF6 gives

    |H|<=eta D_u
       +C_(lambda,Lambda,eta)
          E_N[|I-u|^2 Gamma_L sqrt(K_z)/K_z].         (DSF7)

The estimate is valid for arbitrary correlations and complete tails
whenever its nonnegative forms are finite. It uses no conditional
density of the latent phase law.

## 4. A strict conditional coefficient contraction

There is a sharper scalar coefficient fact which may be useful in a
future endpoint-matched argument. At each output put

    b=E[q|O], s=E[q(I-u)^2|O], c=Cov(I,q|O),
    theta=(Lambda-lambda)/(Lambda+lambda)<1.

Then

    c^2<=theta^2 b s.                                (DSF8)

To prove it, write q_i=E[q|I=i,O], rho=u(1-u). Direct expansion gives

    c^2/(b s)
       =rho(q_1-q_0)^2/[q_0q_1+rho(q_1-q_0)^2]
       <=(q_1-q_0)^2/(q_1+q_0)^2<=theta^2.

The zero-variance endpoints follow by continuity. This contraction
is uniform over arbitrary latent correlations and is strictly below
one at every fixed ellipticity ratio. It is potentially better than
discarding the q dependence through the coefficient in DSF4.

It is not inserted into DSF7 without checking endpoints. In a full
jump cross term the density and field increments involve both y and
y+r, whereas b and s in DSF8 are at one output. An attempted weighted
Cauchy estimate can introduce b(y)p(y+r); translating that term changes
b to its other endpoint. The scalar inequality alone does not pay
that receiving coefficient or its correlation with the kernel score.

## 5. What this pays in RQB and what it does not

RQB's complete current becomes

    C_q<=-(1/2)partial_a J_q-(1/2-eta)D_u
       +C_(lambda,Lambda,eta)
          E_N[|I-u|^2 Gamma_L sqrt(K_z)/K_z].         (DSF9)

This reduces the density cross to the SAME kernel-score risk. If an
application has independently proved a pointwise comparison of this
exact score with an available favorable potential, that comparison
may be inserted. RHP is an example of such a pointwise square-root
reference estimate for its own fixed-output physical channel.

The word EXACT matters here. An output translation in DSF shifts
every factor of K_z(y). IRA's terminal k, output Jacobian, and the
physical fixed-W K-shift must be aligned before identifying its score
with RHP's Gamma_g sqrt(K)/K. A terminal factor is not silently held
fixed under an output translation that actually moves it. Thus DSF
does not by itself make RQB an IRA identity.

Even when the channels do match, C_(lambda,Lambda,eta) is a structural
contrast constant. One cannot assume that both its potential term and
eta D_u fit the available negative forms for arbitrary ellipticity
contrast. A separate signed absorption or coefficient-sensitive
argument would be needed if those constants are too large.

Finally the infinite family q_r still has RQB's marked-amplitude
diagonal: each coefficient's own channel derivative is not the
derivative of one common stable-amplitude potential. DSF resolves
neither that aggregation nor the actual terminal-ground reaction.

Exact dependency: RQB `cca0809e068ad19cc8c37c98636bd783d3a1f98a`.
Contextual comparison: RHP `c20cfd466465cf2bb12bb6f939a0df2a41602ab0`.
The factorization and likelihood inequality are proved in full above.

Provenance: the factorization was derived here from RQB's exact density
cross. The squared conditional-variance factor was retained specifically
to avoid an unjustified posterior-product estimate. The strict scalar
contraction in Section 4 was independently derived here and by
/root/covariance_gate, who requested that its possible endpoint use be
retained. No authoritative target resolution is claimed.
