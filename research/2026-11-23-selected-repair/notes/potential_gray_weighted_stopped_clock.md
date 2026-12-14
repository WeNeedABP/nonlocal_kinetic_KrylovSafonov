# A gray-weighted bounded conditional clock costs log(H)/H

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **GWC37**.
Status: proved stopped-clock estimate and same-law application; independent
audit requested. No domination of the selected excess repair is claimed.

## 1. Exact scope and antecedents

The following complete sources and version-matched written audits were read.
All source identities refer to the integrated base commit
`fb881e69d8a65f99c6d090b5c3767608730d6bb9`.

* PGC35, `../../2026-11-22-rigorous-transfer/notes/contact_pooled_cap_gray_height_and_all_exponential_sources.md`,
  blob `d51f6af0382a6a33828fdc439d07c9addbe04fd8`; audit
  `../../2026-11-22-rigorous-transfer/notes/communication_audit_pooled_cap_gray_sources.md`,
  blob `80b91d9b118cb35215c0cd1029a93376a3f517d7`.
* RTO35, `../../2026-11-22-rigorous-transfer/notes/contact_revealed_capped_observer_actual_history.md`,
  blob `b892602da21bb595d11a16dc13a3cc885e57455c`; audit
  `../../2026-11-22-rigorous-transfer/audits/challenge_audit_revealed_capped_observer_actual_history.md`,
  blob `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`.
* BRC36, `../../2026-11-21-communication/notes/particle_bounded_recent_ridge_clock_and_potential.md`,
  blob `616ab8553e696b62425563e66f8bc9717fc017f1`; audit
  `../../2026-11-21-communication/audits/current_audit_bounded_recent_ridge_clock.md`,
  blob `18786ce0cf0225a39c3fe1e7847c599dc2d6c717`.

The estimate below uses the actual current height at the time of the cost.
It does not replace that height by a running maximum in the assertion.
First-crossing stops are only a device in its proof. In particular it does
not multiply two expectation bounds as if their integrands were independent.

## 2. Abstract stopped-clock lemma

Work on a usual filtered probability space on one deterministic finite
interval `[s,T]`. Let `D_t>=0` be an adapted cadlag process. Assume that

    D_t + int_t^T c(u)du

is a nonnegative supermartingale, where `c>=0` is deterministic and
integrable. Equivalently one may assume the corresponding stopped
conditional height inequality directly. Write

    M_s=D_s+int_s^T c(u)du.                                  (G1)

Let `a_t>=0` be progressively measurable. Assume the UNIFORM CONDITIONAL
future-clock bound

    E[ int_S^T a_t dt | F_S ] <= K                            (G2)

at EVERY honest stopping time `S` in `[s,T]`, with a deterministic finite
constant `K`. An unconditional entrance estimate is not sufficient for
the argument. The clock is a time integral, so it has no atom at a
height-crossing jump or at `T`.

Define the increasing continuous function

    L(x)= x(1+log(1/x))  if 0<x<=1,
    L(0)=0,            L(x)=1 if x>=1.                        (G3)

For every `beta>0`,

    E[ int_s^T min(1,beta D_t) a_t dt | F_s ]
                                      <= K L(beta M_s),     (G4)

and therefore

    E[ int_s^T (1-exp(-beta D_t)) a_t dt | F_s ]
                                      <= K L(beta M_s).     (G5)

Here and below one may use predictable left limits in the time integral:
cadlag paths differ from their left limits only at countably many times.

### Proof, including true crossing receivers

Fix `u in (0,1)` and let

    tau_u=inf{t in [s,T]: D_t>u/beta} wedge T.

This is an honest stopping time. On `{tau_u<T}`, right continuity implies
`D_(tau_u)>=u/beta`; the true jump receiver is used if the crossing is by
a jump. Applying the nonnegative stopped height supermartingale gives

    P(tau_u<T | F_s) <= min(1,beta M_s/u).                    (G6)

No return of the height after the crossing removes its overshoot from
this estimate. For almost every time on a path, `D_t>u/beta` implies
`tau_u<=t`. Conditional Tonelli and the tower property, followed by G2
at this actual stopping time, now give

    E[ int_s^T 1_(D_t>u/beta) a_t dt | F_s ]
      <= E[ 1_(tau_u<T) int_(tau_u)^T a_t dt | F_s ]
      <= K P(tau_u<T | F_s)
      <= K min(1,beta M_s/u).                               (G7)

The event `{tau_u<T}` belongs to `F_(tau_u)`. Layer cake yields

    min(1,beta D_t)=int_0^1 1_(D_t>u/beta)du.

The integral of `min(1,x/u)` over `0<u<1` equals `L(x)`, proving G4.
Finally `1-exp(-x)<=min(1,x)` proves G5. Nonnegative truncation of `a`
and monotone convergence justify the proof without an advance assertion
of absolute integrability. If `M_s=0`, the same argument gives zero.

For a random entrance height one may take expectations in G4--G5. Since
`L` is concave on `[0,infinity)`, Jensen also gives the useful deterministic
version with `L(beta E M_s)` on the right.

## 3. Application to the unchanged RTO physical history

Fix RTO's original classical stage, original feasible caps, positive
source slack, terminal family, observer parameters, and its resulting
single deterministic feedback row `q`. Keep the conservative calendar
law, including the full constant stable floor and every true receiver.

The original gray field is

    D(t,z)=f_0(t,z)+f_1(t,z)-H=min(f_0(t,z),f_1(t,z)).         (G8)

At most one cap is active. PGC therefore supplies on this SAME law

    (Y+L_q)D+delta_source(J_0+J_1)<=C(t)+eta.                 (G9)

Consequently G1 holds along an actual particle with
`c(t)=C(t)+eta`; full stopped Dynkin keeps its true terminal/crossing
height. The common future buffer used in RTO does not change the
original `D` in G8 or the original feasible set.

For an independent pair of particles under this ONE fixed row, set

    D_pair(t)=D(t,Z_t^0)+D(t,Z_t^1).

Then G1 holds in the joint augmented filtration with
`c_pair(t)=2(C(t)+eta)`. Conditioning on the other independent copy does
not change either particle's original generator. The actual relative
physical process satisfies

    d(X_t^0-X_t^1)=(V_t^0-V_t^1)dt,

and has even stable velocity row

    k_pair,t(w)=q(t,Z_t^0,w)+q(t,Z_t^1,-w),
    2a<=k_pair,t(w)<=2b.                                    (G10)

Thus the existing BRC36 clock applies directly to this actual pair with
the bounds `2a,2b`. It is not an auxiliary additive law, a tilted law,
or a different choice of the source-feasible row. For its fixed spatial
tube and terminal, G2 holds with BRC's structural `K_ridge`.

Let

    M=E D_pair(s)+2 int_s^T(C(u)+eta)du,
    beta=B/H,       epsilon=BM/H.

Combining G5 and G10 gives, when `epsilon<=1`,

    E int_s^T [1-exp(-B D_pair(t)/H)] a_ridge,t dt
       <= K_ridge (BM/H)[1+log(H/(BM))].                    (G11)

The same bound holds with the gray feature of either member in place
of the pair feature, since it is smaller. The constants contain no
gray coefficient `R` and no observer covariance eigenvalue. The clock
constant does depend on the fixed BRC tube and actual row bounds.
At native pooled starts the original unscaled gray birth is small;
the right side retains its literal value through `M`.

For a fixed finite terminal measure the estimate may be integrated in
the terminal parameter by Tonelli whenever each terminal uses the
same actual pair law and a uniform G2 constant. No terminal-dependent
feedback or random selection of terminal is being introduced. Arbitrary
singular terminal-age weights cannot be inserted without a new G2 bound.

## 4. Why the logarithm is real under these abstract assumptions

The logarithm cannot in general be removed using only G1--G2. This is
an abstract martingale diagnostic, not a kinetic/native counterexample.

Take `epsilon=2^(-N)`, split `[0,1]` into `N` intervals, and start a
bounded nonnegative martingale at `D_0=epsilon`. While alive, let its
value on interval `k=0,...,N-1` be `epsilon 2^k`. At each intervening
endpoint it doubles with probability `1/2` and becomes zero forever
otherwise. At the last endpoint make the same fair terminal gamble
to either one or zero. All coin tosses are independent of the past.

Set `a_t=N` on an alive interval and zero after death. Every complete
alive interval contributes clock one. At every stopping time, the
expected remaining clock is at most

    1+1/2+1/4+...=2.

Thus G2 holds with `K=2`, and G1 holds with `c=0`, `M=epsilon`.
But each interval contributes `epsilon` to `E int D_t a_tdt`, giving

    E int_0^1 D_t a_tdt=N epsilon
       =epsilon log(1/epsilon)/log 2.                      (G12)

The example includes the actual current height throughout. Replacing
it by a maximum is not responsible for the logarithm.

## 5. The remaining selected-current gate

G11 is a new actual-history occupation estimate. To use it for selected
repair, one must still prove that the actual averaged, source-completed
adverse repair is bounded by an appropriate nonnegative gray-weighted
clock covered by G2, with the same prior, same old decision, same row,
same terminal family, and all receiving increments retained.

NCA35 and NLR35 do not yet supply that domination. Their available
selected decision term is not itself the BRC ridge clock. In particular
this note does not assert `repair <= C(1-exp(-BD/H)) a_ridge`, nor infer
such a bound from separately controlled height and clock integrals.

If the required domination is established with a coefficient independent
of `R`, G11 gives an error of order `log(H)/H` at bounded unscaled birth
and source budget. It does not by itself establish any current inequality
for the positive signed gauge or resolve the unrestricted Holder target.
