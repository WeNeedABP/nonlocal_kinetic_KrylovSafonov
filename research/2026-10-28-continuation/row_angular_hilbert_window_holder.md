# Holder regularity from angular-plus-Hilbert approximation on small logarithmic windows

Date: 2026-10-28. Author: `/root/row_budget`.
Status: complete proper-class theorem candidate; separate whole-chain
interface audit requested. The vector entropy input AHE is newly written.
This combines the saved angular radial-variance and Hilbert-window routes.
The unrestricted target remains open.

## AWH1. Exact theorem

Fix d>=1, s in (0,1), 0<lambda<=Lambda, and finite nonnegative
C_A,R,B. Put sigma=2s and dmu_log(w)=|w|^(-d)dw.
There exist L_*>0, alpha_* in (0,1), C_*<infinity depending only on

    d,s,lambda,Lambda,C_A,R,B

such that the exact target Holder estimate holds under this additional
kernel hypothesis:

For EVERY deterministic window origin q0 with q0+L_*<=0, there are

- a jointly measurable angular field A_(q0)(t,x,v,theta), even in theta,
  with |A_(q0)|<=C_A and no dependence on the increment radius;
- one real separable Hilbert space H_(q0) and strongly measurable factors
  b_(q0)(t,x,v), c_(q0)(t,w), with norms at most sqrt(R), c even in w,
  and c independent of x,v;

such that at almost every equation base,

    integral_(exp(q0)<|w|<exp(q0+L_*))
       |k(t,x,v,w)-A_(q0)(t,x,v,w/|w|)
                     -<b_(q0)(t,x,v),c_(q0)(t,w)>|^2
                                      dmu_log(w)<=B.   (AWH1.1)

The field and factors may change with the window. For each chosen window,
ONE c_(q0)(t,w) is shared across all phase bases. There is no joint
measurable-selection assumption in q0. The full k has the original
stable ellipticity; its separate angular and Hilbert summands need not
be positive. No large-increment approximation assumption is added.

Then, on the original domains and classical convention,

    ||f||_(C^(alpha_*)((1/2,1) x B_(1/2) x B_(1/2)))
       <=C_*[||f||_(L^infinity(D))+||h||_(L^infinity(Q))].
                                                       (AWH1.2)

The length and exponent are existential. Their dependence is not claimed
to cover unrestricted kernels. Pure angular approximation (R=0) and pure
Hilbert approximation (C_A=0) are both included; simultaneous nonzero
summands are permitted on each window.

## AWH2. Closed mixed control constraints

Adjoin to HGC's compact Gram/baseline/multiplier space one angular
coordinate

    A in V_CA={even functions in L-infinity(S^(d-1)), |A|<=CA0},

with weak-star topology, where CA0=max(C_A,lambda). This space is compact
metrizable. On A_Q={Q^(-1)<|w|<Q}, the angular lift A(theta)->A(w/|w|)
is weak-star continuous: polar Fubini turns every L1 annular test into
an L1 sphere test. Consequently

    F_Q(A,h,k)=integral_(A_Q)|k(w)-A(w/|w|)-h(w)|^2 dmu_log

is jointly lower semicontinuous and convex. HGC's Gram domination
|<h,f>|^2<=R<Q_G f,f> remains a closed condition. The full control
space (A,G,h,k) is one compact metrizable space.

Retain these controls jointly with the actual path. G_n(t) remains
deterministic, so its limit first marginal is deterministic as in HGC4.
The averaged Gram reconstructs one deterministic time-dependent Hilbert
factor c(t,w), and the averaged h has a predictable factor b_t, with
the SAME norm bound R. The angular barycenter A_t(theta) is predictable
and has bound CA0. Closed-annulus constraints, followed by exhaustion
and Jensen, yield

    k_t(w)=A_t(w/|w|)+<b_t,c(t,w)>+r_t(w),
    integral |r_t(w)|^2 dmu_log<=B.                   (AWH2.1)

No independence of the angular, Gram, baseline or multiplier coordinates
inside the relaxed control is assumed. Their common joint barycenter
is essential to the last squared-difference inequality.

## AWH3. Original classical failure laws retain those controls

Suppose for contradiction that no finite L admits any uniform positive
estimate in AWH1. Fix 0<4alpha<beta<min(1,sigma), choose L_j->infinity,
and select classical failures with weighted seminorms so large that the
STF scales satisfy r_j<=exp(-L_j). HSI2 proves this using only the exact
pair inequality and the original normalized amplitude bound. Near-maximal
accuracy still tends to one, preserving the sharp limiting modulus.

The normalized central window pulls back inside |w_original|<1. Choose
the ONE angular field and shared factor pair provided by AWH1.1 for
that original deterministic window, then pull them back with the exact
STF coordinate map. Their bounds are unchanged. Keep alpha fixed until
this whole inner construction is complete.

Use ROR/OCM's original classical compact tests and vanishing-source
estimates. On the good equation base E keep k,A,b,c. Outside E, and on
the repaired null base set, set

    k_ext=lambda,
    A_ext(t,z,theta)=lambda,
    b_ext(t,z)=0,

while retaining the deterministic increment factor c(t,w). On E set
A_ext=A and b_ext=b. Thus the angular bound becomes CA0=max(C_A,lambda),
the Hilbert norm R is unchanged, and the residual is zero off E.

Use the fixed scalar lambda below delta_j and the original repaired
multiplier above delta_j for the actual finite-proposal law. Choose
delta_j after the individual compact test's Hessian so the generator
error tends to zero. TBI/OCM's positive-age density pays every joint
null set. The extra angular and Gram coordinates are only retained
bookkeeping variables; they do not define separate reference processes.

For each fixed A_Q, eventually it is contained in the selected central
window and lies above delta_j. Hence the actual controls satisfy F_Q<=B
there. No global or window bound is claimed for the cutoff at finite j.
AWH2's compactness therefore yields one actual law with global mixed
budget AWH2.1. ROR's stopped original test, overshoot and uniform
integrability passage makes the exact sharp u_alpha(-t,Z_t) a true
martingale. Its clipped near-binary source, energy and tag deficits
are O(alpha) by STE/DSC/MRP, uniformly in alpha.

## AWH4. Outer tag limit and communication

Complete AWH3 for alpha_n decreasing to zero. Apply LSP, retaining all
four control coordinates. The global annular constraints and deterministic
Gram marginal survive the outer compactness passage. LSP removes its
fixed finite channel J; retain the original multiplier k as a coordinate,
so the actual generator uses k-j, j=J/nu_sigma. This subtracts only one
bounded deterministic increment function.

The limiting law consequently has

    k_t^res(w)=A_t(w/|w|)+<b_t,c(t,w)>-j(w)+r_t(w),
    integral |r_t(w)|^2 dmu_log<=B,

with stable bounds lambda/2,Lambda and uniform C_A,R. On the SAME law,
LSP makes the nontrivial initial tag a Borel function of current physical
time and position.

AHE4 applies precisely to this mixed representation. Its entropy proof
pays angular, Hilbert and remainder errors on one triangular smoother;
the deterministic -j contributes no posterior displacement. The global
row budget gives a restart- and dilation-uniform occupation modulus.
The positive-volume communication argument excludes the tag. This
contradiction proves existence of L_*,alpha_*,C_* in AWH1.

## AWH5. Verification scope and exact unrestricted remainder

The new interfaces are: Hilbert-valued AE4 and the common-smoother entropy
split (AHE); adding the weak-star angular coordinate to HGC; and exact
window selection before the original-classical limit. The remaining
STF/STE/DSC/LSP, actual cutoff, tail and martingale steps are the expressly
named inherited arguments, not a new proof by unrestricted kernel selection.

At the same window parameters, AWH permits the simultaneous sum of the
reference structures in RWV and HSI, with a residual square budget. This
does not identify their existential length thresholds or imply that every
kernel lies in the union. The target permits uncontrolled base/radial
complexity on every scale. A fixed C_A,R,B satisfying AWH1.1 for a
sufficiently long length is still an additional hypothesis.

Sources: row_angular_hilbert_remainder_entropy.md (AHE),
row_hilbert_gram_control_compactness.md (HGC),
row_hilbert_small_increment_window_delta.md (HSI), ROR/TBI/RGL,
and the saved STF/STE/DSC/LSP and new-main OCM/AOC/RWV proofs.
