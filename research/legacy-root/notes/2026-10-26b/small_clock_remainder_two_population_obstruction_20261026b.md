# Two large frozen graph blocks do not control an arbitrarily fine small-clock remainder

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Discovery: the parent `/root/clock_hessian` proposed the two-branch spatial selection and the wrapped-Gaussian upper-domination improvement; this note reconstructs their combination with NKO and frozen Euler maps.
Status: proved auxiliary deterministic-clock obstruction. This is not a counterexample to the repository's Hölder target, to a near-extremal solution estimate, or to an estimate averaged over the full stable-clock law.

## SCR1. Statement

Fix a positive separation `a`, for example `a=1/8`. Given any sequence `epsilon_N -> 0`, there exist deterministic finite graph clocks and one common coefficient `c_N(r,x,v)`, smooth in `(x,v)` at every physical time, with

    sqrt(7/5) <= c_N <= sqrt(3),
    T_(r,x,v)(b)=c_N(r,x,v)b,

such that the two processes starting from `(0,0)` and `(a,0)` have the following properties.

* Each clock has two distinguished Brownian intervals of length exactly one, and only finitely many intervening Brownian intervals, whose lengths sum to at most `epsilon_N`.
* The intervening intervals occur in a physical-time cluster of length `d_N -> 0` following the first large interval. They are followed by exactly one unit of transport `dX=-V dr`, and then the final large interval. Within a Brownian interval, physical time and position are fixed and its map is frozen at the interval's prestate.
* At the endpoint, and at every operational time `s in [1/2,1]` in the final interval, the two spatial laws have overlap tending to zero. So do their phase laws, their normalized operational occupation laws over this last half-interval, and their joint `(s,X,V)` occupation laws.
* The reference controllability Gram at all these times is bounded above and below by fixed positive multiples of the identity. The same is true with the squared coefficient inserted.

Here the overlap of two probability measures is the total mass of their maximal common submeasure, equivalently `1 - TV` with `TV=sup_A |mu(A)-nu(A)|`. The two starts stay in one fixed compact set. The ellipticity constants, large-block lengths, transport separation and compact-start bound are independent of `N`; only the number and fine structure of the small blocks vary.

In particular, a uniform conditional two-population observability or overlap theorem cannot follow solely from these coarse clock data, even when every tail map is linear, odd, and uniformly bi-Lipschitz.

## SCR2. Opposite finite density cascades with arbitrarily small total noise time

Write `eta=1/8` and `U=dv/(2pi)` on the velocity circle. We use the explicit amplification from `noise_clock_krylov_obstruction_20261026.md`, NKO2–3, and spell out both signs. For a smooth positive density `p`, a phase function

    b(v)=cos(n v)                 or b(v)=cos(n(a-v)),

and a sign `e in {-1,+1}`, put

    Q=p(1-e eta b),   rho(s)=p+s Q'',
    A(s,v)=Q(v)/rho(s,v),   0 <= s <= n^(-2).

As `n` increases, with the relative first and second derivatives of `p` fixed,

    rho(n^(-2),v)=p(v)(1+e eta b(v))+o(1)p(v)

uniformly. The direct derivative bounds in NKO2 apply to either sign and either phase. In particular, make the relative error at stage `j` at most `(1-eta)2^(-j-4)` and retain

    7/10 <= A <= 3/2.

Starting both density constructions at `p_0=1/(2pi)`, choose the SAME increasing integers `n_j`, successively large enough for the relative derivative bounds of BOTH current densities, for

    n_j > 4 sum_(i<j) n_i,
    sum_(j<=N) n_j^(-2) <= epsilon_N.

There is no obstruction to the latter condition: require the stronger stagewise bound `n_j^(-2)<=epsilon_N 2^(-j)`. Define branch zero with `e=-1`, `b(v)=cos(n_j v)`, and branch one with `e=+1`, `b(v)=cos(n_j(a-v))`. Their exact diffusion terminal densities satisfy

    p_N^0 <= C R_N^0,
    R_N^0(v)=(1/(2pi)) product_j (1-eta cos(n_j v)),

    p_N^1 <= C R_N^1,
    R_N^1(v)=(1/(2pi)) product_j (1+eta cos(n_j(a-v))),

with one absolute finite `C=product_(j>=1)(1+2^(-j-4))`.

Set `Z_N(x)=sum_j cos(n_j x)`. The lacunarity removes every unwanted Fourier relation in the first and second moments. Consequently

    E_(R_N^0) Z_N(V)=-eta N/2,
    E_(R_N^1) Z_N(a-V)=+eta N/2,
    Var_(R_N^i) of the displayed statistic <= N/2.

Chebyshev gives error at most `C_1/N` for the respective events

    Z_N(V)<=-eta N/4,       Z_N(a-V)>=eta N/4.       (SCR2.1)

This argument concerns finite smooth cascades only. No infinite-product limit is used.

## SCR3. A common deterministic velocity start and the upper-domination point

At physical time zero first run one frozen interval of Brownian length one with map `T(b)=sqrt(2)b`. Both populations then have velocity `N(0,2)`. Its wrapped density `w` is smooth and bounded, so

    w <= C_0/(2pi)

for an absolute finite `C_0`. Each branch cascade has a positive linear transition operator on initial measures. Applying it to this measure inequality shows that its actual wrapped terminal density is at most `C_0 p_N^i`, and hence at most `C_0 C R_N^i`.

Therefore both conclusions (SCR2.1) hold for the actual branch diffusion, with failure probability at most `C_2/N`. Upper domination is essential here: it gives concentration with probability tending to one, stronger than the fixed positive concentration mass obtained from lower domination alone in NKO4.

All these diffusions can be run on the real velocity line with periodically extended coefficients. Their first two moments are bounded uniformly, since the initial variance is two, `2A<=3`, and their total noise time is at most `epsilon_N`.

## SCR4. Replacing each diffusion by finitely many frozen linear maps

For each fixed `N`, the two branch diffusion coefficients are smooth and globally Lipschitz in velocity within each of their finitely many stages, with finite constants that may depend on `N`. Use a common stage-aligned Euler mesh for both branches. On a mesh step of length `q_k`, replace the diffusion by

    V_(k+1)=V_k+sqrt(2A^i(s_k,V_k)) B_(q_k).

This is exactly one frozen odd linear tail map, with slopes in `[sqrt(7/5),sqrt(3)]`. The step lengths satisfy `sum_k q_k=sum_j n_j^(-2)<=epsilon_N`.

For completeness, the usual strong approximation here needs no uniform-in-`N` assertion. On each fixed stage, boundedness and Lipschitz continuity of the coefficient give the increment estimate `E|V_s-V_t|^2<=3|s-t|`; subtracting its stochastic integral from the Euler stochastic integral and applying the Itô isometry, the spatial Lipschitz bound, the time modulus of continuity, and Gronwall gives terminal mean-square error tending to zero with the mesh. Restart this argument at the finitely many stage boundaries. Both coefficients share one sufficiently fine mesh.

Write `D_N=sum_j n_j`, so `|Z_N(x)-Z_N(y)|<=D_N|x-y|`. Choose a tolerance

    zeta_N=eta N/(128 D_N).

Refine the common mesh until each coupled Euler terminal velocity differs from its diffusion terminal velocity by at most `zeta_N` except on an event of probability at most `1/N`. Thus the opposite signs in (SCR2.1) persist with a fixed smaller margin for the ideal Euler branches. This choice does not increase the sum of the `q_k`.

## SCR5. One spatially selected coefficient and a short physical cluster

Choose smooth cutoffs `chi_0,chi_1` with disjoint supports in the neighborhoods of radius `a/3` around `0,a`, respectively, each equal to one on the corresponding neighborhood of radius `a/4`. For Euler step `k` define the ONE coefficient

    A_k(x,v)=chi_0(x) A_k^0(v)+chi_1(x) A_k^1(v)
                                  +(1-chi_0(x)-chi_1(x)).

It is smooth in phase and lies in `[7/10,3/2]`. At that step use the common map `sqrt(2A_k(x,v)) b`. At the first and last large intervals use `sqrt(2)b`. Define the physical-time coefficient to take these prescribed values at the finitely many distinct jump times; it can be interpolated smoothly between them without changing the graph process or the bounds.

Place all small Euler intervals at distinct physical times in `(0,d_N)`, with the usual deterministic transport between them. During this cluster,

    sup_r |X_r-x_i| <= d_N sup_k |V_k|.

The velocity values at completed intervals form a centered-increment martingale, and

    E|V_terminal|^2 <= 2+3 epsilon_N,
    E sup_k |V_k|^2 <= 4(2+3 epsilon_N).

The same bound holds for the actual common-coefficient process, since its coefficients have the same bounds. Until the position leaves its radius-`a/4` zone, couple this process with the ideal branch Euler chain by the same Brownian increments. They agree exactly up to that exit. The exit probability is at most `C d_N^2/a^2`.

Choose `d_N>0` so small that this exit probability is at most `1/N` and

    P(|X_(d_N)-x_i|>zeta_N) <= C d_N^2/zeta_N^2 <= 1/N.

There is no constraint preventing this choice; there are only finitely many steps for each `N`. In particular choose `d_N<=1/N`.

After this cluster use exactly one unit of transport without intervening Brownian intervals. At the beginning of the final large interval,

    X=X_(d_N)-V_(d_N),

and hence it differs from `x_i` minus the ideal diffusion terminal velocity by at most `2zeta_N`, outside an event of probability `C_3/N`. For branch zero `Z_N(-V)=Z_N(V)`; for branch one the required statistic is `Z_N(a-V)`. Since `2D_N zeta_N=eta N/64`, (SCR2.1) implies

    P_0(Z_N(X)<=-eta N/8) >=1-C_4/N,
    P_1(Z_N(X)>=+eta N/8) >=1-C_4/N.               (SCR5.1)

## SCR6. Vanishing overlap, operational occupation, and a nondegenerate Gram

The sets

    E_N^-={x: Z_N(x)<=-eta N/8},
    E_N^+={x: Z_N(x)>=+eta N/8}

are disjoint. For any common submeasure `lambda` of the two spatial laws,

    lambda(R) <= P_0((E_N^-)^c)+P_1(E_N^-)
              <= P_0((E_N^-)^c)+P_1((E_N^+)^c)
              <= 2C_4/N.

During the last large interval position is fixed. Therefore this same estimate holds for spatial laws at every operational time in that interval. Projecting any common phase submeasure onto position proves the phase overlap bound. The same projection proves the bound for the normalized operational occupation measure over `[1/2,1]`, and for the joint occupation measure retaining `s`; for unnormalized occupation its mass is simply multiplied by `1/2`.

For the reference Gram at a final-interval time `s in [1/2,1]`, the first large interval alone contributes

    (-(1+d_N),1)(-(1+d_N),1)^T,

and the current part of the last interval contributes `s(0,1)(0,1)^T`. The remaining terms are positive semidefinite with total weights at most `epsilon_N` and transport ages in `[1,1+d_N]`. Thus `c I <= C_(N,s) <= C I`, with absolute constants for `d_N,epsilon_N<=1`. Inserting squared slopes between `7/5` and `3` preserves comparable bounds. Covariance nondegeneracy therefore does not explain or prevent the failure.

The fixed-finite-block theorem in `finite_graph_block_phase_observability_20261026b.md` is consistent with this result. Its lower density factor contains `(ell/L)^m`, where `m` is the number of frozen intervals. That number grows in this construction, and that factor is not uniform.

## SCR7. Exact limitation and continuation

This theorem disproves a deterministic-clock extension of finite-block overlap based only on two separated large intervals and the total length of the small remainder. It does not discard any interval of its specified finite clock. Its slopes are already canonical linear stable tail maps for their respective scalar amplitudes, but the prescribed finite clock is not a full stable clock.

In particular, a stable subordinator almost surely has additional microscopic intervals in every physical-time gap. Neither this proof nor an approximation of its finite clock gives a uniformly positive probability of these concentration patterns. A possible stable-clock observability theorem may still exploit an appropriately chosen event of probability bounded below independently of the coefficient and the number of microscopic scales. Establishing or excluding such an event is a separate obligation.

No solution color has been attached, no near-extremal source/energy budget has been verified, and no consequence for the exact Hölder target is claimed. The concrete lesson for that investigation is that small total operational duration is not, by itself, a perturbative hypothesis for phase observability when the spatial/velocity regularity constants of the coefficients are unrestricted.
