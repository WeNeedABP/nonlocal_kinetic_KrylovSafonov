# Profile-visible generator comparison at one common physical time

Date: 2026-11-03. Author: /root/communication.
Status: exact conditional communication criterion and finite-mode
application; independent audit requested.

PIR/PFR show that unweighted row action can miss the relevant
observable completely. This note gives a comparison that keeps
generator cancellations and tests only the chosen terminal profile.
All defects are integrated along the ORIGINAL laws. There is no
change of their actual POSTfuture or transfer of a measurable label
by weak path closeness.

The resulting defect is a new obligation, not something already
bounded by the original profile bracket.

## PGC1. Original laws and additive backward tests

For i=0,1, let P_i be actual conservative kinetic laws with
X'=V and the original predictable even full rows k_i. Let S_i be
actual incoming stopping times and T one COMMON physical terminal
time. Assume the incoming phases belong to one compact K and
T-S_i belongs to [t_*,T_*], with t_*>0.

At each incoming history choose an entire deterministic-after-
conditioning additive reference profile a_i(t,w), even and between
fixed positive bounds, as in QAR. It may vary between histories and
experiments. Choose one common terminal payoff
\[
                    0\le f(x,v)\le1.
\]
For the basic formula take f smooth with bounded derivatives sufficient
for the kinetic Dynkin formula. Define, conditional on the incoming
history,
\[
 u_i(t,x,v)=E_{a_i}^{\,t,x,v}f(X_T,V_T),\qquad S_i\le t\le T.
                                                               \tag{PGC1}
\]
This is the backward ADDITIVE test. Its dependence on the chosen
reference is already known at S_i. It solves
\[
       (\partial_t+v\cdot\nabla_x+L_{a_i})u_i=0,\qquad u_i(T)=f.
                                                               \tag{PGC2}
\]
For merely measurable time-dependent references this equation and the
Dynkin calculation are read almost everywhere in t, or first on
regularized deterministic profiles and then by their integral formula.

Let Q_i^T denote the endpoint law obtained by mixing the reference
future over the ACTUAL incoming-history law. QAR3, which uses no
quadratic-action assumption, supplies the same lower component
\[
                 Q_i^T\ge\rho,\qquad \rho(\mathbb R^{2d})=m>0.
                                                               \tag{PGC3}
\]
The lower component depends only on the reference bounds, K, and
the duration range. The actual endpoint laws need not have densities.

## PGC2. The exact signed original-law defect

Define
\[
 d_i(f)=E_{P_i}\int_{S_i}^T
       (L_{k_i}-L_{a_i})u_i(t,X_t,V_{t-})\,dt.         \tag{PGC4}
\]
For the displayed smooth class the integrand is absolutely integrable:
the second increment is O(|w|^2) at zero and bounded at infinity,
and both rows have fixed upper bounds. The actual velocity drift
relative to symmetric truncation is zero.

The ORIGINAL Dynkin formula, conditioned at S_i and then averaged,
gives exactly
\[
        E_{P_i}f(X_T,V_T)-E_{Q_i^T}f=d_i(f).           \tag{PGC5}
\]
Evenness writes the literal integrand as
\[
 (L_{k_i}-L_{a_i})u_i(t,x,v)
 =\frac12\int
 [u_i(t,x,v+w)+u_i(t,x,v-w)-2u_i(t,x,v)]
                     [k_i(t,w)-a_i(t,w)]\nu(dw).
                                                               \tag{PGC6}
\]
The original row may depend on the full past; it is only evaluated
at that actual past. No receiving symmetry or reference occupation
density is inserted.

A bounded payoff for which PGC4 is defined by a terminal-limit
Dynkin formula has the same identity, PROVIDED that terminal
convergence and that integral limit are proved. Mere weak convergence
to a Borel terminal label is not sufficient.

## PGC3. A positive reference component forces a signed contrast

Since both reference endpoints contain rho and 0<=f<=1,
\[
                    E_{Q_1^T}f-E_{Q_0^T}f\le1-m.     \tag{PGC7}
\]
For the ORIGINAL laws put
\[
 \epsilon_0=E_{P_0}f,\qquad
 \epsilon_1=E_{P_1}(1-f).
\]
Combining PGC5 and PGC7 gives the exact useful orientation
\[
 \boxed{\qquad
     m\le\epsilon_0+\epsilon_1+d_1(f)-d_0(f).
 \qquad}                                             \tag{PGC8}
\]
Thus actual near-segregation by this terminal profile forces
\[
                  d_1(f)-d_0(f)\ge m-\epsilon_0-\epsilon_1.
\]
Only the SIGNED contrast matters. Replacing it prematurely by two
absolute row-action estimates can lose exact cancellation.

For a true original profile martingale M_t=U(t,X_t,V_t) with
f=U(T,.) in [0,1], and retained deterministic labels i, terminal
squared errors Delta_i imply epsilon_i<=sqrt(Delta_i). Hence
\[
 m\le\sqrt{\Delta_0}+\sqrt{\Delta_1}
                         +d_1(U_T)-d_0(U_T).          \tag{PGC9}
\]
If a proposed argument shows that the last contrast tends to zero
for a normalized sharp two-anchor family, PGC9 gives the required
contradiction. The test in that contrast is the additive backward
continuation of U_T, not silently U itself.

This comparison gives communication of the selected profile. It
does not prove overlap of the original endpoint laws for ALL
measurable payoffs from a bound for one f.

## PGC4. Exact finite-mode cancellation is a sufficient mechanism

The criterion is nonempty even when every global unweighted
reference action is large. Suppose that the chosen terminal payoff
has a finite Fourier expansion
\[
 f(x,v)=\sum_{\ell=1}^J c_\ell
                    e^{i(\xi_\ell\cdot x+\eta_\ell\cdot v)},
 \qquad 0\le f\le1,
                                                               \tag{PGC10}
\]
with conjugate pairs making f real. For a deterministic additive
reference a(t,w), its backward test is
\[
 u(t,x,v)=\sum_{\ell=1}^J c_\ell B_\ell(t)
       e^{i[\xi_\ell\cdot x+
                   (\eta_\ell+(T-t)\xi_\ell)\cdot v]},
\]
\[
 B_\ell(t)=
 \exp\!\left(\int_t^T\!\int
  \{\cos[(\eta_\ell+(T-r)\xi_\ell)\cdot w]-1\}
                       a(r,w)\nu(dw)dr\right).       \tag{PGC11}
\]
Assume that along each actual history, for every listed mode,
\[
 \int
 \{\cos[(\eta_\ell+(T-t)\xi_\ell)\cdot w]-1\}
                    [k_t(w)-a(t,w)]\nu(dw)=0.        \tag{PGC12}
\]
These integrals are absolutely convergent by evenness and the
second-order cosine remainder. Then
\[
                     (L_k-L_a)u=0
\]
on the actual histories, so d_i(f)=0. The ORIGINAL expectations
of f equal the reference expectations, and PGC8 yields
\[
                       \epsilon_0+\epsilon_1\ge m.   \tag{PGC13}
\]
There is no full-state law replacement in this conclusion.

For PIR/PFR's terminal cosine payoff, the first frequency
cancellation gives PGC12. Their second cancellation also preserves
focal second moments and the original profile bracket. Their
finite-annular state-feedback laws therefore satisfy this
profile-specific communication statement with constants independent
of N, even while the best single incoming additive forecast has
expected quadratic action growing like 2^(N sigma).

The same conclusion applies to an infinite-annulus perturbation
whenever an actual law exists and PGC12 holds. PIR supplies an
explicit additive example. PFR deliberately does not claim existence
for an arbitrary infinite-annular feedback.

## PGC5. What a direct weighted estimate would actually have to pay

One sufficient absolute estimate for PGC4 is the curvature charge
\[
 C_i(f)=\frac12E_{P_i}\int_{S_i}^T\!\int
   |k_i-a_i|\,|\delta_w^2u_i(t,X_t,V_{t-})|\,\nu(dw)dt.
                                                               \tag{PGC14}
\]
Then |d_i(f)|<=C_i(f). This can be finite while the quadratic
unweighted action is infinite. Exact PGC12 can make d_i vanish
even when PGC14 does not vanish.

The already paid original receiving energy is instead
\[
 E_{P_i}\int\!\int
       |U(t,X_t,V_{t-}+w)-U(t,X_t,V_{t-})|^2
                                      k_i(t,w)\nu(dw)dt.
                                                               \tag{PGC15}
\]
PGC14 contains a SECOND increment of a DIFFERENT backward test.
No inequality from PGC15 to PGC14, or to the signed contrast in
PGC9, has been proved here. Replacing u_i by U would assume exactly
the generator comparison that needs proof. PIR/PFR show why an
unweighted action bound is needlessly strong, but they do not
supply this missing comparison for a general sharp profile.

A smooth scalar composition gives one exact accounting identity:
if, on an actual law, a test happens to equal Phi(U), then
\[
 (\partial_t+v\cdot\nabla_x+L_k)\Phi(U)
 =\int[\Phi(U+\Delta_wU)-\Phi(U)-\Phi'(U)\Delta_wU]
                                                   k\nu(dw).
                                                               \tag{PGC16}
\]
For Phi in C2 its absolute value is at most
\[
                 \tfrac12\|\Phi''\|_\infty\Gamma_kU.
\]
Thus an established intertwining between the ADDITIVE backward
test and such a scalar composition would genuinely pay its
original-law Dynkin defect by the original bracket. No such
intertwining is inferred from zero-order profile fidelity alone.

## PGC6. Genuine local faces and the remaining task

The displayed theorem concerns actual whole-space conservative laws.
For a local solution stopped at a genuine exit, its terminal object
is the full payoff on the stopping record, including exit time,
position and overshooting velocity. Applying Dynkin up to that
stop retains that actual boundary value; it cannot be replaced
by f at the nominal later time.

A stopped-reference version would additionally need a common
reference component on a specified terminal-survivor face and an
admissible backward boundary test. Those are separate hypotheses;
this note does not erase any local face to assert them.

The substantive next task is to estimate the signed original-law
contrast in PGC9 using the normalized two-anchor geometry and the
original receiving-energy budget, or to find an exact observable
intertwining/cancellation that does so. This is weaker than paying
all microscopic row action and stronger than the presently paid
zero-order posterior replacement.

## Dependency ledger

* QAR: communication_additive_reference_action_overlap.md,
  0e7c06f7d9aa88af08e69251385b1afa9eebcd82 — uniform additive
  compact component for history-chosen references.
* PIR: communication_profile_invisible_row_action.md,
  8141f5ce89603d1734f8eec1b6cdd90e7a02cca1.
* PFR: pairing_profile_invisible_feedback_rows.md,
  ccbd22e28d23eea62ddd973476c4c33d41fa117f, audited in
  communication_audit_profile_invisible_feedback.md,
  45d8628fa1e3170fee75c45580b4f5f806099523.
* QTG: communication_inverse_covariance_profile_transport_gate.md,
  b5af91a03064fb72611d299eb348315645d6396e — original bracket
  versus live transport square and the need to retain the actual test.

