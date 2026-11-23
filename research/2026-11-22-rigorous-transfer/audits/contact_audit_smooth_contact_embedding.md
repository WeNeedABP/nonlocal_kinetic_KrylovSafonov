# Independent audit of the smooth genuine-contact decoder embedding

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `notes/challenge_smooth_contact_embedding_of_two_dimensional_decoder.md`.
Exact candidate blob: `97f0597103c6fe766f2757bd6a01f643a15a941e`.
Identifier: **SCE35 independent audit**.
Verdict: **NO_GAP_FOUND in the stated auxiliary-countertest scope**.

The reviewer separately audited the antecedent SJD decoder, exact
`21d4b5d5544e53241a024fea876662a9eb2d7ad1`, in
`audits/contact_audit_two_dimensional_single_jump_decoder.md`, exact
`6c1de7da67f4a037b1104309b9db1ceda34ffc70`. The present review checks the
new contact embedding and all claims added to that input. It does not
assert an independent origin for the earlier decoder construction.

## 1. Exact scope

For dimension two and each fixed `0<sigma<1/1000`, the candidate builds
smooth complementary fields and a common stopped law with a positive
constant stable component and genuine quadratic velocity-contact resets.
Full receiving curvature, material action, original constant-row source
action, jump energy, contact/reset resources, and unscaled own-height
moments tend to zero along that law, whereas the two same-time spatial
occupation measures remain separated. No pointwise global original
source estimate or normalized global sharp modulus is claimed.

Those last exclusions are indispensable. The candidate is not a target
counterexample and does not contradict the RSC/CMC constructions, whose
original global PDE hypotheses are stronger than their output ledgers.

## 2. Smooth contact geometry reconstructed

The periodic cap has distributional second derivative
`psi_0''=-1+r sum delta_(kr)`. Periodic convolution gives the displayed
smooth lower bound `psi''>=-1` and exact value `-1` off the mollifier
bands. Thus `q|v|^2/2-B_i` is globally convex and affine on the declared
shrunken gaps. Keeping a coordinate in a band, or barycentrically
rounding it to the two endpoints of its gap, preserves its mean. The
product law is supported in a single affine face. Expanding the
quadratic term proves the exact gain

    E[B_i(U)-B_i(v)] = (q/2) E|U-v|^2.

This is compatible with smoothness: the outputs are contact-band
endpoints rather than the nonsmooth cap's isolated lattice corners.

The global complementary formula gives `G_i<=B_i` everywhere, with
equality on its own plateau. At a guarded sender and every prospective
receiver, equality holds. Consequently the supporting plane for the
cap is also a global support for the original obstacle, with equality
at all those points. The original `G_i` contact law is therefore exact;
its envelope gap is zero. In this version the sender can itself be a
contact point on a flat face; the candidate does not claim otherwise.

The time extension is also correct. Each cell coordinate
`[x+(t_(j+1)-t)v]/Delta-r a_i` is annihilated by `Y`. At most two time
partition functions are active, their total variation is `O(N)`, and
their velocity multipliers are bounded. This proves the claimed
integrated material estimate without a hidden dependence on the width
of the time blending windows.

## 3. Prospective guards, coupling, and true exits

The robust SJD event controls every prospective corner, not only the
corner sampled by the original literal reset. At a mesh time the own
forecast-plane equation is independent of the integer receiver index.
The competing opposite plane that can meet it depends only on the
unchanged position and is removed by the already paid boundary event.
The other opposite forecast plane is separated by the offset, and
priority suppresses lower sheets. Thus the sender and all prospective
band endpoints lie inside the same plateau when their `O(eta/r)`
normalized perturbation is smaller than the reserved margin.

I reconstructed the error recurrence. If matched grid indices give
forecast error `Delta e_j`, then the next spatial error is `Delta e_j`
and the post-reset velocity error is `e_j-e_(j-1)`. Therefore the phase
error stays `O(Delta eta,eta)` until an index mismatch; it does not grow
as `N eta`. Barycentric index probabilities change by `O(eta/r)` per
step, including the case where the new law is fixed inside a contact
band. A union bound gives `O(N eta/r)=O(Delta^998)`.

The full stopped-path mismatch assertion in S14 concerns the common
band law and the externally indexed **band** law, with the same physical
stop. The comparison to the literal lattice law is a high-probability
phase-closeness coupling, not equality of those two paths. This is the
meaning of the two preceding sentences and is the interpretation used
throughout this audit.

Different physical stops cause no loss of control. Use the literal
decoder on the fixed comparison box of radius `R+1`, and stop the new
law at its own actual radius-`R` exit. Before that stop the comparison
path cannot exit the larger box while the phase error is small. A large
stable exit receiver is covered by SJD's exterior spatial decoder;
the full receiver remains in the payoff. A reset causing exit is
sampled in full. A failed prospective guard stops before sampling any
reset. There is no rare branch on which the algorithm continues with
an uncontrolled contact rule.

Every performed reset has variance at most `d r^2/4`, independently of
the good event. The global expected sum is `O(Nr^2)`, and the associated
stopped martingale has the claimed Doob estimate. Only reset increments
enter that quadratic variation; heavy-tailed stable exits cancel in
the same-driver comparison.

## 4. Full receiving loss and normalized Dynkin sign

At a live own-plateau source, set `ell=B_i-G_i>=0`. It vanishes on a
neighborhood of that source, although no uniform neighborhood is needed.
The full loss

    D_i = c_ref int ell(v+w) nu(dw)

is therefore well defined at each such source. Globally bounded smooth
fields also give the usual finite-stage local integrability. The exact
source identity is `A_c G_i=A_c B_i-D_i`. For paired increments,
`delta_w^2 G_i=delta_w^2 B_i-ell(v+w)-ell(v-w)`, proving
`P_i<=P_B` and `N_i<=N_B+D_i/c_ref` with the stated normalization.

Write `delta=1-G_i`. Between resets,

    A_c(delta/q) = -A_c B_i/q + D_i/q - l delta/q.

At a genuine reset its conditional expected jump is
`-E|Delta V|^2/2`. Solving the stopped Dynkin identity for the loss gives
exactly S18, with the **positive** reset-variance term on its right.
Thus no favorable sign has been inserted incorrectly.

At all live sources `delta<=C q r^2`. At the actual terminal receiver
the same bound holds on the robust event; on its complement use only
`delta<=1` and `q>=q_0`. This gives
`E(delta_tau/q_tau)<=Cr^2+e_N/q_0`. The complete loss budget is therefore

    R_N = r^2(1+l+N) + r^(2-sigma) + e_N/q_0.

With the exact schedules in S2, every exponent is positive. The least
listed one is `7/8-500sigma>3/8`. No receiving tail or contact smoothing
remainder is dropped: the global amplitude/Lipschitz calculation is
integrated over all marks, splitting only at the finite scale `r`.

## 5. Derived resources and heights

The full absolute first-increment bound for the cap is valid because
`sigma<1`: integrate `Cqr|w|` for small marks and `Cqr^2` for large marks.
It gives both paired-curvature and squared-increment estimates uniformly
in `eta`. At a live source the material derivative of `G_i` equals that
of its cap. The loss comparison then pays full `P_i+N_i`, absolute
constant-row source action, and original constant-row jump energy.

For the energy estimate,
`Delta G_i=Delta B_i-ell_i(receiver)` and `ell_i^2<=C ell_i`; hence the
stated bound by cap energy plus `D_i` is valid. Reset endpoints are
guarded own-plateau points, so their feature difference is bounded by
`Cq r^2`; summing its square divided by `q` yields S22. The common
maximum's receiving switch gap is also bounded by `C D_i`, since an
opposite-majority receiver has own `G_i<=sqrt(c_prod)` while its cap is
uniformly near one. Material and paired-curvature comparisons for the
maximum follow at its live, unique-majority sources.

The logarithmic features satisfy `F_i>=0` and
`alpha(F_0+F_1)=1` exactly. On good paths they are
`O(q_f r^2/alpha)`; otherwise `F_i<=1/alpha`. For each fixed `1<=p<2`,
the exceptional exponent is
`1-500sigma-p/4>0`, proving S23 including the true terminal receiver.
Since the `G_i` remain globally bounded below by `c_prod`, the native
exponential birth and logarithmic source chain are uniformly controlled
by their feature energy and source action. Finally
`q_f/alpha=Delta^(-3/16)` times `R_N` still tends to zero, as asserted.

## 6. Spatial separation and limitation

The spatial coupling error `O(Delta eta)` is much smaller than the SJD
spatial tubes and their uniform separation. The extra guard/class loss
is negligible, while the same-reference martingale comparison supplies
a positive surviving mass in a fixed sufficiently large box. Spatial
quadratic overlap therefore still vanishes. The construction is
periodic in position with period `L`; translating the second cohort by
`L(N^2,0)=(1,0)` leaves every code and contact formula unchanged and gives
fixed macroscopic initial separation.

The result legitimately excludes a communication principle based only
on the listed actual-law ledgers, smooth genuine contacts, and a
positive stable floor. It does not exclude a principle using the full
global original PDE or the exact normalized sharp-modulus/barrier
structure. The on-law source action is not a global source bound, and
the example's highly oscillatory complementary fields do not satisfy
the normalized global sharp modulus. Those two missing inputs must
remain explicit in every use of this audit.
