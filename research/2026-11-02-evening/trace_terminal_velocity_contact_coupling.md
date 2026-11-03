# Finite-terminal paired-source contraction at a pure-velocity contact

Date: 3 November 2026. Author: `/root/trace_geometry`, following the
finite-terminal eighth-gauge test proposed by `/root`.
Status: auxiliary all-dimensional coupling proof; independent audit requested.

DSC3 already excludes pure-velocity raw sharp contacts, and even gives
a structural positive spatial separation, by its common receiving
fibers. This note supplies a different actual-process proof of that
exclusion. It does not claim a new unrestricted regularity theorem.

## PVT1. Exact gauge and assertion

Let `k=1+sigma`, `p=8/k>2`, `0<sigma<2`, in any physical dimension d.
The AUTHORITATIVE same-time STF/DSC gauge is

    rho(D,W)=(|W|^8+|D|^p)^(1/8).                       (PVT1)

It is not replaced by the larger additive kinetic radius. Start
two actual profile realizations at `D_0=X_1-X_0=0` and a unit
velocity difference `|W_0|=1`. Use the paired source below, retaining
the admissible original marginal rows. There are structural positive
`h_0,alpha_0,c,C` such that for `h<=h_0`, `alpha<=alpha_0`,

    E rho(D_h,W_h)^alpha
       <=1+C alpha h-c h[1-exp(C alpha)h^(alpha/k)]              (PVT2)
       <=1-c h min(alpha log(1/h),1).                          (PVT3)

Constants may depend on dimension, order and the original ellipticity
bounds. The statement retains the full original small jumps and tails.
There is no spatial-hitting-time or outgoing-return step.

## PVT2. One actual common finite ball source

Fix B=2 and take the even finite channel

    J(w)=j_0 1_(|w|<B),
    0<j_0<=lambda/(2B^(d+sigma)),     q=j_0 |B_B|.

Before its first event, and only until time h/2, both coordinates
use residual rows `K_i-J` plus ONE common rate-q source clock.
The postvelocity laws at that event are uniform on their translated
balls. Couple these two laws maximally: put their common density
on the diagonal poststate, and couple the two remaining densities
by their normalized product. Both marginal increments are exactly
uniform, centered and even. Each marginal complete row is K_i.

If `|W_pre-W_0|<1/2`, the two postvelocity balls have overlap
probability at least a structural `p_d>0`. The successful source
component sets `W_post=0` exactly. The maximal coupling kernel is
weakly continuous in the prevelocities, because ball indicators
and their intersection densities vary continuously in L1; the
remaining product has vanishing total mass when its denominator
vanishes. After its first event, or expiration at h/2, both marginal
rows are restored with separate driving channels.

At the finite-adaptive classical realization stage this preserves
the original kernel fields. The joint MRP relaxed limit retains the
original continuous profile as a marginal martingale and admissible
predictable barycenter rows. Its residual joint jumps lie on the
coordinate axes, so the relative row is the sum of even rows.
No conditional independence of whole limiting histories, or equality
with a prescribed old Borel field after relaxation, is asserted.
The finite source flag and its diagonal-match mark are retained as
in MSI7. That construction uses no future conditioning.

## PVT3. A complete short stop

Let T be the first common event, with T=infinity if the clock expires.
Let zeta be the first exit from `|W-W_0|<1/2` by the residual motion
before that common event. After expiration without a source, zeta
continues to use the full even relative residual motion. Define

    theta=T wedge zeta wedge h.

There is no simultaneous residual and source jump. Before theta,
`1/2<|W|<3/2`, and therefore

    |D_theta|<=3h/2.                                      (PVT4)

The residual maximal inequality, stopped at the common event if
present, gives for `0<beta<min(1,sigma)`

    P(zeta<T wedge h)<=Ch,
    E 1_(zeta<T wedge h)[1+|W_theta|^beta]<=Ch.             (PVT5)

This includes the actual residual overshoot. With
`R_theta=|W_theta|+|D_theta|^(1/k)`, the same bound holds with
`1+R_theta^beta` in place of `1+|W_theta|^beta`.

The unmatched common event has probability at most qh/2, and its
postvelocity is bounded by `3/2+2B`. For the matched event G,
predictable compensation gives

    P(G)>=q p_d int_0^(h/2) P(T>t,zeta>t)dt>=c h.          (PVT6)

The good-flag error inside the integral is O(t), so its contribution
is O(h^2). An O(h) noise probability has not been subtracted from
the O(h) source mass as if their constants had a favorable order.

## PVT4. The matched terminal phase, with all residual noise included

On G, `W_theta=0`, `|D_theta|<=3h/4`, and the common source is
finished. The remaining relative row is the full even sum. Its
conditional upper maximal estimate gives

    E[sup_(theta<=r<=h)|W_r|^beta | F_theta]
                                              <=C h^(beta/sigma).

Since `D_h=D_theta+int_theta^h W_r dr`, for the additive radius
`R_h=|W_h|+|D_h|^(1/k)` we obtain

    E[R_h^beta | F_theta]
       <=C[h^(beta/sigma)+h^(beta/k)
                       +h^(beta/k+beta/(k sigma))]
       <=C h^(beta/k).                                  (PVT7)

Here `1/k+1/(k sigma)=1/sigma>1/k`. Although the authoritative
initial/test gauge is PVT1, using `rho<=R` for this successful
continuation is harmless: Jensen raises its fixed constant to
alpha/beta. Hence

    E[rho(D_h,W_h)^alpha | F_theta]
                          <=exp(C alpha)h^(alpha/k).       (PVT8)

This includes every subsequent original velocity jump and the
entire residual spatial displacement. No small-noise event is
conditioned on and no terminal escape face is dropped.

On either a residual exit or unmatched source, the same upper
moment argument gives the less precise but sufficient estimate

    E[R_h^beta | F_theta]<=C(1+R_theta^beta).              (PVT9)

If a residual exit precedes an unborn common source, at most one
bounded relative source jump remains before expiration. Include
that jump explicitly in PVT9. No even-row estimate is applied
through it without this separate finite-event term.

## PVT5. Capped-log subtraction and the high-order streaming cost

Choose a smooth radial capped logarithm ell on R^d, equal to
`log|w|` for `|w|>=1/4`, with `ell(0)=0`, a finite lower bound and
bounded first and second derivatives. Let
`F_alpha(w)=exp(alpha ell(w))`. Thus

    F_alpha(W_0)=F_alpha(0)=1.

For departures in the good velocity annulus, the full even residual
generator of F_alpha is bounded absolutely by C alpha. Small marks
use its O(alpha) local Hessian; distant marks use the log-weighted
growth bound with `2alpha<=beta<sigma`. The common finite source
also contributes at most C alpha because all its postvelocities
at such departures lie in a fixed compact set. Consequently

    E F_alpha(W_theta)<=1+C alpha h.                     (PVT10)

All endpoint values in this stopped Dynkin identity are actual
postevent values; PVT5 pays their localization.

On `{theta=h}`, no residual exit or common source occurred. The
terminal velocity remains in the closed good annulus, so
`F_alpha(W_h)=|W_h|^alpha`. The EXACT gauge then gives

    rho(D_h,W_h)^alpha-F_alpha(W_h)
      =|W_h|^alpha[(1+|D_h|^p/|W_h|^8)^(alpha/8)-1]
      <=C alpha h^p.                                   (PVT11)

This is the essential high-order streaming estimate. Replacing
PVT1 by an additive radius here would lose this gain.

On a bad residual exit, PVT9 and conditional Jensen, together with
`F_alpha>=exp(-C alpha)`, imply the same capped-log subtraction as
NIP4:

    E[rho(D_h,W_h)^alpha | F_theta]-F_alpha(W_theta)
                            <=C alpha(1+R_theta^beta).    (PVT12)

Its expectation is O(alpha h) by PVT5. On the unmatched common
event it is O(alpha), integrated over probability O(h). On G it
is bounded above by the favorable difference in PVT8 minus one.
Combine PVT6, PVT8 and PVT10--12, using `p>1` to absorb h^p into h.
For small fixed h_0 the favorable bracket is nonnegative, proving
PVT2. The elementary two-range estimate used in MSI5 then proves
PVT3 after decreasing structural h_0 and alpha_0.

## PVT6. Original sharp-contact consequence and exact limitation

Let U be the ORIGINAL continuous ancient profile, expressed in the
forward reflected convention. Suppose its exact same-time modulus
is PVT1 to the power alpha and at the initial same-position unit-
velocity pair its value difference is one. Use the actual joint
MRP realization above. For the finite time h, each marginal is a
true profile martingale in the joint past filtration. Therefore

    1=|E(U_1(h)-U_0(h))|
      <=E|U_1(h)-U_0(h)|
      <=E rho(D_h,W_h)^alpha<1,

a contradiction. Only the exact same-time modulus is used; no
full-phase absolute continuity or uniform approximation modulus
is assumed. The true finite-window construction suffices.

This proves no exclusion of a macroscopic SPATIAL contact. Its
matched branch then retains the initial spatial gap, so PVT7 no
longer has the small h^(beta/k) scale. DSC3 already pays the
pure-velocity exclusion and a structural spatial separation by a
different argument. PVT is a concrete original-row finite-terminal
coupling estimate, not a claimed resolution of the remaining
spatial communication problem.

Sources read: DSC1--3,
`../../direct_same_time_contact_overlap_reduction_20261027a.md`;
STE1 for the precise eighth gauge;
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
MRP1--5; and MSI's fully marked one-source construction in
`trace_matched_source_inward_log_contraction.md`.

## PVT7. A fixed near-velocity cone, including outward pairs

The same proof gives a uniformly contracting actual block on a
whole near-velocity cone, as observed by `/root`. Choose one fixed
structural `h_*>0` sufficiently small for the proof above and suppose

    rho(D_0,W_0)=1,          |D_0|<=h_*.

The angle between D_0 and W_0 is unrestricted. In particular this
includes outward pairs in every dimension. Normalization gives

    |W_0|=(1-|D_0|^p)^(1/8)>=3/4

after decreasing h_*. Run exactly the same source experiment until
the FIXED terminal time `h=h_*`, and use the residual exit strip
`|W-W_0|<1/2`. Its velocity range is now `[1/4,3/2]`; the same
capped logarithm still equals log|W| there and has the same uniform
O(alpha) generator bound. Its initial value satisfies

    F_alpha(W_0)=|W_0|^alpha<=1.

Before the short stop, `|D|<=|D_0|+3h_*/2<=5h_*/2`.
The matched terminal phase moment is consequently still bounded
by `C h_*^(beta/k)`. The true bad-radius budget is still O(h_*),
the source match mass is at least c h_*, and the no-source/good
terminal correction to the EXACT eighth gauge is at most
`C alpha h_*^p`. All constants are uniform over this cone.

The same comparison therefore proves

    E rho(D_(h_*),W_(h_*))^alpha
       <=1-c h_* min(alpha log(1/h_*),1)<1.            (PVT13)

There is no outgoing-return continuation in this argument. The
finite terminal block itself covers both spatial orientations.
For an exact original-profile sharp contact in this cone, the two
original marginal martingale identities give the same contradiction
as in PVT6. DSC3's existing structural spatial-separation theorem
already excludes such raw contacts; the conclusion here is the
quantitative actual-coupling block with all full-row faces paid.
No extension to a macroscopic spatially separated contact follows
by this argument.
