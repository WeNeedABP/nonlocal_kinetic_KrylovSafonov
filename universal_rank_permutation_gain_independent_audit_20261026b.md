# Independent audit of the universal separated-rank strict gain

Date: 2026-10-26. Reviewer: `/root/alternative_analysis/flatness_independent`.
Verdict: **NO_GAP_FOUND in the stated one-angle auxiliary example**.

Frozen candidate: `universal_rank_permutation_gain_20261026b.md` (URG),
author `/root/alternative_analysis`, Git blob
`a50b1ea53c6e2f9494172870597ccceaba00530c`.
The complete source was read. RPA was previously read completely at
`bbe27bedefc71c904113fb83c2c15141ff24bb2e`. The reviewer authored the
independent reconstruction of the parent's concrete contrast-two RPG
example at `ff1ddbe87b858dde3a9f3652c6278f5777930046`; this ownership
overlap is explicit. The universal parameter choice and candidate were
supplied by the URG author and are independently checked here.

## Strict interval ordering

For sigma in (0,2), a>0 and A>=a, set l=a^(1/sigma), h=A^(1/sigma)
and r(q)=(sigma q)^(-1/sigma). There always exists m>0 with
1+m<2^sigma. The choice Q>3^sigma(A/a)(1+m) implies Q>1+m, so the
low/high bins are disjoint and their middle bin has positive length.

Raising positive quantities to the power sigma verifies the exact
equivalence

    Q>3^sigma(A/a)(1+m)
                  iff 3h r(Q)<l r(1+m).

It follows that Z_0=2h r(Q)<D_min=l r(1+m)-h r(Q), with D_min>0.
The middle strict inequality follows explicitly from

    D_max-D_min
       =h[r(1)+r(Q)]-l[r(1+m)+r(Q+m)]
       >=l[r(1)-r(1+m)+r(Q)-r(Q+m)]>0.

Finally r(1)<2r(1+m) is equivalent to 1+m<2^sigma, so
D_max<h r(1)<2h r(1+m)=S_0. Thus all four quantities have the
claimed strict ordering, including the equal-contrast case A=a.
These strict gaps allow an even smooth plateau g with the exact
zero and negative regions asserted in URG1.

## Actual and robust gains

The stable inverse-tail enclosure puts every low/high absolute
difference in [D_min,D_max]. Thus its difference centered cost is
exactly -2, while its sum centered cost is at least -2. Both product
blocks consequently have exact selected cost -2 and total action -4m.
The old high-diagonal difference and sum are at most Z_0 in magnitude,
so their costs are zero. The old low-diagonal cost is bounded below
by -2. This proves the uniform actual improvement of at least 2m
for EVERY actual measurable kernel pair. No rankwise adversary
realizability or quantile-independence assumption is involved.

Every same-rank low robust envelope is nonpositive, and its admissible
witness x=y=h r(q) has difference zero and sum at least S_0. Its
value is therefore exactly zero. The high robust envelope is also
zero, while both full cross-rectangle envelopes are exactly -2.
The chosen feasible matrix thus drops its robust upper objective by
exactly 4m. An optimized LP can only improve that upper certificate;
no dual lower bound or sup/inf interchange is being used.

Both rank marginals retain the same Lebesgue masses. Central pairing
keeps the physical proposal mass 2|B| and cancels compensation. The
cutoff condition eta<[a/(sigma(Q+m))]^(1/sigma) is exactly the strict
positive-tail-mass condition F_i(eta)>Q+m. Hence all modified band
quantiles are actual original quantiles, and the existing finite
SCI interlacing applies without a new small-jump error on the band.

## Homogeneous embedding and scope

All tested sum/difference marks are bounded by 2h r(1), so a profile
equal to 2+g on a neighborhood of that interval preserves every
computed centered cost. Positive smooth interpolation to |z|^beta
is possible for every beta in (0,sigma). The displayed G has degree
beta under (Y,V)->(s^(1+sigma)Y,sV). Near Y=0,V!=0 its tail formula
is exactly |V|^beta, establishing smoothness across that seam; the
usual growth bound gives continuity at the joint origin. The full
remainder generator is integrable because beta<sigma.

The result is a parameter-dependent nonconvex cost at ONE angular
point, with a strict uniform additional coupling gain. It proves no
globally negative generator or single contracting profile valid at
all angles, and no target Holder theorem. Those limitations are
stated correctly. No repair was required during this audit.
