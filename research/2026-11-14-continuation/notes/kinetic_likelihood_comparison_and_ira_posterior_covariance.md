# Coarse kinetic comparison and finite covariance for the exact IRA posterior

Date: 2026-11-14 UTC. Author: /root.
Abbreviation: **KLP-C**, version 1.
Status: auxiliary corollaries; independent exact-hash audit requested.

Exact main input: KLP v1,
`kinetic_likelihood_all_phase_posterior_concentration.md`,
`8f75ec6f2ea33f0a9a7d869ed6f05f0b894397da`; full audit
`9dbaf6c20abab7dd8d7b57f37a55425e6ea816b2` and separate conceptual
audit `508e18caa6a462e987328a14c5b097fee92a5b40`.
The native smooth-law/interlacing scope of KLP is retained throughout.

## 1. A two-sided comparison for smooth positive tests

Use KLP's h, rho=h^(1/sigma), D_h and score bound B. Let Z^q start
at z=(x,v) at time s, and let Z^lambda be the CONSTANT original
kinetic stable law with row lambda and the same starting phase.
For every positive bounded C^1 likelihood satisfying KLP1,

    c_B E_z L(Z^lambda_(s+h))
       <=E_z L(Z^q_(s+h))
       <=C_B E_z L(Z^lambda_(s+h)).                     (KC1)

The constants are independent of the starting phase and the individual
smooth-row derivatives. Therefore the same comparison holds after
integrating any finite positive initial source or older history.

Proof. Under KLP's constructed base Q, keep the actual small row and
the constant large row lambda. KLP5, after conditioning the independent
large skeleton, compares E_Q L with Pi_lambda applied to the deterministic
free-flight likelihood. KLP7--9 compare that quantity to the full constant
kinetic expectation. The actual/base density satisfies
exp(-C)<=D<=(Lambda/lambda)^N. Its lower bound gives the lower inequality
in KC1, while KLP10 at r=Lambda/lambda gives the upper one. No slab
indicator or Holder inequality is needed for this corollary.

This is explicitly a comparison of SMOOTH POSITIVE TESTS at a stated
scale. Its constants depend on B. It neither compares the unsmoothed
transition measures nor permits an arbitrary Borel reward in place of L.
An endpoint-ground factor g may be included directly in L, since its
additional normalized logarithmic score is bounded for rho<=1.

## 2. The exact IRA posterior has finite second moments

Use IRA's native Student sender

    g(v)=<v>^(-d-sigma)

and its original terminal weight k(w)=exp(-<w>^beta), 0<beta<1.
Let a=A_0 tau>0, and retain the exact reference kernel K_a, immutable
color, finite original first-source population M_t, and independent
Gaussian floor epsilon>=0. No velocity or physical-mark cutoff is made.

For each output f with positive density, the posterior of (W,V) has
finite second moments. This is true at EVERY 0<sigma<2 and d>=1,
without a second moment assumption on the unweighted original law.
It is an additional consequence of the TWO actual observation weights,
not a blanket second-moment statement about the native ground alone.

Here is a direct bound. For fixed a>0,

    K_a(y)<=C_a,       K_a(y)<=C |y|^(-d) for |y|>=1.

Thus the two functions of (v,w)

    |w|^2 g(v)K_a(w-v)k(w),
    |v|^2 g(v)K_a(w-v)k(w)                              (KC2)

are bounded. For the second, if |v|>=2|w|+2, its velocity factor is
at most C |v|^(2-2d-sigma), bounded because 2d+sigma>2. In the
complement |v|<=2|w|+2, use K_a<=C_a and the boundedness of
(1+|w|^2)k(w). The first bound is immediate.

At epsilon=0 set w=(f-X)/tau and use the exact density formula

    p(f)=h(f)/(tau^d z) int g(V)K_a(w-V)k(w)dM_t.       (KC3)

The finite mass of M_t and KC2 bound the two unnormalized second
moments. Division by p(f)>0 proves their finiteness. At epsilon>0,
integrate KC3 over the independent Gaussian shift of f, or use directly
the bounded Gaussian density and the integrability of
(1+|w|^2)k(w). The same velocity split above bounds the integrated
velocity moment. Thus no conditional moment is assumed in the next
section. These finiteness constants need not be uniform in f or tau.

## 3. Full joint covariance at the base kinetic scale

Assume every original source contributing to M_t was born no later
than t-tau, with 0<tau<=1. KLP applies to the exact likelihood KC3
including its g factor. At zero Gaussian floor,

    W=(f-X)/tau.

Consequently the KLP normalized phase directions are exactly the
directions of (W,V)/rho, rho=tau^(1/sigma), up to a translation and
a sign in the first block. Choose epsilon_* so that the uniform slab
bound C epsilon_*^delta is at most 1/2. At least half the posterior
mass lies outside every corresponding slab. With KC2 this proves

    Cov((W,V)|F=f) >= c tau^(2/sigma) I_(2d).            (KC4)

The inequality is in the Loewner sense and includes mixed directions;
separate marginal covariance bounds alone would not imply it.

For epsilon>0, first retain the Gaussian latent Z. At fixed Z=z,
W=(f-epsilon z-X)/tau, so the same proof has identical constants.
Total covariance under the subsequent positive Z mixture is the mean
of these conditional covariances plus the nonnegative covariance of
their means. The finite moments from Section 2 justify this identity.
Therefore KC4 holds at every independent Gaussian floor, without a
change to IRA's current or its fine observation rule.

Every immutable color separately has the same bound when its source
mass is positive and its source-age condition holds. The argument does
not condition on later survival or select a new physical population.

## 4. Stronger covariance retaining the true reference age

Let B be IRA's actual latent reference age with prior dB/B on
[A_0 tau,infinity), made finite by the actual observation weights.
For b in that range put, as in PLP24,

    m_b=min(b^(1/sigma),1),
    ell_b=tau m_b,       h_b=ell_b^(sigma/(sigma+1)),
    rho_b=ell_b^(1/(sigma+1)).                           (KC5)

Suppose the actual source age is at least tau^(sigma/(sigma+1));
this suffices for all the h_b. For each fixed b and Gaussian latent,
the single-age likelihood has the KLP score bound at scales
(ell_b,rho_b). This is the explicit PLP24 two-regime calculation;
including g adds only a bounded score. Since X/ell_b differs from
-W/m_b by a constant, KLP gives the full directional lower bound

    Cov((W,V)|F=f,B=b,Z=z)
        >=c diag(m_b^2 I_d,rho_b^2 I_d).                (KC6)

Apply total covariance twice and keep the SAME posterior reference-age
distribution. The result is

    Cov((W,V)|F=f)
      >=c diag(E[m_B^2|F=f] I_d,
                             E[rho_B^2|F=f] I_d).       (KC7)

This keeps more information than replacing every age by its lower
cutoff. For example, the b>=1 component has W spread on scale one
and V spread on scale tau^(1/(sigma+1)). It does not follow that this
component has a uniformly positive posterior mass. That mass remains
inside the displayed expectations.

For the relative reference increment Y=W-V, KC7 implies

    Cov(Y|F=f)
          >=c E[m_B^2+rho_B^2|F=f] I_d.                (KC8)

Conditional slab and inverse fractional pair-energy statements at the
same component scales follow directly from KLP before the age mixture.
All these pointwise output inequalities may be multiplied by any
nonnegative output weight. The original observation and its posterior
are unchanged.

## 5. Remaining mathematical use

KC1 may be used only when its fixed kinetic score bound has been
verified for the actual test. Velocity smoothing of the native field
does not establish the missing spatial score. No spatial blur error
for the original Borel decoder or instantaneous receiving trace is
proved here.

KC4--8 eliminate a moment proviso for IRA's ORIGINAL subexponential
terminal weight and quantify its full joint posterior covariance.
They do not supply a sign or a structural risk clock for
E[(W-V).grad log k(W)(I-u(F))^2]/tau. Nor do they telescope BSD's
mark-dependent coefficient potential across physical time and horizon.
Those are still the executable native obligations. The target remains
unresolved.

Additional exact inputs: IRA 7efbe8391d8029c7603886bca2c22c2c7f0bf4b5;
PLP e1fd82f6d88049969eaee1acc275396d9693b65e and root review
f0ff54656cf3910aad1eb28239f34e0ce5f772d8. The KC1 consequence was
also noticed independently in discussion by independent_route and
repo_setup; the explicit IRA moment and full block covariance arguments
were derived here by /root.
