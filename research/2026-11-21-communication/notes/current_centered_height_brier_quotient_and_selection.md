# CHQ36 — A centered height quotient for the actual binary current

21 November 2026. Author: `/root/contact_current`. Version 2.
**Auxiliary exact identity; independent audit requested.**
The selection term isolated below has no established favorable sign.
This note does not close the unrestricted target.

The root asked whether a cyclic height-weighted current can cancel the
gray-source baseline that NRL36 cannot charge to a receiving debit.
The answer at the level of an exact identity is yes: the quotient below
has a centered first variation which vanishes identically when the
height is constant. The full original jump cross term and an additional
posterior selection current survive. Neither is replaced by a receiver
moment under a different observer.

## 1. One actual cohort and a bounded optional height

Use one immutable-color, whole-space actual HSP35 v2 cohort on a finite
physical interval. Its physical path satisfies `dX=V dt`; V has no
continuous martingale part and has its original predictable,
increment-even stable row `k(w) in [lambda,Lambda]`. Retain the full
history and the actual joint physical/height jump kernel. No Markov
projection or change of physical law is made.

Fix `R>0` and put

    U_t=f_R(H_t)=R H_t/(R+H_t),       0<=U_t<=R.

HSP35 v2 S17 gives a genuine optional supermartingale `U_t-A t`.
On each finite interval its Doob--Meyer decomposition can therefore be
written

    U_t=U_0+N_t+A t-C_t,                              (H1)

where N is a martingale and C is predictable increasing. In particular
`E C_T<=R+A T`. This formulation includes the singular vertical
activity without asserting that its abstract activity measure is carried
by the physical particle state. Any harmless entrance time shift in H1
is understood literally.

The boundedness of U also gives a usable actual jump square bound.
The semimartingale square formula, localization, and `0<=U<=R` yield

    E[U]_T <= R^2+2R E C_T <=3R^2+2RA T.              (H2)

For instance the martingale integral against bounded `U_-` has zero
expectation after localization, and the nonnegative quadratic variation
passes by Fatou. This pays all physical/height cross products below
on any positive copy-age floor. Purely vertical jumps are retained in
H1, although their physical observation increment is zero.

## 2. Same SFC observer, risk, and height-weighted risk

Use the standard unrevealed full-phase SFC copy `K_h`, with fixed
`0<A_copy<=lambda/2`, and let `o=(y,z)` denote its phase output. Write

    p_i(o)=E[1_(I=i) K_h(o-Z_t)],
    q_i(o)=E[1_(I=i) U_t K_h(o-Z_t)],
    p=p_0+p_1,     b_i=p_i/p,     e_i=b_(1-i),
    h_i=q_i/p_i,  S=h_0+h_1,                          (H3)

where each nonempty color has positive p_i at positive h. A missing
color has zero Brier risk and is excluded from quotient statements.
The symbol h_i is a posterior height mean; h without a subscript is
the copy age. The original latent history and row are not revealed.

Define

    D(t,h)=integral p_0 p_1/p do,
    W(t,h)=integral (q_0 p_1+q_1 p_0)/p do,
    M(t,h)=W(t,h)/D(t,h).                            (H4)

Thus `0<=M<=2R`. W is the total height of two opposite posterior
draws, weighted by their ordinary Brier ambiguity. No independent
source prior is introduced.

The first variation of the W integrand for the addition of one actual
source of color i and height u is

    Psi_i(o,u)=e_i(o)[u-h_i(o)]+e_i(o)^2 S(o).        (H5)

Indeed, differentiating `(q_0 p_1+q_1 p_0)/p` with respect to p_i and
q_i, and setting `delta q_i=u delta p_i`, gives H5 directly. The D
first variation is `ell_i=e_i^2`. The CENTERED quotient variation is

    Phi_i(o,u)=Psi_i(o,u)-M ell_i(o)
       =e_i(o)[u-h_i(o)]+e_i(o)^2[S(o)-M].           (H6)

It satisfies

    partial_u Phi_i=e_i>=0,
    sum_i integral E[1_(I=i)K_h(o-Z_t)Phi_i(o,U_t)]do=0. (H7)

When U is the same constant u_* on every source, `S=M=2u_*` and
Phi_i is identically zero on the actual source record. This is the
precise cancellation of the constant gray-source baseline.

## 3. Exact directed quotient identity

For an output function F let

    Delta_w F(o)=[F(o+(0,w))+F(o-(0,w))-2F(o)]/2.

At each physical time define the residual frozen-height selection
current

    Sel_R(t,h)=sum_i E[1_(I=i) integral K_h(o-Z_t)
       integral [k_t(w)-A_copy] Delta_w Phi_i(o,U_t)
                                              nu(dw)do]. (H8)

The height u is HELD FIXED in this output difference. M, the posterior
means, and their shifts are the actual instantaneous values from H3--4.
In particular H8 does not replace a source coefficient by a coefficient
at a shifted physical state. The residual coefficient in H8 is a
consequence of the observation cancellation, not the generator of a
new residual physical process.

Let `kappa_t(omega,w,du')` be the conditional actual receiving-U law at
a physical velocity mark w. It is obtained by disintegrating the joint
physical-jump compensator, and retains all auxiliary receiving data
needed to specify U. Define the full original-row cross current

    Cross_R(t,h)=sum_i E[1_(I=i) integral K_h(o-Z_(t-))
       integral k_t(w) [e_i(o+(0,w))-e_i(o)]
               [u'-U_(t-)] kappa_t(omega,w,du') nu(dw)do]. (H9)

There is NO subtraction of A_copy in H9. The independent copy changes
the physical observation only, so it has no joint increment of U.
Although k is even, the true receiving-U kernel need not be; one may
pair the two complete products in w and -w, but not cancel their
height factors separately.

Finally put

    E_i(t,h,Z)=integral K_h(o-Z)e_i(t,h,o)do,
    dC_R^obs(t,h)=sum_i E[1_(I=i) E_i(t,h,Z_(t-)) dC_t]. (H10)

This is a nonnegative measure. The source A in H1 contributes exactly

    A sum_i integral p_i e_i do=2A D.                (H11)

On every positive copy-age strip the actual directed identity is

    D (partial_t-partial_h)M
       =(Sel_R+Cross_R+2A D)dt-dC_R^obs.             (H12)

The equality is an equality of time measures, with ordinary copy-age
derivatives. For a time-dependent diagonal `h=T_*-t`, it is understood
after restriction to a compact positive-age interval, or distributionally
in `(t,h)` followed by the usual diagonal integration. In particular

    (partial_t-partial_h)M
       <=2A+(Sel_R+Cross_R)/D.                      (H13)

H13 gives no upper bound for its right side and no sign for Sel_R.

### Proof of the exact decomposition

The SFC kernel equation is

    partial_h K_h-v_noise dot grad_x K_h=A_copy L_0^v K_h.

Convolving the actual physical equation and subtracting its copy-age
derivative cancels the noise-velocity transport, leaving common output
transport and the residual physical row acting on the frozen latent
variable U. Common output transport integrates to zero for every
one-homogeneous perspective functional, including W and D. One can
verify this without a velocity first moment by using the same transported
cutoffs as the SFC/HSP interfaces before passing to the whole-space
balance. This is an observation identity, not a density assertion for
the original phase law.

The actual product rule for U times a physical test has three pieces:
the physical test generator at frozen U; the actual drift `A dt-dC` of
U tested at the physical departure; and the full joint jump product
`delta U delta test`. There is no continuous physical/U quadratic
covariation, because X has finite variation and V has no continuous
martingale part. Applying the perspective chain rule for W uses H5,
and applying it for D uses ell_i. Their difference is H6. The height
drift uses `partial_u Phi_i=e_i`, yielding H10--11. The joint product
uses the difference of this same e_i, yielding H9. The remaining frozen
physical part is H8. Finally

    D (partial_t-partial_h)M
      =(partial_t-partial_h)W-M(partial_t-partial_h)D

is the ordinary quotient rule, so no derivative of M is missing from
the frozen test H8. In particular, since the SFC binary balance is
`(partial_t-partial_h)D=-T`, H8 includes the correct `+M T` quotient
term.

For justification, first use finite physical annuli and an age floor,
bounded spatial/velocity cutoffs, and the bounded cap U. Positivity of
K_h and its relative scores give bounded first/second vertical
derivatives of b_i and h_i at that age, with constants depending on R
and the floor. The signed paired integral H8 is then absolutely
integrable, bounded by `C R/h` times the total source mass. H9 passes
the small-mark limit by Cauchy--Schwarz: H2 pays the actual `delta U`
square, and the physical jump square of the smooth bounded e_i is
finite on every positive age strip. Large marks have finite rate and
bounded factors. The compensator in H10 has finite expected mass and
a coefficient in [0,1], so its sign and limit are retained. Bounded
perspective gradients justify the p_i regularization and removal.
The argument keeps the actual joint receiving kernel throughout.

## 4. What survives cyclic pairing: an explicit selection formula

For each output, color and mark set

    a_i(o,w)=E[k_t(w)-A_copy | O=o,I=i],
    c_i(o,w)=E[(k_t(w)-A_copy)(U_t-h_i(o)) | O=o,I=i]. (H14)

Both are even in w. Let a prime denote the shifted output `o+(0,w)`;
retain a_i,c_i at the UNshifted source posterior. Before averaging the
two orientations, the H8 integrand divided by p is exactly

    sum_i b_i {a_i [e_i'(h_i-h_i')
                    +e_i'^2(S'-M)-e_i^2(S-M)]
                 +c_i(e_i'-e_i)}.                  (H15)

This follows simply by taking the posterior expectation of Phi_i at
the shifted output. Averaging H15 at w and -w is the complete cyclic
selection current H8. The formula retains three pieces which cannot
be discarded separately:

- reselection of a different posterior height mean h_i';
- reselection of the opposite-height sum S' and of its centered weight;
- the same-posterior covariance c_i between height and the actual row.

Evenness of the physical increments only pairs the outputs. It is not
source--receiver symmetry, and does not equate h_i with h_i' or kill
c_i. A common state coefficient likewise need not give equal conditional
coefficients under the two color posteriors.

If the actual U process is constant within each color, with values
u_0 and u_1 INCLUDING its true receiving marks, then h_i=u_i,
`S=M=u_0+u_1`, c_i=0, and both Sel_R and Cross_R vanish. Constancy
only of the instantaneous departure heights gives Sel_R=0; it would
not by itself make Cross_R zero when true receiving heights differ.
This includes the instantaneous SCD36 diagnostic with identical constant
heights: its positive binary current is entirely compatible with H12,
because the centered height quotient is constant. Thus centering repairs
the baseline accounting, but cannot create a coercive current inequality
from a constant baseline.

## 5. Actual births, exits, and the remaining chronological gate

H12 is stated for an existing whole-space cohort with no internal birth
or deletion. For a source-age construction each fixed birth cohort
satisfies it after its own birth, with that cohort's OWN p_i,q_i,D,W.
Birth time and the chosen cohort may be observed; latent future history
remains hidden. A mixture that hides birth time has different posterior
means and must be recomputed from H3.

For a live population with actual birth or exit measures, the chain rule
adds the corresponding literal first-variation contribution

    sum_i integral K_h(o-z) Phi_i(o,u)
                           d(Birth_i-Exit_i)(t,z,u)do. (H16)

At a time atom one uses the full finite-addition/removal secant, rather
than its derivative at the old posterior. The height u is the actual
receiving or exiting cap. Unlike e_i, Phi_i is signed; neither this
boundary term nor a posterior mismatch at an exit has a free sign.
Stopping or discarding a source may therefore not be omitted from H12.

The precise new interface is H12 with H15. To turn NRL36's receiving
native separation into a paid normalized current, one would have to
combine the actual jump product H9, the favorable observed compensator
H10, and the SIGNED reselection H15 so that the moving ambiguity weight
does not repeatedly select a rare high-height population for free.
An estimate only on an unweighted receiving height moment does not
control H15/D. BHR36 concerns a different source-position observer and
does not supply this missing comparison.

No estimate of that kind is proved here. The bounded quotient has honest
time faces, so a signed selection estimate could be used without paying
the same constant source height at every logarithmic copy scale. The
next executable calculation is to insert the native two-source pair
inequality into H15 and the full cross H9, retaining the copy-noise
terms from NRL36, and test whether a nonnegative compensated combination
exists. A blanket pointwise debit-only bound is already ruled out by
SCD36 and is not retried.

## Exact source versions

- HSP35 v2, `original_singular_height_superposition_and_optional_trace_v2.md`,
  blob `fe42198eb3ab21c7ab8715666a791b6ec58385e8`, S8; matching root
  audit `4b7feb677d0406be381122d05ae460d3480e22d3`.
- SFC, `standard_unrevealed_future_copy_balance_20261027a.md`, blob
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, exact backward-copy
  cancellation and full original live cross term.
- CBR, `binary_curvature_budget_and_fresh_receiver.md`, blob
  `5dd3b3572b229db29b7b87e036d95964a0d24507`; matching audit
  `dfe0000fe98885c0797abdfbc2c80e3301c647e2`.
- NRL36, `current_native_receiver_pair_lift_and_ambiguity_tilt.md`,
  frozen blob `3e69607223177a83ac20a8cd11c244d4360b2bcf`.
- The historical NCC31 `native_tempered_brier_cross_entropy_current.md`,
  blob `fe1416b5a55596e687969b27c7a6159c5e568210`, has a related
  original-row live-label cross identity on its separate CPB/Doob-law
  scope. Its entropy payment and coefficient-energy premise are not
  transferred to the present HSP height quotient.

Version 1 is preserved as
`../versions/current_centered_height_brier_quotient_and_selection_14637093.md`,
blob `14637093cbb3389a1e8f0ab4b065f39c34da64da`. Version 2 clarifies,
following the independent particle review, that the constant-height
calibration includes actual receiving marks; no formula is changed.
