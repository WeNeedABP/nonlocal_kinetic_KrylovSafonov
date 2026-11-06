# Actual Moreau fans can concentrate with bounded collision budgets

Version CFE1, 2026-10-25. Author: `/root/signed_flux`.
**Complete auxiliary counterexample candidate; author-checked, separate review requested.**
This does not refute the target Holder estimate. It refutes a proposed sufficient lemma: a uniform projected occupation modulus, reciprocal-Jacobian bound, or density-entropy bound for the uniform-center pushforward of actual near-high Moreau contact fans, inferred only from the solution bounds, the source bound, ordering, and the full negative collision/contact-gap budgets.

The examples are stationary smooth solutions for the SAME constant full stable kernel. They converge uniformly to a regular velocity profile, and have no near-low values. A theorem using coexistence of near-high and near-low families is not refuted.

Dependencies read: CPO1–5 in contact_path_ordering_20261025.md (16cf1691a6baad329c637d3e8b5e2eb4bb61002a), SEB1–6 in stopped_envelope_budget_20261025.md (df807fc3550f1fe471bfbae48bd6997704fdee10), and KABP1–6 in kinetic_abp_20261025.md (6d530444482eacf598b0fe22195f4840d23d2feb). The construction below is explicit and does not assume those claims' conclusions about uniformity.

## CFE1 — Parameters and a singular velocity measure

Fix any 0<sigma<2 and 0<lambda<=Lambda. Choose

    max(0,sigma-1)<alpha<1.

Fix 0<r<=1/8 and 0<eta<1/8, and set

    kappa=r^2/(8eta),    a=r/1000,    I=[-a/2,a/2].

Choose an atomless symmetric probability measure nu supported on a compact Lebesgue-null Cantor set C contained in[-a,a], with

    nu((v-l,v+l))<=C_alpha min(1,(l/a)^alpha).          (CFE1.1)

One explicit choice is the symmetric two-branch Cantor measure whose similarity ratio is theta=2^(-1/alpha)<1/2, scaled to[-a,a], giving equal weight to each branch. At level n each interval has length2a theta^n and mass2^(-n)=theta^(n alpha). An interval of length comparable to a theta^n meets at most a theta-dependent bounded number of level-n basic intervals; comparison with the appropriate generation proves CFE1.1. The support has Lebesgue measure zero because its n-th cover has length2a(2theta)^n tending to zero. The maximal mass2^(-n) tends to zero, so the measure is atomless.

Let rho be a nonnegative even C-infinity probability mollifier supported in[-1,1]. Let chi_a be a nonnegative even C-infinity probability density supported in[-3a,3a], strictly positive on[-2a,2a]. For 0<epsilon<1/8 put

    nu_epsilon=(1-epsilon)(nu*rho_(epsilon a))
                                     +epsilon chi_a.       (CFE1.2)

This denotes a smooth probability density. It is even, supported in[-3a,3a], and strictly positive on[-2a,2a]. Its mass outside C_(epsilon a), the open epsilon a-neighborhood of C, is at most epsilon. The interval estimate CFE1.1 remains valid uniformly in epsilon, with a possibly enlarged constant: convolution preserves it, and the added density contributes at most C epsilon l/a, which is bounded by C(l/a)^alpha when l<=a.

Define the smooth convex even function G_epsilon by

    G_epsilon(0)=0,
    G_epsilon'(v)=2a [F_epsilon(v)-1/2],
    G_epsilon''(v)=2a nu_epsilon(v),                      (CFE1.3)

where F_epsilon is the distribution function of nu_epsilon. Then

    0<=G_epsilon(v)<=a|v|,
    |G_epsilon'|<=a,
    [G_epsilon']_(C^alpha)<=C_alpha a^(1-alpha).           (CFE1.4)

The last bound follows by integrating CFE1.1 over the interval between two velocity points. Every c in I is attained by G_epsilon' at a unique point V_epsilon(c) in(-2a,2a). Indeed the distribution has at most epsilon mass outside[-2a,2a], while c in I corresponds to F_epsilon(v) in[1/4,3/4]. Strict positivity of nu_epsilon on that interval makes the inverse smooth and strictly increasing.

## CFE2 — A bounded classical target solution with these contact velocities

Take an even smooth cutoff chi(v), equal to one for |v|<=4a, zero for |v|>=5a, and between zero and one. It is obtained by scaling a fixed cutoff. Put

    Q_epsilon(v)=v^2/2-G_epsilon(v),
    b=1-13a^2/kappa,
    f_epsilon(t,x,v)=b+kappa^(-1)chi(v)Q_epsilon(v).       (CFE2.1)

The function is independent of t,x and smooth and bounded in v. On the cutoff support,

    -5a^2<=Q_epsilon(v)<=25a^2/2.

Consequently

    1-18a^2/kappa <= f_epsilon <=1.                      (CFE2.2)

The lower bound is positive for the stated parameters. In fact18a^2/kappa=144eta/10^6, so the entire solution is within a very small multiple of eta of one.

Use exactly the same kernel for every epsilon:

    K(t,x,v,v+w)=lambda |w|^(-1-sigma).

Define h_epsilon=-L_K f_epsilon. Then f_epsilon is a bounded classical solution of the exact target equation, with

    ||h_epsilon||_infinity <=C_(sigma,alpha,lambda)
                                      a^(2-sigma)/kappa,  (CFE2.3)

uniformly in epsilon. To check this without differentiating the mollifier, CFE1.4 and the fixed cutoff give

    ||f_epsilon-b||_infinity<=C a^2/kappa,
    [partial_v f_epsilon]_(C^alpha)
                              <=C_alpha a^(1-alpha)/kappa.

Thus its centered second difference is at most
C a^(1-alpha)|w|^(1+alpha)/kappa for |w|<=a, and at most C a^2/kappa for |w|>a. The stable integral is bounded by C a^(2-sigma)/kappa because1+alpha>sigma. Each individual function is C-infinity, so its principal value also exists classically. There are no time/spatial derivatives or exceptional-source issues.

Now take the actual global Moreau envelope

    Ghat_c=max_(v in Jbar) [f_epsilon(v)-(v-c)^2/(2kappa)],
    Jbar=[-3/4,3/4].

Its unique maximizing velocity is exactly V_epsilon(c). For a direct check define

    Gtilde_epsilon=chi G_epsilon+(1-chi)v^2/2.

The maximized expression is b-kappa^(-1)[Gtilde_epsilon(v)-cv+c^2/2]. On the region where chi differs from one, |v|>=4a and v^2/2-G_epsilon(v)>=0. Hence Gtilde_epsilon>=G_epsilon everywhere, with equality on[-4a,4a]. The convex function G_epsilon-cv has its unique minimum at V_epsilon(c) in(-2a,2a); the same is therefore true for Gtilde_epsilon-cv on Jbar. No artificial velocity selection has been substituted for a maximizing contact.

At every center c in I,

    Ghat_c>=1-delta,    delta=22a^2/kappa<eta/4,          (CFE2.4)

because |V_epsilon(c)|<2a and |V_epsilon(c)-c|<=5a/2. All contacts lie inside the SEB local center windows since5a/2<r/2. Thus the global and local envelopes agree at these high points, as required in CPO1.

## CFE3 — All relevant collision budgets stay bounded

The same second-difference estimate proves, for EVERY base velocity v,

    integral (delta_w^2 f_epsilon(v))_-
                            |w|^(-1-sigma)dw
       <=C_(sigma,alpha) a^(2-sigma)/kappa.               (CFE3.1)

This is the full negative collision budget, with no missing small-increment tail. It is uniform in epsilon.

At a Moreau contact the nonnegative contact gap is

    W_c(y)=Ghat_c+(y-c)^2/(2kappa)-f_epsilon(y).

For any fixed finite receiving radius r0,

    W_c(V+w)+W_c(V-w)
          =w^2/kappa-delta_w^2 f_epsilon(V),

and therefore

    integral_(|w|<=r0) [W_c(V+w)+W_c(V-w)]
                                  |w|^(-1-sigma)dw
       <=C_sigma r0^(2-sigma)/kappa
                    +C_(sigma,alpha)a^(2-sigma)/kappa.   (CFE3.2)

The quadratic Moreau gap is only asserted on a finite receiving radius: its full tail integral would diverge, unlike the full negative collision integral CFE3.1. Thus the construction respects the local contact-gap scope of KABP6 rather than identifying two different tail conventions.

Moreover SEB's receiving deficit D_eta^+ is identically zero here, since CFE2.2 gives1-f_epsilon<2eta everywhere. For a common B_* larger than the SEB quantity H+C_sigma Lambda eta r^(-sigma), use CFE2.3 to choose it uniformly in epsilon. Fix

    t_*=3/4, x_*=0,
    0<T<=min(1/16,(eta-delta)/(4B_*)).

This is a fixed positive time independent of epsilon. The fan remains strictly inside the comparison geometry. Its contact inclusion paths are the actual straight paths

    X_epsilon(q,c)=-q V_epsilon(c),  0<=q<=T.          (CFE3.3)

The envelope value is constant along each path, so every-prefix SEB calibration holds with the stated B_* and zero D_eta^+. CFE3.1 gives a bounded integrated full negative collision cost along every path as well. The contacts are smooth and unique, and F_x=0: no unbounded spatial compression term is involved.

## CFE4 — Exact concentration of the uniform-center fan

Give I its normalized Lebesgue measure dc/a. Since

    c=2a(F_epsilon(v)-1/2),    dc=2a nu_epsilon(v)dv,

the contact-velocity pushforward has density

    2 nu_epsilon(v) 1_{1/4<=F_epsilon(v)<=3/4}.          (CFE4.1)

Its mass outside C_(epsilon a) is at most2epsilon. Let

    E_epsilon={(t_*-q,x): T/2<q<T,
                                -x/q in C_(epsilon a)}.

This is an open spacetime receiving set. Its area is

    |E_epsilon|=(3T^2/8)|C_(epsilon a)| ->0,             (CFE4.2)

because the compact Cantor support C is Lebesgue-null. But the actual fan occupation satisfies

    (1/a) integral_I integral_(T/2)^T
          1_(E_epsilon)(t_*-q,X_epsilon(q,c)) dq dc
       >=(T/2)(1-2epsilon).                            (CFE4.3)

Thus no modulus Omega(m)->0 can uniformly control these actual contact-fan occupation measures from the displayed fixed parameter bounds and budgets.

At each q>0 the endpoint density is the pushforward of CFE4.1 under x=-qv. It is supported in[-2aq,2aq] and puts mass at least1-2epsilon on a set of length q|C_(epsilon a)|. Jensen's inequality on that set and its complement shows that its ordinary density entropy tends to infinity, uniformly for q in[T/2,T]. Equivalently, with the actual smooth Jacobian

    J_epsilon(q,c)=-partial_c X_epsilon(q,c)
                  =q/[2a nu_epsilon(V_epsilon(c))]>0,

one has

    integral_I log(1/J_epsilon(q,c)) dc ->infinity

up to the harmless fixed normalization constant in the change of variables. Reciprocal-Jacobian Lp bounds implying uniform integrability fail as well. Strict fan ordering, absence of atoms for each individual fan, and smooth uniqueness of every contact therefore do not supply the proposed uniform family measure estimate.

## Exact scope and a surviving possible route

The counterexample works for every0<sigma<2, including sigma>=1 where KABP6's slope-spread bounds hold. A Cantor measure with dimension alpha>sigma-1 has enough fractional potential regularity to keep the contact gap finite while its pushforward densities concentrate. Hence those slope-spread inequalities alone cannot be upgraded to a uniform entropy or reciprocal-Jacobian estimate.

The examples do not have opposite near-extrema: every f_epsilon is close to one throughout the strip. They obey the target equation with a bounded source and retain a uniform velocity C^(1,alpha) bound. They are therefore not target counterexamples. A contact-family theorem requiring simultaneous near-high and near-low configurations, a different weighting of centers tied to collision geometry, or a direct contact-selection statement may still be viable. The present construction rules out the unweighted uniform-center fan premise based only on the available one-sided bounds.
