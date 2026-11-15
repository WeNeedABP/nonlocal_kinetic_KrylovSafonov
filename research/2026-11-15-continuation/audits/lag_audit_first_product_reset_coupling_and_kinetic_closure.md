# Fresh audit of the thinned first product-reset coupling

Date: 2026-11-15 UTC.
Auditor: /root/lag_flux.
Status: **CHECKED / NO_GAP_FOUND** for the one-attempt coupling, exact transformations and moment inputs.

## 1. Binding and provenance

This audit binds KMC v1,
notes/alternate_first_product_reset_coupling_and_kinetic_class_closure.md,
blob fe941fa50f3234c146d7cade261fbf9579832795, read in full.

I separately read COR v1, 3d17ea88e389a9af4124d16c2ca9294b9ff7e42a, and its fresh spatial audit 823abfd7646a8e077cb5c11af0da9d6ff96b3cc2. I authored inherited CFE and MTS and had independently discussed their scale closure and the need to retain all-versus-first selected-event losses. I did not co-write the KMC construction. The complete first-event, conditional-past/future and measurable-kernel arguments below were reconstructed against the frozen version. No fresh whole-proof audit of the earlier CFR/Fourier inputs is claimed here; their own exact audits remain authoritative.

The main coupling is on complete original path laws. Its lack of within-attempt coadaptedness is explicitly retained. The later multiscale/local PDE conversion is outside this audit's conclusion.

## 2. Full physical product channel

With m=d+sigma and r(v)=c_m<v>^(-m), the inequality |w|<=2<v><v+w> gives

    r(v)r(v+w)<=C |w|^(-d-sigma).

The same bound holds for the reflected receiving term r(v)r(v-w). A small structural epsilon_0 therefore places the complete even channel g(v)[r(y)+r(2v-y)]dy below the original positive lower row.

Selecting the product half J(v,dy)=g(v)r(y)dy is a legitimate auxiliary marking of the ORIGINAL jumps. Its density ratio is at most one, its total predictable rate is g(V_-), and its receiver has the same full probability density r for every sender. The reflected channel remains in the original law. A product half need not itself be increment-even for this marking; the complete original generator remains unchanged and even.

The further thinning by delta preserves these statements with rate delta g. No physical large or small tail is removed.

## 3. All-event measure and weighted spatial overlap

Compensation gives the exact expected selected-event measure

    delta dt E[g(V_t)1_(X_t in dx)] r(y)dy.

The position has no jump at a velocity event, and replacing V_(t-) by V_t in a dt occupation is harmless. The g is evaluated at the original sender; the receiving y is carried by r(y), exactly as required.

COR applies to two deterministic initial births in the prescribed compact phase set, with observation interval [1,2] and endpoint weight g. Its common weighted spatial mass eta_g therefore becomes a common selected time/position/receiving-velocity mass delta eta_g. This uses the SAME original continuation row and the SAME product receiver. It does not require a phase occupation density.

I checked that COR's hypotheses match this use, including arbitrary initial point masses, full original tails, unchanged future paths and constants independent of the finite phase library.

## 4. The first-event loss has the stated quadratic bound

For the selected count N_H with intensity bounded by delta g_max, the factorial identity is

    E N_H(N_H-1)
       =2 E integral_0^H N_(t-) delta g(V_(t-))dt.

Since E N_t<=delta g_max t, its upper bound is delta^2 g_max^2 H^2. This derivation does not assume a conditionally Poisson count or independence of the state after selected jumps.

Pathwise, the number of events in [1,2] omitted when only the FIRST event after time zero is kept is at most (N_H-1)_+. This remains true if the first event occurs before time one; then every event in [1,2] is omitted, but there was already an earlier counted event. Thus its expected mass is at most one-half of the factorial moment.

Each first-event submeasure is below the corresponding all-event measure. Removing two positive submeasures decreases their common mass by at most the sum of their removed masses. The claimed

    |F_0 wedge F_1|>=delta eta_g-delta^2 g_max^2 H^2

and the choice of delta,kappa follow exactly. There is no survival denominator. In particular no original-law exponential survival factor is substituted for the first marked-event law.

## 5. Complete conditional paths and exact marginals

Adding a cemetery outcome to each first-event sublaw yields probabilities. Coupling the common part on the noncemetery time/phase space gives a common triple (S,X_S,V_S) with mass at least kappa.

The first selected event is a stopping time in each INDIVIDUAL marked filtration. Auxiliary thinning uses fresh independent randomness and does not anticipate future drivers, so the original Markov continuation retains the strong Markov property in that enlargement. Given the post-jump triple and the past, the subsequent original continuation is P_(S,(X_S,V_S)).

Disintegrating the two stopped pasts conditional on the triple, then using one common continuation on the matched branch, therefore gives exactly the two original complete marginal path laws. On unmatched noncemetery branches one uses the individual continuation; on a cemetery outcome one samples the full conditional path law, including all events and possible early first events. This last clause prevents an unintended change of the cemetery marginal.

The common time lies in [1,2], and the post-jump states agree there. The same time-inhomogeneous row is used after it, so the paths can agree at every subsequent time.

The construction may reveal future information through the coupled segment. KMC correctly makes no martingale assertion in the enlarged joint filtration. It only provides conditional INDIVIDUAL segment marginals at attempt boundaries, which is the appropriate input for a separate blockwise representation argument.

## 6. Measurability for iteration

The original complete path-law kernels are Borel in the starting time and state, and the CFE/MTS constructions preserve measurable dependence on the deterministic boost/scale parameters. At zero pair separation the coupling can be defined directly as the diagonal law.

For positive separation, the selected-event law is a Borel subprobability kernel. On a standard Borel outcome space, ratios on countable refining partitions give jointly measurable Radon--Nikodym versions against F_0+F_1. Their minimum defines a measurable common-part kernel; normalization and fallback on zero-mass branches preserve measurability.

Regular conditional stopped-path distributions can likewise be chosen jointly in the input parameter and outcome. A countable-generator conditional-probability construction on the standard Borel path space supplies the required versions. The common continuation is already a Borel Markov kernel.

Thus the construction is an iterable measurable coupling kernel, not merely an existential choice for each pair. The required conditional marginal remains correct when the next starting pair and duration are measurable functions of the preceding completed segments.

## 7. Time reversal and kinetic/Galilean transformations

I checked the phase algebra explicitly.

Under u=-v and r=T-t,

    xi.x+(zeta-(T-r)xi).(-u)
       =xi.x+[(Txi-zeta)-rxi].u.

Evenness removes the mark sign change, and the reversed amplitude is a_j(T-r,w). The backward position transport becomes X'=u.

Under the forward boost and kinetic scaling,

    t=t_0+R^sigma tau,
    x=x_c+R^sigma tau v_c+R^(1+sigma)y,
    v=v_c+R u,

the two time-dependent v_c phase terms cancel. The remaining nonconstant centers are exactly R^(1+sigma)xi and R(zeta-t_0xi); the constant scalar phase is absorbed into the complex amplitude. The envelope gamma_j(R omega) stays even and its sum remains at most one. Stable homogeneity keeps a_0 and epsilon unchanged.

Therefore the one-attempt constants apply at every current pair scale after the stated common transformation. Both processes use the transformed SAME row. No arbitrary-row class preservation is inferred.

## 8. Full-path moments and scope

The original even-row maximal tail follows by splitting actual marks at a multiple of R: larger-proposal probability is O(T R^(-sigma)); the remaining compensated martingale has quadratic variation O(T R^(2-sigma)), giving the same tail by Doob. No first moment of untruncated large marks is used.

Integrating min(1,C T R^(-sigma)) gives the full beta-moment for every beta<sigma. Exact marginal preservation makes these estimates valid under the possibly anticipative coupling.

At an attempt scale R, the endpoint velocity difference is bounded by R(1+W_0+W_1). Integrating the two velocities over duration H R^sigma bounds the position difference by C R^(1+sigma)(1+W_0+W_1). Raising its normalized value to 1/(1+sigma) only improves the stated estimate with a harmless constant. Thus KMC9 is valid for beta<min(sigma,1).

These results supply the success probability and moment bounds for a multiscale argument. They do not by themselves prove local buffer control, accumulated source/time estimates, unequal-time regularity, or a classical Holder theorem. Those are correctly left to the separate continuation. The full repository target for arbitrary measurable original rows remains outside the CFE hypothesis.

No correction was requested. This audit was newly created through the authorized GitHub connector after executor access became unavailable.
