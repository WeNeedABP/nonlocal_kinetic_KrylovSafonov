# Short recent mixtures retain the ordinary native small-mark current

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **PCL**.
Status: proved current-stability lemma conditional only on the explicitly
stated relative generator bound, supplied by TGL; independent audit requested.
This is a native interface reduction, not a heterogeneous-current estimate.

VCF removes the fixed-age restriction from the fine budget and pays BSC's
short-age source. A separate question is whether the actual recent source
has thereby changed the unpaid current. The answer for the small-mark
current is quantitative: it differs from the ordinary native current by
at most C h/tau, even after the posterior is refitted. On VCF's native
schedule this difference has vanishing GAC-weighted cost.

## 1. Exact scalar kernel and one relative generator hypothesis

Fix a physical age c=L-tau and retain the original observed birth s.
Let z denote the latent phase and binary tag, U(z)=X+tau V, and
k_tau be the actual TBC tempered ballistic density. Let rho(z,w) be the
full retained-half natural residual row

\[
 \rho(z,w)=Q_{\rm nat}(z,w)-(A_0+a_*/2)\ell(w),
 \qquad \ell(w)=\langle w\rangle^{-d-\sigma}.
 \tag{PCL1}
\]

It is positive. Its small even part is uniformly bounded, its small odd
part is O(|w|), and its complete large-mark rate is uniformly bounded.
These are the original BRCI/FRR native bounds. No row is declared even
after the natural transform.

The input needed below is the pointwise kernel estimate

\[
 \left|{\rm PV}\int_{|w|\le1}\rho(z,w)
 [k_\tau(y-U(z)-\tau w)-k_\tau(y-U(z))]\nu(dw)\right|
 \le {C\over\tau}k_\tau(y-U(z)).
 \tag{PCL2}
\]

The PV is the original symmetric cutoff; the odd drift is retained.
TGL proves this for the exact kernel by combining its two-sided tempered
density profile with its relative first/second scores, even pairing, and
the O(|w|) odd coefficient. PCL does not substitute the weaker L1-only
BSC generator bound for PCL2.

For ANY positive finite latent measure m on this same phase/tag space,
with the same row function rho at the fixed physical time, define

\[
 P_i^m(y,s)=\int1_{\{I=i\}}k_\tau(y-U(z))\,dm(z,s),\quad
 P^m=P_0^m+P_1^m,\quad u_m=P_1^m/P^m,
\]
\[
 A_i^m(y,s)=\int1_{\{I=i\}}
 {\rm PV}\int_{|w|\le1}\rho(z,w)
 [k_\tau(y-U(z)-\tau w)-k_\tau(y-U(z))]\nu(dw)\,dm(z,s),
 \quad A^m=A_0^m+A_1^m .
 \tag{PCL3}
\]

The A subscript is a color here; the fixed copy constant A_0 in PCL1
is a different object. These definitions are fiberwise in the observed
birth coordinate. They may equivalently be read as densities with respect
to a common dominating birth measure.

PCL2 gives |A_i^m|<=C P_i^m/tau and |A^m|<=C P^m/tau. The small-mark
retained-half Brier current is exactly

\[
 {\cal T}_{\rm sm}(m)=\int
       [2u_m A_1^m-u_m^2 A^m]\,dy\,ds .
 \tag{PCL4}
\]

This is the actual immutable-bit current, written after integration by
parts in the observation variable. The physical mark, copy subtraction,
and half common square are all encoded in rho. It is not a current
computed at a predictor fitted to a different prior.

## 2. Lipschitz continuity in the entire tagged prior

Let m and m' be two positive finite latent measures on the same space,
put delta m=m'-m, and let |delta m| be its variation measure. Then

\[
 \boxed{\displaystyle
 |{\cal T}_{\rm sm}(m')-{\cal T}_{\rm sm}(m)|
       \le {C\over\tau}\|\delta m\|_{\rm TV,1}.}
 \tag{PCL5}
\]

The norm is total variation mass. In particular, it is twice the usual
supremum-over-events distance for probability measures of equal mass.

Here is the refit calculation. Interpolate m_r=(1-r)m+r m',
0<r<1, and differentiate its own posterior u=P_1/P:

\[
 \dot u={\dot P_1-u\dot P\over P}.
\]

The variation of PCL4 is

\[
 {d\over dr}{\cal T}_{\rm sm}(m_r)
 =\int\{2\dot u(A_1-uA)+2u\dot A_1-u^2\dot A\}\,dy\,ds .
 \tag{PCL6}
\]

Let P^{abs} be the output of |delta m|. Positivity of the kernel and
PCL2 imply

\[
 |\dot P_1|+|\dot P|\le2P^{abs},\quad
 |\dot A_1|+|\dot A|\le {2C\over\tau}P^{abs},\quad
 |A_1-uA|\le {2C\over\tau}P .
\]

Since 0<=u<=1, every term in PCL6 is bounded in absolute value by
C P^{abs}/tau. Its integral is
C||delta m||_{TV,1}/tau, independent of r. Integrating r proves PCL5.

Where P=0 all component densities vanish and the current is assigned zero.
On the interior interpolation interval P>0 wherever either endpoint
output is nonzero. One can first integrate over compact r-subintervals,
use the displayed common integrable bound, and take the endpoints.
Thus no lower density bound or hidden posterior derivative norm is used.

The corresponding Brier risk satisfies the simpler estimate

\[
 |B(m')-B(m)|\le\|\delta m\|_{\rm TV,1}.
 \tag{PCL7}
\]

For a proof, B(m) is the infimum of the squared-error loss over predictors
in [0,1]. Each such loss has integrand between zero and one. Comparing the
same predictor in the two experiments and then taking both infima gives
PCL7. No predictor is kept fixed in the definition of either risk.

## 3. Apply to the actual ordinary/recent mixture

At this SAME physical age and original birth fiber, BSC gives

\[
 \Xi_h=(1-h)\mu+h\nu_h .
\]

Both mu and nu_h are actual mass-M tagged measures on the same native
law, with every postarrival physical jump and original exit convention
retained. Hence

\[
 \|\Xi_h-\mu\|_{\rm TV,1}
     =h\|\nu_h-\mu\|_{\rm TV,1}\le2hM .
\]

Applying PCL5--7,

\[
 \boxed{\displaystyle
 |{\cal T}_{\rm sm}(\Xi_h)-{\cal T}_{\rm sm}(\mu)|
       \le C hM/\tau,\qquad
 |B(\Xi_h)-B(\mu)|\le2hM .}
 \tag{PCL8}
\]

This estimate does not require q to vary slowly in phase, time, or mark.
It does not identify nu_h with its instantaneous product source.
All three posteriors are separately fitted to their own exact priors.

For completeness, the full tail of either current has the one-sided
bound

\[
 \begin{split}
 {\cal T}_{\rm tail}(m)
 &=E_m\int_{|w|>1}\rho(z,w)
    \{(I-u_m(O))^2-(I-u_m(O+\tau w))^2\}\nu(dw)\\
 &\le C E_m(I-u_m(O))^2=C B(m).
 \end{split}
 \tag{PCL9}
\]

The last equality uses I in {0,1}. Its complete natural rate is bounded.
This retains the whole receiving square before discarding it favorably.
PCL does NOT assert an absolute risk-sized bound for the tail difference
between two priors: the receiver posterior may change at outputs where
the original density is very small.

Consequently the two FULL retained-half currents admit the same form of
sufficient upper gate

\[
 H(m)\le {\cal T}_{\rm sm}(m)+C B(m),
\]

while their small-mark terms differ by PCL8. A proof using additional
favorable tail structure is not declared equivalent by this observation.

## 4. The exact GAC-weighted size of this change

Use VCF's varying age h_alpha(tau)=sqrt(alpha) tau^M, M>=1, and the
GAC common minimum floor tau_min=e^{-Z_alpha} with
G(Z_alpha)<=alpha^{-1/4}. Then

\[
 \int_{L0}^{2L0}\int_{\tau_{\min}}^L
 G(\log(1/\tau))
 |{\cal T}_{\rm sm}(\Xi_{h_\alpha})-{\cal T}_{\rm sm}(\mu)|
                 d\tau\,dL
 \le C\sqrt\alpha\,G(Z_\alpha)\le C\alpha^{1/4}.
 \tag{PCL10}
\]

This is the same small order as VCF's completely paid source/age term.

More generally suppose a same-law small-mark upper bound on either prior
has the form

\[
 {\cal T}_{\rm sm}\le(A+\Gamma)B+de/d\tau,
\]

in the corresponding measure sense, A>=0 and Gamma>=0. Replacing it by
the other prior using PCL8 adds at most the positive measure

\[
 C\{h_\alpha/\tau+(A+\Gamma)h_\alpha\}\,d\tau .
 \tag{PCL11}
\]

On the one GAC good horizon set where int A<=K, its amplified mass is at
most

\[
 C(1+K)\sqrt\alpha\,G(Z_\alpha)\longrightarrow0.
 \tag{PCL12}
\]

For the Gamma term use
int Gamma(tau)G(log(1/tau))dtau<=C G(Z_alpha), which follows by
differentiating the defining exponential amplification. The A term uses
h_alpha<=sqrt(alpha) and the stated good-horizon bound. This is not an
unweighted error estimate substituted after comparison.

Thus the SMALL-MARK sufficient current gate can be transferred between
the ordinary native law and this short-age mixture with vanishing
comparison error. Tight A clocks are handled exactly as in GAC by fixing
K, taking alpha to zero, and then discarding the small bad horizon set.

The true recent product source has not been removed from the dynamics:
BSC's birth/death equation and VCF's source estimate still govern Xi_h.
What is proved is that its small mixture mass cannot, by itself, change
the unpaid small-mark current by an order-one amount on the allowed
window. A closing argument must extract further signed information from
the field/decoder or the actual native chronology.

## Sources, scope and next action

- TGL: notes/tempered_generator_bound_and_native_live_to_bit_current_transfer.md,
  e667ac43b34b61b50d2e313fbb5fff8040d355d8, under this run's root.
  PCL2 is its exact relative small-mark generator conclusion. That lemma
  is being independently audited; PCL's interpolation proof is conditional
  on the displayed bound and remains a separately checkable statement.
- VCF: notes/common_count_dominator_and_varying_age_logarithmic_fine_budget.md,
  38b492d4c1612c4b1f29682f464d8e5b5e766ab9, this run; independent audit
  eace8aaf0bf61e79c79fba6ef32111bec36e9382.
- BSC: 88882729ae4723847f06e644d59d3a4c33dbae9e;
  BRCI: f2cdcb0798bb547a06b8761f67ddaaaa61b6386a;
  TBC: f23d3bc7796fb18dc49b423d1a43ad40fd456cfc;
  GAC: 369338011ea2f0a62edd4920776cbb9245f73264.
  These are the exact original notes under research/2026-11-10-transport/notes/
  in initial main 0694a20196ec0978d1de913310c95913aa6f8861.

This reduction keeps the original CWF/native law. It does not transplant
a smooth GSM baseline, a Bellman field, or a distinct occupation estimate
onto that law. The next substantive obligation is an estimate for the
ordinary native small-mark signed current using its common spatial
decoder and field work, or a full-current estimate using favorable tails.
PCL supplies neither estimate.
