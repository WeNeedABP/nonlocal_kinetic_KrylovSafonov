# Comparable opposite radial extrema require a positive degree at fixed contrast

Date: 3 November 2026. Author: `/root`.
Status: complete strengthening of UPD; independent audit requested.
Abbreviation: CED.

## CED1. Periodicity can be removed

Retain the exact profile, cutoffs, radius and source notation of UPD, but replace the periodicity assumption by the following condition at the tested scale r. The C2 shape chi is globally bounded between -1 and 1, and, writing theta_0=log(1/r), there are phases

    theta_+,theta_- in [theta_0-L_*,theta_0],
    chi(theta_+)=1,       chi(theta_-)=-1,                   (CED1)

where L_* is fixed and finite. The shape may be nonperiodic and may depend on p or r. There is no derivative bound and no lower bound on the separation of the two phases.

There are structural positive constants c,C,p_0, depending only on d,sigma,L_* and the fixed cutoffs, such that, for sufficiently small r, every admissible realization of this stationary profile satisfies

    lambda c <= C Lambda p + C(H/A) r^(sigma-p).             (CED2)

In particular p<=c lambda/(2C Lambda) forces H>=c' lambda A r^(p-sigma). This is the exact same fixed-amplitude forcing obstruction as UPD, now without periodicity. It does not assume uniform source bounds; it proves a necessary quantitative lower bound on the actual essential source norm.

## CED2. Proof through a common receiving phase interval

Set rho_+=exp(-theta_+), rho_-=exp(-theta_-). They lie in [r,e^(L_*)r]. UPD3 therefore gives actual source positions at v=0, where time and transport derivatives vanish. At either source, the full receiving radius is rho_i Phi_(a_i)(y), a_i=r/rho_i, and its exact logarithmic receiving measure has density W_(a_i)(tau) from UPD7.

The favorable-curvature bound UPD5--6 did not use periodicity: the global bounds -1<=chi<=1 and the exact departure values +/-1 still imply

    P_+ + N_- <= C p.                                      (CED3)

Choose one COMMON interval of actual receiving phases,

    J=[theta_0-L_*-2, theta_0-L_*-1].                       (CED4)

For xi in J, the corresponding logarithmic radial increments are
tau_+=theta_+-xi and tau_-=theta_--xi. Both lie in [1,L_*+2]. The exact densities W_(a_i)(tau_i) thus have a structural positive lower bound. All these receivers are within the fixed cutoff-one region for sufficiently small r, uniformly in the shape. The same receiving phase xi need not correspond to the same physical mark at the two sources; the two curvature integrals are separate and each is rescaled exactly.

The complete unfavorable receiving increments at the two sources satisfy

    [1-exp(p tau_+)chi(xi)]_+
        >=1-chi(xi)-[exp(p tau_+)-1],
    [1+exp(p tau_-)chi(xi)]_+
        >=1+chi(xi)-[exp(p tau_-)-1].                       (CED5)

The leading functions are nonnegative, so each can use the uniform density lower bound separately. They sum POINTWISE to two on the interval J of length one. The two error integrals are O(p), by UPD5 or by compactness of this tau range. Hence

    N_+ + P_- >= c-Cp >= c/2                               (CED6)

after choosing p_0 structurally small. Combining CED3 and CED6 with the exact two extremal generator inequalities UPD10 proves CED2. The continuity argument in UPD5 retains the essential source norm without assigning its pointwise value at a null source set.

## CED3. Consequences and precise exclusions

Every periodic shape of range [-1,1] and period at most L_* has both extrema in a phase interval of length L_*. Thus CED removes UPD's lower period bound automatically. It also covers a nonperiodic arrangement of full-amplitude sign blocks whenever opposite extrema occur at radii differing by at most exp(L_*).

The estimate does not cover a shape whose opposite full extrema recede to unbounded logarithmic separation, a profile without the fixed power-envelope/global-range relation, or a genuinely nonradial/time-dependent geometry. Nor does it prove a general Hölder lower exponent. Its significance is that changing the sine or plateau shape, concentrating its extrema into tiny sets, shortening its period, or removing periodicity while keeping comparable opposite extrema cannot remove the necessary contrast cost for this radial-power mechanism.

Dependency: `root_uniform_periodic_shape_degree_floor.md`, frozen blob `d95f58a5f56bb4957548c0ca8de47575e15177dc`. CED reconstructs the only changed step above; all receiving, forcing, cutoff, and fixed-tuple conventions remain explicit.
