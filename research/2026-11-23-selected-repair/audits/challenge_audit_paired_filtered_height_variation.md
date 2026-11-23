# Independent audit of PFV37: exact paired height completion

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/root_paired_filtered_height_variational_formula.md`,
exact Git blob `1c2021a9331d0aad22cd19c10b413e671a3db782`.
Verdict: **NO_GAP_FOUND in the scalar paired minimization and its
declared Gaussian calibration**. It is not a posterior construction,
native-history obstruction or complete copy/current estimate.

I read the complete candidate and independently audited the full FBO37
current and source chain rule earlier in this run. I also read the full
PGC source and the exact full stable-row source conventions.

## Normalization and exact minimum

At an active source, g=a^2, g'=-2a/L and
delta_w^2 h=aL(2-t_+-t_-). Substituting in P1 and dividing by
qka^2/2 gives the two receiving positive-part squares, the term
2-2(t_++t_-), and EXACTLY 2eta|2-t_+-t_-|. In particular the
one-half normalization in J has not lost a factor two.

For fixed sum s>=0, a negative receiving t would increase the
other positive t without lowering a nonzero quadratic cost. The
minimum is attained with both nonnegative, proportional to the
opposite r, and equals R s^2 with R=r_+r_-/(r_++r_-).
For s<0 both can be nonpositive, giving zero quadratic cost; its
remaining affine part decreases up to s=0, so it cannot improve
the global minimum. It suffices to minimize over s>=0.

On [0,2] the quadratic has linear coefficient -2(1+eta), hence
stationary point (1+eta)/R. On [2,infinity) it has coefficient
-2(1-eta), hence point (1-eta)/R. Checking their respective
interval conditions gives all three branches P3. The formulas agree
at R=(1-eta)/2 and (1+eta)/2, including the eta=0 and eta=1 limits.

## Gaussian score and the actual source ratio

For literal Gaussian receiving shifts the paired ratios are
exp(plus/minus A-B), so R=exp(-B)/(2cosh A)<=1/2. At eta=1 the
middle branch therefore applies, giving P5 after restoring qka^2/2.
The deficit is at most min(B+log cosh A,1), and
log cosh A<=A^2/2. With A the whitened noise/mark inner product,
this is bounded by C min(|J_white w|^2(1+|noise|^2),1).
Full stable radial integration gives kappa^sigma(1+|noise|)^sigma.
For the eta=1 full-row calibration q=delta_src is the corresponding
constant row; with a general bounded row the same upper-envelope
integration would use its declared upper bound. No physical tail
is deleted in this scalar estimate.

If eta<1, the first branch is unbounded below as R decreases to
zero. Its minimizers t_+=(1-eta)/r_+, t_-=(1-eta)/r_- are finite
for each fixed pair of positive ratios. Taking a sufficiently small
source amplitude makes each a t_i at most one, or at most 1-u/L
when a buffer is retained. Thus the relative divergence does not
require negative original receiving heights. In this branch their
sum exceeds two, so the paired height curvature is genuinely negative.

At a single source its time derivative can indeed be set to the
source equality. This says nothing about global classical extension,
a second color, posterior decisions, or a zero-birth prefix. The source
explicitly retains those missing conditions. It also correctly notes
that P5 has already used the physical kernel term and cannot use its
positive receiving tail a second time for the removed observer copy.
No correction to the frozen candidate is requested.
