# Pure-tag killing and the singular receiving entropy debit

Date: 2026-11-09 UTC. Author: /root/receiving_trace.
Abbreviation: KRD.
Status: **exact finite-state calibration; independent audit requested**.

This note identifies the precise term created by a tempting use of OPS:
kill a path when its original posterior ceases to be sufficiently pure,
and then apply a binary power entropy to the surviving pure populations.
The calculation below is a common two-state Markov calibration, not a
kinetic counterexample and not a counterexample to a possible *combined*
native signed-current estimate. It shows why small total killed mass by
itself does not pay the removed receiving gain. The full collision and
that gain may have to be combined before taking a fine-face limit.

## 1. Exact common chain, killing, and common observation

Let the state space be `{0,1}`, let the immutable fair tag be `I`, and
start at `Z_0=I`. The single common generator is
\[
(Qf)(x)=\delta[f(1-x)-f(x)],\qquad \delta>0.
\tag{KRD1}
\]
Kill at the first jump. A death record may reveal both the true death
state and `I`; it has zero binary uncertainty. Before death the colored
subprobabilities are
\[
A_i(t,x)=\frac{m(t)}2\mathbf1_{x=i},\qquad m(t)=e^{-\delta t}.
\tag{KRD2}
\]
Thus the alive full-state posterior is exactly pure, while the total
killed mass by time `T` is `1-e^{-delta T} <= delta T`.

Use the SAME independent binary observation channel for both colors:
\[
C_\varepsilon(x,y)=(1-\varepsilon)\mathbf1_{y=x}
                       +\varepsilon\mathbf1_{y=1-x},
\qquad 0<\varepsilon<1/2.
\tag{KRD3}
\]
Set `P_i=A_i C_epsilon`. The total observed mass at either output is
`m/2`, and the current observed posteriors are `u(0)=epsilon`,
`u(1)=1-epsilon`. For `0<p<1`, write
\[
U=\varepsilon(1-\varepsilon),\quad
\phi(u)=[u(1-u)]^p,\quad
f_i(u)=\phi(u)+(i-u)\phi'(u).
\tag{KRD4}
\]
The alive copied entropy is exactly
\[
E_p(t,\varepsilon)=m(t)U^p.
\tag{KRD5}
\]
All displayed gradients are finite at each positive `epsilon`; no
endpoint differentiation is being used.

## 2. Full physical collision versus removed receiving gain

Let `J` be the pure receiving operator `(AJ)(x)=delta A(1-x)` on
measures, so `AQ=AJ-delta A`. The killed alive equation is
\[
\partial_tA=AQ-AJ=-\delta A.
\tag{KRD6}
\]
The second term removes the gain at the would-be physical receiver.
It is not merely the loss at the alive source.

The backward entropy contribution of the FULL original common chain is
\[
-\sum_{y,i}f_i(u(y))(P_iQ)(y)
=-m\delta p(1-2\varepsilon)^2U^{p-1}.
\tag{KRD7}
\]
Indeed the forward observed posterior derivative at output `0` is
`delta(1-2epsilon)`, with the opposite derivative at output `1`.
The compensating backward debit from removing the receiving gain is
\[
\begin{split}
\mathcal K_p(t,\varepsilon)
&=\delta\sum_{y,i}f_i(u(y))P_i(1-y)\\
&=m\delta\{U^p+p(1-2\varepsilon)^2U^{p-1}\}.
\end{split}
\tag{KRD8}
\]
Consequently
\[
\text{KRD7}+\mathcal K_p=m\delta U^p=-\partial_tE_p.
\tag{KRD9}
\]
The leading singular terms cancel EXACTLY. The direct killed-source
loss is indeed small; writing only that loss, however, means using the
surviving generator, whose cross-state ellipticity has disappeared.
Keeping the original strictly positive row instead requires KRD8.

For every fixed positive physical time,
\[
\mathcal K_p(t,\varepsilon)
\sim m(t)\delta p\,\varepsilon^{p-1}
\quad(\varepsilon\downarrow0).
\tag{KRD10}
\]
Thus neither the total killed mass nor its physical-time density supplies
a pointwise bound for this receiving debit uniform in the observation
floor. In particular it is not bounded by a constant times the copied
entropy times the death rate.

## 3. A fine-face calibration where the separated debit is not integrable

To make the limit-order issue explicit, let a common observation family
have `epsilon(tau)=c tau^gamma` on a sufficiently short positive interval,
where `c,gamma>0`, and put `t=L-tau` with `L>0` fixed. Then the exact
whole alive entropy satisfies
\[
\frac d{d\tau}E_p(L-\tau,\varepsilon(\tau))
=m\delta U^p
 +mp(1-2\varepsilon)U^{p-1}\varepsilon'(\tau).
\tag{KRD11}
\]
It tends to zero at the fine face and its derivative is locally
integrable there: the second term is of order `tau^(gamma p-1)`.
But the separated positive receiving term KRD8 is of order
\[
\tau^{-\gamma(1-p)}.
\tag{KRD12}
\]
It is not integrable at zero whenever `gamma(1-p)>=1`. The negative
full physical term KRD7 has the matching divergence. Therefore
one cannot discard that negative term, pay KRD8 by total killed mass,
and then pass to the fine face. All operations at a fixed positive
floor are legitimate; the issue is the subsequent separated limit.

This chosen binary observation family is only a calibration of a
claimed observation-stable payment. It is not asserted to be a
kinetic stable copy. Even for `gamma=1`, where KRD8 is integrable,
KRD10 still excludes a uniform pointwise killed-mass payment; it does
not exclude a more refined integrated estimate.

## 4. Exact scope for the research frontier

OPS may bound the probability of paths removed by a posterior-purity
stopping rule. Such a bound alone does not justify replacing the
ordinary physical entropy baseline in BPC by zero while retaining
BPC's full strictly positive physical collision row. The missing term
is the removed receiving gain, paired with the CURRENT copied entropy
gradient. KRD7--9 show explicitly where it sits and which negative
term it cancels.

The calculation does **not** rule out a proof that combines this term
with native receiving energy and the full negative collision square
before estimating it. It supplies no classical native field, no fixed
kinetic geometry, and no counterexample to the authoritative problem.

Supporting source: `degree_one_binary_power_current_and_physical_baseline.md`,
blob `0ebe305b97559dbe0e760eb4f7559abbaa78b752`, especially BPC16--18.
