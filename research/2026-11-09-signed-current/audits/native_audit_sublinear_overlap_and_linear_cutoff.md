# Independent audit of SLP and the linear cutoff primitive

Date: 2026-11-09 UTC. Auditor: /root/native_regularization.
Sources:

- `../notes/sublinear_overlap_linear_tensor_potential.md`, Git blob
  `7879700e381e7b3ac2a2572ad3c697e79888163c` (SLP).
- `../notes/linear_cutoff_outer_primitive_and_native_damping.md`, Git blob
  `fc6eb0f145a41cbe499c9b1626c0ff8db733769b` (LCP).

Verdict: **NO_GAP_FOUND in the stated scalar identities, weighted fine
face, exact shell primitive and conditional damping scope**.

I reconstructed the algebra independently. The parent proposed the
monomial and I discussed the covariance-direction distinction with the
source author, so those discussions are disclosed; this review did
not assume their conclusions. It does not certify a full kinetic
current bound or pay the moving spatial lower face identified in LCP.

## 1. The scalar identity and every weight term

Write `a_i` for the monomial powers and `R=P0^a0 P1^a1`.
Differentiating the linear potential under the common unit velocity
heat gives

    L_eta'=int w[Ri Ni''+Ni Rik Pk''].

Moving the two derivatives in the physical term onto `w Ri` yields
SLP11 exactly: one half of the auxiliary derivative, one half of
the third contraction, `w'' R Abar/2`, and
`w' R(Abar M-M_A)`. In particular the last weight term is not a
derivative of an unknown actual coefficient. The same expansion of
`(wR)''` gives SLP12 with the positive sign on `int w''R`.

Direct monomial differentiation gives SLP5. The negative terms are
bounded below by `-pL S` and `-2pL S`, the last term is at least
`2ell S`, and the first term is nonnegative. This gives
`c_p=2ell-3pL` with no small-contrast assumption. For
`a_*<=c_p/4`, the copy Fisher term consumes at most half of the
available negative physical term in the backward ledger. Young's
inequality for the explicit weight cross term leaves the stated
`-c_p RS/8` and a finite constant multiple of `E_w`.

The weight in SLP9 is integrable: integration in x leaves a velocity
marginal proportional to `<v>^{-k}`, and `k>d`. Its logarithmic first
and second derivatives are bounded, and
`|v dot grad_x log omega|<=m`. Thus the stated common transport
weight error is finite within the source's smooth/integrable or
legally localized scope. The source does not assert a global first
velocity moment merely from a stable tail.

## 2. The native fine face and the outer lower bound

For `q=min(a,b)`, write the integrand as

    w R <= (P U)^q P^(p-q) omega^(1-p).

The three exponents sum to one. Generalized Hölder gives SLP14
exactly, including the finite mass factor. It requires neither a
phase density upper bound nor a spatial volume bound, and fixed
positive exponents precede the native limit.

For SLP15, every incoming outer density is nonnegative. The outgoing
bound `J_i^-<=K P_i` and the identity `sum Pi Ri=pR` directly give
the claimed lower bound. No displacement of the output weight and
no source-to-receiver coefficient replacement is used. The cutoff
rate remains explicit.

## 3. Matrix scope

I reconstructed SLP16 using the log scores as vectors. Matrix
ellipticity gives the same lower constant `2ell-3pL`; no simultaneous
diagonalization is required. The matching derivative is the covariance
parameter divergence, with off-diagonal coordinates paired according
to the stated directional convention. Equivalently one may use an
orthonormal Frobenius basis of symmetric matrices to avoid coordinate
factor ambiguity.

This divergence is not the derivative of the trace potential under
one isotropic heat parameter. SLP explicitly preserves that limitation
and does not substitute the scalar calculation for a kinetic copy age.

## 4. The cutoff derivative and the signed primitive

In LCP, the physical full collision action is independent of the
cutoff, whereas `N_(i,r)` and its outer remainder both depend on it.
Differentiating the exact local-plus-outer identity gives LCP6.
The derivative of `L_r/(2c)` along `r=tau^(1/sigma)` is therefore
LCP7, including its normalization term; the raw shell has no fixed sign.

For the primitive

    Q_r#(eta)=L_r(eta)/2+int_0^eta(O_r+W_r),

substitution of LCP6 gives

    (Q_r#)_eta=P-T_r/2,
    (Q_r#)_r=(L_r)_r(0)/2-int_0^eta(T_r)_r/2.

The weight-error derivative cancels because W was included in the
primitive. The lower face has not disappeared. This is precisely
LCP10, with no appeal to raw tensor monotonicity alone.

Student translation comparison at marks `|w|<=r_*<=H` proves both
intervals in LCP11. The shell quotient is another positive scalar
coefficient interval with the same structural contrast, so the fixed
small p can be chosen for both. The third contraction is linear in
the tensor; applying SLP6 to the positive shell proves
`partial_r T_r>=0`. This justifies every sign in LCP12.

The oscillating radial diagnostic in LCP8 is also supported. The
leading normalized radial integral is the stated periodic function.
With a fixed Student observation, symmetric Taylor expansion and its
bounded relative derivatives give the weighted O(r^2) remainder
directly. The Gaussian prior does not need to remain Gaussian after
the Student convolution for this expansion.

## 5. Full stable tail and positivity of the primitive

I checked LCP13 by the stated split. At `|v|>2H`, the first region
uses comparison of `r_H(v-w)` with `r_H(v)`, and the complementary
region uses `|w|^{-1-sigma}<=C|v|^{-1-sigma}` followed by the total
Student mass. Since r<=H, the resulting H^(-sigma) is at most
r^(-sigma). On `|v|<=2H`, the maximum and a fixed positive lower
bound of the Student give the same estimate.

This proves pointwise domination of the exact incoming outer density
by `C L r^(-sigma)P_i`; the outgoing density has the analogous bound.
Convolution with the fixed other observation and heat preserves it.
Multiplication by positive `w Ri` then proves LCP14 with the factor p.
All actual outer receivers are retained. This is different from, and
does not assume, an unrestricted weighted nonlocal chain rule.

The fixed Student velocity scores are bounded by `C/H`, uniformly
after the other common convolutions. This proves LCP15. The weighted
heat identity gives `E'(eta)>=-C_wE`, and hence the stated comparison
of an earlier eta with the current E. At `eta<=kappa r^2`, the outer
primitive has magnitude at most `C kappa pL r^(2-sigma) E`, and the
local weight primitive has the same or smaller scale on the fixed
r-range. Taking one sufficiently small structural kappa proves both
sides of LCP16, including nonnegativity.

## 6. Natural normalization, damping and the exact remaining faces

The schedule has

    c=eta'=(2kappa/sigma)r^(2-sigma),
    c'/c=(2-sigma)/(sigma tau).

Differentiating `Q=Q_r#/c` gives LCP19 with the negative damping
sign. LCP10--12 bound its only positive shell term by
`C E(0)/tau`. The positive copy Fisher is absorbed by the retained
third contraction after decreasing kappa. This proves LCP20 with
its bounded weight error.

The conditional scalar consequence LCP21 is correct: `Q` is
comparable to E, so the negative Q/tau term controls a positive
multiple of `(E+Q)/tau`; multiplication by the displayed integrating
factor makes the fixed lower-face source integrable. That argument
requires the stated complete scalar ledger and its actual fine face.

Most importantly, `E(0)` is zero PURE-VELOCITY heat with every other
observation held fixed. If a spatial copy changes with tau, that
quantity becomes `E(0,tau)`, and an additional derivative enters the
primitive. It is not generally a small native zero-spatial-copy
overlap. LCP expressly retains this issue, the fixed-Student mixed
transport flux, and the matrix covariance divergence. These are
unresolved use-points, not omissions hidden in the audited scalar lemma.
