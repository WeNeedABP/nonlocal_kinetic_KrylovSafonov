# Audit of bounded canonical path-martingale correctors

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited file: `geometry_bounded_path_martingale_correctors.md`, Git blob
`78ccdd1bdbd98eb71c6d87ee75c8e00157dfb2b9`.
Dependencies checked: NCF cap algebra and source estimates; OLU's exact
receiver/classifier/path-control argument, Git blob
`dff516979027fa63cb85d0d789f7e5fd17514f06`.
Verdict: **NO GAP FOUND in the REPAIRED finite-cutoff actual construction
and its uniform bounded-payoff receiver/compactness interface.** The old
classical-U premise was unsupported and is superseded by PCR's separate
classical approximation, independently checked in
`bridge_audit_classical_cylinder_repair.md`, blob
`437045a308e025cd96f44a227cff04ac053aa0ee`. The ancient U remains continuous throughout. This does not
identify a limiting corrector, limiting selector, or scalar-forward residual.

## 1. Reference construction and the bounded Doob integrand

PCR first chooses a globally bounded CLASSICAL W_alpha approximating
the continuous original U_alpha on a growing cylinder. Its pointwise
Pucci-row projection, vanishing residual, global growth bound, and
radius choices pay the stopped W overshoot uniformly under every
selected law. It then chooses the lower cutoff using the individual
Hessian of W_alpha, with total pre-exit drift at most 2alpha². The
reference finite-rate thinning construction is therefore justified
without differentiating U_alpha or assuming finite-activity phase
occupation avoids exceptional bases. All choices precede the payoff.

The reference filtration is the natural finite marked-point-process
filtration with the initial tagged state adjoined. It has no additional
noise. Its absolutely continuous compensator has no predictable atoms;
in particular there is no hidden terminal-time information jump. The
usual direct conditional-history representation of a bounded canonical
terminal payoff yields a predictable integrand xi against N minus its
compensator. At an arrival the two conditional expectations both lie in
[-1,1], hence |xi|<=2 and g_-+xi is again in [-1,1]. The reference lower
bound on every retained mark turns its compensator exceptional sets into
P^0 dt nu exceptional sets. Reflecting such sets in w retains nullity,
so xi(w) and xi(-w) may be used simultaneously in the even selector.

The finite-cutoff likelihood ratio q/k is bounded above and below, with
bounded finite total rate on the horizon. Its stochastic exponential is a
strictly positive true martingale conditionally on the initial sigma field.
Thus the changed physical law exists, is equivalent, and retains the
initial tagged distribution. The same g and xi are fixed canonical
functionals under both laws; all their stated exceptional sets remain
null. This addresses hypothetical receiving marks as well as actual
jumps. There is no recursive definition of g through the selected law.

## 2. Exact process drift, stopping, and both caps

Under the changed law the drift of g is `integral xi(q-k_j)nu`. The
change in the drift of the CLASSICAL W is `integral Delta_w W(q-k_j)nu`.
Because q-k_j is even, their difference is exactly

    r_alpha + (1/2) integral (q-k_j)
                   [D_w W-alpha(xi(w)+xi(-w))]nu,
    |r_alpha|<=2alpha² before the exit.

This proves PMC6 with the stated sign. Symmetric bounded truncation keeps
the velocity drift zero. No untruncated large-jump first moment is needed.
All field and corrector integrals here are finite at the cutoff.

The indicator `1_(t<=tau_alpha)` is predictable: as a process in t it is
left continuous and adapted. It includes the exiting jump in the stopped
process and uses the pre-jump compact state. The stopped source
`2alpha^2(t wedge tau)+c_*alpha log(1+t wedge tau)` is continuous adapted
finite variation. Between arrivals the compensated Doob martingale has
an already-accounted absolutely continuous variation. There is no extra
continuous martingale or local-time correction to overlook.

At an active cap the inequality e_i gamma>=2alpha holds for H exactly as
for the deterministic NCF field. The scalar NCF3.2 inequality applies to
the paired process increment D^H. The paired concavity gaps are nonnegative
and are multiplied by q>=lambda/2. This yields PMC7, including the full
concavity term even where the cap slope is zero.

The sum of the two caps is between kappa minus the range overshoot and
2kappa. Its initial discrepancy from kappa is O(alpha), because g_0 is
bounded regardless of its dependence on the initial tag or phase point.
The stopped overshoot of H is at most that of W plus alpha, and PCR
pays the stopped W overshoot including the exit event. Consequently the
NCF endpoint expectation gives E(A_0+A_1)<=C_T alpha. The same integration
by parts in the continuous increasing compensator and cap sum gives the
stated L2 bound, using the inherited L2 maximal ancient overshoot. All
constants are independent of xi's variation or of the cutoff rate.
Subtracting the two cap decompositions cancels the common stopped source;
NCF's bounded-variation, stopping-deficit and clipping arguments then apply
to the actual process G. This requires no state-function interpretation of
G or D^H.

## 3. Uniform original-field receivers and the missing small ball

The scalar repaired clipping differs from clip H by at most alpha,
while clip H differs from clip W by at most alpha. On PCR's approximation
region, clip W differs from clip U by at most alpha². This gives the
corrected 2alpha+alpha² comparison at pre-exit departures and hypothetical
receivers inside that region. The bounded receiving value g_-+xi(w)
is retained. Receivers outside the doubled cylinder require |w|>R;
the entire finite-J tail of those marks costs O(alpha²). Post-exit
receivers cost O(alpha²) by the exit probability. Thus the common
receiver field remains the exact b_alpha=clip U_alpha without any
unsupported global pointwise approximation.

OLU's recording argument extends directly to a true martingale plus a
predictable BV source: at the first L selected arrivals its extra cost is
at most L times the expected total source variation. The terminal clipped
deficit is O(alpha), and the selected receiver overshoots are paid by the
maximal L2 overshoot and the uniformly bounded second moment of the finite
channel count. Selecting the channel after constructing the physical law
adds only independent mark coins; it changes no physical future or Doob
corrector. A fixed positive J below the shared structural lower bound has
uniform finite rate. Restricting it to |w|>delta does not increase that rate.
This proves PMC10 with constants independent of the payoff.

The exit event costs at most its O(alpha^2) probability for bounded
classification losses. In the velocity averaging over a in B1, the omitted
receiving ball |a-V|<=delta has volume O(delta^d). Its contribution is bounded
directly by that volume, independently of the receiver lower bound on the
remaining set. In OLU's threshold step epsilon=alpha s/(16(1+sigma)), this
extra loss is at most

    C delta^d/(alpha s) <= C alpha/s <= C(1+sigma)/s^2

in the allowed range alpha s<=1+sigma. Exit losses are equally harmless
or are absorbed into the original receiver bound. Therefore the same
fixed-s logarithmic risk estimate remains uniform over ALL bounded
canonical F_alpha, including alpha-dependent ones of arbitrarily fine
path or spatial resolution. No regularity seminorm of F_alpha occurs.

## 4. Full-row limiting law and exact scope

Extend the cutoff multiplier on its omitted small ball solely as a control
variable. For a compact smooth test its full-generator discrepancy from
the actual cutoff law is uniformly O(delta^(2-sigma)), because centered
second differences are O(|w|^2). The established weak-star compact control
space and actual path tightness therefore pass the martingale problem with
the retained initial tag to a full stable-comparable barycenter row.
History dependence and dependence on the initial tag are permitted.
The uniformly vanishing small-jump quadratic rate excludes an additional
continuous velocity covariance. The stopping-time increment estimate
excludes deterministic jump times. Position remains the transport integral.

The common original field's noisy risk passes at each fixed positive noise
radius by OLU4's tagged Gaussian-density L1 argument, not by bare weak
occupation convergence. It then yields the spatially readable tag on the
limiting actual law. This passage does not require tightness of g or xi.
It does not prove that the reference law is preserved, that different
payoffs share a transition semigroup, or that the exact selector survives
weak convergence. The note correctly leaves these stronger conclusions
unclaimed. Its new uniformity is precisely in the bounded payoff cost.
