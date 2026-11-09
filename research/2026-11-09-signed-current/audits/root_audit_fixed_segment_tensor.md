# Root audit of the fixed segment tensor and coarse refit

Date: 2026-11-09 UTC. Auditor: `/root`.

Frozen source: `notes/fixed_segment_tensor_native_coarse_refit.md`,
Git blob `59d39643e1bcfea79a06556ecbedca48b80b5d34` (FST v2).
The previous version `d7975dbd69dc2dda8b70b19d01bb3b0a09f35fdd`
is preserved. Root discussed the fixed-radius representation and
requested the explicit `R<1` scope in the frozen example.

Verdict: **CHECKED as an exact representation, native coarse-refit
estimate, and explicitly incomplete evolution reduction.** No positive
full-phase diffusion or target resolution follows.

## Representation and the common physical receiver

The triangular segment identity integrates the second derivative twice;
its factor one half agrees with the even-mark generator. The row remains
at the actual source, including for intermediate segment receivers.
The fixed outer measure has total variation bounded by twice its finite
jump rate. No tail has been truncated from the equation.

For Student noise, bounded translations give both matrix bounds by
integrating the isotropic ball tensor. The stated lower constant uses
`l-a>0`, and the constants depend on the fixed ratio `R/H`. Pure velocity
derivatives fall on the Student kernel. The combined segment receiver
kernel is dominated first by this kernel and then by the original stable
receiver measure. This is a domination used to pay an analytic receiver
error; it does not create a new physical law for the coarse observation.

Splitting `I-b^tr(receiver)` through the actual incoming posterior gives
the physical risk plus receiving-energy payment in FST10. The same
argument pays the ordinary coarse posterior. Trace domination then
controls their refit. For the matrix discrepancy, the normalized positive
matrix mark has Frobenius norm one; conditional Cauchy--Schwarz justifies
FST14 without treating signed off-diagonal entries as densities.

## Additional observation and the complete equation

The tower identity in FST15 is exact under the single prior `P`: its
first term is the conditional covariance of the fixed label `N/P`, and
its second is the conditional mean of the already paid discrepancy.
Conditional expectation contracts the latter in `L^2`, also for a
deterministic age depending on physical time. It does not contract the
first term to zero.

The pure vertical Student factor supplies the relative Hessian bound
for the binary posterior uniformly over additional convolution. With
`U=u(1-u)`, the estimates `int P U^2<=r^I` and
`r^I/(r^B+eta)^2<=(1+rho/eta)/eta` give FST19 by two
Cauchy--Schwarz inequalities. The finite outer-mark current has the
claimed `R^(-sigma) r^I` bound. Neither estimate pays the remaining
fixed-label covariance automatically.

Convolving `div_x(v mu)` produces the positive `div_x J_H` term with
`J_H=mu*(w r_H)`. Differentiating
`(H^2+|w|^2)r_H/[2(m-1)]` gives `-w r_H`; the ratio of Student
normalizers is exactly the coefficient in FST22. Thus the remaining
term is `-sum_j partial_(x_j v_j) S_H`. The reflected-copy PDE subtracts
the constant stable amplitude and leaves exactly FST23. No actual
`TU` test has been identified with this mixed derivative.

For Gaussian noise the mixed term becomes constant, but its full phase
matrix is indefinite. The symmetric segment average gives the stated
Gaussian lower bound. Conditional Jensen and the exact likelihood-ratio
moment give FST26 for every finite `p`; there is no pointwise upper
bound. Holder's inequality then yields the weaker native Gaussian
refit in FST27. These moment estimates do not repair the indefinite
mixed term.

## Frozen test and remaining obligation

Version 2 restricts its example to `0<R<1`, with the velocity profile
quadratic on that complete ball. This makes the FPR mark denominator
exactly quadratic, so the row there is constant on each spatial tag
fiber as asserted. In the scaled genuine-copy limit, the pure vertical
Student factor separates, the ordinary score becomes independent of
velocity, and the two different row values produce the explicit
nonzero tensor-prior refit. Tightness and boundedness suffice for the
zero limit of the fixed-source square. The example is frozen; it does
not have a paid temporal native ledger and is not an admissible target
counterexample.

The useful reduction is a fixed, bounded, elliptic matrix label plus
an integrated paid alignment error, a finite outer remainder, and an
explicit mixed spatial/velocity flux. A closing potential must treat
that complete equation on the same law. FST does not provide it.
