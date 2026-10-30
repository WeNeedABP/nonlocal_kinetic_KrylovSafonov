# The normal-current countermodel also defeats Osgood covers at low orders

Date: 2026-10-30. Author: /root/sharp_current.
The adjacent-chord calculation was independently obtained by
/root/scalar_defect and /root/sharp_current before this note was written.
Status: short addendum to the frozen NHC construction; audit requested.

Sources:

- NHC, current_normal_currents_no_lusin_holder_countermodel.md,
  7427327a8e386a33328ecb2d633ce537feba06f2.
- Independent NHC audit, cutoff_audit_normal_currents_no_holder_cover.md,
  7abc99f239baeb14b0328e74f3550a24d022b0f7.
- OGE, scalar_critical_graph_osgood_extension.md,
  6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1.

The free model below remains outside the actual stable class. This
addendum tests only whether weighted normal currents and positive-power
terminal marginals force an OGE-compatible graph piece.

## NGO1. Exact low-order conclusion

Fix a target order 0<sigma<1/2, and choose the Cantor parameter

    sigma<theta<1/2.

Use exactly the NHC construction with this theta. At almost every fixed
t in [1,2], no positive spatial-marginal subset of its monokinetic graph
admits a continuous increasing concave modulus omega with

    omega(0)=0,
    integral_0 dr/omega(r)^(1+sigma)=infinity.       (NGO1.1)

Thus no countable cover by OGE-admissible graph pieces exists in this
range of orders. This statement is stronger than the absence of all
positive Holder pieces. It does not follow from that absence alone;
the explicit dense-grid scales are used below.

## NGO2. Every modulus on a positive piece must pay the grid constraints

Write R_n and Delta_n for NHC's interval and grid scales. For any fixed
t in [1,2] and any Borel E subset K of positive lambda-measure, NHC5's
occupied-child argument supplies, for every sufficiently large n, two
points of E with

    |v-v'|>=c R_(n-1),
    |P_t z-P_t z'|<=Delta_n.

Consequently every increasing modulus controlling the inverse velocity
on E must satisfy

    omega(Delta_n)>=c R_(n-1)                       (NGO2.1)

for all sufficiently large n. The constant c>0 is fixed by the grid
geometry; the first admitted n may depend on E. This statement applies
to a spatial graph piece by lifting it to the a.e. unique inverse in K.

## NGO3. Concavity forces a finite Osgood integral

Let p=1+sigma. On [Delta_n,Delta_(n-1)], concavity and (NGO2.1) imply
that omega lies above the chord joining

    (Delta_n,c R_(n-1)),
    (Delta_(n-1),c R_(n-2)).

Let s_n denote that chord's slope. For all large n,

    R_(n-1)<=R_(n-2)/2,
    Delta_(n-1)<=2R_(n-2)/M_(n-1).

Therefore

    s_n
      =c[R_(n-2)-R_(n-1)]/[Delta_(n-1)-Delta_n]
      >=(c/4)M_(n-1).                              (NGO3.1)

Integrating the negative p-th power of that positive affine chord,
and extending the upper integration limit to infinity, yields

    integral_(Delta_n)^(Delta_(n-1)) omega(r)^(-p)dr
      <= [c R_(n-1)]^(-sigma)/(sigma s_n)
      <=C R_(n-1)^(-sigma)/M_(n-1)
      =C R_(n-2)^(-sigma)
                    M_(n-1)^(sigma/theta-1).       (NGO3.2)

Put a=1-sigma/theta>0. The scale choice
M_(n-1)>=R_(n-2)^(-(n-1)^2) gives

    R_(n-2)^(-sigma) M_(n-1)^(-a)
       <=R_(n-2)^(a(n-1)^2-sigma).                 (NGO3.3)

For all sufficiently large n the exponent is at least one. Also
R_(n-2)<=32^(-(n-2)/theta), since every M_j>=32. The right side of
(NGO3.3) is therefore summable. Summing (NGO3.2) proves

    integral_0^(Delta_N) omega(r)^(-p)dr<infinity

for every sufficiently large N. This contradicts (NGO1.1).

The finite initial set of intervals has no bearing on the zero-endpoint
integrability. Multiplying omega by a finite constant also cannot
restore divergence. Thus every positive graph piece fails the OGE
condition in this low-order range.

## NGO4. The exact remaining scope

The computation requires sigma<theta<1/2. If sigma>=theta, the exponent
sigma/theta-1 in (NGO3.2) is nonnegative, and this proof does not give
a finite integral. No all-order Osgood-cover counterexample is claimed.

In particular, one should distinguish three assertions:

1. NHC excludes every positive Holder piece for all positive exponents.
2. This addendum excludes every concave Osgood-admissible piece for
   target orders 0<sigma<1/2, by choosing theta in (sigma,1/2).
3. A possible weaker graph regularity consequence of weighted currents
   at larger orders remains unproved and is not refuted here.

Both NHC and this addendum concern free transport. Positive stable
production, conditional restart concentration and a full receiving
source are absent. They must not be presented as counterexamples to
OGE itself, which assumes those actual-law properties, or to the
repository's authoritative classical Holder target.
