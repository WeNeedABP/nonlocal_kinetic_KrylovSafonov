# Independent audit of OFA27

Date: 2026-11-17 UTC. Reviewer: `/root`.
Source: `notes/alternative_ordinary_focal_affine_cancellation_and_row_correlation.md`,
Git blob `90be61d3756dcea11e7ce8b8dc0783ade8069938`.

**Verdict: NO_GAP_FOUND at the stated auxiliary-current scope.**
The complete note was read and the same-prior identities reconstructed.

For a fixed w, the shifted focal predictor is still affine in the FULL
unchanged V conditional on the unchanged Y. Its coefficients are
`a(Y+tau Pw)+b(Y+tau Pw).w` and `b(Y+tau Pw)`. Subtracting the unshifted
predictor preserves that affine form. The conditional normal equations
therefore annihilate `E[e Delta_w F|Y]` exactly. This does not require a
product prior, a receiver-symmetric row, or covariance differentiation.

On small marks the exact subtraction of an observation-measurable
reference leaves the ground difference and the original-row correlation.
The ground ratio is uniformly comparable to one and its difference from
one is bounded by C|w|. Young's inequality spends exactly half of the
genuine small-mark square and leaves C R times the finite second-mark
integral. For every large mark, the algebraic inequality in Section 3
retains half its genuine square. The full natural receiving row has
uniform finite mass, so no receiver cutoff or velocity moment loss enters
that sector. Together these give the displayed half-J bound and Cor.

Pairing w and -w in Cor yields the stated second differences of a and b
and the mixed `(b(y+z)-b(y-z)).w` term, with no missing factor of two.
The original evenness is used at the actual sender to make both k0 and
k1 even; it does not compare different senders. Both conditional row
moments remain for a state-dependent coefficient. A posterior average of
q is a valid algebraic reference but does not make either moment zero.

The finite symmetric mark annulus and compact output cutoff justify
the exact cancellations before taking a principal value. At a fixed
output compact, smooth Student moment densities and the positive full
Gram give locally bounded coefficient derivatives. The paired small
integrands have the required |w|^2(1+|V|) or |w|^2(1+|V|^2) bounds.
The large combined current has an integrable upper bound even if its
negative part diverges. The note correctly distinguishes a finite full
current identity from an upper-limit inequality and leaves the general
Cor cutoff in place unless its limit is separately justified.

The state-independent SMALL original row is a sufficient extra premise
for Cor=0; the entire large row may remain state dependent. If an original
birth label is mixed out before observing, its hidden variation cannot be
used as a fixed reference. The note keeps that distinction and the true
additional target-jump terms for a nonimmutable reward. It proves neither
general ordinary/source transfer nor an unrestricted Holder theorem.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
