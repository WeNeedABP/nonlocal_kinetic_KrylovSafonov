# The fixed-test transport reduction does not pay the time-variation occupation interface

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: HOS, version 1.
Status: scoped comparison of two established interfaces, with an elementary
norm diagnostic. No new native occupation or impossibility theorem is claimed.

## Exact sources

- HWT, notes/fixed_test_weak_transport_of_harmonic_receiver_average.md,
  blob e0c75d92c3274517b99dfc30d701f093e1a222b4, root audit
  988b80d2c5a60ce4ae8b4a8cbb273a663eeedc30, under this research directory.
- OST, research/2026-11-08-endpoint-communication/notes/oscillation_partition_time_erased_spatial_density.md,
  blob c5797a8b33d7d6c8c57eddc1f406e256dc3e7277.

Both complete sources were read. OST already contains the proposed
one-dimensional velocity-excursion argument; it must not be presented as
new progress in this window.

## 1. What the older occupation estimate actually supplies

For an actual full even stable kinetic law, OST partitions the velocity
at large jumps and small-martingale oscillations of size comparable to
delta. The expected number of blocks is at most
C(1+T delta^{-sigma}). On each block contributing to
|e.V-c|>=delta, the projected position e.X-ct is monotone. Therefore
\[
 E\int_0^\zeta 1_E(e.X_t-ct)1_{\{|e.V_t-c|\ge\delta\}}dt
 \le C|E|\delta^{-1}(1+T\delta^{-\sigma}).             \tag{HOS1}
\]
Together with its inherited velocity-slab bound this gives a power
small-set estimate after physical time is erased. It applies to one
scalar projection in higher dimensions, not the full spatial density.

The exact time-dependent interface OST15 is different. For
0<=phi(t,y)<=M, with bounded-variation time sections, set
\[
 A_\phi=\|\phi(0,\cdot)\|_{L^1(dy)}
          +\int {\rm Var}_{[0,T]}\phi(\cdot,y)\,dy .
\]
Then, for the OST exponent theta>0,
\[
 E\int_0^\zeta\phi(t,e.X_t-ct)dt
       \le {C_T\over1-\theta}M^{1-\theta}A_\phi^\theta .
                                                               \tag{HOS2}
\]
The proof bounds phi by its spatial time supremum. The absolute,
Lebesgue-in-space temporal variation in A_phi is essential to that
argument; it is not a signed distributional pairing.

## 2. What the new fixed-test estimate supplies

HWT uses the SAME natural harmonic field U and its literal reset average
bar U(t,x). Exact full-jump product identities, paid receiver fidelity,
and horizon integration give, for each fixed admissible smooth test,
a signed estimate of T(bar U) and T(bar U^2), where
T=partial_t+v.grad_x. The endpoint difference potential and actual first
source are retained. With one fixed endpoint-selected finite predictor
along each characteristic, the relevant squared-loss transport pairing
is bounded by C_D(d_j+sqrt(d_j)).

This is useful for its stated signed current, but does not bound HOS2's
A_phi. There are four separate missing passages:

1. The HWT test constant depends on the test's derivatives and jump
   bracket. Total variation requires a supremum over sign tests without
   those derivative bounds. Time-active signs or predictor switches
   create new terms, which HWT explicitly does not pay.
2. HWT is integrated against the actual phase population. HOS2 needs
   a Lebesgue-in-space variation norm. No lower occupation density or
   dominating trace between these measures has been established.
3. HWT controls the transport derivative. Separating partial_t bar U
   from v.grad_x bar U would require an additional estimate.
4. Its horizon-integrated endpoint payment does not control arbitrary
   time sections or the variation of a moving level-set classifier.

Thus the currently proved statements do not reopen OST's unresolved
physical-time alignment. A further absolute trace, a paid temporal
variation, or a replacement for HOS2 would be needed.

## 3. An elementary diagnostic for the norm implication

This example only distinguishes the norms. It is NOT asserted to be the
native receiver average, a harmonic field, a selected folded profile, or
a counterexample to the target.

Choose nonzero nonnegative smooth compactly supported chi in (0,T)
and psi in R. Set a_n=1/n, N_n=n^3 and
\[
 f_n(t,x)=a_n\chi(t)\psi(x)(1+\sin(N_nt)).
\]
Then 0<=f_n<=C a_n, both temporal endpoint values vanish, and for every
fixed smooth compact phase test b(t,x,v),
\[
 \left|\int b(\partial_t+v\partial_x)f_n\,dt\,dx\,dv\right|
 =\left|\int f_n(\partial_t+v\partial_x)b\,dt\,dx\,dv\right|
 \le C_b a_n\longrightarrow0.                         \tag{HOS3}
\]
The integration by parts has no boundary term. Also f_n has zero
physical velocity-jump energy because it is independent of v.

On the other hand,
\[
 \int {\rm Var}_{[0,T]}f_n(\cdot,x)dx
 =\int|\partial_t f_n|\,dt\,dx
 \ge a_nN_n\|\psi\|_1\int\chi(t)|\cos(N_nt)|dt-Ca_n
 \ge c a_nN_n-Ca_n\longrightarrow\infty.               \tag{HOS4}
\]
The last inequality follows, for example, by averaging the nonnegative
periodic function |cos| on an interval where chi is bounded below.

Hence small bounded values and vanishing fixed smooth signed transport
pairings, even with zero velocity-jump energy and zero endpoint values,
do not by themselves imply the variation cost used by OST15. The native
harmonic/receiver/source relations impose additional restrictions, so
HOS3--4 do not rule out a future estimate exploiting those relations.

## Continuation point

Use HWT only inside its exact signed, fixed-test ledger. To obtain an
occupation statement retaining physical time from OST, identify and
prove an additional estimate for the actual time-aligned classifier or
its trace. No such estimate is supplied here. The full target and the
native signed spatial/row covariance remain unresolved.
