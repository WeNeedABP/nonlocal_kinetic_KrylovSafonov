# The separator microperiod may also make its normalized Holder ratio vanish

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: elementary supplementary calculation, self-checked.
Input: SSC1--3 in `stationary_receiver_separator_source_cost_20261026b.md`
at blob `d9bd7b839ae2caf20185cc1148102b5dafc53ca7`.

Fix 0<beta<min(sigma,1). For each finite N, SSC supplies a fixed smooth
periodic separator g_N and f_N(v)=g_N(v/epsilon_N), with 0<=f_N<=1.
Its Euclidean Holder seminorm on any fixed bounded kinetic cylinder is
at most

    [f_N]_(C^beta)<=epsilon_N^(-beta)[g_N]_(C^beta(R)).

The periodic global seminorm on the right is finite for this fixed N.
SSC3 supplies ||h_N||_(L-infinity(Q))>=c epsilon_N^(-sigma), with c
independent of N. Consequently

    ||f_N||_(C^beta(Q')) /
       (||f_N||infinity+||h_N||infinity)
       <=C[epsilon_N^sigma
              +epsilon_N^(sigma-beta)[g_N]_(C^beta(R))].      (SNR1)

For each fixed N this tends to zero as epsilon_N tends to zero. Every
ASB concentration/mixing condition and SSC microscopic-averaging
condition persists for all sufficiently small epsilon_N. We can
therefore additionally impose that the right side of SNR1 is <=1/N.
The same sequence still has concentrated receiver exits and an
order-one initial/invariant color gap, but its normalized C^beta ratio
then vanishes rather than diverges.

One may make this simultaneous for every beta in (0,min(sigma,1)).
Enumerate a countable increasing sequence beta_j tending to min(sigma,1)
and, at stage N, impose SNR1<=1/N for j<=N. For any fixed smaller beta,
choose beta_j>beta and use the elementary bounded-domain Holder
embedding; its constant is independent of N. This diagonal refinement
is permitted because every stage imposes only finitely many smallness
conditions on the freely chosen microperiod.

This concerns this deliberately further-refined family. It does not
prove a uniform estimate for arbitrary stationary colors or arbitrary
choices of microperiod, and says nothing decisive about nonstationary
solution-specific colors. It quantifies why the phase-law obstruction
can coexist with well-behaved normalized solution ratios.
