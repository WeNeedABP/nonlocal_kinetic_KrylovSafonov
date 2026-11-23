# OFH36 — Optional first-receiver cohorts retain a finite original-height budget

21 November 2026. Author: /root/height_particles.
**Auxiliary consequence of the realized HSP35 law; independent audit requested.**
The unrestricted Hölder target remains open.

## 1. What is and is not new

FSR, research/2026-10-29-window/binary_first_source_sharp_age_rate.md,
Git blob 6fb7eaad472123708ea8e09d8c73de2dd1147381, already constructs
an exact first fresh-velocity receiver and retains its unchanged original-law
descendants. That mechanism is not new.

HSP35 v2, research/2026-11-20-duality-contact/notes/original_singular_height_superposition_and_optional_trace_v2.md,
blob fe42198eb3ab21c7ab8715666a791b6ec58385e8, and its root audit
4b7feb677d0406be381122d05ae460d3480e22d3, now supply an ACTUAL
augmented particle law with an individual optional original-height bound.
Applying FSR after any honest stopping time of that law gives a finite first
height moment for the first-receiver birth. No new compatible continuation,
log-height transformation, or countable initial-height mixture is needed
when the retained parent entrance height is integrable.

DHR35 (fb4bc9246a2a744da7d1729876c4efb0f58e4319) remains needed for
its different scope: an arbitrary already given unweighted receiver source
whose height is only weak L1. The result here selects a FIRST event on a
realized finite-mean HSP parent law and preserves its actual future.

## 2. Realized parent assumptions

Fix a legal buffered strip [0,T]. Let (X_t,V_t,H_t,I) be an actual HSP35
particle with immutable color I, finite cadlag nonnegative H, X'=V, and
predictable physical velocity-jump compensator

    k_t(w) |w|^(-d-sigma) dw dt,
    lambda <= k_t(w)=k_t(-w) <= Lambda,    0<sigma<2.

The row may depend on the entire augmented history. For honest bounded
stopping times a<=b assume the actual optional inequality

    E[H_b | F_a] <= H_a + A E[b-a | F_a],       A>=0.       (OFH1)

It is enough to assume the bounded-resolvent version first and then localize
on an integrable entrance band. All true post-jump values occur in OFH1.
Retain HSP's all-time native trace, where invoked:

    H_I^native(t,X_t,V_t) <= C_* H_t                         (OFH2)

at every interior time, including genuine stopping times. This is the
actual native trace premise and not a property of arbitrary height laws.
Possible singular vertical activity remains part of the parent law. Its
nonlocality does not affect the physical compensator or OFH1.

Let S be an honest stopping time, and let delta,L_age>0 be fixed with
S+delta+L_age<=T almost surely. Suppose E H_S<infinity, or work
conditionally on an initial event on which that expectation is finite.

Choose a bounded sending set B and a fixed bounded receiving set U at
positive distance from B. Let 0<=chi<=1 be supported in B, and let rho
be a fixed bounded probability density supported in U. There is a
structural j0>0, depending also on B,U,rho, such that

    j0 chi(v) rho(u) <= lambda |u-v|^(-d-sigma)             (OFH3)

for every sending v and receiver u. Thus the left side is a finite
subkernel of the ACTUAL physical jump compensator on the full original law.

## 3. Mark only the first receiver; do not change dynamics

Enlarge the probability space by independent uniforms attached to physical
jumps in the finite mark channel B to U. Retain a jump from v to u with
probability

    j0 chi(v) rho(u) / [k_t(u-v)|u-v|^(-d-sigma)].

This is in [0,1]. Marking changes no physical or height path. Independent
marking preserves the martingale and supermartingale identities in the
enlarged filtration. Start recording marks after S. Let tau be the first
retained mark and put

    E_b={tau <= S+delta},       tau_bar=tau wedge (S+delta).

Every actual overshoot, the auxiliary height after the physical jump, and
the immutable color are retained.

The marked counting process has predictable total rate j0 chi(V_(t-)).
Its first-event compensator gives, for every bounded Borel birth test f,

    E[1_(E_b) f(tau,X_tau,V_tau,I) | F_S]
      = E[int_S^(S+delta) 1_(t<=tau) j0 chi(V_(t-))
                int_U f(t,X_t,u,I)rho(u)du dt | F_S].     (OFH4)

The expression 1_(t<=tau) is the predictable no-earlier-mark indicator.
Replacing it by 1_(t<tau) under dt is equivalent. X is continuous, so
X_t=X_(t-) at the jump. Formula OFH4 holds even if the full receiving
height is an additional random mark.

In particular the conditional birth phase/color measure is EXACTLY

    beta_S(dt,dx,dI,du)=xi_S(dt,dx,dI) rho(u)du,             (OFH5)

with

    xi_S = j0 E[1_(S<t<=S+delta)1_(t<=tau)chi(V_(t-))
                        delta_(X_t,I)(dx,dI) | F_S] dt.

No height selection, surviving-future selection, or row replacement is
made. The fresh velocity factor is unconditional over the retained height
mark; it need not remain a product after conditioning on H_tau.

## 4. The actual first-receiver height has a finite mean

Use OFH1 at S and tau_bar and nonnegativity at the no-birth endpoint:

    E[1_(E_b) H_tau | F_S]
      <= E[H_(tau_bar) | F_S]
      <= H_S + A E[tau_bar-S | F_S]
      <= H_S+A delta.                                  (OFH6)

This is the principal additional useful interface. It holds directly for
the ACTUAL limiting HSP height and does not infer a first moment from a
weak-L1 receiving estimate. It retains the true height after the selected
jump, not a truncated or pre-jump value. This finite moment concerns the ACTUAL
limiting auxiliary H_tau and, by OFH2, the native lower-trace height. It
does not prove uniform integrability or a first moment for the finite-stage
original F_n receiving marks, nor for an instantaneous height mark before
a possible vertical relaxation in the HSP representation.

Let p_S=P(E_b|F_S). On p_S>0 the normalized birth mean is therefore

    E[H_tau | F_S,E_b] <= (H_S+A delta)/p_S.               (OFH7)

The division by the actual birth probability is indispensable.
There is no structural bound independent of p_S.

For fixed r in [0,L_age], use the globally finite shifted time tau_bar+r.
The event E_b belongs to F_(tau_bar), and tau_bar+r=tau+r on E_b.
Optional sampling at tau_bar and tau_bar+r therefore gives

    E[1_(E_b) H_(tau+r) | F_S]
      <= H_S+A E[tau_bar-S | F_S]+A r p_S.                (OFH8)

The same assertion holds with r replaced by a bounded stopping age of
the filtration shifted at tau_bar, restricting afterward to E_b. This
extension defines the stopping time on the no-birth event as well. The final
term is then A E[1_(E_b) theta | F_S], bounded by A L_age p_S,
not the random product A theta p_S. Thus the entire retained cohort has its
unchanged physical characteristics and its own actual height budget.
After disintegration by the frozen birth data these statements hold for
almost every birth tuple/time. They do not assert a simultaneous kernel
at every prescribed exceptional birth point.

By the conditional HSP maximal inequality, still with the original mass,

    E[1_(E_b) 1_(sup_(0<=r<=L_age) H_(tau+r)>=M) | F_S]
      <= [H_S+A delta+A L_age p_S]/M.                    (OFH9)

Equivalently, one may prove OFH9 first by bounded resolvents and pass the
threshold and resolvent limits as in HSP S8. Nonattained suprema and left
limits remain included. Formula OFH2 transfers the same maximal estimate
to native own-height with threshold M/C_*.

## 5. Lower birth mass, with its precise scope

OFH4 gives the exact mass rather than a fictitious guaranteed reset.
If, conditionally on F_S,

    E[int_S^(S+delta) chi(V_t)dt | F_S] >= c_chi delta,

then the probability of an earlier retained mark is at most j0 delta and

    p_S >= j0 c_chi delta - j0^2 delta^2.                 (OFH10)

Indeed deleting the indicator of no earlier mark loses at most
j0 int_S^(S+delta) P(tau<t|F_S)dt <= j0^2 delta^2.
The sharper factor 1/2 is available but unnecessary.

For a compact entrance velocity set strictly inside {chi=1}, the full-row
small-time velocity estimate bounds leaving that plateau by
C delta r_0^(-sigma). This supplies c_chi>=1/2 for sufficiently small
delta depending on the fixed buffer r_0. The physical law is unchanged.
For two colors with a retained conditional mass floor, the same marking
argument used in FSR supplies positive births of each color.

Combining OFH7 and OFH10 gives a genuine conditional birth-height cost of
order H_S/delta+A. A stopping-time first source is available, but it
does not make an exceptional crossing fibre free.

## 6. Exact boundary of the result

The selected cohort has an exact fresh-velocity product at its own birth,
finite ORIGINAL auxiliary height mean, unchanged actual full-stable
descendants, immutable native color, and all-time own-height fidelity.
This strengthens the available interface for a realized HSP parent.

It does not prove positive-age spatial overlap or a receiving trace at
S itself. In particular, letting delta decrease after a spatial crossing
has the real H_S/delta conditional entrance price. Native separation
exp[-C(H_0+H_1)] then gives no fixed-height crossing contradiction.
A new cancellation, a conditional small-height entrance, or an estimate
on the full repeated source ledger is still required.

## 7. Next executable use

Apply the same construction after a sequence of honest stopping times
and retain the original disjoint/cohort masses. Sum OFH6 only after
checking whether the selected intervals/populations overlap. A single
height reservoir cannot be charged repeatedly without its actual
Doob-Meyer decrement. The next mathematical question is whether a
same-law renewal rule can force a quantitative height decrement at every
failed coarse spatial communication step, while the exact first-event
product (OFH5) keeps its birth mass.

