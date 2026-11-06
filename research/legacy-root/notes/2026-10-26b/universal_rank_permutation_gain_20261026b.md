# Separated rank bins give a strict gain at every fixed stable contrast

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: exact auxiliary derivation; separate review requested.
This generalizes the independently reconstructed contrast-two example
RPG in `robust_rank_permutation_strict_gain_20261026b.md`, Git
`ff1ddbe87b858dde3a9f3652c6278f5777930046`, using the same RPA control.
The receiving cost is constructed for the chosen parameters and one
angular point. No global kinetic Lyapunov inequality is claimed.

## URG1. Strictly separated mark ranges

Fix 0<sigma<2 and 0<a<=A<infinity. Put

    l=a^(1/sigma), h=A^(1/sigma),
    r(q)=(sigma q)^(-1/sigma).

Choose m>0 with 1+m<2^sigma, and choose

    Q>3^sigma (A/a)(1+m).

The low and high rank bins I_L=[1,1+m] and I_H=[Q,Q+m] have the
same mass m. The middle of B=[1,Q+m] is left on the old same-rank
QSR policy. Every admissible actual quantile satisfies
l r(q)<=x_i(q)<=h r(q). Hence the low/high physical ranges give

    D_min=l r(1+m)-h r(Q),
    D_max=h r(1)-l r(Q+m),
    |x_low-x_high| in [D_min,D_max].                (URG1.1)

Define Z_0=2h r(Q) and S_0=2h r(1+m). The parameter choices imply

    0<Z_0<D_min<D_max<S_0.                          (URG1.2)

Indeed Q>3^sigma(A/a)(1+m) is exactly 3h r(Q)<l r(1+m), proving
Z_0<D_min. Monotonicity of r and h>=l give D_max>D_min. Finally
1+m<2^sigma gives h r(1)<2h r(1+m)=S_0, while D_max<h r(1).

Choose an even smooth function g with -1<=g<=0, equal to zero for
|z|<=Z_0 and |z|>=S_0, and equal to -1 on [D_min,D_max] and its
negative reflection. The strict gaps in (URG1.2) permit smooth plateau
cutoffs. At W=0 its centered cost is Delta_zg(0)=2g(z).

## URG2. Uniform actual gain and robust-envelope gain

Exchange all rank mass between I_L and I_H using the two RPA product
blocks of mass m each; keep the middle and outside B unchanged. Every
cross difference lies on the negative plateau, so its selected centered
cost is exactly -2. The new selected-bin action is therefore -4m.

On the old high diagonal, both difference and sum marks have magnitude
at most Z_0, so the old action there is zero. Every low diagonal centered
cost is at least -2. Thus the old selected-bin action is at least -2m,
and for EVERY actual admissible kernel pair,

    R_new g(0)<=R_QSR g(0)-2m.                     (URG2.1)

This statement uses the full actual quantiles. There is no assumption
that independently chosen rankwise extrema are jointly realizable.

For the same-rank robust upper envelope on I_L, the allowed witness
x=y=h r(q) has difference zero and sum at least S_0. Its cost is zero,
while all costs are nonpositive. The low robust envelope is therefore
exactly zero, as is the high one. Both cross rectangle envelopes are
exactly -2 by (URG1.1). Consequently the chosen feasible robust matrix
objective improves by exactly 4m relative to its diagonal competitor.
The actual uniform gain 2m and robust-objective drop 4m are distinct.

The matrix preserves both rank marginals, and its central physical
proposal mass is still 2|B|. A microscopic SCI cutoff satisfying
eta<[a/(sigma(Q+m))]^(1/sigma) leaves all band quantiles exact.
Only a finite part of the existing remainder intensity is rearranged.

## URG3. Positive homogeneous embedding and scope

Choose 0<beta<sigma. All selected diagonal and cross relative marks
are bounded by 2h r(1). Take a positive smooth even phi equal to 2+g
on a neighborhood of that whole receiving interval, and equal to
|z|^beta sufficiently far out, with a positive smooth interpolation.
Then

    G(Y,V)=|Y|^(beta/(1+sigma))
                 phi(V/|Y|^(1/(1+sigma)))   for Y!=0,
    G(0,V)=|V|^beta

is positive off the joint origin, smooth there, and homogeneous under
(Y,V)->(r^(1+sigma)Y,rV) with degree beta. Near Y=0,V!=0 it is
literally |V|^beta; its full remainder action is integrable because
beta<sigma. At (Y,V)=(1,0) the same gains (URG2.1) and 4m persist,
since the additive constant cancels from every tested centered cost.

Thus central rank permutations strictly enlarge the useful actual
control class over same-rank sign selection at EVERY fixed positive
stable order and finite contrast, for an appropriate smooth nonconvex
cost slice. This gives no globally negative generator, no fixed saved
profile certificate, and no target Holder conclusion. The proof is a
uniform strict-gain example, not a replacement for those obligations.
