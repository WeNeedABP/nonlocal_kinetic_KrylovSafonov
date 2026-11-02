# Root reconstruction of local moments, weighted current, and isotropic response

Date: 2026-11-02, during the fixed evening window.
Status: written mathematical reconstruction, not formal verification and
not a claim that the unrestricted target has been resolved.

This audit records the new interfaces used after the third publication.
Root is the author of EWR/HCT and contributed the regression/pressure
coefficient, so independent receipts are identified rather than describing
all of this review as independent.

## RLA1. Actual local moments and the un-killed entropy flux

LVM1--6 were read in full. For psi_beta(v)=v(1+v^2)^((beta-1)/2), the
even-row split at (1+|v|)/2 gives a bounded generator for every 0<beta<sigma.
The local second-difference term is quadratic; the outer term is bounded
by C|w|^beta. No concavity of psi is required. The weak critical maximal
tail pays E sup|psi(V)|. In the stopped product F(X)psi(V), with F an
antiderivative of a nonnegative spatial test, the transport integrand
V psi(V)F'(X) is nonnegative. Fatou therefore proves its spatial-density
bound without presupposing that occupation moment. This is a collapsed
time measure only.

Integrating transverse marks preserves increment evenness. Each coordinate
projection retains an upper stable row and zero symmetric-truncation drift.
Summing the scalar bounds gives genuine local q moments for 1<q<1+sigma.
For the copied observation, the actual-V part uses a mass-one coordinate
kernel against this COLLAPSED measure; the copy-V part uses the CVM moment
profile. The latter has h exponent 1+sigma-q>0 and spatial ball exponent
q-sigma in (0,1). These facts pay the local observation moment uniformly
down to h=0, without an unconditional q-th copy moment.

The full spatial flux is locally finite, even for sigma<=1. On a compact
positive-h rectangle the copied p and q have locally integrable time
derivatives and p is bounded below on compact output sets. The quadratic
perspective chain rule is therefore legal there. Its spatial flux cutoff
is bounded by Q^(-1) times a local first moment, hence C Q^(1/q-1).
This vanishes uniformly in h. The resulting global current is a SIGNED
cutoff limit; this argument does not claim its absolute integrability.

For sigma>1, beta=1 is legal and L V_j=0. The original momentum equation
is paid by the local second moment and integrable E sup|V|. The scalar
hinge potential then has the exact positive Hessian [[P,-j],[-j,rho]],
including its colored counterparts. A local smoothing kernel with compact
support suffices for the Hessian argument; passage of convex potentials
uses local uniform convergence. No global second velocity moment is used.

Independent receipt covering LVM1--6:
`copy_audit_actual_local_velocity_moments.md`, blob
`58d6a78ae97aaff56a90163060108b1d7c9883ff`, candidate
`392218b671a000b76293d4c4ff4bb8128d121443`.

## RLA2. Regression, true faces, and EWR's exact scope

The additive conditional first moment exists at each fixed spatial output
for every sigma>0. Integrating the copy equation with velocity cutoffs
gives partial_h kappa=div n. Scaling gives the divergence of
-((sigma+1)/(sigma h)) x kappa. Isotropy and continuity force the radial
divergence-free difference to vanish. Thus RFX's regression and signs
are correct without a global first copy moment.

The resulting spatial covariance is exactly the sum of physical transport
and the positive copy debit. LVM now permits its full-law signed cutoff
identity, with no actual velocity exit. For EWR, the weight exp[-a(t+h)]
has D w=0 for D=partial_t-partial_h. The initial-time and high-h J faces
are nonpositive; the low-h face is bounded by the spatial Bayes risk;
the final-time face is <=exp(-aT)/(4a). The initial copied-risk minorant
uses only positivity of the additive density on a compact h/output/latent
set and balanced initial tags. It is an observation-noise overlap, not an
actual-law overlap claim. MRP1 explicitly allows any selected FINITE T.

Consequently a sharp failure family forces a positive weighted current.
The order of limits is fixed: choose the copy block and finite T, work at
h_alpha>0, remove the spatial cutoff, and then let alpha decrease. A
separate upper estimate on that current remains necessary.

Independent EWR receipt covering the un-killed extension:
`copy_audit_exponential_rectangle_reduction.md`, blob
`84f52238354e666d0c457e47618c71e985352958`, candidate
`eef042befe06f2fde5a5e206bba7b154bb39a08b`.

## RLA3. The higher-cap local trace and its outgoing geometry

The actual source has bounded jumps and all positive Poisson exponential
moments. Chernoff at theta=log(m/B_R) gives saturation probability
O(B_R^m), while its predictable cap is pathwise <=m+1. SCT therefore
pays the ORIGINAL unclipped martingale, including overshoot, by C_m alpha.
The cap flag and high-velocity flag are removed before dividing the
classification error by epsilon.

On a bounded observation window the actual high-velocity error is
O((1+Q)R^(-q)), by LVM. Optimizing with the source cost R^sigma/log(1/h)
gives beta=q/(sigma+q)>1/2. HCT3's local fine-to-coarse comparison correctly
enlarges the coarse output window; it does not assert false local risk
monotonicity.

For the outgoing extension, the source-good ballistic displacement hV
and independent noise must fit TOGETHER within the classifier radius.
The supplemental review caught a constant allocation issue; the final
HCT5 assigns one eighth of the level-set separation to each, leaving
total one quarter below the one-third safe radius. Its local bad-V split
uses either |V|>1/h, noise>1, or the fixed actual spatial window B_(Q+2).
The first two probabilities are O(h^sigma), and LVM pays the last with
R^(-q). The choice theta=min(log(1/h),1/alpha) makes the argument uniform
through the smaller-h range without changing the hidden shear by a
monotonicity argument.

Independent receipts: `trace_audit_local_trace_higher_clock_cap.md` for
HCT1--4 and `entropy_audit_outgoing_local_trace_wedge.md` for corrected
HCT5. The local trace is not a global risk bound with beta>1/2.

## RLA4. The entire isotropic response and its necessary localization

ISR1--7 were reconstructed. At unit stable scale, the small-mark second
difference is bounded by C|w|^2 p(x); the large-mark part is bounded by
the convolution of two integrable stable tails. Thus |L_j p_a|/p_a<=C/a
for EVERY bounded even testing row, including signed rows. Its score has
mean zero. This is an isotropic spatial fact, not an analogous assertion
for a vertical operator on an anisotropic kinetic density.

Move the hidden-row response onto one independent half-noise. Subtracting
the fine-readout entropy is exactly mean zero conditional on the hidden
state and the first noise. The squared other factor is 4R-3e, by the actual
independent-channel conditional expectation. Hence the ENTIRE absolute
current is <=C a^(-1)sqrt(R e). Hidden row dependence on the original
label has not been averaged away.

The local extension is essential. The mean-zero subtraction must use
chi(Y), not chi(O). Its first term still has EXACT weighted orthogonality
4R_chi-3e_chi. Integrating the second noise with its SIGNED score first
turns the cutoff term into L_j P_(a/2)chi, uniformly bounded by C Q^(-sigma)
times the row amplitude. This gives the amplitude-uniform cutoff payment.
The positive local debit differs from the local half-amplitude risk
difference by at most C a Q^(-sigma). Integrating over a, the lower
unmatched band has favorable sign; this proves the genuine FIXED-prior
amplitude telescope with its cutoff error.

ISR7's same-band response difference also checks. Move the response onto
the fine noise at amplitude ca; the same entropy subtraction gives a
factor sqrt(R_1 e_c). Restarting the constant-noise chain at c0 a bounds
the final-band energy derivative by C e_(c0)/(theta-c0), hence
e_c<=C(1-c)e_(c0). This pays the singular c integral up to one. In its
localized version the debit on the right remains GLOBAL, as explicitly
stated; it is not silently replaced by HCT's local risk.

The fixed hidden shear X+hV changes when h changes. Neither the bounded
score, the local cutoff telescope nor the same-band response difference
is a proof of a kinetic horizon telescope. The narrow-wedge Young bound
still produces a risk integral whose known logarithmic decay is insufficient.

## RLA5. Conditional copy pressure: positive tensor and a signed remainder

Root and the trace agent separately computed the Fourier coefficient.
For sigma>1, subtracting the square of the exact conditional mean from
the second moment cancels the squared-gradient Fourier terms. The remaining
coefficient is A c h^(sigma-1)/[sigma(sigma-1)]. The inverse tensor is
rank one before convolution: it is proportional to u tensor u nu(du),
not identity minus a radial projection. This yields

    S_h=A h^(sigma-1)/[sigma^2(sigma-1)]
                              (u tensor u nu)*kappa_h.

Both its small-u and large-u integrals converge in the stated range. The
conditional innovation variance grows quadratically at large spatial
noise outputs, so it is not bounded by the typical velocity scale.
Multiplication by the Fourier frequency gives n_h=sigma h div S_h and
partial_h kappa_h=sigma h div div S_h.

The pressure rewrite of the spatial copy entropy was expanded directly:
beside the positive gradient quadratic form it contains
-D^2 b:(R_1-bR_0). The first/second derivative cutoff terms have precisely
the coefficient and signs in CPT4. Their global bound is
C_h[Q^(-sigma)+Q^(1-sigma)], tending to zero for sigma>1. This justifies
the complete SIGNED pressure identity, not separate absolute finiteness
of its two interior terms. Dropping the pressure-refitting Hessian would
be an actual change to the equation.

## RLA6. No promotion beyond the proved interfaces

The complete target in launch_message.txt is unchanged. No moment, density,
source-receiver symmetry, contrast restriction or whole-graph assumption
has been added to it. The preceding moment estimates are derived properties
of the actual sharp-family law, with their exact local and time-collapsed
scope. The existing proper-class Holder results remain conditional on
their original extra hypotheses.

The next substantive task is a favorable original-dynamics estimate for
the coarse physical velocity covariance or the actual amplitude/shear
debit, retaining its real faces. The new local trace and response bounds
improve specific inputs; they do not prove that final estimate.
