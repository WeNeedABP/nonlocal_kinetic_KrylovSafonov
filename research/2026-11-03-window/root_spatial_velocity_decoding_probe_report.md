# Persistent spatial decoding of current velocity: a finite-model probe

Date: 3 November 2026. Author: /root.
Status: exploratory computation with an independently checkable discrete adjoint.
No global optimizer, continuum limit, graph occupation, or target counterexample is claimed.

## DV1. Why this experiment is different

The earlier same-field probe optimized terminal distinction between two immutable initial colors. Here one evolving probability law is used, and the question is how well its CURRENT bounded velocity features can be predicted from CURRENT position. The main objective averages that information over the positive time interval [1/2,1]. A separate terminal objective tests the distinction between persistent information and a one-time encoding.

The finite model is exactly the earlier periodic cutoff Markov model in communication_same_field_control_probe.py: position period 4; velocity period 8; positive upwind streaming; symmetric stable-quadrature velocity increments grouped in dyadic bands; departure-dependent controls in [1,16]. Every sign in a band uses the same coefficient, so increment evenness is retained in this finite model. Small unresolved marks and all outside marks are omitted, and velocity wraps periodically. These are material differences from the original problem.

The initial law is uniform on the finite phase grid. Under any constant coefficient it stays uniform, giving zero information about these velocity features from position. Optimization starts from the same reproducible focal-wave seed with a small random perturbation, not from the zero-gradient uniform-control point.

## DV2. Objective and exact discrete derivative

For h=1,2 set psi_h(v)=exp(2pi i h v/8). For a probability vector p(x,v), let

    rho(x)=sum_v p(x,v),
    m_h(x)=sum_v p(x,v)psi_h(v),
    b_h(x)=m_h(x)/rho(x),
    M_h=sum_x m_h(x).

The optimized score is

    J(p)=average_(h=1,2)
          [sum_x |m_h(x)|^2/rho(x)-|M_h|^2].

This subtracts unconditional velocity bias. Concentrating velocity in one arc without encoding it in position does not by itself improve this score. Its corresponding conditional risk is

    R(p)=average_h [1-sum_x |m_h(x)|^2/rho(x)].

Thus J+R is the marginal feature variance, average_h(1-|M_h|^2), rather than identically one. Perfect recovery of both features would give zero conditional risk, but positive risk for these two features is only a finite diagnostic; it is not a theorem about every Borel decoder.

At positive rho the exact derivative for each feature is

    dJ/dp(x,v)
       =2 Re[conjugate(b_h(x))psi_h(v)]-|b_h(x)|^2
          -2 Re[conjugate(M_h)psi_h(v)].

Let p_(n+1)=(Id+dt L_(a_n)^*)p_n. The backward variable receives this derivative at the sampled objective times and otherwise obeys the exact discrete adjoint update. The control derivative in a symmetric band b is

    dJ_total/da_(n,b,x,v)
                =dt p_n(x,v) [L_b q_(n+1)](x,v).

The code keeps q_(n+1) in this expression before adding the time-n running cost. A damped endpoint update with line search accepts only an objective increase. This is local ascent; there is no convexity or global optimality assertion.

The time-average objective uses equal left-endpoint quadrature weights on the selected grid times. The separately reported buffer risk averages all grid snapshots in [1/2,1], including the terminal snapshot. Their O(dt) quadrature distinction is retained rather than silently identifying the two.

## DV3. Saved results

All runs have contrast 16, horizon 1, and two circular features.

| sigma | grid x velocity | objective | accepted steps | optimized score | terminal risk | buffer snapshot-average risk |
|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | 32 x 33 | time average | 30 | 0.316622 | 0.726657 | 0.675027 |
| 1 | 32 x 33 | terminal | 30 | 0.444849 | 0.554564 | 0.782368 |
| 1 | 64 x 65 | time average | 30 | 0.315182 | 0.663128 | 0.674969 |
| 1 | 64 x 65 | time average | 100 | 0.410346 | 0.635947 | 0.583991 |
| 0.5 | 32 x 33 | time average | 100 | 0.283987 | 0.753924 | 0.703962 |
| 1.5 | 32 x 33 | time average | 100 | 0.375246 | 0.656604 | 0.617933 |

The terminal-optimized 32-grid field has better terminal decoding than its time-average counterpart, but substantially worse average risk on the observation interval. This exhibits the intended distinction inside the tested finite model. It does not compare global optima.

The 64-grid time-average search continues to improve between steps 30 and 100. Consequently the 30-step similarity between the two grids is not evidence of a stable continuum optimum. None of the optimized runs approaches zero risk; this is a statement about the saved controls, not a lower bound over all controls.

Changing sigma also changes the finite jump weights and timestep. Changing either grid changes the unresolved cutoff, streaming diffusion, velocity wraparound and control space simultaneously. No Holder exponent, regularity threshold, or monotonicity in sigma is inferred.

## DV4. Verification and reproducibility

Each run performs an independent central directional finite-difference check at its interior seeded control before optimization. Across the six outputs, the largest absolute gradient discrepancy is 1.22e-13. All time-snapshot mass errors are at most 2.23e-16; all probabilities stay positive; controls stay inside [1,16]. The feature variance identity agrees to floating precision. The Euler maximal exit probability is at most 1/2 in every run, so positivity and mass preservation also follow algebraically from the finite stochastic update.

Script: root_spatial_velocity_decoding_probe.py, Git blob
f64ca494e7129a83fbec28661d10c5bb6b601d8a.
It imports the previously audited communication_same_field_control_probe.py.
Every JSON contains both code SHA256 values, the complete objective curve, accepted steps, time statistics, parameter/omission ledger, numerical checks, and final control-array hash. Controls can be reproduced deterministically from the recorded seed and command; no unrecorded optimizer state is required.

Example:

    python -B research/2026-11-03-window/root_spatial_velocity_decoding_probe.py \
      --nx 64 --nv 65 --sigma 1 --contrast 16 --iterations 100 \
      --objective time_average \
      --output research/2026-11-03-window/root_decoding_s1_c16_n64_average_100.json

The six outputs are root_decoding_s1_c16_n32_average.json,
root_decoding_s1_c16_n32_terminal.json,
root_decoding_s1_c16_n64_average.json,
root_decoding_s1_c16_n64_average_100.json,
root_decoding_s05_c16_n32_average_100.json, and
root_decoding_s15_c16_n32_average_100.json.

The mathematical next step remains an actual full-row estimate on time-averaged conditional velocity information or the original source/current trace. This finite computation neither supplies nor disproves that estimate.
