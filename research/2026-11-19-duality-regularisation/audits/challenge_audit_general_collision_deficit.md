# Independent audit: original-row collision and the Jensen deficit

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `../notes/duality_general_prior_collision_deficit_bound.md`,
frozen blob `2c8f427adcf43ef47388a95075e010593157fd31`.

Verdict: **NO_GAP_FOUND in the stated auxiliary upper bound.** The result
controls adverse original collision work by the point-prior Jensen deficit
and a small-power term. It does not prove negative collision work for a
general prior, and the candidate does not claim that stronger conclusion.

## 1. The exact global ratio and point-prior maximum

For every Gamma variance tau, positive Gaussian covariance ordering gives

    G_(epsilon^2+tau)(y)
       >=[G_(epsilon^2+tau)(0)/G_(epsilon^2)(0)]phi(y).

Integrating and then mixing the conditional velocity centers at fixed
Gaussian-observed x gives exactly `f/g<=r0`; no unspecified multiplicative
constant is needed. This reconstruction agrees with the same sharp bound
used independently in the contaminated-tube theorem.

Convexity and positive homogeneity of the perspective imply its maximum
over a probability mixture is at most its common point-component value.
The argument applies directly to a general measure by integral Jensen.
For the point component, `k(y)<=k(0)` gives the lower ratio envelope
`exp(-|y|^2/(2epsilon^2))`. Its Gaussian integral is q^(-d/2), proving
both bounds in (G4). Finally

    q-q^(-d/2)
       =(q-1)+(1-q^(-d/2))<=(1+d/2)(q-1)

for q>=1, which verifies the stated small-power constant.

## 2. The nonnegative source deficit is an exact Bregman quantity

For a point component z, moving S and J in the original first variation
gives

    U(z)=W integral g_z[q r_z r^(q-1)-(q-1)r^q].

Subtracting this from `F_delta=W integral g_z r_z^q` yields exactly
the Bregman remainder B_q(r_z,r) in (G6). It is nonnegative by convexity
of the scalar power. Its integrals are finite because both ratios are
bounded by r0 at fixed h. Integrating U against mu gives F(mu) by Euler
homogeneity, or directly by the same convolution identity. Thus both
statements in (G5), including the source-by-source sign, are justified.

## 3. Positive-convolution semiconvexity and the full row

The Gaussian paired-shift identity gives (G7) with exactly
`|w|^2/(2epsilon^2)` in its exponential, since the inverse covariance
velocity block is epsilon^(-2)I. It applies both to beta and to
`r0^a-alpha=S(r0^a-r^a)`, a nonnegative convolution by the exact ratio
bound. Their signs combine as

    delta_w^2 U
       <=2[1-exp(-|w|^2/(2epsilon^2))](q C0-U).

The bracket is nonnegative independently of the Bregman argument:
it is W times `q(r0^a-alpha)+a beta`. Multiplication by the ORIGINAL
source row, bounded above by Lambda, is therefore legitimate. The
factor one half in the original paired generator cancels the displayed
factor two. Radial scaling gives precisely the finite constant
`integral(1-exp(-|u|^2/2))|u|^(-d-sigma)du` and epsilon^(-sigma).

Every receiving mark remains in this integral. Only original increment
evenness is used; receiving symmetry is never inferred. Smoothness and
boundedness of the Gaussian-convolved first variation justify the full
generator for each fixed h, without a prior moment assumption.

## 4. Integrated bound and scope

Integrating the source inequality and using `integral U dmu=F(mu)` gives
the first line of (G10). Writing

    q C0 M-F(mu)=D(mu)+(q C0-F_delta)M

and applying (G4) gives its second line. The critical-weight derivative
follows by the chain rule and the radial-monotonicity estimate
`epsilon M'(epsilon)<=d M(epsilon)`. At `p=2/sigma`, the factor
epsilon^(-sigma)=2^(sigma/2)/h is correct.

The candidate correctly retains the physical transport and the sign
location of the weight reaction as separate obligations. The auxiliary
result is useful for a near-maximum argument because its deficit is
nonnegative at each actual source, but no receiving comparison follows
solely from a small integrated deficit. That further transfer is not
assumed in this audit.
