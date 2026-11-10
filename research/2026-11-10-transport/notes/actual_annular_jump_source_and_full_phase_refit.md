# Actual annular jumps give a same-law full-phase source approximation

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **NAS**, version 2. Status: exact auxiliary source/refit lemma;
independent audit requested. It gives no new product overlap or
payment of the remaining coefficient covariance.

Version 1 is preserved as
versions/actual_annular_jump_source_and_full_phase_refit_v1.md,
blob f94d710216e1a7839702462371cc76e854f4a473. Version 2 makes the
observation scope of the Taylor estimate explicit; the count and source
identities are unchanged.

This construction uses the unmodified natural Doob law. Its growing
source intensity comes from actual small velocity jumps, not accelerated
resets or a likelihood change. The price is that its birth kernel is a
small-jump receiver, not a product receiver in velocity.

## 1. Actual row and annular count

Let Z_t=(X_t,V_t) be one actual conservative law on [0,T], with
X'=V and full natural transformed velocity row

\[
Q_t(w)=q_t(w){g(V_{t-}+w)\over g(V_{t-})},\qquad
\lambda\le q_t(w)\le\Lambda,\qquad q_t(w)=q_t(-w).
\tag{NAS1}
\]

A fixed natural Student g is sufficient. Any fixed fast Student from
FGT is also allowed: on |w|<=1 its log-gradient bounds give the same
estimates below. The actual compensated drift and full remaining
jump kernel are retained throughout. No large-mark rate bound is
needed for this annular calculation beyond the existence of the
actual conservative law.

Fix 0<delta<=1/2 and A_delta={delta<|w|<=2delta}. Let N_delta count
the actual velocity jumps with marks in A_delta, and write its
predictable intensity as

\[
\lambda_{\delta,t}=\int_{A_\delta}Q_t(w)\nu(dw),
\qquad \nu(dw)=|w|^{-d-\sigma}dw.
\]

The small-mark bounds, uniformly in the incoming latent record, are

\[
c\delta^{-\sigma}\le\lambda_{\delta,t}\le C\delta^{-\sigma},
\qquad |Q_t^{\rm odd}(w)|\le C|w|,\qquad |w|\le1.
\tag{NAS2}
\]

Thus this count has finitely many events on the fixed horizon for
each fixed delta. Its intensity may be history dependent. Define
the actual normalized receiving kernel

\[
P_{\delta,t}F
={1\over\lambda_{\delta,t}}\int_{A_\delta}
                F(t,X_{t-},V_{t-}+w)Q_t(w)\nu(dw).
\tag{NAS3}
\]

It keeps the actual post-jump history whenever that history is part
of the latent record. In phase notation it means the literal
receiving phase. It is not a product reset.

## 2. Positive inverse-intensity shots and their variance

For one fixed 0<h<=1 put

\[
L_{\delta,h}(t)=e^{-t/h}
 +\sum_{S\le t,\ \Delta N_\delta(S)=1}
       {e^{-(t-S)/h}\over h\lambda_{\delta,S}} ,
\tag{NAS4}
\]

where lambda_(delta,S) is predictable, evaluated before the jump.
Writing M_delta=N_delta-int lambda_delta ds,

\[
d(L_{\delta,h}-1)
=-{L_{\delta,h}-1\over h}\,dt
 +{1\over h\lambda_{\delta,t}}\,dM_\delta(t).
\tag{NAS5}
\]

The weight is nonnegative, starts at one, and has mean one.
If I is an immutable initial binary tag, it also has conditional
mean one given I. The martingale isometry gives exactly

\[
E|L_{\delta,h}(t)-1|^2
={1\over h^2}\int_0^t e^{-2(t-s)/h}
                   E[\lambda_{\delta,s}^{-1}]\,ds
\le C{\delta^\sigma\over h}.
\tag{NAS6}
\]

All assertions are at fixed delta,h. The bounded predictable
intensity in NAS2 justifies the product and isometry identities
without an explosion or localization issue for N_delta.

Let mu_i(t) be the original tagged phase law and let

\[
\nu_{\delta,h,i}(t)
=E[L_{\delta,h}(t)1_{\{I=i\}}\delta_{Z_t}].
\]

These laws have the same tagged masses as mu_i. For ANY common
observation kernel C, applied independently conditional on the
actual phase/record,

\[
\sum_i\int {[(\nu_{\delta,h,i}C)-(\mu_iC)]^2\over\mu_iC}
\le C{\delta^\sigma\over h}.
\tag{NAS7}
\]

The integrand is interpreted through the Radon--Nikodym density;
absolute continuity follows from the path weight. NAS7 is just
conditional Jensen applied to L-1. In particular, with total
variation denoting the full L1 norm,

\[
\sum_i\|\nu_{\delta,h,i}C-\mu_iC\|_{\rm TV}
\le C\delta^{\sigma/2}h^{-1/2}.
\tag{NAS8}
\]

No noise-scale factor enters this comparison. The corresponding
same-observation Bayes refit bound from HST is at most
C delta^sigma/h. All of these estimates concern bounded statistical
losses; they do not transfer an unbounded curvature integral by TV.

## 3. Exact full-phase source: retain the count/jump product

For a smooth test F, the product L F has, in addition to L dF and
F dL, the actual common-jump term

\[
\Delta L\,\Delta F
={F(t,X_{t-},V_{t-}+w)-F(t,X_{t-},V_{t-})
                      \over h\lambda_{\delta,t}}
\]

at annular events. Together with the F dL term, its compensator
gives P_delta F/h, not F/h. Consequently, if

\[
B_{\delta,i}(t)=\mu_i(t)P_{\delta,t},
\]

then the weighted weak phase equation is exactly

\[
(\partial_t-A^*)\nu_{\delta,h,i}
={B_{\delta,i}-\nu_{\delta,h,i}\over h},
\qquad \nu_{\delta,h,i}(0)=\mu_i(0).
\tag{NAS9}
\]

For a deterministic state row this is the usual forward equation.
For history-dependent rows every generator pairing is on the actual
weighted joint path/row record; projection uses its own conditional
barycenter. The ordinary mu-barycenter is not substituted for the
weighted one. B_delta likewise means the ordinary joint incoming
record followed by its actual normalized annular receiver.

This differs from the reset HST source m tensor eta. Keeping the
common-jump product is essential to NAS9.

## 4. Evenness gives a second-order copied birth discrepancy

On the symmetric annulus the normalized first two velocity-increment
moments satisfy

\[
\left|{1\over\lambda_{\delta,t}}\int_{A_\delta}
                                  wQ_t(w)\nu(dw)\right|
 \le C\delta^2,\qquad
{1\over\lambda_{\delta,t}}\int_{A_\delta}
                                  |w|^2Q_t(w)\nu(dw)
 \le4\delta^2.
\tag{NAS10}
\]

For the first estimate, the even part cancels and NAS2 bounds the
odd part by C|w|. Its unnormalized integral is O(delta^(2-sigma));
division by the intensity in NAS2 gives O(delta^2). This uses the
original increment evenness; an arbitrary nonsymmetric bounded row
would only give an O(delta) first moment.

For the rest of this section the observation depends only on the
physical phase and on fixed coordinates that are unchanged by the annular
jump (for example an original birth record). It does not reveal the
updated jump history. Let C_ell be its common positive-copy probability
kernel, twice differentiable in the incoming physical velocity in L1
of the output, with

\[
\sup_z\|D_v C_\ell(z,\cdot)\|_{L^1}\le C\ell^{-1},\qquad
\sup_z\|D_v^2 C_\ell(z,\cdot)\|_{L^1}\le C\ell^{-2},
\qquad 0<\ell\le1.
\tag{NAS11}
\]

The norm of the second derivative is its finite-dimensional tensor
operator norm; a different equivalent norm changes only C. The
bounds must hold on the actual intermediate velocities z+(0,sw), with
the unchanged record coordinates held fixed. More generally this
section applies to a record-valued observation only if an L1 Taylor
expansion with these bounds has separately been verified for the
COMPLETE actual post-jump record update. A derivative in velocity with
an updated jump history artificially held fixed does not suffice.
NAS7--8 themselves do cover arbitrary common record observations;
the extra restriction here is specific to the birth-displacement estimate.
Taylor's formula in L1, with the row kept at the original sender,
and NAS10 imply

\[
\sum_i\|B_{\delta,i}C_\ell-\mu_iC_\ell\|_{\rm TV}
\le C\delta^2(\ell^{-1}+\ell^{-2})
\le C{\delta^2\over\ell^2}.
\tag{NAS12}
\]

There is no derivative of q in this argument and no source/receiver
coefficient substitution. For the genuine joint kinetic copy,
ell=tau^(1/sigma) in its physical-velocity score direction.
For TBC's scalar ballistic observation
O=X+tau V+W_tau, the L1 derivatives are tau/a_tau and
tau^2/a_tau^2, where a_tau=tau^(1+1/sigma); hence the same effective
ell applies. Other observations are covered only when NAS11 has
been checked.

## 5. Entire copied source and a fixed positive-floor choice

Let P_i=nu_(delta,h,i) C_ell, let U=P_1/(P_0+P_1), and let
R(P)=int U(1-U)P. For a tagged population D write
L_U(D)=sum_i int (i-U)^2 D_i. The full source pairing in NAS9 is

\[
S_{\delta,h,\ell}
={L_U(B_\delta C_\ell)-R(P)\over h}.
\]

Since the Brier loss is bounded by one, NAS8 and NAS12 give

\[
\boxed{
|S_{\delta,h,\ell}|
\le C\left[
 \delta^{\sigma/2}h^{-3/2}
 +{\delta^2\over h\ell^2}
\right].}
\tag{NAS13}
\]

This is a bound for the ENTIRE actual phase source, with its actual
copied posterior, for the observation class specified in Section 4. No spatial-only replacement is used. The first
term is the shot-weight variance/refit error. The second is the
literal small-jump birth discrepancy.

For a copied characteristic with ell>=ell_min>0, fix one delta and
one h for the whole characteristic. Take

\[
h=\delta^\gamma,\qquad 0<\gamma<\sigma/3.
\]

Then the uniform source bound is

\[
C\left[
\delta^{(\sigma-3\gamma)/2}
+\delta^{2-\gamma}\ell_{\min}^{-2}
\right].
\tag{NAS14}
\]

For example delta=ell_min^K with K(2-gamma)>2 makes both terms
vanish as ell_min decreases. The total source contribution on a
fixed physical/copy interval is its length times this bound.
NAS8 also tends to zero uniformly for every observation and every
native law with the same structural constants.

Delta and h are fixed before differentiating the characteristic.
No derivative of a moving annulus or of a varying shot weight is
claimed. At any prescribed positive floor they can instead be sent
to zero after that floor is fixed. There is no exponentially large
likelihood penalty and no change of the actual physical law.

## 6. Scope and next use

NAS supplies a same-law high-activity full-phase source/refit
approximation. It can preserve bounded native fine risks by NAS8,
and it pays the complete copied source at any fixed positive floor
or under the displayed scale budget. It does not create a broad
product-velocity source, a new coarse overlap, a full-field bracket
bound, or an estimate of the remaining even coefficient covariance.
The receiving kernel approaches the identity; this limitation is
substantive.

A use in a closing argument must identify a current or potential
whose source is actually NAS9. It may not substitute B_delta for a
product reset birth, discard the unchanged full generator, or infer
unbounded-work convergence from NAS8.

Sources: HST 4f6bd2a92baa18b9baa033985f7d40865440438a for the
inverse-intensity shot/refit mechanism; DOP
998d6c31f1610640cf7a01d08b6c8466d52ad052 for natural small odd
and even row bounds; FGT fae39520f1f63fe17a4e092914784ccfa9e8b9be
for the actual conservative fast-Student law; TBC
f23d3bc7796fb18dc49b423d1a43ad40fd456cfc for its scalar copy scores.
Written through the functioning GitHub connector after the local
runtime outage. No local execution or numerical test is claimed.
