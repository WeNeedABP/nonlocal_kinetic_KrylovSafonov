# Independent audit of the finite-mass smooth PMG flux

Date: 20 November 2026. Auditor: `/root/duality_bridge`.
Identifier: **SFG34-A**.
Verdict: **NO_GAP_FOUND in the stated finite-flux, receiver-regularity and original-source commutator scope.**

## Exact source read

Candidate: `notes/root_finite_mass_smooth_positive_flux_gauge.md`,
exact **e2ee7ca3bf540b79bc180e7ff3d541058da119d3**, 9949 bytes.
The complete initial version b715ed6 was read and reconstructed;
the final 8|h|/16|h| annular adjustment and terminology change were
then read directly and the current complete hash checked.

The complete receiver derivation RFD34, exact
**23960b06970d64b9cfc76a75f115405c27a212d2**, and PMF34, exact
**9118ee3414d7ab4a1ebade973c811acc6a8279bc**, were also read. The
PMG construction and its inverse-map/covariance identities were
already fully reconstructed in this window. The old all-order Bessel
matrix potential, exact **8a6002d80add612cf5c4febb6b79dec46162d6fd**,
was reread for the inherited operator/fractional-mass distinction.

## 1. Positive split and constants

The physical split by `chi_R(theta)=(1+theta/R^2)^(-4)` is genuinely
positive on both channels. Its complementary total rate is bounded
by the original upper ellipticity constant times

    c_(d,a) R^(-2a)
      int_0^infinity [1-(1+t)^(-4)]t^(-1-a)dt.

This integral is finite by its O(t) numerator at zero and bounded
numerator at infinity. Thus no signed or infinite tail is hidden.

In the scalar flux, setting theta=q+ell gives

    Z_R=int_0^infinity theta^(-a)chi_R(theta)dtheta
       =R^(2-2a)Beta(1-a,3+a).

The covariance numerator is
`(1/2)int theta^(1-a)chi_R(theta)dtheta`, because
`int_0^theta ell d ell=theta^2/2`. The displayed covariance constant
and scaling are correct. The fourth and sixth Gaussian-mixture
moments use respectively `int theta^(2-a)chi_R` and
`int theta^(3-a)chi_R`, both finite for 0<a<1.

## 2. Exact positive factorization

For each original variance, the actual PMG martingale bracket is
`J_q^2 d ell`, its raw marginal is `gamma_ell h_q/m(theta)`, and the
normalizing factor m(theta) cancels the original Gaussian-mixture
endpoint mass. Multiplication by the positive soft cutoff and
Tonelli therefore give SFG4--6 with the stated factor 1/2.

The positive matrix factor `h J^2/det J` is uniformly comparable
to the identity. The comparison of `R_(a,R)(q,c v)` to
`R_(a,R)(q,v)` follows from ell=c^2 ell' and from the bounded ratios
of q+c^2 ell' to q+ell', including their soft-tail factors. This
verifies a COMMON scalar receiver kernel J_R for every allowed row.
Finite Z_R justifies absolute Fubini against a bounded Hessian in
all dimensions and orders. Even compensation and the complete
finite tail retain the original physical generator.

## 3. Scalar profiles and source weights

The clock tail W_R(ell) lies between structural multiples of
`ell^(-a)(1+ell/R^2)^(-4)`: restrict theta to [ell,2ell] for the
lower bound and use monotonicity for the upper bound. The Gaussian
integral then yields exactly the four regimes in SFG8. In particular
the only possible critical case is d=1,sigma=1 and the subcritical
case is d=1,sigma<1.

The global inequality `J_R(v)<=C R^2 |v|^(-d-sigma)` holds in every
regime, including the critical logarithm. Above R, the ratio is
`R^8 |v|^(-6)<=R^2`. These comparisons check the scale and all
velocity tails in the zeroth commutator.

## 4. Receiver differentiation and the critical local subtraction

RFD's fixed-q derivatives differentiate only heat averages and their
uniformly monotone inverse maps. The source row itself remains
measurable and frozen. On q>=|v|^2, the soft cutoff can be bounded by
`chi_R(|v|^2)`. On q<=|v|^2, its extra ratio is bounded by a fixed
fourth power of `|v|^2/ell`, absorbed in the Gaussian exponential.
Thus the RFD first-derivative and annular logarithmic-modulus proof
keeps that same soft-tail factor. Its derivative q integral converges
also in d=1,sigma<=1. This proves SFG10--11 without a pointwise
second derivative of the row or of the integrated flux.

For the second translation, the final outside radius 8|h| makes the
annular restriction literal when the two gradients are compared.
The radial integral of
`|h|^2 r^(-1-sigma)[1+log(r/|h|)]`
is O(|h|^(2-sigma)). The local region uses the integrable size in the
supercritical case. At d=1,sigma=1, subtracting the same value
N(16|h|) from all three translated terms cancels the constant and
leaves an integrable logarithmic ratio, hence O(|h|). In the
subcritical case the derivative is integrable at zero; evenness
gives a common continuous value there, and subtracting it yields
O(|h|^(2-sigma)). No extra critical logarithm survives in the second
difference. The first-difference bounds and normalized Besov
scaling consequently follow as stated.

## 5. Full receiving-source commutators and scope

The pointwise estimates imply, with the original row kernel K_z,

    |N_(k_z,R)(w)|^2/K_z(w)<=C R^2 J_R(w),
    |D N_(k_z,R)(w)|^2/K_z(w)<=C J_R(w).

Cauchy--Schwarz on the SAME source-to-receiver integral proves both
parts of SFG15. The factor g(v_0)-g(v) cancels the local singularity
for a bounded classical receiving field. The resulting estimates
hold almost everywhere, allowing infinity on the nonnegative source
side, and integrate against the original full carré energy. There
is no symmetry exchange between a sending and receiving row.

For base variables that are not Lebesgue absolutely continuous, the
displayed receiver densities and quotients are understood after
disintegration with respect to the common base projection of the
actual source measure. This preserves the Cauchy--Schwarz argument
and does not create a phase density. The new bounds control velocity
translations of the receiving flux; they do not assert compactness
in the unsmoothed base variables.

The remaining equation is exactly SFG16: its time and kinetic
transport derivative acts on mu, while its uniformly positive
matrix acts on the finite potential rho_R. The finite positive
tail and original exits/sources remain. Nothing in this audit
licenses substituting rho_R for mu or importing a local Aleksandrov
estimate before the complete transport commutator is paid.
