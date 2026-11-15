# Bounded Fourier-measure rows have spatial power nonconcentration

Date: 2026-11-15 UTC.
Authors: `/root/independent_route` and `/root`.
Abbreviation: **FMR**, version 1.
Status: direct finite-activity theorem and conditional full-activity
corollary; fresh audit requested.

Provenance: the authors independently reconstructed the direct
finite-rate Dyson/Fubini passage from PTF to a continuous Fourier
library. `/root` requested the explicit subprobability-kernel
formulation to avoid an implicit measurable polar-decomposition step.
The all-mark corollary uses `/root/lag_flux`'s independently audited
MTS coupling theorem; that coupling is not re-proved here.

## 1. Explicit Fourier-kernel class

Use global transport X'=V on R_x^d times R_v^d and the complete
normalized stable measure nu_sigma, 0<sigma<2. Let
0<=epsilon_*<a_0. On the frequency space R^d times R^d, with coordinate
theta=(xi,zeta), prescribe a Borel subprobability kernel

    Gamma_(r,w)(d xi,d zeta),   Gamma_(r,w)(R^(2d))<=1,

and a complex Borel multiplier b(r,w,xi,zeta) with |b|<=1. Require
Gamma_(r,-w)=Gamma_(r,w) and b(r,-w,theta)=b(r,w,theta). Define

    q(r,x,v,w)=a_0+epsilon_* Re integral
       b(r,w,xi,zeta) exp(i[xi.x+zeta.v]) Gamma_(r,w)(d xi,d zeta).
                                                               (FMR1)

This explicit kernel and multiplier are the data. No measurable polar
factorization of an unspecified complex measure is assumed. The row
is Borel, real, original-even, and lies in
[a_0-epsilon_*,a_0+epsilon_*]. No frequency moment, common frequency
support, or time modulus is assumed in the finite-activity theorem.

For that theorem assume an even B with nu_sigma(B)<infinity such that
Gamma_(r,w)=0 for w outside B. The row then has its entire a_0 stable
baseline on the complement, including all marks outside the perturbed
physical support. A torus version is obtained by requiring xi to lie
in its integer dual lattice.

## 2. Finite-activity theorem

For any finite signed initial phase measure of TV at most M, the actual
forward law of FMR1 satisfies, on every strip [h,2h] with h>0,

    integral_h^(2h)|Phi(t;k)|dt <=C M(1+|k|)^(-gamma),
    integral_h^(2h)|Phi(t;k)|^2dt <=C M^2(1+|k|)^(-gamma),       (FMR2)

with C<infinity and gamma>0 depending only on
d,sigma,a_0,h,epsilon_*/a_0. For positive initial measures its spatial
marginal satisfies

    integral_h^(2h) sup_x mu_t^X(B_r(x))^2dt <=C M^2 r^gamma.  (FMR3)

The constants are independent of the Fourier kernel, the physical
activity, its time/mark dependence, and the initial velocity law.

### 2.1 Actual law and direct Duhamel calculus

The common finite physical support makes q-a_0 a bounded finite-rate
perturbation. Remove the baseline's B-jumps and use proposals on B of
rate (a_0+epsilon_*)nu_sigma(B), accepting with the actual q ratio.
Interlacing with the remaining stable process constructs the actual
conservative law directly. Its state coefficient is Borel; a finite
number of proposals on a finite horizon needs no state Lipschitz
assumption. Each proposal is evaluated at the actual left state.

The perturbation operator has bounded norm at most a structural
multiple of epsilon_*nu_sigma(B). Its finite-order time-ordered
expansion is therefore absolutely integrable against the Fourier
labels and physical marks. More explicitly, the absolute Kth
finite-rate integral is bounded by

    [2 epsilon_* nu_sigma(B)t]^K/K!,

up to the harmless convention for the paired generator. This permits
Fubini at every finite order. Applying the expansion to a Fourier
test gives exactly the continuous-word version of PTF5--7. This is
a direct computation for the prescribed law, not a limit of finite
Fourier libraries.

### 2.2 Positive routing and recorded physical times

At a physical mark w sampled from the complete affine holding clock,
choose theta from the subprobability kernel Gamma_(r,w), where r is
the recorded new physical time. Kill the auxiliary word with the
remaining probability, and choose an independent fair sign e.
The complex factor is b for e=+1 and its conjugate for e=-1; its
modulus is at most one and is discarded in the positive majorant.

Thus the total positive perturbation symbol is bounded by

    integral [1-cos(eta.w)] Gamma_(r,w)(R^(2d))nu_sigma(dw)
                                                    <=|eta|^sigma.

The c-clock row-mass bound and the amplitude reserve remain exact.
The continuous signed frequency label updates

    S_new=S+e xi,
    Z_new=Z+e[zeta+r xi].                        (FMR4)

On the next older free interval the frequency is still

    eta(u;t)=t k+Z_new-u(k+S_new).

Every selected label is a finite vector almost surely. No bound or
moment of its size is needed: HTI's joint reference domination and
WPI's Whitney entropy constants are uniform in those vectors.

Given a recorded history, Gamma_(r,w) is a function of recorded
output only. Applying identical routing to the true and reference
clocks therefore does not reweight external time inside the recorded
Whitney interval. PTF's first shifted-clock reference, its one-time
L_N^(-beta) width cost, all later interval invariants, and the joint
likelihood moments apply without change. Countability of the label
set was not used in any of those arguments; all positive integrals
are justified by Tonelli.

PTF's long-interval extraction and older-suffix summation consequently
give its order bound PTF17. Choosing p' sufficiently large at the fixed
contrast reserve sums every order and proves FMR2. The positive
sinc/Fejer argument proves FMR3 with the same exponent.

## 3. Conditional full-activity corollary with an actual-law passage

Now drop finite physical activity from FMR1. Assume instead that the
RESULTING original row is globally state-Lipschitz on each fixed
time strip, uniformly in physical mark:

    |q(r,z,w)-q(r,z',w)|<=L_H |z-z'|, 0<=r<=H.   (FMR5)

The individual L_H may be arbitrarily large. A sufficient condition is

    sup_(r<=H,w) integral (|xi|+|zeta|)|b(r,w,xi,zeta)|
                                    Gamma_(r,w)(d xi,d zeta)<infinity.
                                                               (FMR6)

Indeed |exp(i theta.z)-exp(i theta.z')|<=|theta||z-z'|,
so FMR6 implies FMR5 with epsilon_* times that moment. FMR5 itself
is enough; no particular moment representation is required.

Under FMR5, MTS1--5 construct the canonical full original-row law and
couple it with the law whose small physical coefficients are replaced
by the stable baseline:

    q_delta=a_0+1_(|w|>delta)(q-a_0).             (FMR7)

This cutoff is exactly FMR1 with
Gamma_(r,w)^delta=1_(|w|>delta)Gamma_(r,w), so it has finite physical
activity. Its row has the same structural bounds and state Lipschitz
constant. MTS gives, for each fixed k and finite horizon,

    sup_(t<=H)|E_z exp(i k.X_t)-E_z exp(i k.X_t^delta)|
                 <=C_(L_H,H)(1+|k|)delta^[(2-sigma)/2],        (FMR8)

uniformly over deterministic starting states. All physical receiving
tails are retained in both processes; only the small coefficient is
replaced, and its full stable baseline remains.

Apply FMR2 to q_delta with constants independent of delta and L_H.
Integrate FMR8 against an arbitrary finite signed initial measure and
pass to the limit at each fixed frequency. This gives FMR2 for the
actual full q law with exactly the same structural C,gamma. The
row-dependent Lipschitz constant has disappeared from the conclusion;
it was used only to identify the actual law in this passage.

For positive initial measures, apply the sinc/Fejer argument directly
to the limiting law's own Fourier transform to obtain FMR3. No
supremum over balls is passed through weak convergence, and no
assumption about mass on ball boundaries is needed.

This is a corollary conditional on the stated FMR5 hypothesis, with
the required coupling already supplied by MTS. It is not a stability
assertion for a general merely state-measurable row.

## 4. Exact scope and continuation point

The Fourier kernel may depend arbitrarily on physical time and mark;
the library may be continuous, have unbounded frequency support, and
have no frequency moments in the finite-activity theorem. Under FMR5
the physical activity may also be infinite. Kinetic changes of scale
push the frequency kernel forward by the corresponding linear maps
and absorb a unit base-point phase into b. They preserve the mass
bound and the representation. A finite transformed Lipschitz constant
is enough for the full-activity corollary, so the structural rescaled
small-ball estimate is unchanged.

The uniform Fourier-variation representation is a real extra premise.
An arbitrary bounded measurable state coefficient need not admit
FMR1 with a subprobability kernel and |b|<=1 at the same structural
contrast. This proof does not manufacture such a representation.

The result is power single-frequency decay and small-ball
nonconcentration. It does not control a common frequency block,
arbitrary small-volume spatial sets, colored-law overlap, total
variation continuity, or the exact unrestricted Holder target.

## Exact supporting versions

- PTF v1, `alternate_recorded_physical_times_allow_timewise_fourier_routing.md`,
  blob `8e9a5b77ad8741b2d02ae86656658b522e001d1e`.
- WPI v1, `alternate_whitney_reference_intervals_give_full_law_spatial_power_nonconcentration.md`,
  blob `2973016110a34394105d2222f94bbc72d4601e3b`.
- HTI v1, `alternate_full_affine_holding_transitions_have_bounded_external_time_information.md`,
  blob `0b8044d177f4f4d61410c673bde3827a345b3464`.
- MTS v1, `lag_radial_coupling_removes_the_finite_physical_activity_restriction.md`,
  blob `829a206ea3694248868a90b38d7df827371eae99`; fresh independent audit
  `1437fad6ad13a5a79856cc45a7700f0ec481678e`.

MTS was read in full for this interface, including the original-even
drift cancellation, common large proposals, and fixed-frequency law
convergence. Its proof is an inherited audited input here.
