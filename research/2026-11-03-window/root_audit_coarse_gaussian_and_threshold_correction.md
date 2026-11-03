# Independent audit: coarse Gaussian occupation and the original-threshold correction

Date: 3 November 2026. Auditor: /root.
Verdict: NO_GAP_FOUND in CGL's stated positive-copy occupation theorem and
STC's explicitly corrected original-threshold multiplier branch. These are
auxiliary results, not a resolution of the unrestricted target.

## CGA1. Exact frozen candidates and reading scope

Read completely and reconstructed:

- `alternative_coarse_gaussian_density_lindeberg.md` (CGL),
  blob 30ccb3719267ffb6905b01a80228fee0fa2039a1.
- `pairing_smooth_tag_original_threshold_correction.md` (STC),
  blob b64a05a9c4744881e6315c9323e683a67a61da0c.
- The frozen SRT predecessor, blob ec83508452f045877c14faefd25121ab8ac061f7,
  was read earlier. Its SRT5 current identification and differentiation of
  U were NOT valid as written. STC expressly replaces those steps. This
  receipt does not silently mark the uncorrected predecessor as proved.

The root independently derived the related Gaussian remainder in EGR,
blob 4db0612314b36aa0beba4dd8837a298f26f0f699. CGL's power-compatible
pointwise estimate and amplitude absorption were independently supplied
by alternative_mechanism. Hao--Zhang's actual primary Section 2.1 was
inspected directly; only its frozen-prior Gaussian matrix identities and
triangular argument are used, not an asserted jump-law density theorem.

## CGA2. Covariance, Taylor coefficient and the actual prior

For the normalized row epsilon^(sigma-2) 1_(|w|<=epsilon)
k_t(w)|w|^(-d-sigma), polar integration gives exactly the displayed
lambda_bar and Lambda_bar bounds for A=(1/2) integral w tensor w K.
The fourth moment is at most Lambda |S^(d-1)|epsilon^2/(4-sigma).
No initial moment, Markov disintegration or phase density enters these
calculations.

The free-coordinate jump is L_s w, L_s=(-sI,I)^T. Direct inversion of
Sigma_(s,t) gives L_s^T Sigma_(s,t)^(-1)L_s=4I/(t-s). Under the convention
g_C=N(0,2C), the difference
G(z+e)+G(z-e)-2G(z)-D_e^2G(z) has leading coefficient D_e^4G/12.
CGL3.1 gives exactly this coefficient, since the integral of
(1-theta)^3 is 1/4 and there are two equal quartic terms. The even
GENERATOR is half this difference. There is no missing factor of two.

A bounded whitened shift and a fourth-degree Gaussian Hermite polynomial
are bounded by a Gaussian with doubled covariance, with a dimensional
constant. The original pointwise row upper bound then gives the SAME-prior
estimate |E|<=C epsilon^2(t-s)^(-2)p^(2a). Holder and convolution
contraction give integral (p^a)^(p-1)|E|<=C epsilon^2(t-s)^(-2)||p^a||_p^p.
The superscript 2a is a covariance amplitude, not a power.

## CGA3. Power identity and triangular absorption

The differentiation at fixed terminal t gives the local coefficient
B-aI, because partial_s Sigma_(s,t)=-L_s L_s^T. Integration by parts yields
exactly the two terms in CGL4.1. The divergence of B has squared norm at
most d sum_(i,j)|D_j B^ij|^2. The displayed Young coefficient, ellipticity
margin and leverage factor therefore reconstruct CGL4.5.

The perspective q^2/f^(2-p) is convex for 1<p<2, also for signed matrix
entries q. Differentiating its Gaussian convolution and completing the
square gives the stated coefficient 2(2-p)/p in the lower bound for
-minus-partial_a V. This is a finite d-by-d matrix calculation for ONE
frozen incoming pair of measures; the evolving row is not frozen in time.

In the triangle 0<=s<=t-h, h<=t<=T, the diagonal face is exactly J_h.
The initial Gaussian face is bounded by C integral_h^T t^(-2d(p-1))dt.
It is finite with the claimed power of T precisely when 2d(p-1)<1.
The Loewner comparison at r and 8r, monotonicity of V, and Gaussian
amplitude comparison yield the displayed C_HZ(p)J_h. Its coefficient
tends to zero with p-1.

Crucially the NEW error is at most

    C epsilon^2 integral_0^(T-h) integral_h^(T-s)
            r^(-2) integral_(a0)^(a1)||p_(s,s+r)^a||_p^p da dr ds
                       <=C epsilon^2 J_h/h.

The inequality uses the same fixed s law and increasing covariance, not
monotonicity of the actual evolving law. Taking h>=C_*epsilon^2 absorbs
this term in the SAME J_h. All integrals are already finite at positive h.
Finally the determinant-one shear (y,v)->(y+sv,v) sends Sigma_(s,s+h)
to the displayed reflected kinetic Sigma_h, confirming the physical form.

The proof actually uses only evenness, a maximum jump size epsilon,
uniform ellipticity of the quadratic covariance, and a fourth moment
bounded by C epsilon^2. The stable formula supplies these inputs. This
observation does not remove the maximum-jump premise or the positive
Gaussian scale floor.

## CGA4. Exact scope of the new occupation bound

CGL is a structural Lp bound for the original law AFTER Gaussian
observation, integrated over actual time, for h>=C_*epsilon^2. It is not
an unsmoothed density theorem at fixed epsilon, a terminal-TV estimate,
or an arbitrary-Borel receiving trace. Sending h to zero at fixed epsilon
is expressly forbidden by its hypothesis.

Read also `alternative_diffusion_classifier_scale_gate.md`, blob
522767e944672549fedf06a4cc3590192fb52fe3. The physical scale interval
2(2-sigma)/3<theta<2 is nonempty. But a receiver error D_R alpha divided
by its admissible classifier threshold of order alpha log(1/delta_phys)
leaves D_R/log(1/delta_phys). Thus making alpha smaller at fixed R does
not absorb an available exponential-in-R^(-2) coefficient. The diagnostic
finite-state martingale correctly demonstrates this generic suppression
loss, with no claim to be an admissible kinetic counterexample.

## CGA5. The corrected original-threshold multiplier argument

The valid STC branch starts with FCW's SAME original-r RHF current. It does
not identify that current with the bounded zeta=arctan(v)-kappa t hinge
current. On an original threshold strip [-L,L], the clipped straddling
length is at most (1+L^2)|arctan(v)-arctan(w)|; hence the horizontal pair
bound is available without a vertical gauge change.

For a normal current T, continuous bounded u and bounded Lipschitz B,
let E_0=int|u-i|d|T| and E_1=int|u-i|d|div T|. Smooth approximations B_n
converge uniformly and have uniformly bounded gradients. The exact
product rule, mass convergence of B_n T, distributional convergence of
their boundaries, and weighted lower semicontinuity with continuous
weight |u-i| give

    int|u-i|d|BT|<=||B||_infinity E_0,
    int|u-i|d|div(BT)|
       <=||B||_infinity E_1+Lip(B)E_0.

These are variation inequalities. The defining distributional pairing of
div(uBT)-u div(BT) then gives STC5. No derivative of u and no undefined
multiplication of an arbitrary order-one distribution by a Lipschitz B
is used. Applying this to B=b composed with the actual inverse chart
retains the complete product-rule boundary, with Lip(B)<=Lip(b)Lip(G).

The same-chart, base-only tagged population limit must retain its full
transport/product-rule boundary; the local transport and original-RHF
commutators are controlled at fixed parameters before observation is
removed. This statement does not construct a new chart from an arbitrary
history tag. A velocity-dependent multiplier still has its separate
threshold commutator. A nonlinear born/age tag is not covered by this
base-only multiplier theorem.

## CGA6. Remaining obligations

Neither CGL nor corrected STC supplies EWR's favorable macroscopic sign.
The former needs an affordable original-profile trace at its coarse
Gaussian scale, while the latter pays a multiplier of the already
specified same-law original current. Every source, threshold gauge,
copy face and parameter order remains attached to its own result.
