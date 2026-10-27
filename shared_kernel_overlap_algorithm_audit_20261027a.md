# Independent algorithm audit of the shared-kernel overlap diagnostic

Date: 2026-10-27. Reviewer: `/root/direct_hitting`.
Reviewed code, read in full through its main workflow:

- `shared_kernel_overlap_probe_20261027a.py`, blob
  `60e6da317443973bf696cca6749ca4bfb6faec09`;
- imported transition primitives in
  `fibre_occupation_bellman_probe_20261027a.py`, blob
  `41cbd2db554b109bf15d49262ca371fd8c250297`.

**Verdict: NO_GAP_FOUND in the stated finite-chain coordinate-ascent
algorithm.** This is not a continuum or global-optimization certificate.
An independent explicit-matrix check is saved in
`shared_kernel_overlap_direct_audit_20261027a.py` and its JSON output.

## SKA1. One policy and the finite Markov transition

At each time, phase state and positive increment bin, one bit chooses
the SAME coefficient for the two signs and for both populations. The
forward push uses this outgoing coefficient before moving mass to the
receiving velocity. It does not evaluate the coefficient at the receiver,
and does not symmetrize source and receiver. The tail bin also has one
common coefficient and sends both tail directions to the cemetery.

The worst-case outgoing probability is
`2 dt upper total_one_side <= cfl < 1`, including the optional
second-moment closure. Thus the explicit collision step is nonnegative
and substochastic on the alive phase states. Transport follows collision
and uses the RECEIVING velocity. Its pullback and pushforward are exact
matrix transposes. The spatial lattice is enlarged enough that no
reachable surviving path leaves it over the finite horizon, so the
material killing is at the velocity boundary and tail.

Both initial velocity weights are identical, from the same annulus-cell
intersection rule. Their spatial separation is rounded to the lattice
and the actual value is reported. The initial distributions, forward
occupancies, and objective may be used OFFLINE to optimize the common
policy; this is not an extra population label in the applied kernel.

## SKA2. The reverse sweep is a valid coordinate ascent

For a fixed decoder, denote the common future decoder value by W and
the future surviving-occupation value by S. At slice n the policy score
for one even increment pair is exactly

\[
 (\mu_n^1-\mu_n^0)\,\delta^2(TW)
 +b(\mu_n^1+\mu_n^0)\,\delta^2(TS),
\]

where T is the deterministic transport pullback and b is the survival
bonus. The positive bin rate and dt multiply this score and do not
change its optimizing sign. Choosing upper for a positive score and
lower for a negative score is the exact linear coordinate maximizer.
The separate increment choices at one slice enter additively in the
Euler transition, so they can be chosen simultaneously.

The sweep proceeds from the last slice backwards. When slice n is
updated, all slices earlier than n still use the old policy. Therefore
the OLD signed and total masses reaching n are exactly the masses for
the current hybrid policy. Already updated future slices are correctly
represented in W and S. This proves monotonicity for every slice update,
not only for the eventual decoder update. Changing past slices later
does not invalidate an improvement already made in that sequence of
hybrid policies.

The decoder update is the sign of each projected signed mass, including
the one common cemetery mass, and zero outside the observation window.
It exactly maximizes the bounded decoder objective for the resulting
forward laws. The two steps therefore give monotone coordinate ascent,
while retaining the explicit possibility of local maxima and policy
dependence on initialization.

## SKA3. Cemetery centering and survival have the stated meaning

The cemetery is absorbing and carries mass `1-alive_mass` for each
population. Its value is the accumulated future dead-state decoder
reward. Subtracting that scalar value from every alive state changes
the current reward to `reward-dead_reward` and gives zero exterior
receiving values, exactly as the code implements. The initial signed
total mass is zero, so the omitted common scalar contributes zero to
the signed objective. The survival value has zero cemetery reward
and adds one unit per observed alive time step.

The reported overlap identity follows from two unit probability laws
at every clock, including the cemetery. Killing both populations does
not by itself create total-variation separation. The additional bonus
2 charges each lost alive unit by 2, at least the largest possible
increase in the signed L1 decoder objective from moving that unit to
the cemetery. This discourages direct cheap-killing gains; it is not a
claim that the optimized chain has no exits or that physical overlap
alone is monotone. Physical common mass, survival, and cemetery common
mass are correctly reported separately.

## SKA4. Independent numerical reconstruction

The audit script builds a full dense transition matrix with an explicit
absorbing cemetery, using uncentered rewards. It compares that matrix
to the production forward pass and the centered backward value, then
reconstructs every hybrid policy in the reverse slice-update order.
The test uses four time steps, 37 spatial states, five velocities,
four positive jump bins, random common policies, bounded random
decoders on the observation window, and the second-moment closure.

The saved executed output records:

- row-sum error `2.22e-16`, with no negative transition probability;
- production/dense forward error `1.67e-16`;
- centered backward/uncentered dense objective error `2.22e-16`;
- reverse-slice gains `0`, `0.0292965`, `0.0709882`, `0.0767801`;
- total frozen-decoder policy gain `0.1770648`;
- subsequent decoder gain `0.2547262`.

These are small finite-model consistency checks, not repeated optimizer
sweeps and not evidence about a continuum limit.

## SKA5. Material limitations

The states and increments are discrete, the velocity domain kills, the
time step is explicit, and there is no cutoff-uniform convergence or
error bound. Omitting unresolved small jumps changes the continuum
operator. The optional second-moment closure replaces their second
moment by nearest-neighbor jumps and ties that coefficient to the first
resolved bin; it is a different finite model, not a proof that every
microscopic admissible control is represented. Exact lattice transport
does not remove these collision and limiting-model limitations.

The code transports with `dX=+V dt`; spatial reflection converts this
to the backward-sign convention in CSO and exchanges the symmetric
initial positions, preserving the kernel class and overlap quantity.
Finally, a positive overlap found after these searches is not a lower
bound over all admissible policies. The optimization and its checks
can diagnose a candidate separating mechanism or an implementation
mistake; they cannot certify the missing all-scale theorem.
