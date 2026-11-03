# Independent reconstruction of the flat-plateau contrast family

Date: 3 November 2026. Auditor: `/root/communication`.
Source: `counter_flat_plateau_linear_contrast.md` (FPL), frozen blob
`f7960b656a81386e324a4a707bef027b60a2f259`.
Verdict: **NO_GAP_FOUND in the actual classical construction, the
uniform data bound, and the necessary/sufficient 1/p contrast order
within the specified fixed-shape family.**

This is an independent reconstruction of the complete proof. It does
not assert a fixed-parameter counterexample to the some-exponent
target, nor a sharp general exponent for all admissible rows.

## 1. Fixed profile shape and complete bounds

The chosen smooth odd zeta gives chi(tau)=zeta(cos(pi tau)) with
period two and chi(tau+1)=-chi(tau). Its positive and negative
plateaus have the stated fixed half-width 1/4. All derivative bounds
are independent of p and r. The complete radius profile with both
cutoffs is globally smooth for every r>0 and supplies all exterior
velocity values.

The radius bounds inherited from HCP give uniform first and second
radial derivative estimates for rho^p chi(log(1/rho)). On the core,
transport has scale rho^(p-sigma). The full stable integral has the
same upper scale by the small-Hessian/large-tail split. The factor
1/(sigma-p) is uniformly bounded for p<=sigma/2. This calculation
retains the receiving cutoffs and bounds the absolute curvature;
there is no needed signed-tail cancellation.

## 2. Exact two-receiver plateau geometry

On either annulus, the actual receiving radii obey
(L-1)rho<=rho_+,rho_-<=(L+3)rho. The logarithmic annulus error
1/16 plus the receiving-radius error bounded by 8/128 is at most
1/8, strictly within the fixed plateau half-width. Both receiving
values therefore have exactly the designated plateau sign. Their
radii are at least (128/3)rho>e rho, so each receiving magnitude is
at least e^p rho^p>=(1+p)rho^p.

The departure value is retained in [-rho^p,rho^p]. It follows that
the full second difference has magnitude at least 2p rho^p with
the selected sign. The exact annular stable mass is bounded below
by a structural positive multiple of rho^(-sigma), independently
of p and r. This proves the two response lower bounds linear in p.
The core radius needed to keep both receivers inside the unit-cutoff
region is fixed independently of p because the annuli have fixed
relative radii and width.

## 3. Exact row, forcing, and finite-rate scope

The discrepancy G=v.grad_X F-L_1 F has magnitude at most
C rho^(p-sigma). Dividing by the full selected annular response
of the same sign gives a nonnegative coefficient at most C_0/p.
The row 1+c_r 1_(A_r) therefore lies in [1,1+C_0/p] and has
exact generator response L_1 F+c_r J_(chosen)=v.grad_X F.
At zero discrepancy the positive branch has coefficient zero,
so that branch is also well-defined. The annular selection and
full receiving integrals are Borel; only measurability is required.

Outside the fixed core, the radius is bounded below uniformly in
p and r. Small receiver segments then have uniform Hessian bounds;
the remaining stable tail uses the bounded complete profile. The
compact velocity cutoff also bounds v.grad_X F globally. Thus the
source bound is uniform in p,r, including at the prescribed exterior
branch of the core boundary. The correction is supported on marks
of magnitude at least a structural multiple of r and is bounded by
C_0/p. Its extra global proposal rate is consequently finite for
every fixed p,r, with the stated C p^(-1)r^(-sigma) bound.

The spatial change X=lambda x is exact: both transport and the
generator are multiplied by lambda. It yields the required interval
[lambda,Lambda] under the displayed contrast assumption and source
bound C lambda. Global definitions of F and H make it unnecessary
for the transformed spatial support to fit inside the original unit
ball. This verifies the data norm C(1+lambda) uniformly in p,r.

## 4. Explicit interior pairs

At r_n=exp(-2n), v=0 and X=0 the radius is r_n and chi is +1.
At X=sqrt(exp(2q)-1)r_n^q e_1 the radius is exactly e r_n and
chi is -1. Their value difference is (1+e^p)r_n^p. Transforming
back to x gives precisely the separation in FPL16. Both points
are in the target interior and have unit cutoffs for all large n.
The quotient therefore diverges for every alpha>p/q. A single
amplitude normalization, independent of p for fixed lambda, preserves
the row and the divergent quotient.

## 5. Necessary contrast for every realizing row

At the regularized center the profile is even in the receiving
velocity, so half of its second difference is its single centered
increment. The substitution tau=(1/2)log(1+|y|^2) gives exactly
the stated weight W_sigma and g_p=exp(p tau)chi(-tau)-1.

For fixed tau, (g_p)_+/p tends to tau precisely on the maximizing
plateau set {chi(-tau)=1}, and tends to zero elsewhere. Its majorant
tau exp(p_0 tau) is integrable against W_sigma: near zero the product
has size tau^(-sigma/2), and at infinity p_0<sigma gives exponential
decay. The negative part vanishes near zero and has an integrable
exponential majorant away from it. Dominated convergence proves
P(p)/p->A>0 and N(p)->D>0. Their positivity follows respectively
from the positive plateau near zero and the negative plateau near
tau=1. These constants are independent of dimension apart from the
sphere-area factor, which cancels in the ratio.

For fixed p, the cutoff affects only remote rescaled receivers and
its error is dominated by the integrable tail
C(1+|y|^p)|y|^(-d-sigma). Thus the full curvature masses of the
actual smooth profiles converge to the displayed limits. If
Lambda P(p)<lambda N(p), every admissible row has strictly negative
generator at those center points with size r_n^(p-sigma), whereas
transport and time derivative vanish there. Continuity of the
extremal integral and the transport for each fixed smooth profile
makes this a lower bound on an open neighborhood, so it forces the
ESSENTIAL source norm to diverge. The argument applies to every
realizing row, not only the constructed finite-annulus row.

It follows that the necessary contrast is [D/A+o(1)]/p. The fixed-p
small-r limit precedes the p-to-zero asymptotic, preserving the target's
quantifier order. The sufficient 1+C_0/p and this necessary order
match for the fixed plateau shape in every dimension.

## 6. Scope retained

At large fixed K=Lambda/lambda the construction excludes exponents
above C_0/[(1+sigma)(K-1)]. This is an upper restriction on any
possible structural theorem. It is stronger than the sine-family
restrictions but still leaves a positive exponent at each fixed K.
Sending p to zero changes the required contrast; no conclusion
defeating every positive exponent at one tuple is licensed.
