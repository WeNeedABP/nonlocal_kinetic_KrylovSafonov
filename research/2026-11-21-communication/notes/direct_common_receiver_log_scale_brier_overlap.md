# CBO36 — Actual common receivers pay the logarithmic scale integral of spatial Brier overlap

21 November 2026. Author: `/root/direct_proof`.

**STATUS:** conditional auxiliary theorem; independent audit requested.
This strengthens the same-time source consequence of RLE36. It neither
asserts positive spatial communication nor changes a physical law.

## 1. Exact source and geometric hypotheses

Use the actual all-mark two-color receiver measures of BRR36 and RLE36:

    beta_i(dt,dx,du,dh)
       =dt xi_i(t,dx) rho(u)du kappa_i(t,x,u,dh),     i=0,1. (CBO1)

The SAME probability density rho is used for both actual velocity
receivers. The height kernel is the disintegration of the genuine
post-jump auxiliary height. It may depend arbitrarily on the receiving
velocity. These are finite measures and

    M_i = integral beta_i = integral_I xi_i(t,R^d)dt < infinity,
    Q_i = integral h beta_i < infinity.                       (CBO2)

Exact new inputs: `particle_bounded_resolvent_receiver_and_inverse_rate.md`,
BRR36 version `ccdb94ff0fec0979e51eb7a9b05972db879b187a`, and
`particle_common_receiver_logarithmic_spatial_energy.md`, RLE36 v2
`61ef82b11e87c9b4edefaf3b185854f631b77df5`.
The input from BRR is the actual receiver first moment, not a first
moment for finite-stage pre-relaxation heights. Its physical compensator
and actual receiver trace are kept as stated there.

On one declared legal spatial compact K and common receiver compact U,
the genuine native trace and separation imply

    log_+(r_*/|x_0-x_1|) <= C (1+h_0+h_1),       C>=1,        (CBO3)

whenever the two actual native receivers have the same velocity u.
At `x_0=x_1` the left side is infinite, so that case has zero mass under
any of the common-u couplings below. CBO3 is exactly RLE's R8: its
same-time kinetic comparison and all-time native own-height trace must
be valid on these carriers. No arbitrary lsc pair is assigned that
native trace. If the geometry is only local, CBO1 is sender-restricted
to K as in RLE36 v2. The constants depend on that declared geometry.

## 2. Spatial observation and the precise result

Let K be any probability density on R^d for which, for `Z~K`,

    L_K = E log_+ |Z| < infinity.                           (CBO4)

The use of K for the observation kernel here is separate from the
spatial compact named above. Write `K_e(z)=e^(-d)K(z/e)`, and define

    m_i^e(t,y)=integral K_e(y-x)xi_i(t,dx),
    O(e)=integral_I integral min(m_0^e,m_1^e)dy dt,
    B(e)=integral_I integral m_0^e m_1^e/(m_0^e+m_1^e)dy dt.  (CBO5)

The fraction is zero when its denominator is zero. B is the actual
unnormalized Bayes Brier risk for the two finite color masses. At every
output one has

    (1/2)min(m_0^e,m_1^e)
       <= m_0^e m_1^e/(m_0^e+m_1^e)
       <= min(m_0^e,m_1^e).                               (CBO6)

No lower bound for the observation density is assumed.

**Theorem.** Put `e_0=r_*/4`. Then

    integral_0^(e_0) O(e) de/e
      <= 4C min(M_0,M_1)+8C(Q_0+Q_1)
                                  +2(M_0+M_1)L_K.        (CBO7)

Consequently the same logarithmic-scale integral of B is finite. If
`L>=4C`, the exact small-scale tail has the stronger bound

    integral_0^(e_0 exp(-L)) O(e) de/e
      <=8C sum_i integral (h-L/(8C))_+ beta_i
        +2(M_0+M_1) E[(log_+|Z|-L/2)_+].                  (CBO8)

Both terms on the right tend to zero for this fixed actual source.
Student densities with any integrable polynomial tail and Gaussian
densities satisfy CBO4. No phase-density theorem is used.

The total bound CBO7 is uniform for a family with uniform C, M_i, Q_i,
and observation log moment. Uniform vanishing of the tail in CBO8
requires uniform integrability of the receiver heights; bounded first
moments alone do not supply that stronger assertion.

## 3. Maximal output coupling with dominated actual receiver marginals

Fix e and an ordinary time t at which the disintegrations exist. Let
`g_e(t,y)=min(m_0^e(t,y),m_1^e(t,y))`. Wherever `m_i^e>0`, use the
actual spatial posterior

    pi_(i,e)(t,y,dx)=K_e(y-x)xi_i(t,dx)/m_i^e(t,y).       (CBO9)

Fill its zero-density versions arbitrarily; `g_e=0` there. Define the
nonnegative common-output coupling

    Pi_(e,t)(dy,dx_0,dh_0,dx_1,dh_1,du)
       =g_e(t,y)dy pi_(0,e)(t,y,dx_0)pi_(1,e)(t,y,dx_1)
         rho(u)du kappa_0(t,x_0,u,dh_0)
                  kappa_1(t,x_1,u,dh_1).               (CBO10)

Its total mass integrated in t is O(e). The same receiver u is sampled
AFTER making the spatial output coupling, independently of its spatial
variables. Both actual height marks are then drawn from their respective
actual kernels at that same u. This construction is why an arbitrary
height--receiver correlation causes no problem.

The i-th `(t,x_i,u,h_i)` marginal of `dt Pi_(e,t)` is

    beta_i(dt,dx_i,du,dh_i)
       * integral K_e(y-x_i)g_e(t,y)/m_i^e(t,y)dy.        (CBO11)

The last factor lies in [0,1]. Hence each marginal is dominated by
the SAME actual beta_i, with no density ratio or lower posterior bound.
In particular, if

    F_i(a)=beta_i({h>=a}),

then `integral 1_(h_i>=a) dt dPi_(e,t)<=F_i(a)`.
These are submeasure comparisons only. Pi is not a coupling of future
physical evolutions, nor does it assign two independent physical jumps
the same jump time.

The same marginal calculation before drawing u and h gives the noise
tail comparison, for every R>0,

    integral 1_(|x_i-y|>e R) dt dPi_(e,t)
       <= M_i P(|Z|>R).                                (CBO12)

This estimate keeps the actual observation kernel and all of its tails.

## 4. Native separation and layer cake

Write `e=e_0 exp(-tau)`, `tau>=0`. On the event

    |x_0-y|, |x_1-y| <= e_0 exp(-tau/2),                 (CBO13)

the triangle inequality gives

    |x_0-x_1| <= (r_*/2)exp(-tau/2),
    log_+(r_*/|x_0-x_1|) >= log 2+tau/2.

For `tau>=4C`, CBO3 therefore implies

    h_0+h_1 >= tau/(4C),
    max(h_0,h_1) >= tau/(8C).                           (CBO14)

The complement of CBO13 has mass at most
`(M_0+M_1)P(|Z|>exp(tau/2))`, by CBO12. With CBO11 this proves

    O(e_0 exp(-tau))
       <= F_0(tau/(8C))+F_1(tau/(8C))
            +(M_0+M_1)P(|Z|>exp(tau/2)),  tau>=4C.      (CBO15)

Layer cake now gives

    integral_0^infinity F_i(tau/(8C))dtau =8C Q_i,
    integral_0^infinity P(|Z|>exp(tau/2))dtau =2 L_K.

On `0<=tau<4C` use `O<=min(M_0,M_1)`. This proves CBO7.
Integrating CBO15 only from L to infinity gives CBO8 exactly. No crude
Markov bound `Q_i/a` is substituted for the true integrable tail.
Such a substitution would incorrectly lose this scale summability.

For a kernel supported in the unit ball, one may instead use
`|x_0-x_1|<=2e` directly and improve the numerical constants. The
heavy-tail version above is the one compatible with Student forecasts.

## 5. Comparison with RLE and the inherited crossing/normal gate

RLE36 pays the independent near-pair mass

    integral_I (xi_0(t) tensor xi_1(t))(|x_0-x_1|<e)dt

in logarithmic scale. CBO pays the normalized common-output overlap
with the density denominator implicit in its posterior coupling. It
therefore avoids an artificial factor `e^(-d)` that would result from
bounding the observation kernel against the independent product measure.
The extra step is CBO11: a maximal output coupling has actual receiver
marginals dominated by the two genuine source measures.

Neither estimate supplies an exceptional-time receiving fibre or an
unblurred affine normal. BTT/PHI's singular crossing issue is unchanged.
In particular CBO7 does not assert a positive fine-scale overlap: its
conclusion is a paid integral of the overlap as it vanishes.

The same bound applies to subcarriers whose actual receiver measures
are dominated by fixed multiples of beta_i, with those multiples paid.
For example, at a fixed bounded sending velocity and bounded sending
height, BRR's predictable rate has a positive deterministic lower bound;
one may compare the corresponding restricted ordinary carrier with the
actual BRR source as a measure comparison. This is not an unweighted
comparison for an entire parent law, nor a new law after a height cutoff.

The precise potential use is now a SAME-source, SAME-observation current
bound whose error is `C B(e)/e`. CBO7 pays its absolute scale integral.
A target proof would still have to establish that current identity,
retain its physical-time faces and real source/descendant multiplicities,
and compare the accumulated error with a nonvanishing coarse quantity.
Finite error alone is not a contradiction: even a power-law entropy
profile can vanish at the fine face while satisfying such a finite budget.
No source ledger is transferred to a different future law here.
