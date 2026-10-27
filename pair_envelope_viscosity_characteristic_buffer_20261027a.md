# Viscosity passage and a characteristic buffer for the pair envelope

**Date:** 2026-10-27.  
**Status:** auxiliary written proof, author checked; no complete kinetic regularity result.  
**Inputs:** BPE in \`buffered_pair_envelope_parabolic_20261027a.md\`; ELC in \`full_dimensional_elliptic_levy_coupling_20261027a.md\`; the audited TVA construction and its explicit receiving-set addendum \`two_sided_approximation_receiving_compacts_20261027a.md\` (TRC).  
TRC was read in full at blob \`2d24c74775559c122ae5a6a56065a4d7b00a1d0d\`.

## VCB1. A bounded viscosity input needs no sharp classical approximants

Let \(u_1,u_2\) be bounded continuous functions on a time/spatial strip
with all receiving velocities. Suppose each satisfies the viscosity
Pucci sandwich with source size \(H\) on the needed receiving region,
and suppose the exact comparison (BPE1.2) holds for their values.
Assume a compact spatial-pair set \(D\), a fixed receiving-velocity
region, and the cost/profile bounds of BPE2.

Then the floored envelope \(\bar F\) obeys the same viscosity upper
inequality as BPE2.3. Here the original \(\lambda,\Lambda\) may be
converted to or from TVA's harmless fixed-order factor \(2-\sigma\).

**Proof.** Use TRC separately for the two inputs, with one fixed
equation neighborhood containing the projections of \(D\) and the
receiving velocities under consideration. Independently exhaust all
receiving velocities by compact approximation sets. This gives
classical \(w_{i,n}\to u_i\) locally uniformly on the whole continuity
strip, with uniform global bounds, and realizing kernels/source bounds
on the fixed equation neighborhood.

Form \(F_n,\bar F_n\) using these approximants, the same cost, the same
spatial set, and the same floor. On every compact pair-velocity/time
set the envelopes converge uniformly, because taking a maximum over
the fixed compact set \(D\) is 1-Lipschitz in the uniform norm.
At any bounded receiving state, the approximation also gives
\[
 w_{1,n}(t,x,v)-w_{2,n}(t,y,u)-P_\alpha(x-y,v-u)
 \le \epsilon_n,\qquad \epsilon_n\to0,
\]
uniformly over \(D\). A boundary winner therefore has value at most
\(-\alpha B+\epsilon_n\). For all sufficiently large \(n\), it cannot
win above the floor \(-\alpha B/2\).

The classical proof of BPE2 now applies locally to \(\bar F_n\).
It never needed a global sharp bound for the approximants: the sharp
bound was used only to exclude a boundary winner at the current
bounded receiving state. For nonlocal increments, the comparison
\(\bar F_n\ge g_n\) follows directly from the definition of the envelope,
including at arbitrarily large receiving velocities.

All \(\bar F_n\) have a uniform lower bound given by the floor and a
uniform upper bound given by
\(\|w_{1,n}\|_\infty+\|w_{2,n}\|_\infty\), because the cost and the
localization are nonnegative. Thus their full stable tails are uniformly
bounded. Local uniform convergence and a finite-radius/tail split give
weighted tail convergence in the \(2d\) pair-velocity variables.

For completeness, take a strict smooth upper test of \(\bar F\).
Nearby maxima of \(\bar F_n-\phi\) give convergent contact points.
If the limiting value is above the floor, the preceding boundary gap
puts their winners in the interior. For every fixed sufficiently small
joint-jump splitting radius, use \(\phi\) on the inner ball and
\(\bar F_n\) on its complement. The inner integral converges by smoothness;
the outer integral converges by local uniform convergence and the
uniform tail bound. The explicit Pucci formula is Lipschitz in the
second difference, so the same convergence holds for the extremal.
This passes the upper inequality. At the floor itself, the direct
constant-branch argument in BPE2 applies. This proves the claim.

In particular no unproved simultaneous viscosity sum theorem, no
preservation of the sharp seminorm by smoothing, and no artificial
common original kernel is required.

## VCB2. Global growth, clipping, and the ZEP interface

Suppose now that the inputs are continuous ancient viscosity profiles
with a common growth bound
\[
 |u_i(t,x,v)|\le C(1+|t|^{1/\sigma}
                      +|x|^{1/(1+\sigma)}+|v|)^\alpha,
 \qquad 0<\alpha\le\alpha_0<\sigma,                   \tag{VCB2.1}
\]
on the finite time/spatial patches used in the envelope, and satisfy
the zero-source sandwich there at every velocity. The ZEP profiles
have this bound, after fixing a finite base patch.

Use the same scalar clipping map
\[
 \mathsf c_M(a)=\max(-M,\min(M,a))
\]
for both inputs. Since this map is nondecreasing and 1-Lipschitz,
\(a-b\le P\), \(P\ge0\), implies
\(\mathsf c_M(a)-\mathsf c_M(b)\le P\). Hence clipping preserves
the exact sharp pair comparison.

For a large \(R\), choose \(M_R=C_1R^\alpha\) so that the clipped
functions \(u_{i,R}\) agree with \(u_i\) on the chosen time/spatial
patch and on \(|v|\le2R\). At receiving velocities in a fixed compact
set, the changed values then involve only \(|j|\gtrsim R\). Direct
tail integration yields
\[
 |L(u_{i,R}-u_i)|
 \le C\int_{|j|\gtrsim R}|j|^\alpha|j|^{-d-\sigma}\,dj
 \le C R^{\alpha-\sigma}.                            \tag{VCB2.2}
\]
The constant is uniform for \(\alpha\le\alpha_0<\sigma\).
The same estimate applies to viscosity patched evaluations, since the
clipping is inactive in a whole receiving neighborhood. Thus the
bounded clipped inputs obey the sandwich with
\(H_R=CR^{\alpha-\sigma}\).

Apply VCB1 at each fixed \(R\). The resulting floored envelopes satisfy
the desired inequality with an additional \(2H_R\).
They converge locally uniformly to the unbounded-input envelope, and
all of them lie in the **same** interval
\([-\alpha B/2,0]\), by the preserved sharp comparison.
Therefore their joint-velocity tails converge by dominated convergence.
Let \(R\to\infty\), again using the explicit patched Pucci formula.
The additional source tends to zero.

This establishes BPE's envelope inequality directly for the global
viscosity profiles under its geometric cost and localization hypotheses.

The order of operations matters: first fix the clipping radius and use
TRC's bounded-input tail convergence, then remove the clipping with
(VCB2.2) and the bounded floor. A single unjustified global uniform
approximation of an unbounded ancient profile has not been used.

## VCB3. Time caps and fixed time lags

All TVA approximations above are made on compact time intervals strictly
inside the ancient equation region \(t<0\). The resulting envelope
inequality therefore holds for every negative common time.

If \(\bar F\) has its designated contact at the terminal time zero,
apply the ordinary parabolic point estimate on cylinders ending at
\(-\delta<0\). Continuity gives values of
\(G=-\bar F\) in their later halves tending to \(G(0,V_*)\).
Letting \(\delta\downarrow0\) gives the same estimate on the desired
backward cylinder. No future extension or equation at positive times
is needed.

For two original times separated by a fixed \(\tau\le0\), take
\(u_1(t,x,v)=u(t+\tau,x,v)\) and \(u_2(t,y,u)=u(t,y,u)\).
The cost supplied by ZEP's sharp seminorm is
\[
 P_{\alpha,\tau}(x,y,v,u)=
 \left(
 |\tau|^{8/\sigma}+|v-u|^8+
 |x-y-\tfrac{\tau}{2}(v+u)|^{8/(1+\sigma)}
 \right)^{\alpha/8}.                                \tag{VCB3.1}
\]
It is independent of the common time \(t\). Use this cost, rather than
the same-time cost, in the envelope.

On a region where its base gauge is bounded below by \(c_0>0\), the
same profile estimates hold:
\[
 |(v\cdot D_x+u\cdot D_y)P_{\alpha,\tau}|
 +\int |\delta_h^2P_{\alpha,\tau}|\,|h|^{-2d-\sigma}\,dh
 \le C\alpha.                                      \tag{VCB3.2}
\]
Here \(\tau\) is in a fixed bounded interval. More precisely the bound
scales as \(C\alpha\rho_\tau^{\alpha-\sigma}\).
To see the uniformity, dilate a base point to \(\rho_\tau=1\).
The normalized lag obeys \(|\tau|\le1\); the normalized spatial and
relative-velocity coordinates range over a compact set. The cost has
\(O(\alpha)\) local jets. For large receiving jumps use the logarithmic
power estimate from ZEP3/VFC2. A possible zero of the gauge in a receiving
fiber occurs only when the normalized lag is zero; the resulting
logarithmic singularity is locally integrable, exactly as in VFC2.
This proves (VCB3.2).

In particular \(|v-u|\ge c_0\) suffices even if the spatial pair coincides.
A structural nonzero lag also suffices without separating \(v,u\).

## VCB4. A buffer transported by the two characteristics

Fix a terminal common time \(t_0\), put \(\theta=t-t_0\), and choose a
bounded nonnegative \(C^2\) function
\(\psi_0(X,Y)\) on \(\mathbb R^{2d}\), equal to zero near the designated
spatial pair and at least one outside a bounded spatial-pair region.
Define
\[
 \psi(t,x,y,v,u)=
           \psi_0(x-\theta v,\ y-\theta u).           \tag{VCB4.1}
\]
Then
\[
 (\partial_t+v\cdot D_x+u\cdot D_y)\psi=0             \tag{VCB4.2}
\]
exactly.

Consider the floored envelope
\[
 \bar F(t,V)=\max\left\{-\frac{\alpha B}{2},\
 \sup_{x,y}
   [u_1(t,x,v)-u_2(t,y,u)-P_{\alpha,\tau}(x,y,v,u)
                              -\alpha B\psi(t,x,y,v,u)]
                         \right\}.                  \tag{VCB4.3}
\]
The sharp comparison gives \(-\alpha B/2\le\bar F\le0\).
Above the floor, every winning pair satisfies
\(\psi_0(x-\theta v,y-\theta u)<1/2\), hence lies in a bounded moving
spatial region. On a bounded pair-velocity/time cylinder, this region
is contained in one fixed compact spatial set and the supremum is
attained.

For a local original equation, that moving region must stay inside the
equation domain. A sufficient condition is that the original two spatial
regions have a margin exceeding \(T R\), where
\(|\theta|\le T\) and \(|v|+|u|\le R\). The global ZEP profiles have no
spatial boundary obstruction.

For the frozen joint kernel \(J\), evenness and its upper bound give
\[
 |L_J\psi(t,x,y,v,u)|
 \le C\|\psi_0\|_{C^2_b,\mathrm{scaled}}|\theta|^\sigma.
 \tag{VCB4.4}
\]
More explicitly,
\[
 |\delta_h^2\psi|
 \le\min\{\|D^2\psi_0\|_\infty|\theta|^2|h|^2,\
                                            4\|\psi_0\|_\infty\},
\]
and integration against \(|h|^{-2d-\sigma}\,dh\) proves
(VCB4.4). For a unit-height cutoff varying on spatial scale \(r_x\),
this is \(C|\theta|^\sigma r_x^{-\sigma}\).
At \(\theta=0\), the joint generator of the buffer is exactly zero.

The exact smooth-contact computation now reads
\[
 \begin{split}
 \partial_tg-L_Jg
 ={}&L_JP_{\alpha,\tau}
        -(v\cdot D_x+u\cdot D_y)P_{\alpha,\tau}\\
    &+\alpha B L_J\psi
        -\alpha B(\partial_t+v\cdot D_x+u\cdot D_y)\psi
        +h_1-h_2.
 \end{split}
\]
Using (VCB4.2), one obtains
\[
 \partial_t\bar F-\mathcal M^+_*\bar F
 \le C\alpha+C\alpha B|\theta|^\sigma r_x^{-\sigma}+2H
 \tag{VCB4.5}
\]
wherever (VCB3.2) is valid. The floor branch is handled as before.

Large jumps cause no missing-domain error. Hold the actual physical
winning pair \(x,y\) fixed. After any velocity jump, either it lies in the
new moving spatial region and is an admissible competitor, or its
transported coordinates lie outside that region. In the latter case
\(\psi\ge1\), so its value is at most \(-\alpha B\), already dominated
by the floor. Thus the same all-jump comparison used in BPE remains valid.

The viscosity passage in VCB1--2 applies on increasing fixed compact
spatial sets. For each bounded velocity cylinder they eventually contain
all active moving winners. The resulting envelopes lie in the fixed
bounded interval, so their nonlocal tails pass by a finite-radius/tail
split. This proves (VCB4.5) for the ZEP viscosity profiles as well.

## VCB5. Quantitative short-time consequence and the remaining loss

On a cylinder of time length \(T\) and velocity radius \(T^{1/\sigma}\),
the normalized source contribution in the point estimate is
\[
 C\alpha T+C\alpha B T^{1+\sigma}r_x^{-\sigma}+2HT.
 \tag{VCB5.1}
\]
For zero source and superlevel threshold \(\eta\alpha B\), the resulting
relative-measure bound has right side
\[
 C\left[
    \frac{T}{\eta B}
       +\frac{T^{1+\sigma}}{\eta r_x^\sigma}
   \right]^\varepsilon.                            \tag{VCB5.2}
\]
The characteristic buffer improves its own accumulated source from
order \(T\) to order \(T^{1+\sigma}\).

It does not establish the desired comparison of the two original
fibers. If their spatial separation is order one and the spatial
windows have radius \(r_x\), aligning them within time \(T\) calls for
velocities of order \(1/T\). A joint stable jump to windows of radius
\(r_x/T\) at that distance has scale
\[
 T\,(r_x/T)^{2d}\,(1/T)^{-2d-\sigma}
                 =T^{1+\sigma}r_x^{2d}.              \tag{VCB5.3}
\]
Dividing the buffer error by this rare-connection scale loses
\(r_x^{-(2d+\sigma)}\). The time improvement cancels in that crude
comparison. Therefore a proof needs additional structure, for example
a justified correlation between the source support and the actual
connection, or a different way to keep the same physical spatial
winners. Formula (VCB5.2) alone does not provide it.

**Verification record:** the VCB1 proof was checked against TRC's
explicit approximation and tail statement; the clipping and characteristic
calculations are written above. Independent focused review of this
combined argument is still pending.

