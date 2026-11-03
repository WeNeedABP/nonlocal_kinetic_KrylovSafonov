# Independent audit of the cemetery-corrected binary lift

Date: 2026-11-03. Auditor: `/root`.
Source checked in full: `trace_cemetery_convex_binary_lift.md`, version
`92d2fb7fc3559c6b4246029dff1fe1f99e8a7f24`.
Verdict: **NO_GAP_FOUND in CBL1--7 at fixed K,R and on compact charts**.
This is an auxiliary normal-current construction, not a Holder proof.

## 1. The actual stop and its bounded readout

The auxiliary position is continuous at the genuine individual stop.
Its velocity changes to 3R, while the exact original post-stop mark
is retained inside psi_R(V_kappa). The relation CBL2 is literal on
both sides of the stop because psi_R is the identity on the entire
active velocity range. At an exit-causing jump, original Ito first
supplies psi_R(V_kappa)-V_(kappa-), and the transfer then supplies
3R-psi_R(V_kappa). Their sum is the required auxiliary jump; neither
the true overshoot nor this transfer is omitted.

Evenness gives |L psi_R|<=C R^(1-sigma), and the bounded Lipschitz
readout gives Gamma(psi_R)<=C R^(2-sigma), by splitting at R.
Thus both drift and transfer have finite mass at every order. This
does not assert a finite unprojected segment from a heavy true exit
velocity to 3R when sigma<=1.

## 2. The convex repair and threshold source

Integrating the continuity equation once in x gives H_t as the
negative cumulative momentum. Differentiating and using the momentum
source yields H_tt=P-b((minus infinity,x]), with the sign in CBL7.
The beta domination therefore gives the positive extra diagonal
E=beta dx-B dx, bounded by 2 beta dx. The resulting full Hessian is
positive semidefinite. The spatial slope, temporal slope, and convex
correction slope have the stated uniform finite-window bounds.

The current (rho_I^{<a},j_I^{<a},-Q_eta) has the correct vertical
sign: differentiating the exact hinge balance in a gives the
horizontal divergence equal to partial_a Q_eta. The initial and
terminal threshold faces, and the actual death transfer inside Q,
remain present. Integrating the convex hinge remainder in a gives
one half of the squared bounded-readout jump, so CBL9 is finite.
The independent entropy audit separately reconstructed these source
and time-atom steps.

## 3. The entire Hessian product is paid

I checked the two-component moment-Hessian product algebra. The
second component is a covariance of A and I 1_(A<a); symmetrizing
it splits into a threshold-straddling term paid by (A-A')^2 and a
tag-difference term paid by |A-A'||I-I'|. The first component has
the same two payments after using the bounded auxiliary velocities.
There is no missing first-component quadratic term.

The active-active quadratic part is paid by BPT with exponent
1+q<2 and bounded active velocities. The active-active binary linear
part vanishes for equal labels and is paid by the SAME-time FSG tube
for opposite labels. The Gaussian tail outside the fixed clearance
tube is uniformly bounded as its scale decreases. For a mixed
active/cemetery pair the relative velocity has a fixed sign and
magnitude at least 2R until the second death; the spatial area
formula therefore pays its linear tube by one. Both cemetery
velocities coincide, so their relative weights vanish.

The separate correction product is at most
2(beta*chi_d)(t) times a nonnegative spatial probability density.
Its integral is bounded by 4L beta([0,T]), including time atoms.
It does not require evaluating a posterior against an unregularized
singular time measure.

Fixing the spatial smoothing FIRST and then taking the time smoothing
small is necessary and sufficient here. At fixed spatial scale the
moment and horizontal fields are bounded and their time convolutions
converge in L1, which pays the product error. No different-time
version of the sharp-profile clearance was used.

## 4. The chart, limiting lift, and physical pushback

The smooth maps Id+grad F are strongly monotone and have 1-Lipschitz
inverses. Convex supporting-plane extensions on a larger chart give
the same local construction if global maps are desired. The uniform
gradient bound controls images of compactly localized currents.
The current mass, its boundary mass, and every Hessian contribution
are uniformly bounded at fixed K,R. Normal-current compactness thus
gives a subsequential lift on each compact chart.

The inverse graph limit is correctly identified with the resolvent
of the limiting convex subgradient. Strong monotonicity gives a unique
inverse value at each image point, even where the potential is not
differentiable. Uniform convergence of these inverse maps, with their
common Lipschitz bound, permits pushback of normal currents: the
straight homotopy error is bounded by the uniform map error times
the current and boundary mass bounds. Smooth approximation of the
fixed limiting inverse gives the same passage. At positive smoothing,
pushback is exact; hence the limiting physical current is retained.
No arbitrary representative of a binary spatial color is evaluated
on a collapsed chart fiber.

## 5. Limits of the conclusion

This construction uses an explicitly auxiliary cemetery motion after
death. The original full row is retained before death and in the
composed receiving source; it is not claimed after death. The convex
correction has a paid but potentially nonzero time-diagonal work.
The tag is the immutable binary I, not EMD's variable source-age
entropy weight. The argument proves neither tangency to a Hamiltonian
level nor a favorable sign of the lifted current. It also supplies no
uniform lift-mass bound as K or R tend to infinity.

These are substantive remaining obligations, not formal consequences
of normality or of a Lipschitz inverse chart. In particular the known
actual branch-reveal cancellation and straddling-pressure terms are
not removed by this audit.

## 6. Supplemental check of CBL8

Source version `2efb6f4038d1e50be70bb32693d41e9baaa2b513` adds CBL8;
the previously audited mass and chart argument is unchanged.
Verdict: **NO_GAP_FOUND in the added scoped refinement**.

On thresholds strictly below R, the cemetery velocity 3R contributes
zero to both horizontal threshold components. An odd monotone bounded
readout equal to the identity on [-4R,4R] also preserves these threshold
indicators for every true receiving velocity. The composed hinge
source still retains the full receiver and transfer; no unprojected
overshoot moment is inferred.

Keeping the forced terminal switch in the terminal face gives the
interior correction bound

    beta_int <= C_T [R/K+(T+1)R^(1-sigma)].

It tends to zero for sigma>1, R tending to infinity and K/R tending
to infinity. The corresponding position perturbation is bounded by
3RT P(death)+T E[1_(death) sup |V|]. The upper stable maximal tail
gives uniform integrability of the last first moment exactly when
sigma>1, and the displayed diagonal makes the first term vanish.
The original and auxiliary hinge potentials therefore approach one
another uniformly. Their lift-current masses can still grow with K;
none of this proves a uniform normal lift or a tangency limit.
