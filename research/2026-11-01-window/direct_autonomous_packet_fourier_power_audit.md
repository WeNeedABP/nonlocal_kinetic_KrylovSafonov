# Independent audit of the elementary autonomous packet bound

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_autonomous_packet_fourier_power.md`, Git blob
`68be7016991f949ebf1ffd08309b5196eac5e9c4`.

**Verdict: PASS.** AFP1 is a valid constant-temporal-phase average for
the stated actual law. AFP2 correctly converts it into an all-orders
autonomous packet bound. The candidate appropriately records that POA
now gives a stronger exponent for packets.

For `g_e(z)=z/(e^2+z^2)`, scaling gives
`||g_e||_infinity<=C/e` and `||g_e''||_infinity<=C/e^3`.
The symmetric second-difference formula with the actual upper stable
row bound yields `||L_K g_e(n.v)||_infinity<=C e^(-1-sigma)` by
splitting increments at `|w|=e`. No coefficient derivative or frozen
row is used. The bounded test `exp(i k n.x)g_e(n.v)` has bounded
transport derivative because `z g_e(z)=1-h_e(z)`, and its collision
generator is bounded. Localization therefore gives the stated exact
martingale identity without a velocity moment assumption.

Uniform projection concentration with exponent `0<beta<2` bounds
`E h_e(n.V_t)` by `C e^beta`: the annular sum has ratio exponent
`beta-2<0`, and the region beyond unit velocity contributes at most
`e^2`. Choosing `e=k^(-1/(beta+1+sigma))` balances the collision and
concentration terms. The endpoint term is smaller, proving AFP1.

For the autonomous positive majorant, the same frequency process is
used for every horizon. Its survival probability is nonnegative and
nonincreasing in the horizon. Thus its value at time `h` is bounded
by `2/h` times the positive average over `[h/2,h]`. Domination then
transfers the power to every original initial probability and all
terminal times at least `h`.

Autonomy is essential to this monotonicity step. The exponent supplied
here does not in general imply spatial L2 density, and no full phase
regularity or arbitrary-row Holder result is asserted.
