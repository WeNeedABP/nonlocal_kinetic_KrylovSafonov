# The variance-proportional positive budget for the one-sided copies

Date: 2026-10-27. Author: `/root/physical_winners`.
Status: complete auxiliary extension; independent review requested.

Inputs: OSC, `one_sided_stable_copy_energy_geometry_20261027a.md`;
ISS, `stable_copy_interval_score_source_check_20261027a.md`,
`b9622a2d549f9a27696336b54724d206522d3da1`; and VPP,
`compatible_copy_variance_proportional_positive_budget_20261027a.md`,
`3b115efa204bae90a7b8e2262e64eff5ca97fd07`.
The source/interval score lemma and VPP have separate reconstructions.
This note supplies the passive-current premise left open in OSC5. It
does not remove the initial-branch reveal defect or prove the target.

## OVP1. Statement and constants

Use either the positive-slope or reflected negative-slope OSC copy in
any dimension, with R=2 and the fixed smooth cutoff a of ISS5. Its
positive plateau height A and all other copy parameters are fixed.
For any compactly supported phase prior P, single-valued color F in
[0,1], and equal-time kinetic Hölder parameters eta,H as in VPP, put
`V=Var_P F`. Retain the genuine state-dependent even Gaussian current
channels of VPP. Then

    int_0^infinity dh int nu(dq)dtheta [T_(q,theta)(h)]_+
      <= C_B V {1+[(1+log_+(H/sqrt(V)))/eta]^(1-gamma_osc)},

    gamma_osc=sigma/[2(d+sigma)+2+sigma]>0.               (OVP1.1)

The interpretation at V=0 is zero. All current sizes and copied horizons
are included, and all priors, including singular ones, are allowed.
For V<=C_0 alpha, eta>=c_0 alpha, and fixed H,B, the bound is

    C alpha^gamma_osc [log(e/alpha)]^(1-gamma_osc)=o(1).   (OVP1.2)

There is also a direct physical-current version: if K_res(z,w) is any
nonnegative even density bounded above by Lambda |w|^(-d-sigma), then
`int_0^infinity [T_(K_res)(h)]_+ dh` has the same right side. Here the
positive part is taken after integrating its velocity increments. Use
K_res itself in the paired identity and its stable upper envelope in
the two mark regions; this is precisely the calculation in VPP2--5
without the preliminary Gaussian channel integration. This version
applies to `K-A|w|^(-d-sigma)` in OSC4 even if that residual has no
positive lower bound. It makes no claim about a Gaussian-channel
positive decomposition with uniform map constants when ellipticity
degenerates. Alternatively choose A<=lambda/2, which leaves a strictly
elliptic residual and permits the original channel formulation.

## OVP2. Verify every copy ingredient used by VPP

The OSC Lévy family is monotone in h. Its dyadic band is therefore a
positive independent convolution channel. Kinetic scaling is

    G_h =_law h^(1/sigma)(h G_1^x,G_1^v).

ISS extracts a free kinetic stable interval both from the full law and
from its dyadic band. It proves the full-copy pointwise vertical shift
comparison with exponent

    M_osc=2(d+sigma),

the bounded band score `C h^(-1/sigma)`, and relative full-copy first
and second phase derivatives at their natural anisotropic scales.
Convolution preserves these estimates under arbitrary hidden priors.
The reflection from the positive to the negative slopes preserves all
of them.

The required small-order moments of G_1 are finite. One direct argument
splits its Lévy measure at radius one: the bounded-jump component has
all second moments, while the finite large-jump component has any
moment below sigma, by its stable radial tail. The elementary
subadditivity inequality for powers below one (and its standard
finite-sum counterpart when needed) gives the corresponding moment of
their sum. In the eta range used here, the largest velocity power is
2eta<sigma and the spatial power is 2eta/(1+sigma)<sigma. Hence the
comparison-estimator risk is exactly

    R(h)<=min(V,C H^2 h^(2eta/sigma)),

with constants uniform for eta bounded away from sigma/2 on the stated
side. The monotone-information telescope is unchanged:

    int_0^infinity [E(h/2)-E(h)]dh/h=(log 2)V.

At h=0 this follows from the Hölder estimator. At infinity, the
compact-prior likelihood comparison below gives E(h)->0.

## OVP3. Coarse horizons and no omitted tail

Let the prior support be |z|<=B. At large h, every hidden displacement
in normalized copy coordinates has magnitude at most
`C B h^(-1/sigma)`. ISS's relative first and second derivatives,
combined with the fixed-scale local likelihood ratio, give

    ||m_h-F_bar||_infinity<=C B h^(-1/sigma)sqrt(V),
    ||grad_v m_h||_infinity<=C B h^(-2/sigma)sqrt(V).

For example subtract the likelihood at one fixed hidden origin in the
centered numerator. Its constant part cancels because
`E(F-F_bar)=0`; the remaining first difference is bounded by the
relative derivative times the normalized support radius. Use
`E|F-F_bar|<=sqrt(V)`. Differentiating that centered numerator requires
the relative second derivative and gives the second inequality.
The denominator stays between fixed positive multiples of the origin
likelihood once h exceeds a fixed h_B.

Splitting the stable velocity difference energy at
`|w|=h^(1/sigma)` gives

    D_all(h)<=C B^2 V h^(-1-2/sigma).

The absolute paired bound
`C[D_all+sqrt(R(h)D_all/h)]`, with R(h)<=V, therefore integrates on
[h_B,infinity) to at most C_B V. In particular the coarsest horizons
are paid even though the copy's angular Lévy measure vanishes outside
its wedge. No global isotropic phase-density comparison is required.

## OVP4. Import only the proved algebra, not an unproved endpoint

VPP2 and VPP3 are identities and envelope estimates for any copy with
the stated total score and shift bound. VPP4 uses the now-verified
band score. Replacing its M by M_osc gives

    int nu dtheta T_+(h)
       <=C h^(-1) R(h)^(1-gamma_osc)e(h)^gamma_osc.

The same Hölder telescope, fine risk integral and OVP3 coarse estimate
prove OVP1.1. No physical generator identity is used in this frozen step.

Consequently OSC4's favorable conservative physical inequality now has
a paid positive passive term whenever its ACTUAL current prior has
small variance and a controlled color modulus. Its mixed/source terms
can be paid by the universal score argument of LCB, with unchanged
`C sqrt(H T A_original)+2 H G` form. This is a valid analytic premise,
not a conclusion about the information carried by the hidden initial
branch. A two-population mixture has order-one color variance; splitting
it into low-variance branches introduces the explicit branch-reveal
entropy defect. That defect and local stopping remain separate terms
until proved otherwise.
