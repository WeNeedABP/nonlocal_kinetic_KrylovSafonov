# Independent audit of actual low-variation ranks

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `carrier_packing_actual_rank_low_variation.md`, blob
`82d8d9b9bb691e9f55334d223496cb44317ce28b`.
Verdict: **NO_GAP_FOUND** in RLV1--7 in their stated bounded-jump,
near-constant-small-row, buffered finite-moment scope.

## RVA1. Actual ranks and logarithmic total variation

Spatial PTC makes each CDF continuous and gives the deterministic,
uniform approximation |R_delta-R|<=C delta^beta. Weak continuity of
the spatial law and continuity of X give continuity of the actual rank.
Its uniform marginal uses the continuous-CDF probability transform,
not a rearrangement of the physical coupling.

For each positive delta the independent-copy differentiation of
R_delta is justified by the bounded mollifier and finite first velocity
moments. The AAP tube potential is applicable before velocity clipping:
its endpoint cost is C/q times a uniformly integrable fixed sub-stable
moment. Splitting at |Y|=r and taking r=delta,
q=1/log(1/delta) yields E TV(R_delta)<=C(1+log(1/delta)).
No bounded-velocity-only trace estimate was substituted here.

## RVA2. From logarithmic approximation to every p-variation

For increments of R in (2^(-j-1),2^(-j)], the approximation accuracy
2^(-j-3) makes the corresponding R_delta_j increment at least
2^(-j-2). Their number is therefore at most
2^(j+2)TV(R_delta_j), simultaneously for every finite partition.
The resulting geometric series proves the stated expected p-variation
bound for every p>1, with at most order (p-1)^(-2) near 1.

The interpolation inequality in RLV4 is also correct. Apply
V_p(f)<=osc(f)^(p-p_1)V_(p_1)(f) to f=R_delta-R, use the uniform
approximation, and bound V_(p_1)(R_delta) by a constant times its
total variation since the ranks lie in [0,1]. This proves convergence
in p-variation in probability, and of the displayed expected p-power
variation. Continuity and finite p-variation for p<2 imply zero
quadratic variation along every vanishing-mesh partition sequence.

## RVA3. Young current and the positive pressure sign

A square-integrable cadlag martingale has locally finite q-variation
for q>2; the greedy-oscillation proof uses optional isometry and a
dyadic sum with exponent q-2>0. Choosing p>1 with 1/p+1/q>1 makes
the continuous-rank Young integral against the velocity well-defined.
The smooth integrands psi(t,R) have the same required variation.

The smooth-rank product identity converges without a missing
stochastic term: phi(t,R_delta) converges uniformly, so its Ito
integrals against V converge in L2 under the bounded bracket density.
The endpoint products and deterministic-time terms converge in L1.
The p-variation convergence identifies this same limit with the Young
integral. In particular it is integrable and its expectation is the
right side of RLV5; uniform integrability of arbitrary Young sums is
not being assumed separately.

For compactly time-supported tests, if phi_m=psi and A_m=u,

    E integral V psi(t,R)dR
       =-integral u phi_t dt dm
       = integral A psi_t dt dm
       = integral psi dPi,

where Pi=-partial_t A. The m-boundary term is constant mean velocity
times a time derivative and vanishes. Thus the positive pressure sign
in RLV6 agrees with MAP/QHI. Uniform rank marginals likewise make
the UNWEIGHTED smooth rank current zero, including endpoint terms.

## RVA4. The whole-graph quantile commutator

The H1_t L2_m identity Q_t=u can be evaluated at the random right
endpoint rank on each deterministic partition interval, because that
rank has the uniform marginal. Its exceptional mass set has probability
zero. After subtracting the actual X increment and using the whole-graph
identity only in ordinary dt dP occupation, the absolute sum is bounded
by the stated integral of
|u(a,R_right(a))-u(a,R_a)|.

Both random mass arguments have uniform marginals for EVERY a. Hence
one L1(dt dm) approximation of u by a bounded continuous function pays
both errors. Continuity of R pays the remaining diagonal term. This
proves RLV7 with no regularity assumption on a Borel representative
of u and no illicit evaluation of the graph identity at a trace time.

## RVA5. Why the remaining metric issue is real

The same PTC estimate gives a useful but insufficient common metric
bound: for interior ranks m<m',

    Q_t(m')-Q_t(m)>=c (m'-m)^(1/beta),

with the usual one-sided quantile conventions. It follows because the
spatial interval between the quantiles carries at least m'-m mass,
whereas PTC bounds that mass by C times its length to beta.
For beta<1 this is a power greater than one. Zero variation in that
metric is compatible with any continuous path of finite p-variation
for all p>1, so it does not force R to be constant. If a uniform
linear spatial concentration bound beta=1 were separately available,
this argument would be substantially stronger; RLV/PTC do not supply it.

The unweighted distributional rank current cannot be multiplied by an
arbitrary Borel u. RLV's explicit free smooth/Cantor diagnostic remains
compatible with low rank variation and the quantile commutator. The
new actual lower-floor result is the regularity and the exact positive
current identity, not yet a source/trace renormalization theorem.
