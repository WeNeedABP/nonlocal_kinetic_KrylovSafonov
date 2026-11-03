# Inactive work for arbitrary compact entropies and its exact negative ledger

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new companion to PCW; independent audit requested. This keeps the
same actual population, completion, observation order, and threshold
gauge. It records a sign which rules out interpreting a crossing of old
high-velocity mass as a required POSITIVE entropy increment.

## IRL1. One chart and the inherited source decomposition

Keep precisely PCW1's scalar bounded-jump FPE/FAT whole-graph law,
fixed physical/velocity cutoffs, actual source, and positive-time buffer.
The nonlinear active population is
\[
 \nu_h=\zeta\chi_R(1+\psi(a_h))\mu,\qquad
 \psi(a)=(1+a)\log(1+a)-a.
\]
Its current is OCC's ACTIVE original-threshold current in its OWN
completed chart. Write \(G_h=(\tau_h,\xi_h)\), and use the active density
\(m_h\) and ordinary graph \(u\) supplied by OIW.

On a fixed compact threshold strip \(J\), set
\[
 {\cal I}_h
 =\{(y,r):m_h(y)>0,\ u(G_h(y))>r\}
       \cup\{(y,r):m_h(y)=0\}.                       \tag{IRL1}
\]
The value of \(u(G_h)\) is not assigned on the second set.

For every fixed nonnegative \(\eta\in C_c^2(\mathbb R)\) vanishing at
the two cemetery velocities, PCW2--4 prove on one common completion
\[
 W_{\eta,h}=A_{\eta,h}+S_{\eta,h}+P_{\eta,h},\qquad
 A_{\eta,h}\ll
    m_h1_{\{u(G_h)<r\}}\,dy\,dr,\quad S_{\eta,h}\le0. \tag{IRL2}
\]
Here \(W=\operatorname{div}(c_\eta T)-c_\eta\operatorname{div}T\)
is the intrinsic Lipschitz work. The singular source part is the
common-observation limit of
\[
 S_{\eta,h,n}
 =-\frac{R_{\eta,h,n}^{\rm cum}\,
                \rho_{\nu,h,n}^{<r}}{J_{h,n}}\,dy\,dr,\qquad
 R_{\eta,h}^{\rm cum}(dt,x)
 =\int_{(-\infty,x]\times\mathbb R}
       \zeta\chi_R\eta\,dR_{{\rm non},h}^{\rm sing}. \tag{IRL3}
\]
The superscript 'sing' means singular with respect to PHYSICAL TIME.
All nonnegative factors and actual receiving phases are retained.

The measures in (IRL3) are products of synchronized observed fields.
The notation does not define a product of two singular limiting
physical fields. The finite fixed-\(h\) source-clock compactness used
in PCW supplies these limits; the intrinsic sum \(W\) is canonical.

In particular \(A_{\eta,h}|_{{\cal I}_h}=0\) for every such \(\eta\).
This uses the fixed-\(h\) time-density truncation argument of PCW4.
It does not replace source-clock nullity by physical-time nullity.

## IRL2. Positive inactive work requires no low-support condition

PCW10, including the bounded-jump FTC compatibility check, gives
\[
 h|P_{\eta,h}|(E\times J)
 \le C_{\eta,R,J}L_c^2[h\log(1/h)]^\gamma
 =:\epsilon_{\eta,h}\longrightarrow0,              \tag{IRL4}
\]
where \(L_c=1+\log(1+\lambda+h^{-1})\) and
\(\gamma=\beta p/(\beta+p)>0\).

Since \(S\le0\) and \(A=0\) on the inactive set,
\[
 h(W_{\eta,h})^+({\cal I}_h)
 \le\epsilon_{\eta,h}.                             \tag{IRL5}
\]
Thus the low-support condition on \(\eta\) in PCW7 is unnecessary
for its positive-work estimate. That condition remains useful for
OIW's stronger EXACT zero identity on the positive-density inactive
region, and is not being withdrawn from that identity.

For an already constructed mass-additive positive normal subcurrent
\(T_f=\vartheta T\), \(0\le\vartheta\le1\), intrinsic multiplication gives
\(W_{\eta,h,f}=\vartheta W_{\eta,h}\). Consequently (IRL5) holds with
\(W_{\eta,h,f}\) as well. This is a statement about this same current;
no history restriction or source-pair lift is introduced.

## IRL3. The entire inactive work is an explicit reverse-clock debit

Put \(L_{\eta,h}=-S_{\eta,h}\ge0\). Restriction of (IRL2) gives the
EXACT signed identity
\[
 1_{{\cal I}_h}W_{\eta,h}
   =-1_{{\cal I}_h}L_{\eta,h}
                  +1_{{\cal I}_h}P_{\eta,h}.       \tag{IRL6}
\]
The total-variation version is
\[
 \big\|h\,1_{{\cal I}_h}W_{\eta,h}
       +h\,1_{{\cal I}_h}L_{\eta,h}\big\|_{\rm TV}
 \le\epsilon_{\eta,h}.                             \tag{IRL7}
\]
Because taking the positive or negative part is Lipschitz in total
variation, it also follows that
\[
 \big\|h(W_{\eta,h}|_{{\cal I}_h})^-
             -hL_{\eta,h}|_{{\cal I}_h}\big\|_{\rm TV}
 \le\epsilon_{\eta,h}.                             \tag{IRL8}
\]
For \(T_f=\vartheta T\), replace \(L\) and \(P\) by
\(\vartheta L,\vartheta P\); all estimates remain valid.

This pays the LOCATION and SIGN of a possible large negative inactive
work. It does not bound that debit by an additive constant. A direct
mass bound from the synchronized products is only
\[
 |L_{\eta,h}|(E\times J)
 \le |J|\,\sup_t\nu_{h,t}(\mathbb R^2)
               \int\zeta\chi_R\eta\,dR_{{\rm non},h}^{\rm sing}.
                                                               \tag{IRL9}
\]
The first factor involving \(\nu\) can grow as \(C L_c\). More
fundamentally, (IRL3) couples a CUMULATIVE reverse source to the active
below-threshold population at the same observed base. It is not the
unweighted scalar \(R_{\rm non}\) in RBE/LAC. Neither unit leading
coefficient nor a bounded multiplicity for that coupling is proved.

The identity continues to hold on the critical-time set
\(\{\nabla\tau_h=0\}\), which is contained in \(\{m_h=0\}\).
It gives no arbitrary representative of a receiving phase there.
For low-supported \(\eta\), OIW additionally sets \(W=0\) on
\(\{m>0,u>r\}\), so (IRL6) says \(L=P\) there; both then have
\(h\)-mass at most \(\epsilon_{\eta,h}\). This does not imply that
the full \(R_{\rm non}\) has small mass.

## IRL4. High-side tests have the opposite crossing sign

There is an exact stronger sign when \(\eta\) lies above all retained
thresholds. Assume
\[
 \eta\ge0,\qquad \operatorname{supp}\eta\subset[k,\infty),
                  \qquad J\subset(-\infty,k].
\]
At every positive observation, OCC's full ordered active pair kernel is
\[
 \Omega_{\eta,r}(v,w)
  =\frac{\eta(v)1_{\{w<r\}}-\eta(w)1_{\{v<r\}}}{w-v},
 \qquad
 d\Lambda_{aa}=\frac{(v-w)^2}{2J_h}\nu(dv)\nu(dw).    \tag{IRL10}
\]
It is symmetric in \(v,w\). If both velocities lie above \(r\), both
indicators vanish; if both lie below, both entropy values vanish.
For \(v>r>w\), the only possible value is
\[
 \Omega_{\eta,r}(v,w)=-\frac{\eta(v)}{v-w}\le0.       \tag{IRL11}
\]
The exchanged ordering has the same value. Hence the pair work is a
NONPOSITIVE measure before observation removal and after the common
limit. On the inactive set, (IRL6) therefore improves to
\[
 W_{\eta,h}|_{{\cal I}_h}
   =-L_{\eta,h}|_{{\cal I}_h}
                     -|P_{\eta,h}|_{{\cal I}_h}\le0. \tag{IRL12}
\]
Every positive normal subcurrent inherits this exact sign.

Thus crossing old high-velocity mass under a high-side compact entropy
would contribute NEGATIVE work. A proposed activation argument which
demands a fixed positive increment from that crossing has the wrong
sign. The raw reverse clock may pay this negative work; its presence
cannot be suppressed by (IRL5).

## IRL5. Linear age has no singular reverse debit

There is a separate useful corollary, in the LINEAR-age population's
OWN chart. Replace the nonlinear weight by \(B_{\rm lin}=1+a_h\).
MBC16 is the exact phase balance
\[
 (\partial_t+v\partial_x)[(1+a_h)\mu]
   =L_K^*[(1+a_h)\mu]+c\,\beta_{\rm source,post}
                            -c\,a_h\mu.           \tag{IRL13}
\]
There is neither convex reverse remainder nor source Bregman term.
Every compact entropy source has a time-AC projection: the genuine
source is compensated with its actual POSTmark; all other terms are
ordinary-time generator, cutoff, or decay terms. Completion and
threshold faces remain those of OCC for this new population.

The proof of PCW4 applies at fixed \(h\), now to the ENTIRE entropy
source and also to signed compact \(\eta\). It gives \(S=0\) and
\(A\ll m_{\rm lin}1_{\{u<r\}}dy\,dr\). Thus
\[
 W_{\eta,h}^{\rm lin}|_{{\cal I}_h^{\rm lin}}
       =P_{\eta,h}^{\rm lin}|_{{\cal I}_h^{\rm lin}}. \tag{IRL14}
\]

For completeness the pressure input needs no logarithmic majorant.
On a slab \([s,s+h]\), the ordinary population \(1+a_h\) is dominated
by the actual terminal path weight
\[
 1+T_h(s)+c\,N((s,s+h]).
\]
Its mass is uniformly bounded. The past-age term is APT's \(q=1\)
initial cohort; the final count term selects at most one actual future
source. A pair selects at most two. APT's same conditional bounded
pressure potential, FTC fixed-time concentration, and maximal moment
localization therefore prove the same short-slab bound
\(C[h\log(1/h)]^\gamma\). Restoring this RAW linear population introduces
no \(L_c^2\). Summing the \(O(h^{-1})\) slabs and retaining the asserted
factor \(h\) gives
\[
 h\,|W_{\eta,h}^{\rm lin}|({\cal I}_h^{\rm lin})
 \le C_{\eta,R,J}[h\log(1/h)]^\gamma\longrightarrow0. \tag{IRL15}
\]
This is total variation, not only positive work. Any already
constructed positive normal subcurrent in this linear owned chart
inherits it.

MBC17--18 simultaneously supply fully uncancelled downward births for
the linear population, with scaled birth measure \(hP_{\rm down}\)
equal to the actual fixed source/straddling measure. These facts still
do not prove that a definite entropy increment is needed before a
birth reaches the ordinary active side. No transfer of the linear
chart into the nonlinear one is asserted.

## IRL6. What an activation argument must still add

For nonlinear age, negative inactive work is accounted for by the
actual singular reverse-clock coupling in (IRL6), up to the small
pair work. For linear age, ALL inactive compact work is small by
(IRL15), and interior downward births are uncancelled.

Neither statement provides a fixed trace displacement between a
birth and its first ordinary active point. The velocity graph is
Borel, a positive normal arc may reach a different graph-side set
without a quantified entropy increment, and endpoint representatives
must still be supplied by the actual chart construction. Birth
absolute continuity at each fixed \(h\), or a small vertical current
mass, does not by itself supply that missing lower bound.

A closing use of the nonlinear ledger must also compare the
reverse-clock coupling in (IRL3) to the original scalar receiving-log
balance with its correct coefficient. A closing use of the linear
ledger must prevent arbitrarily fast activation at vanishing compact
entropy displacement. These are explicit remaining obligations,
not consequences of the current estimates.

## Frozen supporting sources

- PCW: pairing_owned_chart_positive_critical_work.md,
  befe7e2c44e982a169d5d9183017780b9e49b295.
- PCW independent audit:
  communication_audit_owned_chart_positive_critical_work.md,
  653c59836190af446159c64d97fcdc2210ea46a6.
- OCC: ../2026-11-02-evening/entropy_owned_chart_compact_entropy_calculus.md,
  5697a2620905ca513212dd908f0ba104edf18ed5.
- OIW: ../2026-11-02-evening/trace_owned_chart_inactive_entropy_work.md,
  bdd85471c4300dd2c8ba67adf9dfc1a0182111c6.
- MBC: ../2026-11-02-evening/trace_marked_boundary_source_cohorts.md,
  0325d2704a3f9c2f89f6586777a972517c3617e2.
- APT: pairing_posterior_age_total_pressure_decay.md,
  165ecd18b4a1dbc8e3698e4281919e4dd3ea7ebf.
- FTC: ../2026-11-02-window/current_small_mark_completion_concentration.md,
  d15b87dee21c3c77af26452736516fc0854db66d.

The extension to arbitrary nonnegative compact entropy, the exact
negative-work ledger, the high-side sign, and the linear-age
total-variation corollary are new here. The actual phase balances,
chart calculus, and source conventions are inherited.
