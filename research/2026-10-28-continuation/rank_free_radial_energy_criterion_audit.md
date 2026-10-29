# Independent audit of the free-law radial-energy criterion

Date: 2026-10-28. Auditor: `/root/audit_new`.
Verdict: **NO_GAP_FOUND**, conditional on the cited published radial
projection theorem, in the explicitly free-transport setting.

Audited source: `rank_free_radial_energy_criterion.md`, Git blob
`08dedab62894e5bf1adfb0058876275cce60de47`.
This is a full independent read and reconstruction, not a formal audit.

Primary source checked directly: Tuomas Orponen, *On the dimension and
smoothness of radial projections*, Analysis & PDE 12 (2019), 1273--1294,
Theorem 1.11 on printed page 1277 and the definition of S(mu) on page
1276. The published PDF is
https://msp.org/apde/2019/12-5/apde-v12-n5-p06-s.pdf .
In the plane it gives exceptional-centre dimension at most 2-s for a
compact measure with finite s-energy, s>1, with centres outside its
support. This is exactly the imported assertion; the audit does not
claim an independent proof of Orponen's theorem.

1. One deterministic AC spatial projection of the observed initial
   phase measure implies that it charges no set of Hausdorff dimension
   below one. Its linear projection maps such a set to a Lebesgue-null
   subset of the spatial line, and domination by the AC marginal pays
   its observed mass.
2. The rational closed-ball localization correctly handles centres
   inside the full reference support. Finite energy passes to every
   restriction. A point outside a closed ball is outside the support
   of the restricted measure; countably many such balls cover every
   reference point except the centre. Finite energy removes an atom
   there. Absolute continuity of each radial restriction passes to a
   disjoint countable decomposition and hence to the full radial image.
3. On directions giving crossings in a compact time interval, the
   ratio chart has denominator bounded away from zero and nonzero
   derivative. Thus it preserves absolute continuity of the directional
   measure. Each free reference line contributes one signed step, so
   the rank derivative has total variation at most the reference mass
   and is dominated by the AC crossing-time image. Absence of crossing
   atoms pays the displayed CDF's pointwise representative.
4. The cone comparison is pointwise and uses only bounded velocities.
   At the observed occupation's typical points, the reference CDF has
   ordinary spatial derivative zero, by segregation and the observed
   density. The comparison therefore gives rank derivative zero there.
   The separately established AC trace, not an unproved chain rule,
   turns this into constancy.
5. Rational separated velocity restrictions make every crossing sign
   agree. Constancy then excludes crossing mass for each restriction;
   their countable union covers every unequal-velocity pair. Equal
   velocities never reverse spatial order. This removes the possible
   cancellation in the unrestricted signed cross-CDF.
6. For a countable finite-energy decomposition, total variation is
   bounded by the sum of component masses, so the AC traces sum in
   W^{1,1} on compact time intervals. The lower-local-dimension
   sufficient condition follows from uniform ball-mass restrictions
   and the layer-cake energy integral, with strict exponent room.

The finite s-energy premise is additional, and the free crossing-time
formula is essential. Randomly curved stable trajectories have no such
fixed radial chart without a new argument. The result therefore pays
one exact free-law trace mechanism but makes no implication for the
unrestricted stable kinetic law or the authoritative Holder target.
