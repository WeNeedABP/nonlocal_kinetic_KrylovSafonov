# Independent audit: ball-source absorption and surviving work

Date: 2026-11-03. Auditor: `/root/entropy_gate`.

Source read in full:
`copy_ball_source_absorption_and_work.md`,
blob `b47f539048c5fb593d1be778efe4120a487fa8d0`.
The auditor also read the complete BVT1--6 and MC1--9 sources and
reconstructed the ABL limit used in BSA4. ABL and SLC were authored
by this auditor; that dependence is disclosed rather than presented
as a second independent audit of their unchanged proofs.

**Outcome: NO_GAP_FOUND in BSA1--5 in the stated auxiliary scope.**

## 1. Exact vertical kernel and absorption sign

Direct integration of the uniform ball gives

    E_r(u)=(B-|r-u|)_+^2/(4B),
    integral E_r(u)dr=B^2/6,
    partial_r E_r(u)=Gamma{u+w<r}-1_(u<r).

The tangent averages to zero because the physical mark mean is zero.
For the actual positive departure measure m this proves
`Q_extra(v<r)dr=partial_r Z_extra`, including its exact sign. Adding
the DOWNWARD current `(0,0,-Z_extra)` to the original-row current
therefore removes the extra source from its interior divergence.
The original and added downward fluxes are both positive. Its
threshold cutoff face is exactly `-chi'(Z_K+Z_extra)`.

The finite threshold derivative makes the added vertical current
normal without a derivative of m in time or position. A base-only
push preserves that calculation. The source marks must be pushed
with the same observed chart when the forward chart has a completed
time fiber; BSA2 states that qualification explicitly. A genuine
killed population retains the post-death face even when the forced
source is the exit-causing jump.

## 2. Whole compact-entropy work is invariant

The entropy potential c_eta has no threshold dependence. Thus its
pairing with the added vertical current vanishes exactly, including
in the normal-current product rule. The boundary version is

    integral c_eta chi Q_extra(<r)dr
                           =-integral c_eta chi' Z_extra.

Consequently the former interior source is carried by the retained
threshold face; it is not deleted. No sign change or cancellation of
the existing horizontal work follows from source absorption alone.

## 3. Original-threshold short-slab limit

MC13 bounds the original-threshold horizontal pair term on a compact
threshold strip by the SAME monotone covariance pressure used in
ABL. That pressure vanishes in ABL's actual shrinking-slab family.
ABL7 removes the local single transport, and RHF bounds the original
vertical mass by O(h). Therefore the remaining horizontal current
is exactly the displayed J_r in BSA8. Its derivative is

    partial_1 J_r
       =lambda_A e^Theta r_0/a_bar
                             [Gamma{u+w<r}-1_(u<r)],

because `partial_1 Theta=1/a_bar`. The limiting positive added
vertical density is `w E_r(u)` with the same w. This verifies the
interior conservative identity in BSA9 and all its signs. It does
not erase the time and threshold faces of a localized current.

The incoming u=0 example has eta(0)=0 and a strictly positive
Gamma-average of eta. On the displayed negative threshold interval,
both J_r and g_eta are positive wherever r_0 and the initial spatial
CDF are positive. A smooth spatial density and a retained interior
cutoff give a set of positive measure with strictly positive work.
The same calculation can be realized by the actual restarted tilt
over a constant stable original row started from that initial law.
It imposes neither a future whole graph nor a sharp two-label U
fidelity premise, and BSA does not claim those properties.

## 4. Scope of the diagnostic

The calculation rules out the implication from positive vertical
source absorption alone to vanishing or favorable whole horizontal
entropy work. It is not a target counterexample and does not test
an argument that supplies an additional actual overlap or signed
two-label communication estimate. The selected GSC law and the
restarted ABL family are explicitly distinguished. Their source
chronology and endpoint laws are not silently interchanged.
