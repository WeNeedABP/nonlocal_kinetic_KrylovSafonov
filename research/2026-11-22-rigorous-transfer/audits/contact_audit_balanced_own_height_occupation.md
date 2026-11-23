# Audit of balanced whole-clock own-height occupation

Date: 22 November 2026. Auditor: `/root/contact_envelope`.

Reviewed source:
`../notes/communication_balanced_own_height_occupation_and_return_trace.md`,
exact **1f6ae9bacfcf37fc4adba60e7e1de1118b07ea87** (HOC35).

Verdict: **NO_GAP_FOUND in its stated finite-law scope.** The complete
own-height integral is independent of the live height cap, the residual
height identity includes its true terminal reward, and the native
whole-clock and return-trace conclusions follow with their stated
constants. No extra height moment or uniform mesh follows.

The auditor previously reconstructed the BPC/IPB source interface and
the BVO half-cycle identities. This review independently checks the
new optional-height and weighted-count argument, rather than asserting
independent origin for those earlier constructions.

## 1. Positive action and calendar stopping

The input is the current audited IPB source
**8de427d5326bea10958946dce12d203798c73ef0**, audit
**29520e2030ec3b64091fafabbf7681af60e7ffd1**. Its bound for the integral
of the POSITIVE actual original-height action is precisely the
quantity A_+ in H1. It applies to both physical and residual pieces,
with the original full receiver retained at the one true exit.

For any localized stopping time theta, Dynkin gives

    E F_theta<=H0+E int_0^theta (A_mode F)_+ du
                                                    <=H0+A_+.

The extension to the full stopped experiment is valid without an
unbounded squared-height estimate. F is nonnegative, the accumulated
positive action has an integrable terminal value, and localization
followed by Fatou supplies the required inequality. Equivalently
F minus its positive action is a local supermartingale with a common
integrable lower bound for its negative parts.

A deterministic calendar level r is reached at an operational stopping
time, or the earlier terminal receiver is retained. The same optional
inequality applies even though that operational time is not bounded by
a deterministic multiple of r. For each fixed r, a physical observation
occurs exactly there with probability zero; the calendar is otherwise
strictly advancing in physical mode and frozen only in residual pieces.
Thus the live calendar integral is the physical occupation. Tonelli
proves H3 without a spurious independence of height and clock.

## 2. The exact residual balance

At a finite experiment all live heights are bounded by the finite
guard, the expected number of physical observations is finite, and
the original full terminal height is integrable. Thus the two weighted
Campbell identities are legitimate directly:

    h E sum_(aux starts) F=int F dn,
    h E sum_(successful aux returns) F=int F da.

Summed residual Dynkin yields

    E sum_(successful returns)F
      +E[1_(aux exit) F_terminal]
      -E sum_(aux starts)F=int L_I F da.

Multiplication by h gives H4 with the correct MINUS terminal-height
term on its right. The row I is the actual constant row held through
that piece, and the value at its actual receiving exit is kept. There
is no source evaluation at a virtual continuation or at a projected
receiver.

IPB's original paired-curvature budget makes `int |L_I F| da` finite.
Hence the claimed equality has no infinity-minus-infinity issue.
Dropping only its favorable nonnegative terminal reward and bounding
the positive residual action by the already paid A_+ gives

    int F da<=int F dn+h A_+.

Together with H3 this is exactly H5. It does not replace the actual
height by the cap and remains uniform when the cap depends on alpha.

## 3. Native feature and count consequences

For G=exp(-alpha F/2), each of `1-G` and `(1-G)^2` is at most
alpha F/2. Their sum is therefore at most alpha F. This verifies H6
with the written factor and the whole-clock measure n+a.

The noninitial physical births are precisely successful residual
observations, with phase counting measure a/h. The actual auxiliary
starts have phase counting measure n/h. These give H7, while adding
the first physical birth contributes the separate h H0. No future
completion conditioning or receiver relabeling is used.

The result supplies an unscaled FIRST height occupation and hence
O(alpha) own-feature fidelity on the actual whole-clock carrier. It
does not imply an integrable maximum height, a higher height moment,
or an adjoint/source equation after a different observation. Those
boundaries are correctly retained in the reviewed source.
