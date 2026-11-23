# Independent audit of the gray-weighted stopped clock

Date: 23 November 2026. Reviewer: `/root/proof_frontier`.
Candidate: [potential_gray_weighted_stopped_clock.md](../notes/potential_gray_weighted_stopped_clock.md), **GWC37**, exact Git blob **3ae3cb0cb90d78b5b8f84a64a04b5e801043bc72** (9325 bytes).
Verdict: **NO_GAP_FOUND in the stopped-clock inequality and its stated fixed-law, fixed-ridge application.** No domination of the selected current is established or inferred.

## 1. Sources and review scope

I read the complete candidate and the following complete exact sources and matched audits at the integrated base `fb881e69d8a65f99c6d090b5c3767608730d6bb9`:

* PGC35: source `d51f6af0382a6a33828fdc439d07c9addbe04fd8`, audit `80b91d9b118cb35215c0cd1029a93376a3f517d7`.
* RTO35: source `b892602da21bb595d11a16dc13a3cc885e57455c`, audit `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`.
* BRC36: source `616ab8553e696b62425563e66f8bc9717fc017f1`, audit `18786ce0cf0225a39c3fe1e7847c599dc2d6c717`.

This audit reconstructs GWC's new stopped-height argument and checks that BRC's actual-law hypotheses match the independent pair of the fixed RTO row. It does not independently re-prove every deeper TPD/DCP antecedent of BRC.

## 2. First crossing, overshoots and conditional occupation

For a fixed level `u/beta`, the first entrance into the open set `D>u/beta`, capped at T, is a stopping time for an adapted cadlag process under the usual conditions. On the event that this time is strictly before T, right continuity gives `D_tau>=u/beta`. Equality is possible for continuous entrance; a jump crossing uses the actual receiver, including its overshoot.

The process `D_t+int_t^T c` is assumed nonnegative and supermartingale. Bounded optional sampling therefore gives the conditional maximal estimate

\[
 \mathbb P(\tau_u<T\mid\mathcal F_s)
 \le \min(1,\beta M_s/u).
\]

The nonnegative future source buffer in this supermartingale is not discarded with the wrong sign. Subsequent returns below the level do not invalidate the event estimate.

The event `{tau_u<T}` belongs to `F_tau_u`. Before the first crossing the level indicator is zero; after it the indicator is at most one. The clock is a Lebesgue time integral, so a singleton jump time or terminal time carries no mass. Thus

\[
 \mathbb E_s\int_s^T1_{\{D_t>u/\beta\}}a_t\,dt
 \le \mathbb E_s\left[1_{\{\tau_u<T\}}
       \mathbb E_{\tau_u}\int_{\tau_u}^T a_t\,dt\right]
 \le K\min(1,\beta M_s/u).
\]

This use of the tower property is legitimate precisely because the hypothesis is conditional at **every** stopping time. Separate unconditional height and clock estimates would not suffice.

Layer cake now gives

\[
 \int_0^1\min(1,x/u)\,du
 =\begin{cases}x[1+\log(1/x)],&0<x\le1,\\1,&x\ge1,\end{cases}
\]

with value zero at x=0. This proves G4 and, by `1-exp(-x)<=min(1,x)`, G5. Nonnegative truncation and monotone convergence justify the integrals without a prior integrability assumption. The function is concave: its derivative is `log(1/x)` on `(0,1)`, falls to zero at 1, and stays zero thereafter. The final Jensen version is therefore correct.

Cadlag paths and their predictable left limits differ at only countably many times. For this nonatomic time clock, the choice does not change the integral.

## 3. Transfer to the same actual RTO law

RTO fixes one deterministic Borel feedback row before adding the independent future observer. Its original capped fields, conservative full stable law and source constraints are unchanged. The PGC identity

\[
 D=f_0+f_1-H=\min(f_0,f_1)
\]

uses the exact complementary-cap property. Its drift is at most `C(t)+eta`, so the required nonnegative supermartingale follows by full stopped Dynkin. The shifted buffer does not replace this original D.

For two independent realizations of this one fixed row, conditional independence preserves both original particle generators in the joint filtration. The sum of the two gray heights has deterministic source bound `2(C+eta)`. The relative physical process has transport velocity difference and jump row

\[
 q(t,Z_t^0,w)+q(t,Z_t^1,-w),
\]

which is even and lies between `2a` and `2b`. No label-dependent new control, observer tilt or additional physical velocity drift appears. BRC permits predictable dependence on the entire augmented actual past, so it applies to this row.

BRC's bound is conditional at every honest starting stop, uniformly in the actual phase, for its **fixed** compact normalized spatial tube and corresponding velocity threshold. These are exactly the hypotheses needed for G2. Its full stable tails and bounded true exit contribution are already retained; the application does not continue a pre-exit law by fiat.

Combining these facts gives the displayed `log(H)/H` gray-weighted ridge occupation estimate with the literal unscaled birth/source budget M. There is no factor R or covariance inverse in this calculation. Dependence on the fixed tube and row interval remains, as stated.

The terminal integration statement is also correctly qualified: it needs the same physical law and a uniform conditional-clock constant for each prescribed terminal. An additional singular terminal weight or an expanding union of tubes needs its own bound.

## 4. Sharp logarithm in the abstract class

In the stated fair-doubling example, the probability of being alive in interval k is `2^(-k)` and its current height is `epsilon 2^k`. Each alive interval contributes clock one, so its expected weighted contribution is exactly epsilon. Summing N intervals yields `N epsilon`.

At any stopping time inside an alive interval, the unelapsed part of that interval contributes at most one, and the expected subsequent contributions form the geometric series `1/2+1/4+...`. The conditional clock bound is therefore at most two. The fair terminal gamble preserves the nonnegative bounded martingale assumption.

The same logarithmic order also applies to the exponential gray weight at beta=1: throughout the time integral `0<=D_t<=1/2`, and `1-exp(-D_t)` is bounded below by a fixed positive constant times D_t. Thus the logarithm is not an artifact of using a running maximum or of replacing the exponential by its linear upper bound. This example remains an abstract martingale diagnostic, not a kinetic or native counterexample.

## 5. Precise remaining gate

The lemma pays a gray factor times a clock already known to have uniformly bounded conditional future occupation. It does **not** show that NCA's selected decision-current defect, its original material completion, or the covariance-averaged excess is bounded by such a clock. Nor does it license multiplying independently controlled expectation bounds.

GWC37 supplies a valid new occupation estimate on the unchanged RTO law. A separate same-prior, same-decision, full-receiver domination is still needed to turn it into a current estimate. No change in the unrestricted target's open status follows from this audit.
