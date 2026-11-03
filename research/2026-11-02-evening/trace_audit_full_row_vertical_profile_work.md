# Independent audit of compensated full-row vertical profile work

Date: 3 November 2026. Auditor: `/root/trace_geometry`.

Source: `copy_full_row_compensated_vertical_profile_work.md`, frozen
Git blob `609f3466a94a73bf54d6e0498678a55b9481540e`.

Result: **NO_GAP_FOUND in FVW1--5 in the stated full-lower-row scope.**

I independently reconstructed the threshold derivative of the exact
RHF gauge. The subtraction is independent of threshold, so away
from the departure the derivative is the signed tail integral in
FVW5. For sigma>=1 its threshold singularity is a principal-value
distribution, not a finite variation measure. The proof correctly
avoids multiplying that distribution by an arbitrary continuous U.

The squared derivative divided by the ACTUAL receiving kernel is
bounded by `C|r-u|^(1-sigma)`. It is integrable at the departure for
every sigma<2. The three near-departure estimates for the squared
flux (sigma below, equal to, or above one) are correct. For distant
departures the distance from `|r-u|` to `|u|+L` is at most 2L; this
gives the claimed `C_L|u|^(1-sigma)` bound for both quotients. The
resulting occupation integral is paid by the actual local absolute
first-velocity flux, with no global first moment or velocity cutoff.
The full stable lower bound is used at the receiver r-u; it cannot
be silently replaced by a lower bound on only a smaller mark set.

At each genuine small-mark cutoff the vertical flux is continuous
and its derivative locally integrable. Both U products on a retained
physical/threshold compact are legitimate. Subtracting U at the
ACTUAL departure is exact because the constant multiplies the
derivative of the compactly supported flux test. One may verify
this first with bounded departures, then remove that restriction:
the original finite-cutoff expression is integrable using bounded
receiver U, while the compensated expression is controlled by the
displayed receiving energy and weighted kernel norm.

Cauchy--Schwarz uses precisely the original K and original receiving
jump difference. The small-mark cutoff kernels converge in the
required weighted L2 space by domination, giving the canonical
full-row distribution and the O(sqrt(Delta)) bound. Its full-row
postreceivers remain included even when they cause a genuine stop.
No post-alive receiver filter or replacement source compensator is
used.

For classical U, locally integrable flux and bounded compact
threshold derivative justify the literal vertical-work identity.
For the original continuous profile, only the compensated
distribution is asserted. Its threshold order and norm are exactly
those proved; no Radon variation, arbitrary U times a PV boundary,
or automatic product with the whole normal current is inferred.

Finally I checked the same-base-map push and face qualifications.
Keeping the actual physical base as a mark preserves the threshold
derivative and therefore the norm. Replacing that marked U by an
observed-base value at the singular derivative would require a new
energy/trace passage and is explicitly excluded. The threshold
cutoff derivative, RHF gauge dependence, actual source terms and
true death/time faces are all retained. Horizontal original-profile
work and a signed communication estimate remain unproved.
