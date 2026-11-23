# Independent audit of BHC36

21 November 2026 UTC. Reviewer: `/root/direct_proof`.
**Verdict: NO_GAP_FOUND in the declared actual-law auxiliary scope.**
This is not an audit of a complete Hölder proof, a positive normalized
source comparison, or a closed coarse/fine rectangle.

## 1. Exact reviewed version and independence

Candidate:
`../notes/current_balanced_hellinger_physical_current_and_height_ledger.md`,
version 2, blob **`3b3dcbb7eef58f0e55df4acb19e052781353b0be`**.

The exact first version, blob
`36d56d0cfcb04517bee2f14d2ddb11d382bf7fd4`, is preserved as
`../versions/current_balanced_hellinger_physical_current_and_height_ledger_v1.md`.

I reconstructed B3--B34 from the displayed definitions and read the full
candidate. I freshly read the exact CBF32 source
`5a96f340370216b76984fd1ae61193d06bb373ba`, checked its transport identity
against HCC36, and reread DHC36's full-row conjugate proof through its
sublinear integrated bound. HHD36's global remainder is the source I
previously independently audited at
`3f0015fa819dc5cfb58f058dd3e896d74970be8d`.

I authored the separate terminal-potential constructions. This review
therefore treats BHC's assumed actual source decomposition as an INPUT;
it does not purport to independently re-audit my own TRP/SRP construction.
The new work reviewed here is the Hellinger bridge, full physical-time
identity, unbounded-variation control, and its indexed-family scope.

## 2. Two precision corrections made during review

No scalar inequality or current sign needed correction. Version 2 adds
two necessary bookkeeping conventions explicitly:

1. The drift a_i is BEFORE the nondecreasing height compensator C_i in
   `dU_i=a_i dt+dM_i-dC_i`. Its absolutely continuous part is not also
   subtracted from a_i. The favorable tangent from C_i is counted once.
2. At atomic purely vertical or decreasing-height source faces, first
   form the actual nonnegative output-density increment. Its Hellinger
   contribution is the exact positive secant, with the varying first
   variation, not old beta times that increment. This also includes an
   initial hidden disclosure atom.

These conventions are now stated adjacent to B14 and agree with the
actual diffuse/atomic chain rule. My verdict applies to the revised bytes.

## 3. Exact balanced bridges and finite information ledger

The raw bases M_i are probabilities because the observer is a probability
kernel and m_i is the raw original mass. The tilted bridges P_i have mass
one because their output integral is `E=int sqrt(q0 q1)`. Both have output
marginal `sqrt(q0 q1)dy/E`, and each Euler mass is exactly E/2.

The likelihood ratio is

    dP_i/dM_i=(m_i/E)g(U_i) sqrt(q_(1-i)/q_i).

Squaring and using g^2<=g gives

    int (dP_i/dM_i)^2 dM_i<=m0 m1/E^2.

Consequently both KL terms are finite. A second conditional
Cauchy--Schwarz calculation gives

    E_(P_i) exp[-log(g(U_i))/2]<=sqrt(m0m1)/E.

Thus the height information is finite as well. Finally the elementary
bound `sqrt(ab)|log(a/b)|<=C(a+b)` pays the output-log-ratio integrals.
Their cancellation is therefore a legitimate cancellation of finite
terms, not an infinity-minus-infinity step. It proves B9 exactly.

This algebra remains valid when the feature depends measurably on the
output velocity. Under the REFERENCE base M_i, the noise is still the
original independent K_h sample. The tilted bridge is only an integration
device; no source or physical dynamics are transferred to it.

## 4. Transport sign and the original physical product

The hard-cap kernel identity is

    partial_h K_h(z)=B_h K_h(z)+z_v.grad_(z_x)K_h(z).

It is the vertical boundary generator B_h, not the different age measure
A_h of CBF32. At source Z_t, the physical transport contributes
`-V_t.grad_(y_x)K_h(y-Z_t)` and h=T-t contributes `-partial_h K_h`.
Their sum is exactly

    -y_v.grad_(y_x)K_h(y-Z_t)-B_h K_h(y-Z_t).

Because the height parameter is y_v only, no derivative of that parameter
appears in the spatial output transport. The measure-preserving output
flow cancels the integrated transport without assuming a velocity moment
of the original priors.

The physical jump remainder B12 is the exact product remainder after
subtracting the actual height tangent. The true post-height is retained
at the same fixed output parameter. The original small physical linear
compensation cancels in the even-row principal value; no common channel
is removed before applying that even-row estimate.

With the version-2 compensator convention, the decreasing-height tangent,
continuous vertical bracket, and pure vertical convex remainder are
favorable. At atomic nonphysical output increments their exact secants
are required as stated above. On finite localization B14 is an equality;
substituting the source upper bound gives B15 in the stated direction.

## 5. The copy square is used only in its legal scope

For output-independent heights, q_i is a genuine convolution. At a
vertical copy mark write `R_i=q_i(y+w)/q_i(y)`. The difference between
the Euler increment and the translated overlap increment is

    (e/2)(R0+R1-2sqrt(R0R1))
       =(e/2)(sqrt(R0)-sqrt(R1))^2.

Integrating the translated overlap difference gives zero. This proves
B16, including its factor 1/2 for the stated generator convention.

For a height family indexed by y_v, B_h also shifts the parameter when
applied to q_i. The original current contains only g(U_i^(y_v)) B_h K_h,
so importing the convolution square would be incorrect. The candidate
correctly retains only B13's raw copy term and asserts no sign for it.
This distinction is essential for the diagonal terminal potential.

## 6. First variation and moment bounds

For `Phi_delta(a,b)=sqrt((a+delta b)(b+delta a))`, direct differentiation
and `sqrt((a+delta b)(b+delta a))>=sqrt(ab)` show that its first numerator
piece is at most `sqrt(b/a)`, while the other is at most sqrt(delta).
Thus B17 is correct. The derivatives are bounded at fixed delta. This
regularizes the analytic overlap without relabelling the original native
colours or their receiving laws.

The exact B9 budget controls both the DHC height quantity Q and the own-
noise entropy tilt. In particular `Q<=C(1-log g)` and
`b_g<=C epsilon(1-log g)` give B20. The hard-cap Chernoff envelope supplies
the original-noise exponential moment of
`F(Z)=1+|Z|log(2+|Z|)`, so the entropy inequality gives B22's F bound.
Applying the same inequality first to `exp(S/C)`, followed by a concave
majorant for powers of log, gives its logarithmic S-moment bound.

The Euler factor is E/2 for each colour. Consequently the complete raw
copy bound is `|C_copy|<=C E L/h`, and the adverse height-source cost is
`C epsilon A E L`. The copy constant is independent of epsilon. No
bounded-posterior test or output independence of g is used for these
entropy estimates.

## 7. Full-row receiving estimate and exponent check

DHC's scalar minimization is applied to the true receiver at each fixed
source/output pair. Its difference from the actual remainder is a
nonnegative actual receiver excess. HHD supplies the lower log-kernel
remainder for any `max(1,sigma)<r<2`, and the complete original even row
then gives B27 with every far tail retained.

For the mixed height/noise term set

    a_*=(1-sigma)_+ +min(sigma,1)/4,
    gamma=(1-a_*)/2.

The required Hölder height exponent is
`a_*/(1-gamma)=2a_*/(1+a_*)<1`. It is therefore paid by B20 on the SAME
bridge. The remaining noise moment is finite by B22. The resulting
`L^a_*[1+log(1+L)]^sigma` is bounded by `C L^theta`, where
`theta=1-sigma/(2r)`: for sigma<1 the positive margin follows from
`theta-a_*=3sigma/4-sigma/(2r)>0`; for sigma>=1 one has a_*=1/4 and
theta>1/2. The curvature term has the same bound directly.

Thus B28 and B29 are correct. The negative parts are integrable on each
positive-age compact band after the stated positive-E localization.
Favorable receiver/source/vertical measures can pass by Fatou. This is a
lower measure statement unless all signed terms have the stronger
integrability needed for equality. No lower-ellipticity coercivity was
created by this negative-cost estimate.

## 8. Native source coupling and complete faces

At a fixed output, the Euler masses are balanced before selection. After
the channel and sending-height weights they are exactly B34 and need
not be balanced. The candidate only couples dominated submeasures of
these actual weighted source measures. Preserving the two true receiving
marginals at the same receiving velocity then gives B33 from the declared
native all-receiver height barrier. No sending-height subtraction is
inserted and no missing lower source-mass bound is asserted.

The original and self-completed receiving heights in B30 are different
possible interfaces. They are not silently interchanged. Every actual
receiver still needs the compatible native trace and legal exterior
convention of the application.

True births and exits use their exact Hellinger secants. In particular
the unweighted exit mass does not linearly control the exit loss under
unbounded beta. Artificial potential resets also remain actual adverse
faces. A fixed full-terminal potential avoids a reset only when that
separate process has really been constructed.

## 9. Scope of the verdict and remaining obligation

The exact balanced-information identity, the full actual physical-time
current, the output-velocity-indexed extension, and the displayed
negative-part bounds pass this review. The parameter family is required
to be jointly measurable and to have the actual source decomposition;
its construction and native trace remain explicit inputs.

The candidate does NOT prove that the selected source pays the raw copy
term, that its two selected masses have a quantitative common part, or
that the actual fine/noise exponent beats the remaining clock. The
unrestricted target therefore remains open. These limitations are
correctly retained in the reviewed version.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
