# Ballistic write selectors and a period-free static-residence budget

Date: 2026-10-26. Authors/provenance: `/root/clock_hessian/general_prior_passive` derived the ballistic selector and independently reconstructed the residence proofs. `/root/clock_hessian` discovered the period-free two-population residence bound and the thin-set refinement below.
Status: proved scoped actual-law estimates. They do not exclude recovery using correlated spatial information or construct a fixed-horizon relay.

Input: `spatial_to_velocity_full_kernel_write_20261026b.md`, frozen `8ffe8ae0b42bb625c41d5dd6ddc4844e228ff194` (XVW). Its chosen Doeblin mixing time is SUFFICIENT, not a necessary minimum writing time. Sending all finite-shell frequencies to infinity can speed microscopic writing at a fixed nominal period. BWR2 below avoids any inference from that sufficient clock choice.

## BWR1. A ballistic selector removes the initial-velocity drift restriction

In the XVW write interval `[0,tau]`, replace each spatial gate `chi_i(X_r)` by `chi_i(Y_r)`, where `Y_r=X_r+rV_r`. The coefficient remains one deterministic function of the current physical time and phase. Between velocity jumps, `X'=-V` makes Y constant. At a velocity jump w at age r, `Delta Y_r=r w`. Thus Y starts at the initial position independently of the initial velocity.

For every full even stable-comparable original kernel, the large-jump/small-martingale argument with these weighted increments gives

    P(sup_(r<=tau)|Y_r-Y_0|>=b)
       <=min(1,C b^(-sigma) integral_0^tau r^sigma dr)
       <=min(1,C tau^(1+sigma)b^(-sigma)).           (BWR1.1)

Indeed jumps with `|r w|>b/4` have expected count at most `C b^(-sigma) integral r^sigma dr`. The compensated remaining Y jumps have quadratic-variation expectation at most `C b^(2-sigma) integral r^sigma dr`; evenness cancels the finite-annulus compensator. Doob proves the bound. All microscopic activity is retained.

While Y remains in its radius-a/4 branch core, the velocity generator is the corresponding IM finite-shell branch. XVW2's actual same-kernel classification error remains

    C/N+2exp(-gamma tau rho^(-sigma))
                         +C tau^(1+sigma)a^(-sigma),   (BWR1.2)

now for every initial velocity or initial velocity law, without `tau|V_0|<<a`. Phase mixing is uniform in its initial phase. The smooth finite-rate Duhamel argument still supplies a local classical zero-source predictor. Time continuity of the gates is local in phase; bounded-tail domination supplies the local generator identity.

This residence scale is sharp up to constants for the interval-gate architecture. If the assigned Y core has length at most a, every velocity jump with `|r w|>a` leaves it. The rate is at least `c(r/a)^sigma`. Thus

    P(Y remains in its core through tau)
       <=exp[-c a^(-sigma) tau^(1+sigma)].           (BWR1.3)

Survival at least `1-e`, for small e, forces `tau<=C e^(1/(1+sigma))a^(sigma/(1+sigma))`. This is a residence bound for that gate, not a universal encoding-duration theorem. The retained information is the correlated shear `X+rV`, not literally X alone.

## BWR2. Period-free two-population residence loss

Consider two actual kinetic laws under ONE full even kernel with fixed stable bounds. Initial positions may differ; both initial velocities equal the same deterministic v0. Let the write last `tau>=0` and the read last `t>0`. Let `E_0,E_1` be ANY fixed disjoint Borel velocity sets. Define p_i as the probability of failing to remain in E_i throughout the read, counting an initial read state outside E_i as failure. Then

    max(p_0,p_1)>=c t/(tau+t).                       (BWR2.1)

Consequently, if both residence probabilities are at least `1-e`, for small e, then

    t<=C e tau.                                    (BWR2.2)

No projected Markov property, periodicity, thinness, or position independence is assumed.

Proof. Put `T=tau+t`, choose a sufficiently large structural A, and let `R=A T^(1/sigma)` and `B=[v0-R,v0+R]`. The original stable maximal estimate gives separately for both populations

    P_i(sup_(r<=T)|V_r-v0|>R)<=1/4.                (BWR2.3)

Disjointness implies that for at least one index i, `|E_i intersect B|<=R`. Put `D=B minus E_i`, so `|D|>=R`. From every v in B the original kernel dominates

    Q(v,dz)=lambda (2R)^(-1-sigma)1_B(v)1_D(z) dz.

Its active rate is `mu=lambda (2R)^(-1-sigma)|D|>=c R^(-sigma)`, since all these destinations have `|z-v|<=2R`. Represent it by independent rate-mu proposals to a uniform point of D, accepted when V lies in B. The residual is nonnegative and uses the equivalent original principal-value/compensating-drift convention. This decomposes the same law.

Before the first read exit, every accepted Q mark causes exit. Its stopped count is at most the exit indicator. The compensator therefore gives

    p_i >=mu integral_read P_i(no earlier exit,V_(r-) in B)dr
        >=mu t(3/4-p_i).                            (BWR2.4)

The second inequality uses (BWR2.3) and the bound p_i on every earlier-exit probability. Hence `p_i>=(3/4)mu t/(1+mu t)`. Since `mu t>=c A^(-sigma)t/T` and `t/T<=1`, this proves (BWR2.1). Rearrangement yields (BWR2.2) for `e<c/2`.

The class may be the repository's explicit full-activity finite-remainder laws. More generally the proof applies to any existing law with the stated jump compensator and maximal estimate; it does not assert existence of arbitrary rough limiting laws. Constants are independent of microscopic cutoff and shell count.

### BWR2a. Arbitrarily moving temporal velocity codes

The same conclusion holds for deterministic measurable families `E_0(u),E_1(u)` that are disjoint at every read age u and independent of position. Let p_i count the first failure to remain in the assigned moving set. With the same B and R as above, set `D_i(u)=B minus E_i(u)`. At each age,

    |D_0(u)|+|D_1(u)|>=2R,     |D_i(u)|<=2R.

For population i use the dominated finite component

    Q_i(u,v,dz)=lambda(2R)^(-1-sigma)1_B(v)1_(D_i(u))(z)dz.

It is a decomposition of that population's unchanged original kernel; the two analysis decompositions need not coincide. Every accepted mark before a prior failure causes failure. Thus, with `c_R=lambda(2R)^(-1-sigma)`,

    p_0+p_1
       >=c_R integral_read sum_i |D_i(u)|
                         P_i(no earlier failure,V_(u-) in B)du
       >=2c_R R t [3/4-(p_0+p_1)].

Rearrangement gives `p_0+p_1>=c t/(tau+t)`, and hence the same maximum-error and `t<=C e tau` conclusions after changing constants. Movement of the code between jumps can only add failures. This permits arbitrary temporal code changes; dependence of the assigned sets on position is not covered, because the two source positions would no longer share the same pair of complements D_i(u).

## BWR3. Thin periodic sets have a stronger local hazard

Suppose an assigned velocity set E has period P and measure fraction `0<m<=1/4`. At every source v put `R=mP`. The annulus `R<=|w|<=2R` has length 2R and lies in an interval of length `4R<=P`. At most `mP=R` of its destinations belong to E, because any interval of length at most P contains at most one period's E mass. At least R of its destinations therefore lie outside, giving original exit rate

    lambda(2R)^(-1-sigma)R>=c(mP)^(-sigma).          (BWR3.1)

Uninterrupted residence for time t consequently has probability at most

    exp[-c t(mP)^(-sigma)].                         (BWR3.2)

This also applies to a measurable family `E(r,x)` with the same period and uniform upper measure fraction m. At a velocity jump its time and position do not change, so the same bound holds at every alive source. Movement of the assigned set between jumps adds possible first exits. Later re-entry or information recovery is not estimated.

## BWR4. Local geometry of the standard IM2 Riesz decoder

Write the IM2 decoder as

    S_N(z)=sum_(j=1)^N[-cos(n_j z)],
    E_N={z:S_N(z)>m_*N/2},

where `m_*>0` is its fixed microscopic bias and `n_(j+1)>2n_j`. Fix `theta in (0,m_*/2)` and `k=floor(theta N)`. Every real interval J of length `ell=1/n_(k+1)` satisfies

    |E_N intersect J|/ell<=C_theta/N.               (BWR4.1)

Indeed the first k summands contribute at most k. On E_N the remaining sum `F=sum_(j>k)-cos(n_j z)` exceeds `(m_*/2-theta)N`. On any such J,

    (1/ell)integral_J F^2 dz <=(N-k)/2+C.

The diagonal errors are bounded by `C sum_(j>k)(ell n_j)^(-1)`. The off-diagonal errors are bounded by `C sum_(j>k)(j-k)/(ell n_j)`, since `|n_j-n_i|>=n_j/2` for i<j. Both are bounded geometric series, uniformly in J and the frequency gaps. Chebyshev proves (BWR4.1).

After velocity scaling by rho, every interval of length `ell_v=rho/n_(k+1)` contains at most `C_theta ell_v/N` of the assigned set. For large N take `R=C_theta ell_v/N`, enlarging the fixed constant if needed. Then `4R<=ell_v`; at most R of the annulus `R<=|w|<=2R` lands in the assigned set. The original exit intensity is at least

    c_theta (N n_(k+1)/rho)^sigma.                 (BWR4.2)

The same bound holds for shifted decoders. This strengthens a hazard based only on nominal period or Haar measure, but does not prove a matching lower bound on actual transient writing time. BWR2 needs no such matching estimate.

## BWR5. Exact relay implication

XVW/BWR1 writes a bit unconditionally under one full kernel and admits a short-time zero-source predictor with small original energy. A following KTP-style comparison requiring uninterrupted residence in two fixed disjoint velocity branches must obey BWR2 regardless of microscopic writing speed. It cannot justify a long read following a very short write with vanishing error.

First-exit residence is stronger than successful final decoding. A process may leave its assigned velocity set and later restore the label from correlated spatial information. None of these bounds excludes that recovery. A fixed-horizon relay must track it explicitly instead of treating static branch agreement as preserved information.
